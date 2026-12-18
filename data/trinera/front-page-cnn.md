# Trinera/front-page-cnn

## Resumen

`Trinera/front-page-cnn` es una red neuronal convolucional (CNN) pequena, de aproximadamente 800 KB, disenada para clasificar si una pagina escaneada de un volumen encuadernado de periodico o revista corresponde a la primera pagina de un numero (portada con cabecera). El modelo lo publica el usuario Trinera y se distribuye en formato ONNX, con pipeline `image-classification`.

El problema que resuelve es concreto: en digitalizaciones de tomos encuadernados que contienen varios numeros de una publicacion, identificar automaticamente las paginas de portada permite segmentar el volumen por numeros y extraer despues metadatos como fechas y numeros de ejemplar. El modelo recibe la parte superior del 40 % de la pagina en escala de grises (redimensionada a 288 × 160) y devuelve una puntuacion continua; las puntuaciones de un mismo volumen se agrupan con el metodo de Otsu para separar portadas del resto.

Es relevante por su ligereza (menos de 1 MB) y su enfoque de dominio especifico para digitalizacion de patrimonio documental, dentro de un flujo donde un modelo de lenguaje lee posteriormente las paginas candidatas. No se dispone de informacion sobre licencia, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con cinco bloques de convolucion |
| Parametros totales | no disponible (tamano del modelo: aproximadamente 800 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (exportado en ONNX en precision original) |
| Idiomas soportados | no disponible (entrada de imagen) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Entrada | uint8, forma (batch, 160, 288), escala de grises, 40 % superior de la pagina |
| Salida | float32, forma (batch,), puntuacion continua (no probabilidad) |
| Preprocesado | redimensionado bilineal a 288 × 160 y estandarizacion por imagen dentro del grafo |

## Arquitectura y entrenamiento

El modelo es una CNN de cinco bloques convolucionales con unos 800 KB de pesos, orientada a una tarea binaria de clasificacion de pagina. La entrada es la franja superior del 40 % de la pagina en escala de grises, redimensionada a 288 × 160 de ancho por alto; la estandarizacion por imagen esta integrada en el propio grafo ONNX. La salida es una puntuacion float32 por imagen, no una probabilidad calibrada: para decidir que paginas son portadas dentro de un volumen se aplica el metodo de Otsu sobre las puntuaciones de ese volumen, separando dos grupos.

El entrenamiento se realizo con numeros de publicaciones periodicas exportadas de Kramerius (repositorio digital checo). El codigo de entrenamiento y exportacion se encuentra en el archivo `train_front_page_classifier.py` del proyecto `page_metadator`. No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, el uso de tecnicas de regularizacion o aumentacion de datos, ni sobre si se aplico algun tipo de ajuste posterior.

## Capacidades

- Clasificacion binaria implicita de paginas: puntua en que medida la parte superior de una pagina se parece a la portada de un numero de publicacion periodica.
- Salida continua por imagen, apta para umbralizacion adaptativa por volumen mediante el metodo de Otsu.
- Procesamiento por lotes (`batch`) de imagenes en escala de grises de 160 × 288 pixeles.
- Inferencia ligera en formato ONNX, ejecutable con ONNX Runtime y compatible con despliegue en CPU.
- Preprocesado integrado en el grafo (redimensionado y estandarizacion), lo que simplifica la integracion.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Segmentacion de tomos digitalizados: dado un volumen encuadernado con varios numeros, el modelo puntua todas las paginas y Otsu separa las portadas, permitiendo dividir el tomo en numeros individuales para su catalogacion.
- Extraccion de metadatos asistida por LLM: las paginas identificadas como portada se pasan a un modelo de lenguaje que lee numero de ejemplar y fecha, tal como describe el autor en la model card.
- Catalogacion de fondos de hemeroteca: procesar lotes de imagenes exportadas de Kramerius u otros repositorios para generar indices de numeros y fechas sin revision manual pagina a pagina.
- Control de calidad de digitalizaciones: detectar volumenes en los que no se identifican portadas o en los que aparecen demasiadas, lo que puede indicar errores de escaneo, paginas faltantes o desorden.
- Pipeline OCR previo: reducir el numero de paginas que se envian a OCR o a un LLM, procesando solo las candidatas a portada y ahorrando coste computacional.
- Prototipado y pruebas en entornos sin GPU: al ocupar menos de 1 MB y ejecutarse en ONNX Runtime, es viable integrarlo en scripts de escritorio o servicios ligeros para experimentar con umbralizacion y preprocesado.
- Investigacion en clasificacion documental: servir como linea base ligera para comparar enfoques de deteccion de portadas en colecciones historicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; el modelo pesa aproximadamente 800 KB y la entrada es de 160 × 288 pixeles en uint8, por lo que puede ejecutarse integramente en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superiores) aceleraria el procesamiento por lotes, pero no es necesaria.
- Cabe en cualquier GPU consumer y en CPU de gama baja, asi como en entornos embebidos o contenedores sin acelerador.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java), integracion directa en scripts Python, servicios HTTP ligeros con FastAPI o similares. No se distribuye en GGUF ni en formatos para llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo y la resolucion de entrada se espera un coste muy bajo por imagen en CPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia de categoria, se trata de una CNN de clasificacion de imagenes de menos de 1 MB, un orden de magnitud por debajo de clasificadores genericos como ResNet-50 (unos 25 millones de parametros), pero especializada en una tarea documental concreta. No hay datos de rendimiento que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trinera/front-page-cnn | aproximadamente 800 KB | no aplica | no disponible | no disponible | Hugging Face (ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La salida no es una probabilidad calibrada; requiere umbralizacion por volumen (Otsu) y no debe interpretarse como confianza directa.
- Entrenado especificamente con numeros de publicaciones periodicas exportadas de Kramerius; su rendimiento en otros tipos de documento, idiomas o formatos de escaneo no esta documentado.
- La entrada debe ser el 40 % superior de la pagina en escala de grises a 160 × 288; un recorte o preprocesado distinto puede degradar los resultados.
- No se especifica la licencia, por lo que el uso comercial no esta garantizado y debe consultarse con el autor antes de integrarlo en produccion.
- Riesgo de falsos positivos en paginas con cabeceras, titulares grandes o publicidad en la parte superior, que pueden parecerse a una portada.
- Riesgo de falsos negativos en portadas sin cabecera visible o con disenos atipicos.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre el numero de ejemplos usados.
- El repositorio indica un tamano de 0.0 GB y cero descargas, lo que sugiere un proyecto reciente o poco difundido; conviene validar el modelo con una muestra propia antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trinera/front-page-cnn
- Codigo de entrenamiento y exportacion: `train_front_page_classifier.py` en el proyecto `page_metadator` (no se proporciona URL en la informacion disponible)
- Repositorio de origen de los datos: Kramerius (no se proporciona URL en la informacion disponible)
