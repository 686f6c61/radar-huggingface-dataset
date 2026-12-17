# Z3NN001/Gemma-video-classifier-1-MLX-fp16

## Resumen

Gemma-video-classifier-1-MLX-fp16 es un clasificador de acciones en video derivado de google/embeddinggemma-2, publicado por el usuario Z3NN001 (zen-ai). El modelo recibe un clip de video (o una imagen) y devuelve una de 735 acciones humanas procedentes de los conjuntos UCF101 y Kinetics-700, junto con una descripción corta en inglés y una probabilidad calibrada. No genera texto libre: es un clasificador con interfaz de decisión, no un modelo de preguntas y respuestas sobre video.

La arquitectura parte del codificador de visión y el tronco de texto de EmbeddingGemma 2, con 304,5 millones de parámetros. Se eliminaron el codificador de audio (304 M) y la tabla de vocabulario de texto (134 M), ya que un video solo necesita 5 tokens especiales. Sobre el embedding del clip se añade una cabeza lineal entrenada de 735 × 768, con probabilidades calibradas mediante temperature scaling sobre datos reservados.

El modelo está pensado para Apple silicon: se distribuye en formato MLX float16 y procesa un clip en aproximadamente 0,3 segundos en un Mac M4. Es relevante para desarrolladores que necesitan clasificación de acciones rápida y local en hardware de consumo, sin depender de APIs externas ni de GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión y texto (EmbeddingGemma 2) con cabeza lineal de clasificación (735 × 768) |
| Parametros totales | 304.545.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa 4 fotogramas por clip, 70 tokens de visión por fotograma) |
| Tipos de cuantizacion | No disponible en este repositorio (float16); el autor indica que 8/4 bits no acelera la inferencia y no se publica |
| Idiomas soportados | No disponible (las etiquetas y descripciones están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, float16) |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador de visión y el tronco de texto de google/embeddinggemma-2. Cada clip se convierte en un único vector de embedding a partir de 4 fotogramas muestreados uniformemente, con 70 tokens de visión por fotograma. Sobre ese vector se aplica una cabeza lineal entrenada de 735 clases (101 acciones de UCF101 y 700 de Kinetics-700, con solapamiento). Las probabilidades se calibraron con temperature scaling ajustado sobre clips de entrenamiento y medido sobre clips de test.

El autor indica que la cabeza publicada se reentrenó con todos los clips disponibles (47.286, incluyendo train y test), por lo que las métricas presentadas proceden de una ejecución previa con datos reservados. La implementación MLX usa capas de visión optimizadas (proyecciones fusionadas, `mx.fast.rms_norm`, RoPE 2D calculado una vez y `mx.compile`), con vectores de salida que coinciden con el modelo PyTorch (coseno ≥ 0,998 en 3.783 clips y la misma decisión en el 99,6 % de los casos).

## Capacidades

- Clasificación de acciones en video entre 735 clases de UCF101 y Kinetics-700, con descripción corta en inglés y probabilidad calibrada.
- Clasificación de imágenes individuales y de listas de fotogramas PIL.
- Interfaz de decisión con opciones propias: el usuario puede definir entre 2 y 10 alternativas (por ejemplo, "a sport", "playing music", "cooking") y el modelo elige la más cercana.
- Modo zero-shot basado solo en la descripción textual de la etiqueta, sin cabeza entrenada.
- Preguntas sí/no sobre frases de acción (marcado como experimental por el autor).
- No es un modelo generativo: no responde preguntas arbitrarias sobre el video ni produce texto libre.
- No soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Moderación y etiquetado automático de contenido audiovisual: el modelo clasifica clips cortos en una de 735 acciones en unos 0,3 segundos en un Mac M4, lo que permite procesar lotes en local sin enviar video a servicios externos.
- Indexación y búsqueda de archivos de video: al convertir cada clip en una etiqueta de acción con probabilidad calibrada, se pueden construir catálogos consultables por acción ("riding or walking with horse") sobre bibliotecas de footage.
- Análisis deportivo básico: con opciones propias definidas por el usuario (por ejemplo, "a sport", "playing music", "cooking"), el modelo puede etiquetar clips de entrenamiento o competición en categorías cerradas con probabilidades calibradas (ECE 0,003 en el conjunto de prueba con distractores aleatorios).
- Detección de eventos en grabaciones de vigilancia: el clasificador puede filtrar clips por acciones concretas y priorizar revisiones humanas, siempre que la acción buscada esté entre las 735 clases o se formule como opción propia.
- Preetiquetado para anotación de datasets: el modelo sirve como primer paso de etiquetado automático en pipelines de curación de datos de video, reduciendo el trabajo manual antes de la revisión humana.
- Clasificación de imágenes fijas: al aceptar rutas de imagen o listas de fotogramas PIL, puede usarse para etiquetar fotogramas clave extraídos de videos largos o para tareas de clasificación de imagen con las mismas 735 clases.
- Prototipado en Apple silicon: desarrolladores que trabajan en Mac pueden integrar el modelo mediante MLX sin GPU dedicada, con una latencia de ~0,30 s por clip (MLX) o ~0,47 s (PyTorch-MPS).

## Benchmarks y rendimiento

Resultados sobre clips no vistos durante el entrenamiento (4 fotogramas por clip, 70 tokens de visión por fotograma):

| Conjunto de prueba | Top-1 | Top-5 | Clases con ≥ 80 % de precisión |
|---|---|---|---|
| UCF101, split 1 (3.783 clips, 101 acciones) | 92,2 % | 98,7 % | 87 / 101 |
| Kinetics-700 val, 40 % fijo (13.748 clips, 700 acciones) | 60,0 % | 83,2 % | 196 / 700 |

Modo zero-shot (sin cabeza entrenada, solo descripción de la etiqueta): UCF101 78,7 %, Kinetics-700 48,2 %.

Calibración (ECE, 0 = perfecto; ajustado en entrenamiento, medido en test):

| Pregunta | Precisión | ECE |
|---|---|---|
| Una de las 735 acciones | 66,9 % (UCF101 + Kinetics test) | 0,036 (0,228 antes de calibrar) |
| Opciones propias, 2-10, distractores aleatorios | 94,2 % | 0,003 |
| Opciones propias, 10, con 5 distractores muy similares | 63 % (muestra de 100 clips) | 0,13 |
| Sí/no sobre frase de acción (experimental) | 79 % balanceado | 0,030 |

Comparación con LiquidAI d1-2B (MLX 8 bits) en una muestra de 100 clips de test (50 UCF101 + 50 Kinetics), misma pregunta para ambos (elegir una de 10 opciones: la acción verdadera + 5 similares + 4 aleatorias):

| Modelo | Precisión | Tiempo por clip (Mac M4) | Tamaño |
|---|---|---|---|
| Este modelo, cabeza entrenada restringida a las 10 opciones | 87 % | ~0,37 s | 0,3 B |
| Este modelo, zero-shot (solo texto de opción) | 63 % | ~0,37 s | 0,3 B |
| LiquidAI d1-2B, zero-shot | 79 % | ~1,6 s (mediana; hasta 3,7 s en clips de 10 s) | 1,9 B |

El autor advierte de que 100 clips es una muestra pequeña y que d1 es mejor en acciones no vistas durante el entrenamiento de este modelo.

Velocidad (4 fotogramas, 70 tokens, Mac M4, extremo a extremo incluyendo decodificación de video): MLX ~0,30 s por clip, PyTorch-MPS ~0,47 s. El codificador de visión consume ~90 % del tiempo y está limitado por cómputo, por lo que la cuantización a 8/4 bits no acelera la inferencia. Reducir tokens por fotograma acelera pero empeora la precisión (Kinetics, PyTorch: 50 tokens 377 ms y −2,5 puntos; 35 tokens 290 ms y −6,8 puntos; por debajo de 70 es no oficial).

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,9 GB en float16; en Apple silicon se ejecuta en memoria unificada, sin necesidad de VRAM dedicada.
- GPU recomendadas: Apple silicon (M4 probado por el autor, ~0,3 s por clip); no se han publicado requisitos para GPUs NVIDIA o AMD en este repositorio.
- Cabe en GPU de consumo: sí, en equipos Apple silicon; no hay datos publicados para GPUs consumer NVIDIA/AMD.
- Opciones de despliegue: MLX (librería principal, con `mlx-vlm` 0.8.5, `opencv-python`, `pillow`, `tokenizers`); existe una versión alternativa en PyTorch bf16 (Gemma-video-classifier-1-pytorch-bf16) que el autor menciona como otro formato.
- Latencia y throughput: ~0,30 s por clip en MLX y ~0,47 s en PyTorch-MPS (Mac M4, extremo a extremo con decodificación de video). No se han publicado cifras de throughput para procesamiento en lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-video-classifier-1-MLX-fp16 | 304,5 M | No disponible (4 fotogramas, 70 tokens/fotograma) | UCF101 top-1 92,2 %; Kinetics-700 top-1 60,0 % | Apache 2.0 | Hugging Face (MLX fp16) |
| Gemma-video-classifier-1-pytorch-bf16 | No disponible (misma base) | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (PyTorch bf16) |
| LiquidAI d1-2B (MLX 8 bits) | 1,9 B | No disponible | 79 % en selección de 10 opciones (muestra de 100 clips) | No disponible | Hugging Face |

El autor señala que d1 es un modelo de decisión general y mejor en acciones no vistas durante el entrenamiento de este clasificador, mientras que este modelo es más preciso y unas 4 veces más rápido en sus 735 acciones.

## Limitaciones y advertencias

- Una acción principal: el clip completo se reduce a un único vector dominado por la acción principal. El modelo no enumera todo lo que aparece en la escena ni cuenta o localiza objetos.
- No preguntar por objetos o animales aislados: las preguntas sí/no están calibradas solo para frases de acción. En pruebas con 3 clips, "a cow" en un clip de ordeño dio 0,14 y "a dog" en un clip de paseo canino dio 0,15; el ranking es correcto pero las probabilidades son demasiado bajas. El autor marca el modo sí/no como experimental.
- Acciones casi idénticas: se confunden a menudo (braza frente a crol, krumping frente a breakdancing, bowling frente a bateo en críquet). Las preguntas sí/no entre una acción y su hermana más cercana solo aciertan ~57 % (dato parcial en la información disponible).
- La cabeza publicada se reentrenó con todos los clips (train + test, 47.286), por lo que las métricas presentadas corresponden a una ejecución previa con datos reservados y no deben interpretarse como rendimiento sobre datos nunca vistos por la versión publicada.
- No es un modelo generativo ni de razonamiento: no lee preguntas arbitrarias ni produce texto libre; solo compara el clip con etiquetas u opciones.
- Idiomas: las etiquetas y descripciones están en inglés; no hay información sobre otros idiomas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- El rendimiento está medido en Apple silicon; no hay datos publicados de latencia o precisión en GPUs NVIDIA/AMD.
- La cuantización a 8/4 bits no acelera la inferencia porque el codificador de visión está limitado por cómputo; no se publican versiones cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Z3NN001/Gemma-video-classifier-1-MLX-fp16
- Versión PyTorch bf16: https://huggingface.co/Z3NN001/Gemma-video-classifier-1-pytorch-bf16
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Modelo de comparación LiquidAI d1-2B: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
