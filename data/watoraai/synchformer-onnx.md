# watoraAI/synchformer-onnx

## Resumen

Synchformer es un modelo de sincronizacion audio-visual desarrollado por Vladimir Iashin, Weidi Xie, Esa Rahtu y Andrew Zisserman (ICASSP 2024). Dado un fragmento de 4,8 s de video junto con su audio, el modelo estima el desfase temporal entre imagen y sonido en un rango de -2,0 a +2,0 s en pasos discretos de 0,2 s (21 clases). No es un modelo generativo ni de reconocimiento de contenido: su unica tarea es la sincronizacion.

El repositorio `watoraAI/synchformer-onnx` es un reempaquetado comunitario de los pesos originales (checkpoint `24-01-04T16-39-21`, entrenado sobre AudioSet) convertidos a ONNX en fp16 para ejecutarse con ONNX Runtime y el proveedor de ejecucion DirectML. Los pesos no se han modificado salvo su almacenamiento en fp16; se conserva la licencia MIT del proyecto original y la atribucion a Vladimir Iashin.

Es relevante porque permite ejecutar el modelo original en entornos Windows con GPU DirectML (por ejemplo, una RTX 4060) sin depender de PyTorch, con una verificacion reportada de coincidencia 10/10 en la clase de desfase frente al modelo PyTorch original sobre 10 clips. El repositorio ocupa 0,5 GB repartidos en tres grafos ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de sincronizacion audio-visual del paper Synchformer; dos codificadores de caracteristicas, video y audio, mas un modulo de fusion/sincronizacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4,8 s de video y audio (120 frames a 25 fps) |
| Tipos de cuantizacion | fp16 (pesos ONNX); la convolucion de mel se mantiene en fp32 |
| Idiomas soportados | no disponible (modelo audio-visual, no linguistico) |
| Licencia | MIT (Copyright (c) 2024 Vladimir Iashin) |
| Formato de pesos | ONNX (fp16) |
| Tamano del repositorio | 0,5 GB |
| Entradas | `frames` uint8 (1, 120, 224, 224, 3); `wave` float32 (B, 76800) |
| Salidas | `vfeat` float32 (1, 14, 8, 768); `afeat` float32 (B, 14, 6, 768); `logits` float32 (B, 21) |
| Resolucion de trabajo | escalado del lado corto a 256 y recorte central a 224x224 |
| Audio de entrada | 16 kHz mono, 4,8 s (76800 muestras) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura propuesta en el paper Synchformer: Efficient Synchronization from Sparse Cues (ICASSP 2024). El repositorio divide la inferencia en tres grafos encadenados: un grafo de video que extrae caracteristicas visuales (`vfeat`, forma (1, 14, 8, 768)), un grafo de audio que extrae caracteristicas acusticas (`afeat`, forma (B, 14, 6, 768)) y un grafo de sincronizacion que combina ambas y produce 21 logits. Los grafos incluyen el preprocesamiento de test del modelo original: los fotogramas se escalan a [-1, 1] y se cortan en 14 segmentos de 16 frames con paso 8; el audio se corta en 14 segmentos de 0,64 s con paso 0,32 s y se calcula un mel-espectrograma con n_fft 1024, ventana 400, hop 160 y 128 bandas mel en estilo torchaudio, aplicando log(x + 1e-6), relleno a 66 frames y normalizacion acorde al entrenamiento del codificador AST.

El checkpoint convertido corresponde a `24-01-04T16-39-21`, entrenado sobre AudioSet (MD5 del original: `54037d261253aad8bd8ba82cdd7e71a7`). No se dispone de informacion sobre volumen de datos de entrenamiento, composicion detallada del dataset ni uso de RLHF/DPO. El grafo de video no depende del audio, lo que permite ejecutarlo una vez y lanzar los grafos de audio y sincronizacion sobre un lote de desplazamientos distintos.

## Capacidades

- Estimacion del desfase audio-video en 21 clases discretas: de -2,0 s a +2,0 s en pasos de 0,2 s (el indice k corresponde a (k - 10) x 0,2 s, positivo si el sonido adelanta a la imagen).
- Extraccion de caracteristicas visuales (`vfeat`) y acusticas (`afeat`) por separado mediante grafos ONNX independientes.
- Procesamiento de fotogramas RGB a 25 fps y audio de 16 kHz mono como materias primas (el preprocesamiento esta embebido en los grafos).
- Calculo reutilizable de caracteristicas de video para evaluar varios desplazamientos del audio sobre el mismo clip con un solo pase de video.
- Ejecucion en ONNX Runtime con proveedor DirectML (verificado sobre RTX 4060).
- No es un modelo de generacion de texto, codigo, vision general, tool calling, agentes ni multilingue; no dispone de modo de razonamiento ni capacidades de audio-habla.

## Casos de uso

- Sincronizacion de pistas de audio y video en pipelines de postproduccion: dado un montaje con sonido desfasado, el modelo estima el retraso en pasos de 0,2 s para corregir automaticamente el offset de la pista de audio.
- Control de calidad automatico de retransmisiones: analizar clips de emisiones en directo para detectar rendijas de reloj o desfases audio-video (por ejemplo, entre camara y mesa de mezclas) superiores a un umbral.
- Deteccion de escenas de doblaje o audio reemplazado: un desfase consistente y grande entre voz y movimiento labial puede indicar contenido postprocesado o manipulado, util como senal auxiliar en verificacion de autenticidad.
- Preprocesamiento de datasets multimodales: filtrar clips de video con audio desincronizado antes de usarlos en entrenamiento de modelos audio-visuales, usando la salida de 21 clases como criterio de aptitud.
- Alineacion previa en sistemas de reconocimiento de habla en video: corregir el offset de audio y video antes de ejecutar modelos de transcripcion o de localizacion de hablantes que asumen sincronia.
- Analisis de grabaciones de conciertos y actuaciones musicales: el repositorio cita pruebas sobre 10 clips de una grabacion de concierto; es un escenario realista para evaluar la calidad de sincronizacion de planes de camara multiples.
- Integracion en herramientas de escritorio Windows con DirectML: al ejecutarse en ONNX Runtime sin PyTorch, puede incrustarse en aplicaciones nativas que necesiten evaluar desfases localmente sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor del reempaquetado reporta la siguiente verificacion funcional frente al modelo PyTorch original:

| Prueba | Metodo | Resultado |
|---|---|---|
| Coincidencia de clase de desfase | 10 clips de una grabacion de concierto, DirectML (RTX 4060) | 10 de 10 |
| Diferencia de probabilidades de clase | DirectML vs. PyTorch original | dentro de 0,02 (L1) |
| Fidelidad de la convolucion de mel | frente a torchaudio | error relativo de 6 x 10^-7 |
| Latencia del grafo de video | RTX 4060, DirectML | ~0,56 s por clip |
| Latencia de audio + sincronizacion | RTX 4060, DirectML | ~23 ms por desplazamiento de audio |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,5 GB con pesos fp16 (video 246 MB, audio 192 MB, sincronizacion 43 MB), por lo que los pesos caben holgadamente en GPUs consumer de 4 GB o menos, si bien no se indica el pico de memoria de activaciones.
- GPU recomendadas: el autor verifica con DirectML sobre una RTX 4060; no se documentan pruebas en A100, H100 u otras GPUs de datacenter.
- Cabe en GPU consumer: si, al menos en la RTX 4060 probada; no se han publicado mediciones en iGPU ni en GPU sin soporte DirectML.
- Opciones de despliegue: ONNX Runtime con proveedor DirectML (verificado); otros proveedores de ONNX Runtime (CUDA, CPU, CoreML) son teoricamente compatibles por el formato, pero no estan verificados en la informacion disponible.
- Latencia y throughput estimados: ~0,56 s para el grafo de video por clip y ~23 ms por evaluacion de audio y sincronizacion en RTX 4060 con DirectML. El modelo evalua una ventana fija de 4,8 s por inferencia, por lo que el throughput depende del numero de ventanas a procesar.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Synchformer ONNX (este repo) | Sincronizacion audio-visual | no disponible | ventana fija de 4,8 s | Coincidencia 10/10 con PyTorch en prueba del autor | MIT | ONNX en Hugging Face; pesos originales en GitHub |
| Synchformer original (PyTorch) | Sincronizacion audio-visual | no disponible | ventana fija de 4,8 s | Referencia; el ONNX replica sus predicciones | MIT | GitHub v-iashin/Synchformer |
| Alternativas de sincronizacion audio-visual | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tarea muy restringida: solo estima el desfase temporal en un rango de -2,0 a +2,0 s; desfases mayores o multiples de 0,2 s no representables quedan fuera del modelo.
- Ventana fija de 4,8 s: el audio y el video deben recortarse exactamente a esa duracion; no hay soporte de clips mas largos sin segmentacion propia.
- Requisitos de preprocesamiento estrictos: el escalado del lado corto a 256 y el recorte central a 224x224 deben aplicarse antes de pasar los fotogramas como uint8; cualquier desviacion degrada la precision.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si existe riesgo de prediccion erronea cuando el contenido no presenta pistas de sincronizacion claras (audio ambiente sin eventos visuales asociados).
- Sesgos: no se documentan sesgos especificos; el modelo se entrena sobre AudioSet, cuya distribucion de contenido condiciona su rendimiento en dominios distintos (por ejemplo, animacion o video sintetico).
- Idiomas: no disponible; el modelo no procesa texto, aunque la voz de los videos puede verse afectada por la distribucion de AudioSet.
- Verificacion limitada: la validacion reportada procede de 10 clips de una sola grabacion de concierto; no hay evaluacion publicada en dominios diversos.
- Licencia: MIT, uso comercial permitido siempre que se conserve la atribucion y el aviso de copyright (Copyright (c) 2024 Vladimir Iashin); el reempaquetado no anade pesos nuevos, pero los pesos originales pertenecen a los autores del paper.
- Si se usa en publicaciones, el autor solicita la cita BibTeX del paper ICASSP 2024.
- En produccion conviene validar el proveedor de ejecucion (DirectML frente a CUDA o CPU), ya que solo se ha comprobado la coincidencia de resultados con DirectML.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/watoraAI/synchformer-onnx
- Paper (arXiv): https://arxiv.org/abs/2401.16423
- Codigo y pesos originales (GitHub): https://github.com/v-iashin/Synchformer
