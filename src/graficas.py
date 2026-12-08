import matplotlib.pyplot as plt
# Grafica 1: Frecuencia simple y estimacion de Mc

def graficar_frecuencia(datos):
    
    """
    Genera un grafico de barras que representa la frecuencia
    de eventos sismicos registrados para cada magnitud.

    Parametros:
        datos (DataFrame): Tabla que contiene las columnas
        'magnitude_value_M' y 'Total_eventos'.

    Retorna:
        None: Muestra el grafico de frecuencia por magnitud.
    """
    

    # Identificar la magnitud con mayor frecuencia
    indice_max = datos["Total_eventos"].idxmax()

    Mc = datos.loc[indice_max, "magnitude_value_M"]
    frecuencia_max = datos.loc[indice_max, "Total_eventos"]

    plt.figure(figsize=(10, 6))

    plt.bar(
        datos["magnitude_value_M"],
        datos["Total_eventos"],
        width=0.09,
        color="skyblue"
    )

    # Marcar la magnitud de completitud estimada
    plt.axvline(
        x=Mc,
        color="red",
        linestyle="--",
        linewidth=2,
        label=f"Mc estimada = {Mc}"
    )

    plt.annotate(
        f"Mc = {Mc}\n{frecuencia_max} eventos",
        xy=(Mc, frecuencia_max),
        xytext=(Mc + 0.5, frecuencia_max),
        arrowprops=dict(arrowstyle="->", color="red")
    )

    plt.title("Frecuencia de eventos por magnitud")
    plt.xlabel("Magnitud del evento sísmico")
    plt.ylabel("Cantidad de eventos")

    plt.legend()
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        "../Graphics/histograma_magnitudes.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    
    
    

# Grafica 2: Frecuencia acumulada N(M)
def graficar_frecuencia_acumulada(datos):
    """
    Genera un grafico de dispersion que representa la relacion
    entre la magnitud de los sismos y la cantidad acumulada
    de eventos con magnitud igual o superior.

    Parametros:
        datos (DataFrame): Tabla que contiene las columnas
        'Magnitud_Media' y 'N(M)'.

    Retorna:
        None: Muestra y guarda el grafico de dispersion.
    """

    plt.figure(figsize=(10, 6))

    plt.scatter(
        datos["Magnitud_Media"],
        datos["N(M)"],
        marker="o",
        color="orange"
    )

    plt.title("Magnitud vs. Frecuencia acumulada")
    plt.xlabel("Magnitud del evento sísmico")
    plt.ylabel("Cantidad acumulada de eventos N(M)")

    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        "../Graphics/frecuencia_acumulada.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()


# Grafica 3: Logaritmo de frecuencia acumulada
def graficar_frecuencia_acumulada_log10(datos):
    """
    Genera un grafico de dispersion que representa la relacion
    entre la magnitud de los sismos y el logaritmo decimal
    de la frecuencia acumulada.

    Parametros:
        datos (DataFrame): Tabla que contiene las columnas
        'Magnitud_Media' y 'log_10(N(M))'.

    Retorna:
        None: Muestra y guarda el grafico de dispersion.
    """

    plt.figure(figsize=(10, 6))

    plt.scatter(
        datos["Magnitud_Media"],
        datos["log_10(N(M))"],
        marker="o",
        color="red"
    )

    plt.title("Magnitud vs. Logaritmo de frecuencia acumulada")
    plt.xlabel("Magnitud del evento sísmico")
    plt.ylabel("log10(N(M))")

    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        "../Graphics/frecuencia_acumulada_log10.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
