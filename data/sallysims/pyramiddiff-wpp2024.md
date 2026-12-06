# SallySims/pyramiddiff-wpp2024

## Resumen

PyramidDiff (WPP 2024) es un modelo de difusión condicional de pequeno tamano (un UNet 1D de aproximadamente 7,3 millones de parametros) desarrollado por el usuario SallySims. Modela la estructura de poblacion por edad simple y sexo, representada como un array de 2 x 101 valores (participaciones de poblacion para edades de 0 a 100+). No es un modelo de lenguaje: es una herramienta estadistica generativa orientada a demografia y salud publica global.

El modelo resuelve cuatro tareas concretas sobre piramides de poblacion: generar piramides plausibles a partir de condiciones resumen (edad mediana, porcentaje menor de 15 anos, porcentaje mayor de 65, ratio de sexos y ano), reparar el age heaping (preferencia de digito en edades terminadas en 0 y 5), rellenar edades faltantes (inpainting) y marcar piramides implausibles mediante el error de denoising. Se entreno sobre los datos de World Population Prospects 2024 de Naciones Unidas, con edades simples por sexo para paises y areas entre 1950 y 2023.

Es relevante ahora porque ofrece una alternativa aprendida a los metodos clasicos de suavizado demografico, con una mejora medida sobre la mejor linea base clasica en la reparacion de heaping (0,096 frente a 0,102 por mil en el conjunto de test) y una capacidad de deteccion de anomalias con AUROC de 1,000. Es, sin embargo, un prototipo de investigacion con un entrenamiento corto (3000 pasos de optimizacion) y no esta pensado para estadisticas oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet 1D de difusion condicional |
| Parametros totales | 7.284.738 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de 2 x 101 valores de participacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un UNet 1D de difusion condicional con unos 7,3 millones de parametros. Trabaja sobre piramides de poblacion codificadas como arrays de 2 x 101 (sexo x edad simple de 0 a 100+), donde cada valor es una participacion de poblacion. La generacion es condicional a un vector de resumen demografico (edad mediana, porcentaje menor de 15, porcentaje mayor de 65, ratio de sexos y ano) y produce muestras con incertidumbre basada en el muestreo.

El entrenamiento uso la variante Medium de World Population Prospects 2024 de Naciones Unidas, con poblacion por edad simple y sexo para paises y areas entre 1950 y 2023, ademas de proyecciones 2024-2100 solo para los paises de entrenamiento. El split es por pais, 80/10/10 para entrenamiento, validacion y test; validacion y test son puramente historicos. La ejecucion de entrenamiento fue corta: 3000 pasos de optimizacion. Una innovacion tecnica destacable es el modo de reparacion de heaping: parte de un suavizado clasico PCHIP que preserva los totales de ventana, anade ruido parcial y aplica denoising reimponiendo en cada paso los totales observados de las ventanas de 5 anos centradas en los digitos con heaping, de modo que el modelo solo decide la forma dentro de la ventana.

## Capacidades

- Generacion de piramides de poblacion plausibles a partir de condiciones resumen (edad mediana, porcentaje menor de 15, porcentaje mayor de 65, ratio de sexos y ano), con incertidumbre por muestreo.
- Reparacion de age heaping (preferencia de digito en 0 y 5) combinando un arranque PCHIP con denoising y proyeccion por paso de los totales de ventana.
- Inpainting de edades faltantes (evaluado para un tramo oculto de 20 anos).
- Deteccion de piramides implausibles mediante el error de denoising (AUROC de 1,000 frente a heaping simulado).
- Modelado especifico por sexo (estructura 2 x 101).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: es un modelo demografico especializado.

## Casos de uso

- Reparacion de heaping en encuestas: dada una piramide con preferencia de digito en edades terminadas en 0 y 5, el modelo repara la forma dentro de cada ventana de 5 anos preservando los totales observados, con un MAE de 0,096 por mil en test, mejor que la mejor linea base clasica (0,102).
- Generacion de escenarios contrafactuales: a partir de condiciones resumen como edad mediana, porcentaje menor de 15 y ratio de sexos, se pueden muestrear piramides plausibles para explorar escenarios demograficos y su incertidumbre.
- Control de calidad de datos: usar el error de denoising como puntuacion de anomalia para marcar piramides implausibles antes de incorporarlas a un pipeline estadistico (AUROC de 1,000 frente a heaping simulado).
- Relleno de edades faltantes en series historicas: para huecos en la estructura por edad, el modelo puede inpaintar el tramo oculto, aunque en el tramo evaluado (30-49) no supera a la interpolacion lineal (0,752 frente a 0,341 por mil), por lo que su uso debe restringirse a casos donde se valide el tramo concreto.
- Investigacion demografica comparada: generar piramides condicionadas por ano y resumen para estudiar la forma de la estructura por edad en distintos regimenes demograficos.
- Docencia y visualizacion: producir ejemplos sinteticos de piramides con propiedades controladas para materiales educativos o pruebas de software estadistico.

## Benchmarks y rendimiento

Reparacion de heaping (paises de test retenidos, 1702 piramides; heaping simulado). MAE de participaciones por edad simple, por mil de poblacion total (menor es mejor):

| Metodo | MAE |
|---|---|
| Entrada con heaping (sin reparacion) | 1,687 |
| Media movil de 5 puntos + proyeccion de ventana (clasico) | 0,128 |
| Interpolacion PCHIP preservando totales de ventana (clasico) | 0,102 |
| PyramidDiff, arranque con entrada cruda, una proyeccion final | 0,119 |
| PyramidDiff, arranque con entrada cruda, proyeccion por paso | 0,099 |
| PyramidDiff, arranque PCHIP, proyeccion por paso (por defecto) | 0,096 |

Indice de Whipple medio: verdad 100, con heaping 193, PCHIP 100, PyramidDiff por defecto 100. AUROC de la puntuacion de anomalia (limpio frente a heaping simulado): 1,000.

Inpainting (paises de test retenidos, 1702 piramides, edades 30-49 ocultas en ambos sexos). MAE solo en las edades ocultas, por mil de poblacion total:

| Metodo | MAE |
|---|---|
| Edades ocultas rellenas con la participacion media | 1,486 |
| Interpolacion lineal del logaritmo de la participacion | 0,341 |
| PyramidDiff inpainting | 0,752 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 7,3 millones de parametros el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna con al menos unos pocos GB de VRAM; tambien es viable en CPU para inferencia puntual.
- Cabe en GPU consumer: si, practicamente en cualquier modelo (GTX 1060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: carga directa con PyTorch mediante el script `pyramiddiff.py` descargado con `snapshot_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de difusion para piramides de poblacion en la informacion proporcionada. La comparacion relevante disponible es frente a metodos clasicos de suavizado demografico, recogida en la seccion de benchmarks.

| Alternativa | Tipo | MAE heaping (por mil) | Licencia | Disponibilidad |
|---|---|---|---|---|
| PyramidDiff (por defecto) | difusion condicional | 0,096 | MIT | Hugging Face |
| PCHIP preservando totales de ventana | clasico | 0,102 | no aplica | implementacion propia |
| Media movil de 5 puntos + proyeccion | clasico | 0,128 | no aplica | implementacion propia |

## Limitaciones y advertencias

- El heaping se evaluo contra un proceso sintetico; el heaping real de encuestas difiere y varia por pais, sexo y edad.
- Entrenado sobre estimaciones modeladas y suaves de WPP, por lo que infrarepresenta irregularidades del mundo real (choques migratorios, guerras, poblaciones pequenas).
- La reparacion asume que el heaping mueve personas como maximo 2 anos; no corrige errores grandes de declaracion de edad ni omision selectiva por sexo.
- El inpainting no supera a la interpolacion lineal en el tramo evaluado (30-49); no se probaron otros tramos ni la condicion usada cuando faltan edades.
- Es un prototipo de investigacion; no debe usarse para estadisticas oficiales ni para decisiones a nivel individual.
- Entrenamiento corto (3000 pasos), lo que limita la madurez del modelo.
- Licencia MIT para el modelo, pero los datos de WPP 2024 de Naciones Unidas tienen sus propios terminos de uso que deben revisarse antes de reutilizarlos.
- No se documentan sesgos especificos mas alla de los derivados de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SallySims/pyramiddiff-wpp2024
- Dataset de entrenamiento: https://huggingface.co/datasets/SallySims/wpp2024-single-age-pyramids
- World Population Prospects 2024 (Naciones Unidas): https://population.un.org/wpp/
