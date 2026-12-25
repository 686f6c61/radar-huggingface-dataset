# pengowray/oversample-beats

## Resumen

Oversample-beats es un modelo de seguimiento de pulsos musicales (beat tracking) en formato ONNX, publicado en el repositorio de Hugging Face `pengowray/oversample-beats` por el usuario del mismo nombre. Se trata de una conversión a ONNX del modelo Beat This! en su variante pequeña (`small0`), desarrollado por el Institute of Computational Perception de la JKU Linz, y se distribuye como el fichero `beat-this-small-fp16.onnx`. El modelo no fue reentrenado: los únicos cambios introducidos son la conversión a ONNX para ventanas de 10 segundos y el uso de pesos en 16 bits.

El modelo resuelve un problema concreto de análisis musical: localizar los pulsos (beats) y el primer pulso de cada compás en una señal de audio. Su relevancia radica en que se integra como dependencia descargable en la aplicación Oversample, que lo solicita cuando el usuario pide esa funcionalidad, y en que procede de un método publicado en ISMIR 2024 cuya propuesta es prescindir del postprocesado con redes bayesianas dinámicas (DBN).

El repo tiene un tamaño declarado de 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta. La información disponible no incluye datos sobre el número de parámetros, la licencia del modelo original se documenta como MIT y no se publican idiomas soportados ni pipeline de Hugging Face asignado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de beat tracking del metodo Beat This!, formulacion de red neuronal no especificada en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (ventana de entrada de 10 segundos: 500 columnas de 20 ms) |
| Tipos de cuantizacion | pesos en 16 bits (fp16) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (`beat-this-small-fp16.onnx`) |

Especificaciones de entrada y salida:

| Elemento | Valor |
|---|---|
| Entrada | `[1, 500, 128]`: 500 columnas de 20 ms, 128 bandas mel |
| Salida | `[1, 500, 2]`: logit de pulso y logit de primer pulso de compas por columna |
| Frecuencia de muestreo | 22.050 Hz |
| FFT | 1024 muestras, ventana Hann, tamanos divididos por 32 |
| Hop | 441 muestras |
| Escala mel | Slaney, 30 a 11.000 Hz, pico 1 por banda |
| Normalizacion | `ln(1 + 1000 x)` |
| Umbral de deteccion | picos por encima de 0 |
| SHA-256 | `7886d955b7d0dc9e721227509e3a2cf90413420d751aa225bf6e91c51935ab38` |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo base como Beat This! en su variante pequeña (`small0`), del Institute of Computational Perception de la JKU Linz, descrito en el articulo de Francesco Foscarin, Jan Schluter y Gerhard Widmer titulado "Beat this! Accurate beat tracking without DBN postprocessing" (ISMIR 2024). El rasgo metodologico central del trabajo es la eliminacion del postprocesado basado en redes bayesianas dinamicas, de modo que el modelo produce directamente logits por columna temporal que se interpretan como pulsos cuando superan el umbral 0.

El repositorio de Hugging Face no contiene informacion sobre la arquitectura interna (tipo de capas, profundidad, atención o recurrencia), el numero de parametros ni los datos de entrenamiento empleados. El autor indica explicitamente que la red no fue entrenada adicionalmente para esta publicacion. Los unicos cambios aplicados son la exportacion a ONNX para ventanas de 10 segundos de audio y la conversion de los pesos a 16 bits, lo que se traduce en una entrada `[1, 500, 128]` y una salida `[1, 500, 2]`.

## Capacidades

- Deteccion de pulsos (beats) en musica a partir de audio mono a 22.050 Hz.
- Deteccion del primer pulso de cada compas (necesario para inferir la posicion dentro del compas y la metricidad).
- Inferencia sobre ventanas de 10 segundos con 500 columnas de 20 ms.
- Procesamiento autocontenido sin postprocesado DBN: cada columna recibe un logit y se considera pulso si el pico supera 0.
- Ejecucion portable mediante ONNX Runtime en entornos con o sin GPU.
- Integracion en la aplicacion Oversample, que descarga el fichero bajo demanda.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni multilingue.

## Casos de uso

- Sincronizacion de metronomos y aplicaciones de practica musical: el modelo entrega, por cada columna de 20 ms, un logit de pulso y otro de primer pulso de compas; umbralizando en 0 se obtiene la rejilla rítmica con precision de 20 ms, suficiente para seguir una interpretacion en directo o sobre una grabacion.
- Anotacion automatica de corpus musical: en flujos de investigacion en music information retrieval, el modelo genera anotaciones de beat en lugar de etiquetado manual, aprovechando su condicion de implementacion de referencia de ISMIR 2024.
- Analisis de compas y estructura rítmica: el segundo canal de salida (primer pulso de compas) permite segmentar la pieza en compases y detectar cambios de compas sin una etapa posterior de inferencia bayesiana.
- Integracion en DAW y herramientas de edicion: al ser un unico fichero ONNX con pesos fp16 y ventanas de 10 s, se puede ejecutar en local para generar guias de tempo o marcas de compas sobre una pista importada.
- Sincronizacion audiovisual en produccion: el detector permite ajustar cortes de video o transiciones a los pulsos detectados, procesando la pista de audio por bloques de 10 segundos.
- Aplicaciones interactivas en navegador o movil: el formato ONNX facilita su ejecucion mediante ONNX Runtime Web o en dispositivos, siempre que se implemente la extraccion mel (FFT de 1024, hop 441, 128 bandas, normalizacion `ln(1 + 1000 x)`) y el troceado en ventanas de 10 s.
- Sistemas de recomendacion y analisis de colecciones: procesar lotes de pistas para obtener densidad rítmica, estabilidad de tempo y compas predominante como caracteristicas para indexado o busqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas propias, y el articulo de referencia (ISMIR 2024) no estar incluido en la informacion proporcionada, por lo que no se recogen cifras de F-measure ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada: no disponible. No se informa del numero de parametros; el repo declara un tamano de 0,0 GB y el fichero se distribuye en fp16, lo que sugiere un modelo pequeno, aunque no hay cifra verificable.
- GPU recomendadas: no disponible. Un modelo ONNX de este tipo se puede ejecutar en cualquier GPU compatible con ONNX Runtime; no se documentan modelos concretos como A100, H100 o RTX 4090.
- Ejecucion en GPU de consumo: no confirmada por el autor, pero la ventana de entrada acotada (`[1, 500, 128]`) y los pesos en 16 bits indican un requisito de memoria bajo; no hay estimacion publicada.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) es la via directa por el formato; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI. La aplicacion Oversample activa la descarga del modelo bajo demanda.
- Latencia y throughput: no disponible. Cada inferencia cubre 10 segundos de audio con 500 columnas de 20 ms y 128 bandas mel; el coste real depende de la implementacion de la extraccion de caracteristicas y del backend de ejecucion.
- Preprocesado necesario en el cliente: remuestreo a 22.050 Hz, FFT de 1024 muestras, hop de 441 y banco mel de Slaney entre 30 y 11.000 Hz con normalizacion `ln(1 + 1000 x)`.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| pengowray/oversample-beats | Beat tracking (export ONNX de Beat This! small0) | Ventanas de 10 s, mel 128 bandas | MIT | ONNX fp16 | Hugging Face (0 descargas) |
| Beat This! (CPJKU, JKU Linz) | Beat tracking sin postprocesado DBN | Audio, ventanas configuradas por el usuario | MIT | no disponible | Repositorio GitHub de CPJKU |
| Otros sistemas de beat tracking | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable documentado en la informacion es el propio modelo original de Beat This!, del que esta publicacion es una exportacion sin reentrenamiento. No se dispone de datos de rendimiento de ninguno de los dos en la informacion proporcionada, por lo que no es posible establecer comparaciones numericas.

## Limitaciones y advertencias

- No hay datos de tamano de modelo, arquitectura ni benchmarks: el rendimiento real no se puede verificar con la informacion disponible.
- La entrada esta fijada a ventanas de 10 segundos y 500 columnas de 20 ms: el procesado de pistas largas exige troceado y agregacion propia, con riesgo de discontinuidades en los limites de ventana.
- El preprocesado no es opcional: cualquier desviacion en frecuencia de muestreo (22.050 Hz), FFT, hop, banco mel, rango de frecuencias o normalizacion altera la entrada esperada y degrada la deteccion.
- La interpretacion de la salida requiere umbralizar en 0 y extraer picos; no se documenta un postprocesado de refinamiento (el metodo original lo omite de forma deliberada), por lo que la resolucion temporal esta acotada por la columna de 20 ms.
- Uso comercial: la licencia del modelo base se declara MIT, lo que permite uso comercial, pero no se adjunta el texto de licencia en la informacion disponible ni se detallan condiciones adicionales del autor de la exportacion.
- Procedencia y soporte: el repositorio no registra descargas ni likes y no se indica versionado, mantenimiento ni pruebas de integridad mas alla del SHA-256 publicado.
- No se documenta comportamiento en generos con tempo no constante, compases irregulares o audio con ruido; no consta ninguna evaluacion del modelo peor o mejor en estos escenarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pengowray/oversample-beats
- Proyecto original Beat This!: https://github.com/CPJKU/beat_this
- Aplicacion Oversample: https://app.oversample.com
- Articulo de referencia: Francesco Foscarin, Jan Schluter, Gerhard Widmer, "Beat this! Accurate beat tracking without DBN postprocessing", ISMIR 2024 (enlace no disponible en la informacion)
