import matplotlib.pyplot as plt

#Grafica 1: Frecuencia simple por magnitud

def graficar_frecuencia(datos):
    
    plt.figure(figsize=(10, 6))
    
    plt.bar(datos['magnitude_value_M'], datos['Total_eventos'], color='skyblue')
    
    plt.title('Frecuencia de Eventos por Magnitud', fontsize=16)
    plt.xlabel('Magnitud del evento sismico')
    plt.ylabel('Cantidad de eventos')
    
    plt.grid(axis="y")
    plt.tight_layout()
    plt.show()