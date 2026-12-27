# StatsGary/eurosat-land-cover-classifier

## Resumen

El modelo StatsGary/eurosat-land-cover-classifier es un clasificador de imagenes de satelite basado en ConvNeXt-tiny, afinado por completo por el autor StatsGary como parte de la serie tutorial hug-and-tune (cuaderno 16). Recibe un recorte RGB de Sentinel-2 de 64 x 64 pixeles a 10 metros por pixel y lo asigna a una de diez clases de cobertura del suelo: cultivo anual, bosque, vegetacion herbacea, autopista, edificios industriales, pasto, cultivo permanente, edificios residenciales, rio y mar o lago.

El modelo parte de facebook/convnext-tiny-224 y se ha entrenado sobre el conjunto EuroSAT_RGB con un total de 16.200 imagenes de entrenamiento, 5.400 de validacion y 5.400 de prueba. Con 27,8 millones de parametros, alcanza un 98,6 % de exactitud y un macro-F1 de 0,986 en el conjunto de prueba limpio, con un error de calibracion esperado (ECE) de 0,003. Su relevancia radica en que ofrece un punto de partida reproducible y ligero para tareas de teledeteccion, aunque con limitaciones claras de robustez ante imagenes con bruma o desenfoque.

Al tratarse de un modelo de vision por clasificacion, no procesa lenguaje natural, no dispone de ventana de contexto textual ni cuantizaciones publicadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-tiny (red convolucional pura, afinada por completo desde facebook/convnext-tiny-224) |
| Parametros totales | 27.827.818 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagenes; entrada de 224 x 224 tras redimensionado) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en safetensors |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ConvNeXt-tiny preentrenado en ImageNet-1k y afinado por completo sobre blanchon/EuroSAT_RGB. Los recortes originales de 64 x 64 pixeles se amplian a 224 x 224 sin recorte previo. El entrenamiento se hizo durante 3 epocas con lotes de 64, tasa de aprendizaje 0,0001, calentamiento del 10 % con decaimiento lineal, decaimiento de pesos de 0,05, precision fp16 y aumento de datos consistente en volteos aleatorios y rotaciones de 90 grados. La mejor epoca se selecciono por macro-F1 de validacion, con valores de [0,9675; 0,9798; 0,9842].

Como referencia, el autor entrena tambien una sonda lineal sobre DINOv2-small congelado (una capa lineal sobre el token CLS concatenado con la media de tokens de parche, optimizador AdamW, 400 pasos de lote completo y decaimiento de pesos 0,1). No se emplean tecnicas de RLHF, DPO ni decodificacion especulativa, propias de modelos de lenguaje.

## Capacidades

- Clasificacion de imagenes de satelite RGB en 10 clases de cobertura del suelo.
- Inferencia directa mediante la libreria transformers con pipeline de image-classification.
- Modelo ligero (27,8 M de parametros) adecuado para ejecucion en CPU o GPU de consumo.
- Salida con puntuaciones de probabilidad por clase (util para filtrar por confianza).
- Sin capacidad de procesamiento de lenguaje ni de generacion de texto.
- Sin soporte documentado de tool calling, agentes, modo de razonamiento ni capacidades multilingues.
- No aprovecha bandas espectrales adicionales de Sentinel-2 distintas de RGB.

## Casos de uso

- Inventario preliminar de cobertura del suelo en Europa: clasificacion automatica de recortes Sentinel-2 RGB para redactar mapas iniciales de uso del suelo, con revision humana de los casos de baja confianza.
- Control de cambio en zonas boscosas: comparacion de recortes a lo largo del tiempo para detectar perdida de masa forestal, aprovechando que la clase Forest obtiene una sensibilidad del 0,993.
- Monitorizacion agricola: identificacion de cultivos anuales, permanentes y pastos (sensibilidades de 0,995, 0,959 y 0,980) como capa auxiliar en sistematicas de seguimiento parcelario.
- Deteccion de superficies construidas e industriales: clasificacion de zonas residenciales e industriales (0,993 y 0,990) para estudios urbanisticos o de expansion urbana.
- Cartografia de cuerpos de agua continentales: identificacion de rios y lagos o mar (0,974 y 0,998) en estudios hidrologicos o de inundaciones, siempre con imagenes limpias.
- Prototipo educativo y docente: punto de partida reproducible (cuaderno 16 de hug-and-tune) para ensenar fine-tuning de vision por computador y evaluacion con intervalos de confianza bootstrap.
- Deteccion de carreteras: localizacion de autopistas (0,996 de sensibilidad) en analisis de infraestructuras a partir de imagenes satelitales limpias.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de prueba (5.400 recortes), con intervalos de confianza del 95 % por bootstrap:

| Sistema | Exactitud | Macro-F1 | ECE |
|---|---|---|---|
| Clase mas frecuente | 0,103 (0,094 a 0,111) | 0,019 (0,017 a 0,020) | 0,897 |
| Estadisticas de color + regresion logistica | 0,717 (0,705 a 0,730) | 0,708 (0,695 a 0,720) | 0,044 |
| DINOv2-small, sonda lineal | 0,964 (0,959 a 0,969) | 0,963 (0,957 a 0,967) | 0,011 |
| ConvNeXt-tiny, afinado completo (este modelo) | 0,986 (0,983 a 0,989) | 0,986 (0,983 a 0,989) | 0,003 |

Sensibilidad por clase en prueba (estadisticas de color / DINOv2-small / ConvNeXt-tiny):

| Clase | Estadisticas de color | DINOv2-small | ConvNeXt-tiny |
|---|---|---|---|
| Annual Crop | 0,762 | 0,977 | 0,995 |
| Forest | 0,901 | 0,984 | 0,993 |
| Herbaceous Vegetation | 0,637 | 0,962 | 0,979 |
| Highway | 0,399 | 0,929 | 0,996 |
| Industrial Buildings | 0,864 | 0,972 | 0,990 |
| Pasture | 0,768 | 0,952 | 0,980 |
| Permanent Crop | 0,574 | 0,944 | 0,959 |
| Residential Buildings | 0,836 | 0,984 | 0,993 |
| River | 0,590 | 0,941 | 0,974 |
| SeaLake | 0,801 | 0,984 | 0,998 |

Robustez ante recortes con bruma (35 % de mezcla hacia gris y desenfoque leve, sin reentrenamiento):

| Sistema | Exactitud limpia | Exactitud con bruma | Caida |
|---|---|---|---|
| Estadisticas de color + regresion logistica | 0,717 | 0,302 | 0,416 |
| DINOv2-small, sonda lineal | 0,964 | 0,849 | 0,115 |
| ConvNeXt-tiny, afinado completo | 0,986 | 0,471 | 0,515 |

Errores mas frecuentes del modelo: Permanent Crop predicho como Herbaceous Vegetation (14 casos); River predicho como Highway (9); Permanent Crop predicho como Annual Crop (8); Industrial Buildings predicho como Residential Buildings (5); Herbaceous Vegetation predicho como Pasture (5).

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB con pesos fp32 (27,8 M de parametros, unos 111 MB), y aproximadamente 0,5 GB en fp16; el repositorio ocupa 0,1 GB en el Hub.
- GPU recomendadas: cualquiera con soporte CUDA suficiente para un modelo de este tamano; funciona correctamente en RTX 3060, RTX 4090, A100 y H100, aunque las GPU de gama alta estan sobredimensionadas para esta carga.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU actual e incluso en CPU, dado el reducido numero de parametros.
- Opciones de despliegue: transformers con pipeline de image-classification, exportacion a ONNX o TorchScript, y uso en entornos de inferencia de vision; la model card no documenta integracion con vLLM, llama.cpp ni Ollama, orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion de entrada | Exactitud (EuroSAT) | Robustez con bruma | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| StatsGary/eurosat-land-cover-classifier (ConvNeXt-tiny) | 27,8 M | 64 x 64 ampliado a 224 x 224 | 0,986 | 0,471 | Apache 2.0 | Hugging Face |
| DINOv2-small con sonda lineal (referencia del autor) | no disponible | no disponible | 0,964 | 0,849 | no disponible en la informacion | uso interno del cuaderno tutorial |
| Estadisticas de color + regresion logistica (referencia) | no disponible | 64 x 64 | 0,717 | 0,302 | no disponible | baseline clasico |

## Limitaciones y advertencias

- Division aleatoria del conjunto de datos: los recortes EuroSAT proceden de escenas mayores divididas al azar, por lo que recortes vecinos de la misma zona pueden aparecer en entrenamiento y prueba. 1.584 de los 5.400 recortes de prueba tienen un recorte de entrenamiento con menos del 2 % de diferencia en pixeles (exactitud 0,988 en ellos frente a 0,985 en el resto). Se espera menor exactitud en regiones y anos fuera de EuroSAT.
- Solo imagenes limpias: la bruma y el desenfoque reducen la exactitud en 51,5 puntos porcentuales en la prueba del autor; nubes, nieve u otros sensores pueden perjudicar mas. La sonda lineal sobre DINOv2-small mantiene un 84,9 % con bruma frente al 47,1 % de este modelo, por lo que se recomienda una alternativa como esa si las imagenes pueden estar borrosas.
- Solo RGB, solo Europa, solo 10 clases: ignora las otras 10 bandas espectrales de Sentinel-2, no ha visto otros continentes y debe asignar cada recorte a una unica clase aunque contenga varias.
- No apto para decisiones autonomas: debe usarse para redactar o comprobar mapas de cobertura del suelo, con revision humana de los recortes de baja confianza.
- Riesgo de confusion entre clases: cultivo permanente confundido con vegetacion herbacea o cultivo anual, rio confundido con autopista, edificios industriales con residenciales.
- Licencia Apache 2.0, compatible con uso comercial, siempre que se respeten las condiciones de atribucion de la licencia y las fuentes de datos (EuroSAT, licencia MIT, y datos modificados de Copernicus Sentinel).
- No procesa lenguaje: no es adecuado para tareas de texto, agentes o razonamiento linguistico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/eurosat-land-cover-classifier
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Dataset EuroSAT_RGB: https://huggingface.co/datasets/blanchon/EuroSAT_RGB
- Repositorio de la serie tutorial: https://github.com/StatsGary/hug-and-tune
- Articulo EuroSAT: P. Helber, B. Bischke, A. Dengel y D. Borth, "EuroSAT: A Novel Dataset and Deep Learning Benchmark for Land Use and Land Cover Classification", IEEE JSTARS 12(7), 2019.
