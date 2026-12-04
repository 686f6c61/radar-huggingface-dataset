# strangelab/compact-bird-classifier-go-fp16

## Resumen

Compact bird classifier for BirdNET-Go es un paquete ONNX de 173,9 MB que empaqueta los pesos oficiales de BirdNET+ 3.0.1 del equipo de BirdNET en precision mixta (FP16), con el vocabulario completo de 11.725 clases. Lo publica Strange Lab como adaptacion independiente para que la aplicacion BirdNET-Go pueda cargarlo sin rechazarlo. El problema que resuelve es de empaquetado: el fichero FP16 oficial deja el eje temporal como dinamico y BirdNET-Go espera una entrada fija de cinco segundos, por lo que el modelo original no se puede usar directamente en esa aplicacion.

La solucion aplicada es declarar la forma de entrada fija de cinco segundos en el grafo ONNX. Segun la model card, los pesos y las operaciones son identicos a la exportacion FP16 del editor; solo cambia la declaracion de la forma. El paquete incluye ademas el fichero `labels.txt` con las etiquetas de clase.

Es relevante para quienes despliegan clasificacion bioacustica en produccion con BirdNET-Go: reduce la descarga de pesos un 49,5 % frente a los pesos FP32 de la galeria (344,6 MB frente a 173,9 MB) manteniendo, segun las pruebas del autor, practicamente el mismo comportamiento de clasificacion. No es un modelo de lenguaje ni un transformer generativo: es un clasificador de audio de 11.725 clases para sonidos de aves.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificacion de audio (BirdNET+ 3.0.1), exportada a ONNX con operaciones en precision mixta FP16 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio fija de 5 segundos |
| Tipos de cuantizacion | FP16 (precision mixta); no se documentan otras variantes en este paquete |
| Idiomas soportados | no disponible (clasificacion de sonidos de aves, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`) + `labels.txt` |

## Arquitectura y entrenamiento

El modelo subyacente es BirdNET+ 3.0.1, del equipo de BirdNET, un clasificador bioacustico con vocabulario de 11.725 clases. Este paquete no reentrena ni modifica los pesos: toma la exportacion FP16 del editor y fija el eje de entrada a cinco segundos, que es la forma que BirdNET-Go exige. La model card afirma que los pesos y las operaciones permanecen identicos a la exportacion FP16 original.

No se detallan en la informacion disponible ni el numero de parametros, ni la composicion del dataset de entrenamiento, ni el numero de tokens o clips usados, ni si hubo etapas de ajuste fino posteriores. La innovacion tecnica relevante aqui es de empaquetado y precision: la conversion a FP16 reduce el tamano de pesos aproximadamente a la mitad, y la declaracion de forma estatica permite la integracion con el runtime de BirdNET-Go. La model card indica que la declaracion de tamano fijo preservo el vector de confianza completo y los embeddings de forma exacta en 24 clips comprobados.

## Capacidades

- Clasificacion de audio de sonidos de aves en 11.725 clases, con salida de vector de confianza completo.
- Extraccion de embeddings, ademas de la clasificacion, segun las comprobaciones del autor.
- Entrada de audio de cinco segundos con forma fija, compatible con el pipeline de BirdNET-Go.
- Integracion con ONNX Runtime (probado con ONNX Runtime 1.32.0 en Apple Silicon).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling: es un clasificador de audio, no un modelo generativo.
- No se documentan capacidades multilingues ni modos especiales (thinking, audio generativo, etc.).

## Casos de uso

- Monitorizacion bioacustica continua: desplegar el modelo en BirdNET-Go para clasificar flujos de audio de campo en tiempo real, seleccionando `birdnet_plus_v3.0` como modelo local para la fuente de audio correspondiente.
- Investigacion ecologica con grabadoras autonomas: procesar grabaciones de estaciones remotas y obtener detecciones por especie con el vocabulario completo de 11.725 clases, reduciendo el almacenamiento y la transferencia de pesos gracias al menor tamano del paquete.
- Despliegue en dispositivos con recursos limitados: el paquete de 173,9 MB frente a los 344,6 MB en FP32 facilita su distribucion y almacenamiento en instalaciones donde el espacio o el ancho de banda son limitados.
- Validacion y auditoria de detecciones: usar los embeddings y el vector de confianza completo para revisar detecciones dudosas o alimentar etapas posteriores de analisis.
- Integracion en pipelines existentes de BirdNET-Go: sustituir la ruta de modelo por la del paquete local mediante `birdnetplus.modelpath` y `birdnetplus.labelpath` en la configuracion YAML.
- Pruebas de regresion en CI: comparar las salidas del paquete FP16 con las del modelo de referencia sobre clips etiquetados, como hizo el autor con clips TABMON de Francia y Noruega.
- Analisis de biodiversidad en estudios comparativos: usar el modelo como clasificador base reproducible en distintos emplazamientos, con la advertencia de que la model card solo documenta pruebas en clips de Francia y Noruega.

## Benchmarks y rendimiento

La model card no presenta metricas estandar de benchmarks (MMLU, HumanEval, GSM8K, etc.), que no aplican a este tipo de modelo. Si documenta una comparacion medida frente al modelo FP32 de la galeria:

| Metrica | Resultado |
|---|---|
| Tamano de pesos FP32 (galeria) | 344,6 MB |
| Tamano de pesos de este paquete (FP16) | 173,9 MB |
| Reduccion de descarga | 49,5 % |
| Coincidencia de clase top en clips TABMON etiquetados por expertos | 1.472 de 1.474 |
| Falsas detecciones, primeros 126 clips franceses | 124 (ambos modelos) |
| Falsas detecciones, primeros 170 clips noruegos | 106 (ambos modelos) |
| Preservacion de vector de confianza y embeddings | exacta en 24 clips comprobados |
| Latencia de inferencia en CPU (Mac del autor) | varios milisegundos mas lenta para FP16 que para el fichero de galeria |

No se midieron memoria pico ni rendimiento en Raspberry Pi.

## Requisitos de hardware

- Tamano de descarga de pesos: 173,9 MB; el repo ocupa 0,2 GB.
- VRAM estimada: no disponible en la informacion proporcionada; al tratarse de un clasificador de audio pequeno, es previsible que quepa en GPU de consumo, pero no hay cifras publicadas.
- GPU recomendadas: no disponibles; la unica prueba documentada es en CPU sobre Apple Silicon.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: BirdNET-Go con ONNX Runtime (probado con la version 1.32.0); la configuracion permite indicar la ruta de la libreria con `birdnet.onnxruntimepath`.
- Latencia y throughput: en la prueba del autor, la inferencia en CPU fue varios milisegundos mas lenta con FP16 que con el fichero de galeria; no se publican cifras absolutas ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (BirdNET+ 3.0.1 FP16, forma fija) | no disponible | audio de 5 s | coincide con FP32 en 1.472/1.474 clases top | Apache 2.0 | Hugging Face |
| BirdNET+ 3.0.1 FP16 oficial (eje dinamico) | no disponible | audio de 5 s, eje dinamico | referencia de la comparacion del autor | Apache 2.0 (segun el original) | Zenodo |
| BirdNET+ 3.0.1 FP32 de la galeria | no disponible | audio de 5 s | referencia; 344,6 MB de pesos | Apache 2.0 (segun el original) | Galeria del editor |

No se dispone de datos para comparar con otros clasificadores bioacusticos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling; cualquier uso fuera de clasificacion de audio no esta previsto.
- La validacion se limita a clips TABMON de Francia y Noruega; el comportamiento en otras regiones o especies no esta documentado.
- No se midieron memoria pico ni rendimiento en Raspberry Pi, por lo que las cifras de despliegue en hardware de bajo consumo no estan confirmadas.
- La forma de entrada esta fijada a cinco segundos; audio de otra duracion debe ajustarse al formato que espera BirdNET-Go.
- Depende de la version de ONNX Runtime soportada por BirdNET-Go; incompatibilidades de runtime pueden impedir la carga.
- Es un paquete independiente de Strange Lab; el credito del modelo corresponde al equipo de BirdNET y aplican la licencia y el texto de uso aceptable originales.
- Riesgo de falsos positivos: la propia comparacion del autor registra 124 falsas detecciones en los primeros 126 clips franceses y 106 en los primeros 170 noruegos, por lo que las detecciones deben tratarse como candidatas y no como confirmaciones.
- No se documentan sesgos especificos ni cobertura de idiomas (no aplica a texto).

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/compact-bird-classifier-go-fp16
- Modelo original, licencia y atribucion (Zenodo): https://zenodo.org/records/24362980
- Referencia de configuracion de BirdNET-Go: https://github.com/tphakala/birdnet-go/blob/main/doc/wiki/configuration-reference.md#birdnetplus
- Instalacion de ONNX Runtime en BirdNET-Go: https://github.com/tphakala/birdnet-go/wiki/ONNX-Runtime-Installation
- Fuente de los clips TABMON (Zenodo): https://zenodo.org/records/21103360
