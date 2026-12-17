# Z3NN001/Gemma-video-classifier-1-pytorch-bf16

## Resumen

Gemma-video-classifier-1-pytorch-bf16 es un clasificador de acciones en video de 304,5 millones de parámetros desarrollado por Z3NN001 (zen-ai), construido a partir de google/embeddinggemma-2. No es un modelo generativo: recibe un clip de video o una imagen y devuelve una de 735 acciones humanas (combinación de UCF101 y Kinetics-700) junto con una descripción corta en inglés y una probabilidad calibrada. Para ello conserva el codificador visual y el tronco de texto de EmbeddingGemma 2, elimina el codificador de audio (304 M) y la tabla de vocabulario de texto (134 M), y añade una cabeza lineal entrenada de 735 × 768 sobre el embedding del clip.

El modelo está pensado para responder a la pregunta "¿qué acción está ocurriendo?" con baja latencia, no para responder preguntas arbitrarias sobre el video. Su relevancia práctica radica en que ofrece un clasificador de acciones compacto, calibrado (ECE de 0,036 tras temperature scaling) y ejecutable en GPU de consumo o Apple Silicon, con un rendimiento competitivo frente a modelos de decisión generales mucho más grandes en su conjunto cerrado de 735 acciones. Se distribuye en PyTorch con pesos bfloat16, con una variante MLX fp16 publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EmbeddingGemma 2 (codificador visual + tronco de texto) con cabeza lineal de clasificación (735 × 768) |
| Parametros totales | 304.545.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de 4 fotogramas, 70 tokens de visión por fotograma) |
| Tipos de cuantizacion | bfloat16 (PyTorch); fp16 en la variante MLX; el autor indica que 8/4 bits no acelera porque el codificador visual es compute-bound |
| Idiomas soportados | no disponible (las etiquetas y descripciones están en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch, bfloat16); variante MLX fp16 en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-2 y reutiliza su codificador visual y su tronco de texto, descartando el codificador de audio (304 M de parámetros) y la tabla de vocabulario de texto (134 M), ya que un video solo necesita 5 tokens especiales. Sobre el embedding del clip de 768 dimensiones se entrena una cabeza lineal de 735 × 768 que mapea a las 735 acciones de UCF101 + Kinetics-700. Las probabilidades se calibran mediante temperature scaling ajustado con clips de entrenamiento y medido sobre clips de test.

El entrenamiento de la cabeza se realizó inicialmente sobre un conjunto retenido y después se reentrenó con todos los clips disponibles (47.286 clips, train + test), por lo que la versión publicada ha visto los clips de test. El autor reporta además un modo zero-shot sin cabeza entrenada, basado únicamente en la descripción textual de las etiquetas, que alcanza 78,7 % en UCF101 y 48,2 % en Kinetics-700. La inferencia usa 4 fotogramas por clip con 70 tokens de visión por fotograma.

## Capacidades

- Clasificación de acciones en video entre 735 clases (UCF101 + Kinetics-700) con probabilidad calibrada.
- Clasificación de imágenes individuales (pipeline image-classification en las etiquetas del repositorio).
- Extracción del embedding de clip de 768 dimensiones (`vectores`).
- Descripción corta en inglés de la acción detectada.
- Cabeza principal de 735 acciones más dos cabezas zero-shot pequeñas heredadas de la aplicación original: `actividades` (12 etiquetas) y `emociones` (7 etiquetas).
- Preguntas sí/no sobre frases de acción (`noul`), marcadas como experimentales y calibradas solo sobre frases de acción.
- No genera texto libre ni lee preguntas arbitrarias: compara el clip con etiquetas y elige la más cercana.
- No soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Moderación y etiquetado automático de video: clasificar clips subidos por usuarios en una de 735 acciones para indexación, filtrado o revisión posterior, con la ventaja de que las probabilidades están calibradas (ECE 0,036) y permiten fijar umbrales de confianza razonables.
- Búsqueda y recuperación de video: usar el embedding de 768 dimensiones (`vectores`) para indexar clips y recuperar por similitud, o clasificar directamente contra el conjunto de 735 acciones.
- Analítica de contenido deportivo y de ejercicio: reconocimiento de acciones como natación, ciclismo o deportes de raqueta; el autor advierte que acciones casi idénticas (braza frente a crol, cricket bowling frente a batting) se confunden a menudo, por lo que conviene validar en el dominio concreto.
- Procesamiento en dispositivos Apple Silicon: la variante MLX fp16 procesa un clip en torno a 0,30 s en un Mac M4 (end-to-end, incluyendo decodificación de video), lo que permite clasificación local sin GPU dedicada.
- Pipelines de visión por computador en servidor: integración en PyTorch sobre CUDA o CPU con bfloat16; el codificador visual consume aproximadamente el 90 % del tiempo y es compute-bound, por lo que el rendimiento escala con GPU y no con cuantización.
- Clasificación con opciones restringidas: en la variante MLX se pueden pasar opciones propias (2 a 10) y preguntas sí/no; con 10 opciones y distractores aleatorios el modelo alcanza 94,2 % de precisión con ECE 0,003, útil para decidir entre un conjunto cerrado de acciones de un dominio concreto.
- Filtrado previo en pipelines de video: descartar o etiquetar clips antes de pasarlos a un modelo generativo más costoso, aprovechando su coste de 0,3 B de parámetros.

## Benchmarks y rendimiento

Resultados sobre clips no vistos durante el entrenamiento (4 fotogramas por clip, 70 tokens de visión por fotograma):

| Conjunto de test | Top-1 | Top-5 | Clases con accuracy ≥ 80 % |
|---|---|---|---|
| UCF101, split 1 (3.783 clips, 101 acciones) | 92,2 % | 98,7 % | 87 / 101 |
| Kinetics-700 val, 40 % fijo (13.748 clips, 700 acciones) | 60,0 % | 83,2 % | 196 / 700 |

Ambos usan la misma cabeza de 735 acciones. El autor advierte que la cabeza publicada se reentrenó después con todos los clips (train + test, 47.286 clips), por lo que esas cifras provienen de la ejecución retenida y no de la versión final.

Modo zero-shot (sin cabeza entrenada, solo descripción textual de etiquetas): UCF101 78,7 %, Kinetics-700 48,2 %.

Calibración (ECE, 0 = perfecto; ajustada en entrenamiento, medida en test):

| Pregunta | Accuracy | ECE |
|---|---|---|
| Una de las 735 acciones | 66,9 % (UCF101 + Kinetics test juntos) | 0,036 (0,228 antes de calibrar) |
| Opciones propias, 2–10, distractores aleatorios | 94,2 % | 0,003 |
| Opciones propias, 10, con 5 distractores muy similares | 63 % (muestra de 100 clips) | 0,13 |
| Sí/no sobre frase de acción (experimental) | 79 % balanceado | 0,030 |

Comparación con LiquidAI d1-2B (MLX 8 bits), muestra de 100 clips de test (50 UCF101 + 50 Kinetics), misma pregunta para ambos: elegir una de 10 opciones (la acción verdadera + 5 similares + 4 aleatorias):

| Modelo | Accuracy | Tiempo por clip (Mac M4) | Tamano |
|---|---|---|---|
| Este modelo, cabeza entrenada restringida a las 10 opciones | 87 % | ~0,37 s | 0,3 B |
| Este modelo, zero-shot (solo texto de opciones) | 63 % | ~0,37 s | 0,3 B |
| LiquidAI d1-2B, zero-shot | 79 % | ~1,6 s (mediana; hasta 3,7 s en clips de 10 s) | 1,9 B |

El autor señala que d1 es un modelo de decisión general y es mucho mejor en acciones no incluidas en el entrenamiento de este modelo, mientras que este es mejor y unas 4 veces más rápido en sus 735 acciones. La muestra de 100 clips es pequeña y debe tratarse como cifra aproximada.

Velocidad (4 fotogramas, 70 tokens, Mac M4, extremo a extremo incluyendo decodificación de video): MLX ~0,30 s por clip, PyTorch-MPS ~0,47 s. Reducir tokens por fotograma acelera pero empeora la precisión (Kinetics, PyTorch: 50 tokens 377 ms y −2,5 puntos; 35 tokens 290 ms y −6,8 puntos; por debajo de 70 es no oficial).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 304,5 M de parámetros en bfloat16 el peso ocupa aproximadamente 0,6 GB, más las activaciones del codificador visual.
- GPU recomendadas: no disponible; el modelo funciona en CUDA, Apple MPS y CPU.
- Cabe en GPU de consumo: sí, por tamaño de pesos; el autor no publica cifras de VRAM ni modelos concretos de GPU.
- Opciones de despliegue: PyTorch con transformers >= 5.23 (con `embedding_gemma2`), script `decision_gemma.py` incluido en el repositorio; variante MLX fp16 para Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~0,30 s por clip en MLX y ~0,47 s en PyTorch-MPS sobre Mac M4, extremo a extremo con 4 fotogramas y 70 tokens. El codificador visual supone ~90 % del tiempo y es compute-bound, por lo que la cuantización 8/4 bits no acelera (no publicada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-video-classifier-1 (este modelo) | 304,5 M | 4 fotogramas, 70 tokens por fotograma | UCF101 92,2 % top-1; Kinetics-700 60,0 % top-1; 87 % en 10 opciones con cabeza restringida | apache-2.0 | Hugging Face (PyTorch bf16 y MLX fp16) |
| LiquidAI d1-2B | 1,9 B | no disponible | 79 % en 10 opciones zero-shot; mejor en acciones no entrenadas | no disponible en la informacion | no disponible en la informacion |
| google/embeddinggemma-2 (modelo base) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |

La comparación con d1-2B procede de una muestra de 100 clips y el propio autor la califica de aproximada.

## Limitaciones y advertencias

- Una sola acción principal: todo el clip se reduce a un vector dominado por la acción principal; no enumera todo lo que aparece en la escena ni cuenta o localiza objetos.
- No debe usarse para preguntas sobre objetos o animales aislados: las preguntas sí/no (`noul`) están calibradas solo sobre frases de acción; en pruebas con 3 clips, "a cow" en un clip de ordeño dio 0,14 y "a dog" en un clip de paseo de perro dio 0,15, con el ranking correcto pero probabilidades demasiado bajas. `noul` es experimental.
- Acciones casi idénticas se confunden con frecuencia (braza frente a crol, krumping frente a breakdancing, cricket bowling frente a batting); las preguntas sí/no entre una acción y su hermana más cercana aciertan solo ~57 %.
- Solo 4 fotogramas: se pierden acciones que dependen del sonido o de gestos pequeños (estornudar, toser, chasquear los dedos, "estar emocionado", mirar fijamente).
- Las etiquetas están en inglés y provienen de los nombres de clase de los datasets (por ejemplo, `riding or walking with horse`).
- No es un modelo de decisión general: no lee preguntas; compara el clip con etiquetas y elige la más cercana.
- La cabeza publicada se reentrenó con train + test (47.286 clips), por lo que las métricas reportadas corresponden a la ejecución retenida y no a la versión final.
- Licencia apache-2.0: permite uso comercial, pero el modelo base google/embeddinggemma-2 puede tener condiciones propias que conviene revisar.
- Requiere transformers >= 5.23 con soporte de `embedding_gemma2`; las opciones personalizadas y las preguntas sí/no solo están implementadas en la variante MLX.

## Enlaces

- Repositorio Hugging Face (PyTorch bf16): https://huggingface.co/Z3NN001/Gemma-video-classifier-1-pytorch-bf16
- Variante MLX fp16: https://huggingface.co/Z3NN001/Gemma-video-classifier-1-MLX-fp16
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Perfil del autor: https://huggingface.co/Z3NN001
