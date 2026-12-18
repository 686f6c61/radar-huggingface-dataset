# Z3NN001/Gemma-video-classifier-1-CoreML

## Resumen

Gemma-video-classifier-1-CoreML es un clasificador de acciones en video derivado de EmbeddingGemma 2, desarrollado por Z3NN001 (zen-ai) y publicado en Hugging Face. Convierte un clip de video en una de 735 clases de acciones humanas (la union de los conjuntos UCF101 y Kinetics-700) con su probabilidad asociada; no genera texto. Se trata de la version en formato Core ML del mismo clasificador disponible en MLX-fp16 y PyTorch-bf16, optimizada para ejecutarse integramente en el Apple Neural Engine.

La arquitectura combina el codificador de vision (16 capas) y el tronco de texto (24 capas) de EmbeddingGemma 2 con una cabeza lineal de 735 clases, todo en pesos float16 (unos 560 MB en disco, 0,6 GB de repositorio). El modelo procesa 4 fotogramas por clip con 70 tokens de vision por fotograma, lo que da una secuencia fija de 290 tokens en el tronco de texto.

Su relevancia actual reside en el rendimiento en hardware Apple: clasifica un video en ~162 ms en lote (incluyendo decodificacion) sobre un Mac mini M4, lo que supone 2,1 veces mas rapido que la version MLX en GPU del mismo equipo, con solo ~270 MB de memoria en inferencia individual y sin dependencias de PyTorch, coremltools ni transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de vision (16 capas) + tronco de texto (24 capas) de EmbeddingGemma 2 + cabeza lineal de 735 clases |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Secuencia fija de 290 tokens (4 fotogramas x (70 + 2) + 2) con mascara de padding |
| Tipos de cuantizacion | float16 (requerido por el Neural Engine) |
| Idiomas soportados | no disponible (las etiquetas de clase estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (.mlpackage / .mlmodelc); ~560 MB en disco |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador de vision y el tronco de texto de EmbeddingGemma 2, a los que se anade una cabeza lineal de clasificacion de 735 acciones. La conversion a Core ML reescribio el codificador de vision en el diseno de layout propio del Neural Engine de Apple ((frames, channels, 1, tokens), convoluciones 1x1, atencion dividida por cabeza y mascara solo de claves), siguiendo el enfoque de `ml-ane-transformers`, con las mismas matematicas que el original y aproximadamente 1,4 veces mas rapido que una conversion directa. Todo lo que depende de la forma de la entrada (embeddings posicionales, RoPE 2D, mascara y matriz de pooling 3x3) se calcula fuera del grafo en NumPy, de modo que el grafo Core ML es denso y estatico. La RMSNorm final se reescala por su maximo para evitar desbordamientos en float16.

La cabeza de clasificacion se entreno sobre el split de entrenamiento y se evaluo en clips no vistos (4 fotogramas por clip, 70 tokens de vision por fotograma). No se detalla el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO; esa informacion no esta disponible en la model card. La cabeza publicada (`cabeza_acciones.*`) se reentreno posteriormente sobre los 47.286 clips completos (entrenamiento y test), por lo que las metricas de la tabla siguiente corresponden a los pesos originales de precision completa, no a la cabeza liberada.

## Capacidades

- Clasificacion de acciones en video: devuelve una de 735 clases humanas (UCF101 + Kinetics-700) con probabilidad y top-k.
- Extraccion de vectores de clip de 768 dimensiones y 735 logits mediante el metodo `vector(frames)`.
- Procesamiento por lotes con solapamiento de decodificacion de video y ejecucion en el Neural Engine.
- Inferencia 100 % en Neural Engine, liberando la GPU del equipo.
- Preprocesado en NumPy puro que replica bit a bit el procesador original.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de generacion.

## Casos de uso

- Clasificacion de archivo de video en macOS: procesar lotes de clips (por ejemplo, grabaciones de deporte o actividades) con `clasificar_muchos`, aprovechando el solapamiento entre decodificacion OpenCV y Neural Engine para alcanzar 6,2 videos por segundo en un Mac mini M4.
- Etiquetado automatico de datasets de video: generar etiquetas top-1/top-5 sobre clips de UCF101 o Kinetics-700 para tareas de curacion de datos, con la advertencia de no reutilizar los conjuntos de test como held-out.
- Filtrado previo en pipelines de vision: usar el vector de 768 dimensiones como embedding de clip para busqueda por similitud o agrupamiento antes de aplicar modelos mas costosos.
- Aplicaciones de escritorio en Swift/Xcode: integrar `vision.mlpackage` y `tronco.mlpackage` directamente en apps macOS 15+ sobre Apple silicon, con carga en ~2 s tras la primera compilacion.
- Monitorizacion de contenido en dispositivos Apple: clasificar clips en local con ~270 MB de memoria en modo individual, sin enviar video a la nube.
- Prototipado de reconocimiento de acciones sin stack PyTorch: solo cuatro dependencias (`pyobjc-framework-CoreML`, `numpy`, `pillow`, `opencv-python`), util en entornos donde no se quiere instalar transformers ni coremltools.
- Analisis de clips deportivos concretos: el ejemplo de la model card identifica "snowboarding" con 86 % de confianza y muestra alternativas como "ski ballet" o "skiing mono".

## Benchmarks y rendimiento

Precision del modelo con pesos originales de precision completa (cabeza entrenada solo con el split de entrenamiento y evaluada en clips no vistos):

| Conjunto de test | Top-1 | Top-5 |
|---|---|---|
| UCF101, split 1 (3.783 clips, 101 acciones) | 92,2 % | 98,7 % |
| Kinetics-700 val, 40 % fijo (13.748 clips, 700 acciones) | 60,0 % | 83,2 % |

Fidelidad de la version Core ML frente al modelo de precision completa, medida sobre una muestra de 2.000 clips de UCF101 + Kinetics con la cabeza liberada: misma decision top en el 96,3 % de los clips, precision 0,8 puntos inferior y vectores de clip con coseno medio de 0,9971. La diferencia proviene del float16 exigido por el Neural Engine. No se realizo una ejecucion completa held-out de la version Core ML.

Velocidad en Mac mini M4 con 32 GB de RAM, sobre los mismos 200 clips de Kinetics:

| Version | Por video en lote (decodificacion incluida) | Videos / s |
|---|---|---|
| MLX fp16, GPU | 333 ms | 3,0 |
| Core ML fp16, Neural Engine | 162 ms | 6,2 |

Ambas versiones coinciden en la decision top en 200 de 200 videos. Un video individual con fotogramas ya decodificados tarda ~166 ms (preprocesado + vision + tronco); decodificar 4 fotogramas con OpenCV anade ~70 ms cuando no se solapa.

## Requisitos de hardware

- Memoria: ~270 MB en modo individual y ~620 MB en modo lote con decodificacion paralela; el modelo en disco ocupa ~560 MB.
- Hardware obligatorio: macOS 15+ sobre Apple silicon con Neural Engine; no se ejecuta en GPU NVIDIA ni en CPU x86.
- GPU recomendadas: no aplica; la ejecucion es en Neural Engine, lo que deja la GPU libre.
- Cabe en equipos consumer Apple: si, en cualquier Mac con Apple silicon (M1 o posterior); el ejemplo medido es un Mac mini M4.
- Despliegue: paquetes Core ML (`vision.mlpackage`, `tronco.mlpackage`) con script `decision_gemma_coreml.py`; tambien existen formatos MLX-fp16 y PyTorch-bf16 para otros flujos.
- Latencia y throughput: ~162 ms por video en lote (6,2 videos/s) y ~166 ms por video individual sin decodificacion, en Mac mini M4.
- Primera ejecucion: macOS compila el modelo para el Neural Engine una vez (~1 minuto) y lo cachea; las ejecuciones posteriores cargan en ~2 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-video-classifier-1-CoreML | no disponible (~560 MB en float16) | 290 tokens fijos (4 fotogramas) | 92,2 % top-1 en UCF101; 60,0 % en Kinetics-700; 162 ms/video en M4 | Apache 2.0 | Core ML (Neural Engine) |
| Gemma-video-classifier-1-MLX-fp16 | no disponible | 290 tokens fijos (4 fotogramas) | Misma precision; 333 ms/video en M4 (GPU) | Apache 2.0 | MLX (GPU Apple) |
| Gemma-video-classifier-1-pytorch-bf16 | no disponible | 290 tokens fijos (4 fotogramas) | Misma precision; velocidad no disponible | Apache 2.0 | PyTorch bf16 |

No se dispone de datos en la informacion proporcionada sobre otros clasificadores de video comparables (por ejemplo, basados en VideoMAE o X3D) en cuanto a parametros, contexto o licencia.

## Limitaciones y advertencias

- Una sola accion principal por clip: no enumera todo lo que aparece en la escena, ni cuenta ni localiza objetos.
- Confusion entre acciones casi identicas (por ejemplo, braza frente a crol, krumping frente a breakdance).
- Solo 4 fotogramas por clip: las acciones que dependen de sonido o de gestos muy breves se pierden en su mayoria.
- Las etiquetas son nombres de clase en ingles de los datasets UCF101 y Kinetics-700.
- La cabeza liberada se reentreno sobre los 47.286 clips (entrenamiento y test); no debe usarse para medir rendimiento held-out en esos conjuntos.
- La version Core ML pierde 0,8 puntos de precision y acierta la misma decision top que el modelo de precision completa en el 96,3 % de los clips, por el float16 del Neural Engine.
- Restriccion de plataforma: requiere macOS 15+ y Apple silicon; no es ejecutable en Linux, Windows ni GPU NVIDIA.
- La primera ejecucion implica una compilacion de ~1 minuto para el Neural Engine.
- La model card original aparece truncada en la seccion de advertencias; no se dispone de informacion adicional sobre sesgos o restricciones mas alla de las listadas.

## Enlaces

- Hugging Face: https://huggingface.co/Z3NN001/Gemma-video-classifier-1-CoreML
- Version MLX-fp16: https://huggingface.co/Z3NN001/Gemma-video-classifier-1-MLX-fp16
- Version PyTorch-bf16: https://huggingface.co/Z3NN001/Gemma-video-classifier-1-pytorch-bf16
- Modelo base: google/embeddinggemma-2 (referenciado en la model card; no se proporciona URL directa)
- Referencia tecnica citada: Apple `ml-ane-transformers` (no se proporciona URL directa)
