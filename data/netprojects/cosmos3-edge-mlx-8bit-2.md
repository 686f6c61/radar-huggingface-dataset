# netprojects/Cosmos3-Edge-MLX-8bit

## Resumen

Cosmos3-Edge-MLX-8bit es una conversión a MLX del componente razonador (vision-language) del modelo Cosmos3-Edge de NVIDIA, publicada por NetProjects (Internet Projects Ltd) para su ejecución nativa en Apple Silicon. El modelo original es un sistema multimodal que acepta texto, imágenes y vídeo y responde en texto, con un modo de razonamiento opcional (etiquetas think) activado por defecto. Esta conversión cuantiza el modelo de lenguaje a 8 bits (afín, grupo 64) y mantiene la torre de visión SigLIP2 y el proyector en bf16, reduciendo el peso del repositorio a 3,1 GB frente a los 4,9 GB de la versión bf16.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo vision-language de NVIDIA en hardware de consumo Apple (MacBook Pro con chip M5 Max) con una paridad de siguiente token del 98,4% respecto a la implementación de referencia en transformers; por otro, documenta con detalle el proceso de conversión, verificación de paridad y evaluación, algo poco habitual en ports comunitarios. El modelo cuenta con 2.435.616.496 parámetros totales y una ventana de contexto que, según las pruebas del autor, se ha validado hasta 16K tokens con resultados equivalentes a los del código original.

No debe confundirse con el generador de vídeo del mismo checkpoint: este build incluye únicamente el razonador, no los tensores del generador de vídeo, que se publican por separado (Cosmos3-Edge-Omni-MLX-8bit y bf16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder multimodal (LLM de 28 capas + torre de visión SigLIP2) |
| Parametros totales | 2.435.616.496 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Validado hasta 16K tokens en pruebas de aguja; máximo oficial no disponible |
| Tipos de cuantizacion | 8 bits afín grupo 64 (LLM); bf16 (torre de visión y proyector); también existe build de 6 bits |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Tamano del repositorio | 3,1 GB |
| Modelo base | nvidia/Cosmos3-Edge (revision 344d602) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo de lenguaje es un decoder de 28 capas con dimensión oculta 2048, 16 cabezas de consulta y 8 cabezas clave-valor (GQA), MLP con activación ReLU² y vocabulario de 131.072 tokens. Utiliza RoPE 3D intercalado (M-RoPE) con secciones 24/20/20 y theta 1e8, siguiendo la implementación de NVIDIA. La torre de visión es de estilo SigLIP2 con 27 capas y parches de 16 píxeles a resolución nativa; la rejilla de posiciones aprendida de 16×16 se redimensiona por imagen o fotograma con el mismo filtro bilineal antialias que el original, y la atención permanece dentro de cada imagen o fotograma. Un merger de parches 2×2 proyecta las características visuales al espacio del modelo de lenguaje.

Para vídeo, los fotogramas se codifican uno a uno con las marcas de tiempo de NVIDIA entre ellos, y las posiciones siguen la función `get_rope_index` original. El preprocesamiento de entrada utiliza el procesador propio de NVIDIA desde transformers 5.22.2 o superior, de modo que el redimensionado de imágenes, el muestreo de fotogramas y las marcas de tiempo coinciden con el modelo original; los vídeos se decodifican con PyAV. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto a partir de entradas de texto, imagen o vídeo (image-text-to-text).
- Razonamiento multimodal con modo de pensamiento opcional (etiquetas think), activado por defecto como en la plantilla de chat de NVIDIA.
- Comprensión de imágenes a resolución nativa gracias a la torre SigLIP2 con rejilla de posiciones redimensionable.
- Comprensión de vídeo con muestreo de fotogramas configurable (por ejemplo, `--fps 4`) y marcas de tiempo entre fotogramas.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) con partes de texto, `image_url` y `video_url`, y streaming.
- El texto de razonamiento se devuelve en el campo `reasoning_content` del servidor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modo de pensamiento sugiere capacidad de razonamiento, pero no se detalla.

## Casos de uso

- Descripción y análisis de imágenes en local: el modelo puede recibir una fotografía y generar una descripción de la escena mediante el comando `generate --image`, adecuado para prototipos en Mac sin depender de la nube.
- Análisis de vídeo con muestreo de fotogramas: con `--video clip.mp4 --fps 4` y una pregunta como "¿Qué ocurre?", el modelo resume eventos temporales, útil para revisiones rápidas de material audiovisual.
- Asistente visual conversacional: el servidor compatible con OpenAI permite integrar el modelo en aplicaciones de chat multi-turno que envían imágenes o vídeos como partes del mensaje, con streaming de respuestas.
- Evaluación de modelos vision-language en Apple Silicon: investigadores pueden usar los scripts `parity.py` y `bench.py` para comparar la paridad y el rendimiento frente a la implementación de referencia en transformers.
- Razonamiento visual con traza de pensamiento: al devolver `reasoning_content`, el modelo es adecuado para aplicaciones que necesitan auditar el razonamiento intermedio, como sistemas de preguntas y respuestas sobre documentos visuales.
- Procesamiento por lotes de contenido visual en un Mac de sobremesa: con un pico de memoria de 5,5 GB para prompts de 16K tokens, se pueden ejecutar flujos de clasificación o descripción de imágenes por lotes en hardware de consumo.
- Desarrollo y depuración de pipelines multimodales: la coincidencia del preprocesamiento con el procesador de NVIDIA permite usar este build como banco de pruebas local antes de desplegar en infraestructura con GPU.

## Benchmarks y rendimiento

| Build | Tamano | Mismo siguiente token que la referencia de NVIDIA | RealWorldQA (765) | CV-Bench (25% de muestra) |
|---|---|---|---|---|
| Cosmos3-Edge-MLX-8bit (recomendado) | 3,1 GB | 98,4% | 69,2 | 87,0 |
| Cosmos3-Edge-MLX-6bit | 2,6 GB | 97,7% | 68,6 | 87,3 |
| bf16 (pesos originales, mismo código) | 4,9 GB | 98,7% | 68,9 | 87,2 |
| Puntuaciones publicadas por NVIDIA | — | — | 70,5 | 85,3 (conjunto completo) |

Las mediciones se realizaron en un MacBook Pro M5 Max (128 GB) el 7 de noviembre de 2026. La columna "mismo siguiente token" compara cada build con el modelo de NVIDIA tal como se implementa en transformers 5.22.2 (bf16, CPU) sobre 19 prompts (texto, una y varias imágenes, vídeo), con 48 tokens forzados por teacher forcing; la KL media sobre los 64 tokens más probables es de 0,002 (8 bits) y 0,007 (6 bits). Los benchmarks se ejecutaron con pensamiento desactivado, decodificación greedy y puntuación de respuesta exacta; CV-Bench usa cada cuarto elemento de cada fuente. El autor advierte que los ajustes de evaluación de NVIDIA no están publicados, por lo que las puntuaciones muestran que el port se comporta como el modelo, no que reproduzcan la configuración de NVIDIA.

## Requisitos de hardware

- VRAM (memoria unificada en Apple Silicon): pico de 5,5 GB con un prompt de 16K tokens y 7,3 GB con uno de 32K tokens, usando el build de 8 bits.
- El repositorio ocupa 3,1 GB en disco; el build de 6 bits ocupa 2,6 GB y el bf16, 4,9 GB.
- Hardware objetivo: Apple Silicon con MLX; las mediciones se hicieron en un MacBook Pro M5 Max con 128 GB de memoria unificada.
- Límites de memoria configurables: `COSMOS_MEMORY_LIMIT_GB` (por defecto 24) y `COSMOS_CACHE_LIMIT_GB` (por defecto 2, la caché de buffers MLX se vacía tras cada petición).
- Opciones de despliegue: el paquete `cosmos3_edge_mlx` incluye un CLI de generación y un servidor compatible con OpenAI (`/v1/chat/completions`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con pesos MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RealWorldQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Edge-MLX-8bit | 2.435.616.496 | Validado hasta 16K | 69,2 | OpenMDW-1.1 | Hugging Face (MLX) |
| Cosmos3-Edge-MLX-6bit | 2.435.616.496 | Validado hasta 16K | 68,6 | OpenMDW-1.1 | Hugging Face (MLX) |
| Cosmos3-Edge bf16 (original) | 2.435.616.496 | Validado hasta 16K | 68,9 | OpenMDW-1.1 | Hugging Face (transformers) |
| nvidia/Cosmos3-Edge | 2.435.616.496 | No disponible | 70,5 (publicado) | OpenMDW-1.1 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Este build contiene únicamente el razonador; los tensores del generador de vídeo del checkpoint original no están incluidos.
- No es un modelo oficial de NVIDIA: la conversión la publica NetProjects y no está afiliada a NVIDIA.
- Los ajustes de evaluación de NVIDIA no están publicados, por lo que las puntuaciones del port no son directamente comparables con las oficiales.
- El modo de pensamiento está activado por defecto; en producción puede aumentar la latencia y el consumo de tokens si no se desactiva con `--no-think` o `enable_thinking: false`.
- Riesgo de alucinación: no cuantificado en la información disponible, aunque es inherente a los modelos generativos multimodales.
- Sesgos conocidos: no documentados en la información proporcionada; el repositorio incluye los documentos `BIAS.md`, `EXPLAINABILITY.md`, `PRIVACY.md` y `SAFETY.md` de NVIDIA sin modificar.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- Restricciones de licencia: OpenMDW-1.1; deben revisarse los términos antes de uso comercial.
- Dependencia de Apple Silicon y MLX: no ejecutable en GPU NVIDIA ni en entornos CUDA sin reconversión.
- El contexto máximo oficial no está documentado; las pruebas de aguja solo validan hasta 16K tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Cosmos3-Edge-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Repositorio de código: https://github.com/internet-projects/cosmos3-edge-mlx
- Build de 6 bits: https://huggingface.co/netprojects/Cosmos3-Edge-MLX-6bit
- Generador de vídeo (8 bits): https://huggingface.co/netprojects/Cosmos3-Edge-Omni-MLX-8bit
- Generador de vídeo (bf16): https://huggingface.co/netprojects/Cosmos3-Edge-Omni-MLX-bf16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
