# Okothr/chinese-handwriting-a1-a2

## Resumen

Chinese handwriting recogniser, A1-A2 es una red neuronal convolucional pequena desarrollada por el usuario Okothr para reconocer caracteres chinos manuscritos individuales. El modelo clasifica una imagen de 48x48 pixeles de trazos de boligrafo en una de 964 clases, que cubren todos los caracteres empleados en las palabras y frases de la aplicacion "Chinese for beginners", tanto en chino simplificado como tradicional. Está pensado para ejecutarse en el navegador, lo que lo hace adecuado para aplicaciones educativas ligeras sin backend.

Con aproximadamente 1,98 millones de parametros, cuatro capas convolucionales y una capa lineal, el modelo se entrenó desde cero con 657.408 dibujos generados a partir de las rutas de trazos estandar de Make Me a Hanzi, aplicando transformaciones aleatorias de inclinacion, tamano, posicion y deformacion de trazos. Su publicacion el 28 de diciembre de 2026 lo convierte en una incorporacion reciente al ecosistema de Hugging Face, con cero descargas y cero likes en el momento de la consulta.

La relevancia actual del modelo reside en su enfoque de entrenamiento sintetico: evita depender de datasets de escritura humana real, lo que simplifica el entrenamiento pero introduce limitaciones de generalizacion que el propio autor reconoce. Es una pieza especializada para el reconocimiento de caracteres aislados en un vocabulario cerrado de 964 clases, no un sistema de reconocimiento de escritura a mano general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (4 capas convolucionales + 1 capa lineal) |
| Parametros totales | 1.982.052 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, entrada de imagen 48x48) |
| Tipos de cuantizacion | No disponible (formatos safetensors y ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | Chino (zh), simplificado y tradicional |
| Licencia | Arphic Public License |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional disenada para clasificacion de imagenes: recibe una imagen de 48x48 pixeles con valores entre 0 y 1 que representa los trazos del caracter, pasa por cuatro capas convolucionales y termina en una capa lineal que produce 964 puntuaciones, una por cada caracter del vocabulario. El repositorio incluye `train.py`, que contiene la definicion de la red y el procedimiento exacto de conversion de trazos a imagen.

El entrenamiento se realizo desde cero sobre 657.408 dibujos generados sinteticamente a partir de las rutas de trazos estandar de Make Me a Hanzi. Cada dibujo se modifico de forma aleatoria con rotaciones, cambios de tamano, desplazamientos y deformaciones de trazos (curvatura y union de trazos). No se mencionan tecnicas de RLHF, DPO ni fine-tuning posterior; tampoco se indica el numero de epocas ni el hardware empleado en el entrenamiento.

## Capacidades

- Clasificacion de caracteres chinos manuscritos individuales en un vocabulario cerrado de 964 clases, con cobertura de chino simplificado y tradicional.
- Entrada de imagen de 48x48 pixeles con valores normalizados entre 0 y 1.
- Salida de 964 puntuaciones ordenadas segun `labels.json`.
- Inferencia en navegador gracias a la exportacion a ONNX.
- Capacidad de manejar variaciones moderadas de inclinacion, tamano, posicion y deformacion de trazos, segun los datos sinteticos de entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues fuera del chino.
- No verifica el orden de los trazos.

## Casos de uso

- Aplicacion educativa de aprendizaje de chino: el modelo permite a un estudiante escribir un caracter en pantalla y recibir retroalimentacion inmediata sobre si coincide con la forma esperada, ejecutandose en el propio navegador sin servidor.
- Identificacion de caracteres en ejercicios de vocabulario A1-A2: al estar limitado a las 964 clases del vocabulario de la aplicacion, encaja directamente en actividades de practica de palabras y frases basicas.
- Herramientas de repaso para escuelas o academias de chino: el modelo puede integrarse en cuadernos digitales que validan la escritura de caracteres del nivel basico.
- Clasificacion offline en dispositivos de bajos recursos: el modelo de ~2 millones de parametros y su exportacion a ONNX permiten ejecucion en moviles o navegadores sin conexion.
- Prototipado de interfaces de entrada de caracteres: desarrolladores pueden usar el modelo como base para reconocer trazos aislados en editores de texto chinos basicos.
- Generacion de datos de prueba para sistemas de reconocimiento de escritura: el modelo puede usarse como discriminador base para validar dibujos sinteticos dentro de un pipeline de evaluacion educativa.

## Benchmarks y rendimiento

Los unicos resultados publicados son sobre dibujos sinteticos generados con el mismo procedimiento que el entrenamiento:

| Tipo de dibujo | Primer acierto | En top 5 |
|---|---|---|
| Forma estandar nitida | 100,0% | 100,0% |
| Variacion normal (como en entrenamiento) | 99,8% | 100,0% |
| Desordenado, mas variacion que en entrenamiento | 88,4% | 95,8% |

No se han publicado resultados sobre escritura humana real ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 1.982.052 parametros; en precision completa (FP32) ocupa aproximadamente 8 MB, y en cuantizacion de 8 bits alrededor de 2 MB. Cabe en cualquier GPU, incluso en memoria compartida.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en navegador y en GPU integradas.
- Cabe en consumer GPU: si, en cualquier GPU consumer e incluso en dispositivos sin GPU.
- Opciones de despliegue: inferencia en navegador via ONNX Runtime Web; servidores ligeros con ONNX; integracion en aplicaciones Python con los pesos safetensors. No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI porque no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera latencia muy baja en cualquier plataforma, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. No se han encontr Comparativas con otros modelos de reconocimiento de escritura en la informacion proporcionada.

## Limitaciones y advertencias

- No se ha medido sobre escritura de personas reales; la precision sobre trazos humanos sera probablemente inferior a las cifras sinteticas publicadas.
- El modelo siempre devuelve uno de sus 964 caracteres, incluso si la imagen no contiene un caracter chino o contiene un caracter fuera del vocabulario.
- No verifica el orden de los trazos.
- El vocabulario esta cerrado a 964 clases; los caracteres chinos fuera de ese conjunto no se reconocen correctamente.
- No se documentan sesgos especificos, pero el entrenamiento exclusivamente sintetico introduce un sesgo hacia las formas generadas por Make Me a Hanzi.
- Licencia Arphic Public License: es una licencia heredada del proyecto original de trazos; conviene revisar sus condiciones antes de redistribuir el modelo o derivados en produccion comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- El tamano del repositorio figura como 0.0 GB, lo que sugiere que los binarios pueden no haberse subido o son extremadamente pequenos; conviene verificar la disponibilidad real de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Okothr/chinese-handwriting-a1-a2
- Licencia Arphic Public License: https://huggingface.co/Okothr/chinese-handwriting-a1-a2/blob/main/ARPHICPL.txt
- Aplicacion relacionada: https://huggingface.co/spaces/Okothr/chinese-for-beginners
- Make Me a Hanzi (fuente de rutas de trazos): no se proporciona enlace en la informacion disponible.
