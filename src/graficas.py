import matplotlib.pyplot as plt

#Grafica 1: Frecuencia simple por magnitud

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
    
    plt.figure(figsize=(10, 6))
    
    plt.bar(datos['magnitude_value_M'], datos['Total_eventos'], color='skyblue')
    
    plt.title('Frecuencia de Eventos por Magnitud', fontsize=16)
    plt.xlabel('Magnitud del evento sismico')
    plt.ylabel('Cantidad de eventos')
    
    plt.grid(axis="y")
    plt.tight_layout()
    plt.show()
    
    
    
def graficar_frecuencia_acumulada(datos):
    

    """
    Genera un grafico de dispersion que representa la relacion
    entre la magnitud de los sismos y la cantidad acumulada
    de eventos con magnitud igual o superior.

    Parametros:
        datos (DataFrame): Tabla que contiene las columnas
        'Magnitud_Media' y 'N(M)'.

    Retorna:
        None: Muestra el grafico de dispersion.
    """
    
    plt.figure(figsize=(10, 6))
    
    plt.scatter( 
            datos['Magnitud_Media'],
            datos['N(M)'],
            marker='o',
            color='orange')
    
    
    plt.title('Magnitud vs. Frecuencia acumulada')
    plt.xlabel('Magnitud del evento sismico')
    plt.ylabel('Cantidad acumulada de eventos')
    
    plt.grid(True)
    plt.tight_layout()
    plt.show()
    
    
def graficar_frecuencia_acumulada_log10(datos):
    
    """
    Genera un grafico de dispersion que representa la relacion
    entre la magnitud de los sismos y el logaritmo de la
    frecuencia acumulada de eventos.

    Parametros:
        datos (DataFrame): Tabla que contiene las columnas
        'Magnitud_Media' y 'log_10(N(M))'.

    Retorna:
        None: Muestra el grafico de dispersion.
    """
    
    plt.figure(figsize=(10, 6))
    
    plt.scatter( 
        datos['Magnitud_Media'],
        datos['log_10(N(M))'],
        marker='o',
        color='red')  
    
    plt.title('Magnitud vs. Logaritmo de la frecuencia acumulada')
    plt.xlabel('Magnitud del evento sismico')
    plt.ylabel('Log10(Cantidad acumulada de eventos)')
    
    plt.grid(True)
    plt.tight_layout()
    plt.show()