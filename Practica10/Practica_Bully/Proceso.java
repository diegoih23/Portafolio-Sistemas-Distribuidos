import java.util.ArrayList;
import java.util.List;

public class Proceso {
    private int id;
    private boolean activo;
    private boolean coordinador;
    private static int totalMensajes = 0;

    public Proceso(int id) {
        this.id = id;
        this.activo = true;
        this.coordinador = false;
    }

    public int getId() {
        return id;
    }

    public boolean estaActivo() {
        return activo;
    }

    public boolean esCoordinador() {
        return coordinador;
    }

    public void establecerCoordinador(boolean coordinador) {
        this.coordinador = coordinador;
    }

    public void desactivar() {
        this.activo = false;
        this.coordinador = false;
    }

    public static void reiniciarContador() {
        totalMensajes = 0;
    }

    public static int obtenerTotalMensajes() {
        return totalMensajes;
    }

    public void responderOK(Proceso destino) {
        totalMensajes++;

        System.out.println(
                "P" + id + " responde a P" + destino.getId() + ": OK");
    }

    public void anunciarCoordinador(List<Proceso> procesos) {
        for (Proceso proceso : procesos) {
            if (proceso.estaActivo() && proceso.getId() != id) {
                enviarMensaje(proceso, "COORDINATOR");
            }
        }
    }

    public void enviarMensaje(Proceso destino, String mensaje) {
        totalMensajes++;

        System.out.println(
                "P" + id + " envia a P" + destino.getId() +
                        ": " + mensaje);
    }

    public void mostrarEstado() {
        String estado = activo ? "ACTIVO" : "INACTIVO";
        String rol = coordinador ? "COORDINADOR" : "PROCESO";
        System.out.println("P" + id + " - Estado: " + estado + " - Rol: " + rol);
    }

    public static void main(String[] args) {
        List<Proceso> procesos = new ArrayList<>();

        for (int i = 1; i <= 5; i++) {
            procesos.add(new Proceso(i));
        }

        // P5 será inicialmente el coordinador
        procesos.get(4).establecerCoordinador(true);

        System.out.println("Procesos creados:");
        for (Proceso proceso : procesos) {
            proceso.mostrarEstado();
        }

        System.out.println("\nPrueba de envio de mensaje:");
        procesos.get(1).enviarMensaje(procesos.get(4), "MENSAJE DE PRUEBA");

        System.out.println("\n===== PARTE 3: FALLA DEL COORDINADOR =====");

        Proceso p2 = procesos.get(1);
        Proceso p3 = procesos.get(2);
        Proceso p4 = procesos.get(3);
        Proceso p5 = procesos.get(4);

        System.out.println("\n--- Desactivando P5 ---");
        p5.desactivar();
        p5.mostrarEstado();

        System.out.println("\nP2 detecta la falla de P5 e inicia la eleccion");

        Proceso.reiniciarContador();
        long inicio = System.nanoTime();

        System.out.println("\n--- Eleccion iniciada por P2 ---");

        p2.enviarMensaje(p3, "ELECTION");
        p3.responderOK(p2);

        p2.enviarMensaje(p4, "ELECTION");
        p4.responderOK(p2);

        p2.enviarMensaje(p5, "ELECTION");
        System.out.println("P5 no responde porque esta INACTIVO");

        System.out.println("\n--- P4 inicia una nueva eleccion ---");

        p4.enviarMensaje(p5, "ELECTION");
        System.out.println("P5 no responde porque esta INACTIVO");

        System.out.println("\n--- Nuevo coordinador ---");

        p4.establecerCoordinador(true);
        System.out.println("P4 anuncia que es el nuevo coordinador");
        p4.anunciarCoordinador(procesos);
        long fin = System.nanoTime();

        long tiempoNanosegundos = fin - inicio;
        double tiempoMilisegundos = tiempoNanosegundos / 1_000_000.0;

        System.out.println("\n===== RESULTADOS DE LA PARTE 4 =====");
        System.out.println("Total de mensajes: " + Proceso.obtenerTotalMensajes());
        System.out.println("Nuevo coordinador: P4");
        System.out.println("Tiempo de convergencia: " +
                tiempoMilisegundos + " ms");
        System.out.println("\n===== ESTADO FINAL =====");

        for (Proceso proceso : procesos) {
            proceso.mostrarEstado();
        }
    }
}