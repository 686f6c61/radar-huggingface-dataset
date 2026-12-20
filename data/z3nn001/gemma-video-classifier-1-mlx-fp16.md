# Z3NN001/Gemma-video-classifier-1-MLX-fp16

## Resumen

Gemma-video-classifier-1-MLX-fp16 es un modelo de clasificación de vídeo y reconocimiento de acciones desarrollado por Z3NN001 (zen-ai), construido mediante fine-tuning de Google EmbeddingGemma 2. Con 304,5 millones de parámetros, está diseñado para ejecutarse íntegramente en Apple Silicon mediante el framework MLX, sin necesidad de conexión a internet ni de APIs externas.

El modelo reconoce 735 acciones humanas en clips cortos (deportes, música, baile, cocina, manualidades, tareas del hogar, animales y actividades cotidianas) y devuelve la acción, una descripción breve en inglés y una puntuación de confianza calibrada. Además, ofrece búsqueda semántica de vídeos por texto en inglés y español, búsqueda de momentos concretos dentro de un vídeo, detección de texto en pantalla, búsqueda de vídeos similares, clasificación con etiquetas personalizadas a partir de pocos ejemplos y lectura de expresiones faciales.

Su relevancia actual radica en que permite comprensión de vídeo privada y local en dispositivos Apple, con un tamaño de repositorio de 1,0 GB y un rendimiento medido de 92,2 % top-1 en UCF101 y 60,0 % top-1 en Kinetics-700, lo que lo hace adecuado para aplicaciones de escritorio y móviles que no pueden enviar vídeo a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EmbeddingGemma 2 (backbone de embeddings) con cabeza de clasificación; framework MLX |
| Parametros totales | 304.545.304 (304,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (variante MLX); existen variantes Core ML y PyTorch bf16 |
| Idiomas soportados | No disponibles como idiomas de generación; la búsqueda por texto admite inglés y español |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX fp16); también disponible en Core ML y PyTorch bf16 |

## Arquitectura y entrenamiento

El modelo parte de Google EmbeddingGemma 2 como backbone y añade una cabeza de clasificación para tareas de vídeo, con un total de 304,5 millones de parámetros. Está empaquetado en formato MLX fp16 para ejecutarse en GPU de Apple Silicon, y el autor distribuye versiones equivalentes en Core ML (para Apple Neural Engine) y en PyTorch bf16 (para GPU NVIDIA, MPS o CPU).

El ajuste fino se realizó sobre conjuntos de datos de reconocimiento de acciones como UCF101 y Kinetics-700, según las etiquetas del repositorio. El autor indica que las probabilidades están calibradas: el error de calibración baja de 0,228 a 0,036 tras la calibración. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de 735 acciones humanas en clips cortos, con acción, descripción breve en inglés y confianza calibrada.
- Búsqueda de vídeos por texto en inglés y español (94 % de coincidencia en el top 10 sobre 17.531 vídeos).
- Búsqueda de momentos concretos dentro de un vídeo (13 de 13 aciertos en un vídeo de 1 minuto con 10 escenas).
- Detección de texto en pantalla (títulos, carteles, subtítulos) a partir de las palabras del texto.
- Búsqueda de vídeos similares a partir de un clip de referencia.
- Clasificación con etiquetas personalizadas aprendidas a partir de 5 vídeos de ejemplo por etiqueta, sin entrenamiento con GPU (93 % con 5 etiquetas, 85 % con 20).
- Respuestas sí/no a frases sobre el contenido del vídeo (79 % de acierto).
- Lectura de expresiones faciales en primeros planos, fotograma a fotograma (feliz, triste, enfadado, sorprendido, asustado, asqueado o neutro), a unos 0,1 s por fotograma en un Mac mini M4.
- Funcionamiento también sobre imágenes, con listas de opciones personalizadas (94 % de acierto con 2 a 10 opciones).
- Ejecución completamente local, sin internet ni API.

## Casos de uso

- Organización de bibliotecas de vídeo: etiquetar automáticamente cada clip según la acción que contiene, aprovechando el reconocimiento de 735 acciones y la confianza calibrada para filtrar resultados dudosos.
- Clasificación con categorías propias: mostrar 5 vídeos de ejemplo por categoría y dejar que el modelo archive el resto, útil para archivos corporativos o personales con taxonomías específicas.
- Búsqueda de material audiovisual: localizar clips donde alguien surfea, cocina o toca la guitarra mediante consultas en inglés o español, con 94 % de coincidencia en el top 10 sobre 17.531 vídeos.
- Salto a un momento concreto: encontrar el segundo exacto de un gol, un salto o una caída dentro de un vídeo, con preparación de un vídeo de 15 minutos en 2 min 26 s y búsquedas de unos 8 ms en un Mac mini M4.
- Seguimiento de reacciones: analizar cómo cambia la expresión facial en un primer plano segundo a segundo, adecuado para estudios de usabilidad o análisis de contenido.
- Aplicaciones de deporte y fitness: reaccionar a lo que hace el usuario en tiempo real en aplicaciones de escritorio o móviles con Apple Silicon.
- Comprensión de vídeo privada en dispositivo: integrar el modelo en aplicaciones que no pueden enviar vídeo a la nube por requisitos de privacidad o normativos.
- Búsqueda de texto en pantalla: localizar títulos, carteles o subtítulos dentro de un vídeo a partir de sus palabras (5 de 5 aciertos en un vídeo de 15 minutos).
- Ojos para modelos de solo texto: combinado con un modelo de lenguaje de 1,2B (LFM2.5), permite responder preguntas sobre vídeo con un consumo conjunto de 1,9 GB de memoria.

## Benchmarks y rendimiento

Resultados medidos en clips no vistos durante el entrenamiento:

| Test | Top-1 | Top-5 |
|---|---|---|
| UCF101 (101 acciones) | 92,2 % | 98,7 % |
| Kinetics-700 (700 acciones) | 60,0 % | 83,2 % |

Calibración: el error de calibración baja de 0,228 a 0,036 tras la calibración (0 es perfecto).

Funciones adicionales, también sobre clips no usados como ejemplos:

| Test | Resultado |
|---|---|
| Búsqueda por texto sobre 17.531 vídeos: coincidencia en el top 10 | 94 % |
| Búsqueda por texto sobre 17.531 vídeos: primer resultado correcto | 69 % |
| Etiquetas propias, 5 vídeos de ejemplo por etiqueta, 5 etiquetas | 93 % |
| Etiquetas propias, 5 vídeos de ejemplo por etiqueta, 20 etiquetas | 85 % |
| Vídeos similares: uno de la misma acción en los 5 primeros | 72 % |
| Búsqueda de momento: acierto al primer intento, 13 búsquedas en un vídeo de 1 minuto con 10 escenas | 13 de 13 |
| Búsqueda de títulos en pantalla por sus palabras, en un vídeo de 15 minutos | 5 de 5 |
| Nombrado de cada escena de ese vídeo, entre 20 opciones escritas | 9 de 10 |
| Preguntas sí/no sobre la acción | 79 % |

Imágenes con listas de opciones escritas, sin entrenamiento sobre ellas (unos 300 a 400 imágenes aleatorias por test):

| Test | Opciones | Top-1 |
|---|---|---|
| Objetos (Caltech-101) | 101 | No disponible (dato truncado en la model card) |

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 1,0 GB en fp16; el modelo combinado con un LLM de 1,2B (LFM2.5) consume 1,9 GB de memoria según el autor.
- GPU recomendadas: Apple Silicon (GPU de Mac) para la variante MLX; Apple Neural Engine para la variante Core ML; GPU NVIDIA, MPS o CPU para la variante PyTorch bf16.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon; el autor cita un Mac mini M4 como referencia de rendimiento.
- Opciones de despliegue: MLX (variante fp16), Core ML (variante para Neural Engine) y PyTorch (variante bf16). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: búsqueda sobre 13.748 vídeos indexados en unos 12 ms en un Mac mini M4; búsquedas de momento de unos 8 ms tras preparar un vídeo de 15 minutos en 2 min 26 s; lectura de expresiones faciales a unos 0,1 s por fotograma en un Mac mini M4.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la información proporcionada. El autor distribuye tres variantes del mismo modelo (Core ML, MLX fp16 y PyTorch bf16) orientadas a distintos backends de ejecución:

| Variante | Backend | Plataforma |
|---|---|---|
| Gemma-video-classifier-1-CoreML | Core ML | Apple Neural Engine (Mac), la más rápida |
| Gemma-video-classifier-1-MLX-fp16 | MLX | GPU de Apple (Mac) |
| Gemma-video-classifier-1-pytorch-bf16 | PyTorch | GPU NVIDIA, Apple MPS o CPU |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica como generación de texto libre; el modelo clasifica y devuelve etiquetas, aunque la precisión en Kinetics-700 es del 60,0 % top-1, lo que implica un 40 % de errores en esa tarea.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; la búsqueda por texto admite inglés y español, pero los idiomas soportados oficialmente figuran como no disponibles.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial con atribución y avisos correspondientes.
- Caveats para producción: el modelo está orientado a Apple Silicon (MLX/Core ML); para otros entornos debe usarse la variante PyTorch bf16. La lectura de expresiones faciales solo funciona en primeros planos donde la cara ocupa la mayor parte de la imagen. Las métricas de etiquetas personalizadas dependen del número de etiquetas (93 % con 5 frente a 85 % con 20). Los datos de benchmarks de imágenes con opciones están truncados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Z3NN001/Gemma-video-classifier-1-MLX-fp16
- Variante Core ML: https://huggingface.co/Z3NN001/Gemma-video-classifier-1-CoreML
- Variante PyTorch bf16: https://huggingface.co/Z3NN001/Gemma-video-classifier-1-pytorch-bf16
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Vídeo de referencia citado en la model card: Prince Canuma, "I Built a Free JARVIS That Controls My Entire Mac" (YouTube)
