# Xylolabs/gemma-4-E4B-NVFP4

## Resumen

Gemma-4-E4B-NVFP4 es una versión cuantizada en formato NVFP4 del modelo google/gemma-4-E4B, publicada por Xylolabs. Se trata de un checkpoint multimodal any-to-any (entrada de texto, imagen y audio, salida de texto) de la familia Gemma 4 de Google DeepMind, cuantizado a 4 bits en coma flotante (NVFP4) mediante modelopt para reducir el tamaño de pesos y acelerar la inferencia en GPU NVIDIA.

El modelo base E4B pertenece a la gama de modelos pequeños de Gemma 4, con 4,5B parámetros efectivos (8B contando embeddings), 42 capas, ventana de atención deslizante de 512 tokens y una longitud de contexto de 128K tokens. La cuantización NVFP4 reduce el tamaño del repositorio a 11,3 GB, lo que permite desplegarlo en GPUs de gama alta con menos memoria que la versión BF16.

Su relevancia radica en que combina soporte multimodal nativo (texto, imagen y audio), ventana de contexto de 128K, modo de razonamiento configurable y soporte de function calling, todo bajo licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención de ventana deslizante local intercalada con atención global (última capa siempre global), RoPE proporcional (p-RoPE) y claves/valores unificados en capas globales |
| Parametros totales | 4,5B efectivos (8B con embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens (modelo base); el comando de ejemplo de vLLM usa 32768 |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4) |
| Idiomas soportados | Más de 140 idiomas (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B emplea un transformer híbrido que intercala capas de atención de ventana deslizante local (512 tokens) con capas de atención global, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y RoPE proporcional (p-RoPE) para optimizar el consumo de memoria en contextos largos. El modelo tiene 42 capas y un vocabulario de 262K tokens.

La versión cuantizada aplica cuantización NVFP4 mediante modelopt de NVIDIA, con dos modos documentados: W4A16 (pesos a 4 bits, activaciones a 16 bits) y W4A4 (pesos y activaciones a 4 bits). No se dispone de información detallada sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. La model card del modelo base menciona que la familia Gemma 4 está diseñada con modos de razonamiento configurables, soporte nativo de system prompt y mejoras en capacidades de código y agentes.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables.
- Procesamiento multimodal: texto, imagen (con soporte de relación de aspecto y resolución variable), vídeo y audio (audio nativo en E2B, E4B y 12B).
- Generación de código y matemáticas.
- Soporte de function calling y tool calling nativo.
- Capacidades agénticas y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidad any-to-any: entrada de texto, imagen y audio con salida de texto.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 128K tokens, manteniendo el hilo de la conversación y consultando historiales extensos sin perder información relevante.
- Generación de código en producción: soporta function calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias, con la ventaja de un tamaño reducido que permite desplegarlo en GPUs de gama alta.
- Asistentes multimodales en dispositivos: al procesar texto, imagen y audio, el modelo puede servir como asistente local en portátiles o estaciones de trabajo con GPU, respondiendo a consultas sobre imágenes o transcripciones de audio.
- Análisis de documentos extensos: con 128K tokens de contexto, puede resumir, extraer información o responder preguntas sobre informes, contratos o documentación técnica de gran extensión.
- Agentes autónomos de múltiples pasos: el soporte de tool calling y razonamiento multi-paso permite construir agentes que planifiquen, ejecuten herramientas y verifiquen resultados en flujos de automatización.
- Traducción y procesamiento multilingüe: con soporte de más de 140 idiomas, puede usarse para traducción automática, moderación de contenido multilingüe o generación de respuestas en el idioma del usuario.
- Despliegue en entornos con memoria limitada: la cuantización NVFP4 reduce el tamaño a 11,3 GB, lo que permite ejecutar el modelo en GPUs con menos VRAM que la versión BF16, manteniendo una fidelidad razonable (KL media de 0,032 en W4A16).

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización medidas en una GPU NVIDIA H200 con BF16 google/gemma-4-E4B como referencia, sobre 159 fragmentos de 512 tokens en WikiText-2, chat en inglés y prosa reservada:

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 11,24 GB | 0,03645 | 0,03120 | 0,02899 | 0,03221 | 92,03% |
| Xylolabs NVFP4 (W4A4) | 11,24 GB | 0,16598 | 0,14724 | 0,14442 | 0,15254 | 83,08% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 11,3 GB en NVFP4; se recomienda al menos 16 GB de VRAM para el modelo y overhead de inferencia, y 24 GB o más para contextos largos.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de precisión), A100, H100; GPUs consumer de gama alta como RTX 4090 (24 GB) pueden alojar el modelo, aunque el soporte de NVFP4 depende de la arquitectura (Blackwell y posteriores tienen soporte nativo; en otras arquitecturas puede requerir emulación).
- Cabe en GPU consumer: sí, en GPUs con 24 GB o más de VRAM, sujeto al soporte de NVFP4 por parte del hardware y del runtime.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando documentado en la model card: `vllm serve Xylolabs/gemma-4-E4B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`). No se documentan opciones para llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-NVFP4 | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio, vídeo | Apache 2.0 | safetensors NVFP4 |
| google/gemma-4-E4B (BF16) | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio, vídeo | Apache 2.0 | safetensors BF16 |
| google/gemma-4-E2B | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio, vídeo | Apache 2.0 | safetensors |
| google/gemma-4-12B Unified | 11,95B | 256K | Texto, imagen, audio, vídeo | Apache 2.0 | safetensors |

La principal diferencia frente al modelo base BF16 es el tamaño reducido (11,3 GB frente al checkpoint original) y la aceleración en hardware NVIDIA compatible con NVFP4, a costa de una ligera pérdida de fidelidad (KL media de 0,032 en W4A16). Frente a E2B, E4B ofrece más capacidad a cambio de mayor tamaño; frente a 12B Unified, E4B es más pequeño y con menor contexto (128K frente a 256K).

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de precisión respecto al modelo BF16: la KL media es de 0,032 en W4A16 y de 0,153 en W4A4, con un Top-1 de 92,03% y 83,08% respectivamente.
- El modo W4A4 degrada notablemente más la fidelidad que W4A16; se recomienda W4A16 para tareas sensibles a la precisión.
- El soporte de NVFP4 depende del hardware y del runtime; en GPUs sin soporte nativo puede requerir emulación o no estar disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de sesgo o robustez en la información disponible.
- La model card no detalla la composición del dataset de entrenamiento ni posibles sesgos conocidos del modelo base.
- El modelo está pensado para despliegue con vLLM y modelopt_fp4; otras herramientas de inferencia pueden no soportar este formato de cuantización.
- Aunque la licencia es Apache 2.0, conviene revisar los términos de la licencia de Gemma 4 de Google para confirmar compatibilidad en usos comerciales específicos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Google DeepMind Gemma: https://deepmind.google/models/gemma/
