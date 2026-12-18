# Z3NN001/Gemma-video-classifier-1-mlx-vlm

## Resumen

Gemma-video-classifier-1-mlx-vlm es un clasificador de vídeo derivado de google/embeddinggemma-2, publicado por el autor Z3NN001 (zen-ai) en formato MLX. No es un modelo generativo: se trata de un encoder bidireccional con una cabeza de clasificación lineal entrenada sobre 735 acciones, con probabilidades calibradas, que responde a preguntas tipadas sobre un vídeo (elección entre opciones, verdadero/falso, clasificación top-k). El checkpoint empaqueta los pesos en un único fichero que `mlx_vlm.load()` puede abrir.

Su relevancia es práctica: ofrece una alternativa ligera (≈440 millones de parámetros, repo de 0,9 GB) para reconocimiento de acciones y clasificación de vídeo en Apple Silicon mediante MLX, con resultados publicados por el autor de 92,2 % top-1 en UCF101 y 60,0 % top-1 en Kinetics-700 sobre clips no usados en entrenamiento. La licencia Apache 2.0, heredada del modelo base, facilita su uso comercial.

La principal advertencia es de disponibilidad: el modelo requiere una implementación `gemma_video_classifier` de mlx-vlm que está propuesta pero no incluida en ninguna release, por lo que hoy solo es utilizable a través de la variante MLX que incluye su propio código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional (derivado de google/embeddinggemma-2) con cabeza de clasificación lineal |
| Parametros totales | 439.890.167 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo se distribuye en safetensors/MLX; existe una variante MLX fp16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx; repo de 0,9 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional con cabeza de clasificación, construido sobre EmbeddingGemma 2 de Google. No genera texto en ningún caso: produce puntuaciones y probabilidades sobre categorías o preguntas cerradas. La cabeza lineal se entrenó sobre 735 acciones y las probabilidades resultantes están calibradas, de modo que una confianza declarada del 85 % con cinco opciones se corresponde con un acierto real del 84 % según el autor.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO o técnicas de aumento de datos) no están disponibles en la información proporcionada. La innovación destacable es la interfaz de "decision API" de mlx-vlm, que permite formular preguntas tipadas sobre el vídeo (por ejemplo, elección entre opciones escritas o preguntas booleanas con instrucciones) además de la clasificación top-k sobre las 735 acciones entrenadas.

## Capacidades

- Clasificación de vídeo en 735 acciones entrenadas mediante `model.classify(..., top_k=5)`.
- Preguntas de elección múltiple sobre el contenido del vídeo: se pasa una lista de criterios escritos y el modelo devuelve la opción ganadora con probabilidad.
- Preguntas booleanas con instrucciones en lenguaje natural (por ejemplo, "a person riding a horse").
- Probabilidades calibradas, aptas para umbrales de confianza en producción.
- Procesamiento de vídeo mediante la librería MLX y mlx-vlm.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso, al no ser un modelo generativo.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Moderación y etiquetado automático de vídeo subido por usuarios: clasificación top-k sobre las 735 acciones para asignar categorías y detectar contenido fuera de política antes de publicación.
- Búsqueda y organización de archivos de vídeo: indexar clips por acción detectada y permitir consultas booleanas del tipo "¿aparece una persona montando a caballo?" sobre la biblioteca.
- Análisis deportivo amateur: elegir entre opciones escritas ("un deporte", "tocar música", "cocinar") para etiquetar clips cortos en aplicaciones de entrenamiento o análisis de técnica.
- Control de calidad en líneas de producción grabadas: preguntas booleanas con instrucciones para verificar si se ejecuta un paso concreto del proceso en el vídeo.
- Filtrado previo en pipelines de datos para entrenamiento de modelos de vídeo: descartar o agrupar clips por acción antes de un etiquetado más costoso.
- Clasificación en local sobre Apple Silicon: al ejecutarse con MLX y ocupar 0,9 GB de repo, es viable en un Mac para prototipado y procesado por lotes sin depender de la nube.
- Anotación asistida en investigación: preetiquetar clips de UCF101 o Kinetics-700 con top-k y revisar manualmente solo los casos de baja confianza.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre clips no usados en entrenamiento:

| Prueba | Resultado |
|---|---|
| UCF101 (101 acciones), top-1 | 92,2 % |
| Kinetics-700 (700 acciones), top-1 | 60,0 % |
| Elección entre 5 opciones escritas | 94 % |
| Calibración: cuando declara 85 % con 5 opciones, acierta | 84 % de las veces |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,9 GB y los pesos suman 439.890.167 parámetros, por lo que la inferencia cabe holgadamente en memoria unificada de un Mac moderno.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (series M); no hay datos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no hay información sobre GPUs de consumo NVIDIA.
- Opciones de despliegue: mlx-vlm (requiere la implementación `gemma_video_classifier`, aún no publicada en release); la variante MLX fp16 incluye su propio código y es la vía utilizable hoy. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base es google/embeddinggemma-2, pero no se han publicado métricas que permitan una comparación cuantitativa con otros clasificadores de vídeo.

## Limitaciones y advertencias

- El modelo no genera texto: solo clasifica o elige entre opciones proporcionadas; la respuesta correcta debe estar entre las opciones y siempre gana una de ellas.
- Requiere una implementación de mlx-vlm (`gemma_video_classifier`) propuesta pero no incluida en ninguna release; hoy solo funciona con la variante MLX que trae su propio código.
- Riesgo de alucinación en el sentido de asignar una acción incorrecta con alta confianza cuando el vídeo queda fuera de las 735 acciones entrenadas; la calibración reportada se refiere a elección entre 5 opciones.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el autor pide explícitamente no usarlo para identificar o monitorizar personas.
- Es un derivado independiente no hecho ni respaldado por Google; Gemma es marca registrada de Google LLC.
- El modelo se publicó con 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de robustez en producción.
- El tamaño del repo (0,9 GB) y el formato MLX limitan su portabilidad fuera del ecosistema Apple.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Z3NN001/Gemma-video-classifier-1-mlx-vlm
- Variante MLX fp16 con código propio: https://huggingface.co/Z3NN001/Gemma-video-classifier-1-MLX-fp16
- Modelo base: https://huggingface.co/google/embeddinggemma-2
