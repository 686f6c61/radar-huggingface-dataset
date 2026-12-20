# Xylolabs/kanana-2-o-1.3b-MLX-3bit

## Resumen

kanana-2-o-1.3b-MLX-3bit es una cuantización en formato MLX de 3 bits del modelo multimodal kanana-2-o-1.3b de Kakao, realizada por Xylolabs. El modelo original es un sistema omnimodal compacto de unos 1,53B parámetros totales que comprende texto, imagen y audio y responde en texto. Esta variante cuantizada se distribuye como un único repositorio de 0,8 GB con pesos en safetensors en formato MLX, pensada para ejecutarse en Macs con Apple Silicon mediante la librería `mlx-lm >= 0.31.3`.

El modelo base combina un LLM de 1,29B parámetros (kanana-2-1.3b-instruct) con un codificador de visión tiny de 98,7M parámetros y un codificador de audio tiny de 122M parámetros, más proyectores multimodales. Está orientado a coreano e inglés y destaca por su capacidad de comprender texto, imagen y audio en una misma petición, reconocimiento de voz multi-hablante y llamadas a herramientas tanto por texto como por voz.

La relevancia de esta ficha radica en que ofrece una opción de despliegue local de bajo consumo de memoria (menos de 4,5 bits por peso) para un modelo omnimodal. Su compromiso principal es la pérdida de fidelidad frente al modelo BF16 original: la propia model card reporta una divergencia KL de 0,15 en WikiText-2 y una coincidencia top-1 del 79,49%, por lo que es apta para escenarios con restricciones de memoria donde se tolere degradación de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal (LLM transformer + codificador de visión + codificador de audio); el LLM base es kanana-2-1.3b-instruct |
| Parametros totales | ~1,53B en el modelo original (LLM 1,29B + visión 98,7M + proyector visión 6,8M + audio 122M + proyector audio 11M); tamaño exacto de la variante cuantizada no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K+ (según la model card, la cuantización cabe en Macs de 8 GB con contexto de 32K o superior) |
| Tipos de cuantizacion | 3-bit g64 en proyecciones del decodificador de texto; `embed_tokens` y `lm_head` en 8-bit g64; normas en BF16 |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | kanana-open-license (licencia "other", Kanana Open License Agreement) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b es un sistema omnimodal de Kakao construido sobre el LLM kanana-2-1.3b-instruct (1,29B parámetros), al que se añaden un codificador de visión tiny (98,7M parámetros) con un proyector MLP de fusión de parches 2×2 (6,8M) y un codificador de audio tiny (122M parámetros) con un proyector 1-D C-Abstractor (11M). El resultado son unos 1,53B parámetros totales. La model card indica que el modelo entiende texto, imagen y audio y responde en texto, lo que permite combinar modalidades en una sola petición.

Esta variante concreta es una cuantización realizada por Xylolabs mediante MLX. Según la model card, las proyecciones del decodificador de texto usan 3-bit `g64`, las capas `embed_tokens` y `lm_head` permanecen en 8-bit `g64` y las normas se mantienen en BF16. La cuantización se sitúa por debajo de 4,5 bits por peso y se distribuye para `mlx-lm >= 0.31.3`. La model card no detalla el dataset de entrenamiento del modelo base, el número de tokens ni si se empleó RLHF o DPO; esa información no está disponible en los datos proporcionados.

## Capacidades

- Comprensión omnimodal: texto, imagen y audio en una misma petición, con respuesta en texto.
- Reconocimiento de voz (STT) en streaming: transcribe audio mientras llega y emite texto en bloques cortos para subtítulos de baja latencia.
- Traducción en streaming entre coreano e inglés a partir de audio.
- Reconocimiento de voz multi-hablante (ASR): transcripción de conversaciones de hasta 7 hablantes y hasta 20 minutos, con etiquetas de hablante y marcas de tiempo.
- Comprensión de documentos e imágenes.
- Respuesta a preguntas habladas (spoken question answering).
- Llamadas a herramientas (tool calling) tanto desde peticiones escritas como habladas, mediante la interfaz estándar `tools` de OpenAI.
- Conversación general en coreano e inglés.
- Capacidad de razonamiento y generación de texto heredada del LLM base (kanana-2-1.3b-instruct).

## Casos de uso

- Subtitulado y transcripción en directo: la capacidad de STT en streaming permite transcribir audio en bloques cortos con baja latencia, adecuada para subtítulos en tiempo real o actas de reuniones.
- Traducción simultánea coreano-inglés: el modelo traduce audio entre ambos idiomas mientras se emite, útil para interpretación en vivo en entornos con recursos limitados.
- Transcripción de reuniones multi-hablante: el ASR multi-hablante con etiquetas de hablante y marcas de tiempo (hasta 7 hablantes y 20 minutos) permite generar actas estructuradas de reuniones.
- Asistente de documentos con imagen: la comprensión de documentos e imágenes permite responder preguntas sobre capturas, formularios o páginas escaneadas, combinando texto e imagen en una sola petición.
- Automatización por voz con tool calling: al soportar llamadas a herramientas desde peticiones habladas mediante la interfaz `tools` de OpenAI, puede integrarse en flujos de atención al cliente o control de aplicaciones por voz.
- Despliegue local en Mac con memoria limitada: al ocupar 0,84 GB y caber en Macs de Apple Silicon con 8 GB o más y contexto de 32K, es adecuado para prototipos y aplicaciones de escritorio que no pueden depender de la nube.
- Preguntas y respuestas habladas sobre una foto: la combinación de audio e imagen en una misma petición permite responder a una pregunta hablada sobre una imagen, útil en asistentes de accesibilidad.

## Benchmarks y rendimiento

La model card de la cuantización reporta métricas de fidelidad frente al modelo BF16 (que obtiene 6/7 respuestas correctas en la comprobación de respuestas) medidas con `mlx-lm 0.31.3` sobre WikiText-2, chat y texto bilingüe reservado:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% | 6/7 |
| Xylolabs MLX 6-bit | 1,27 GB | 0,003622 | 96,49% | 0,003245 | 97,61% | 0,003524 | 96,69% | 6/7 |
| Xylolabs MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% | 6/7 |
| Xylolabs MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,84 GB en disco; según la model card, cabe en cualquier Mac con Apple Silicon de 8 GB o más con contexto de 32K o superior.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (M1, M2, M3, M4 y posteriores). No se indica compatibilidad con GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon de 8 GB o más; no se especifica soporte para GPU de consumo NVIDIA.
- Opciones de despliegue: `mlx-lm >= 0.31.3` (comando `mlx_lm.generate`). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-MLX-3bit (esta ficha) | ~1,53B (base) | 32K+ | MLX safetensors 3-bit | kanana-open-license | Hugging Face (Xylolabs) |
| kanana-2-o-1.3b (original) | ~1,53B | 32K+ | safetensors BF16 | kanana-open-license | Hugging Face (kakaocorp) |
| kanana-2-o-1.3b-w4a16 | ~1,53B | 32K+ | safetensors w4a16 | kanana-open-license | Hugging Face (kakaocorp, rama w4a16) |
| Xylolabs MLX 4-bit | ~1,53B (base) | 32K+ | MLX safetensors 4-bit | kanana-open-license | Hugging Face (Xylolabs) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (por ejemplo, otros modelos omnimodales pequeños) en la información proporcionada.

## Limitaciones y advertencias

- Degradación de calidad: la cuantización de 3 bits presenta una divergencia KL de 0,152931 en WikiText-2 y una coincidencia top-1 del 79,49%, frente al 97,51% de la variante de 8 bits; es un compromiso notable para tareas sensibles a la precisión.
- Idiomas limitados: solo coreano e inglés; no hay soporte declarado para español ni otros idiomas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se reportan evaluaciones específicas; el modelo base es un LLM pequeño (1,29B), por lo que el riesgo de alucinación puede ser relevante en tareas de conocimiento.
- Restricciones de licencia: la licencia kanana-open-license ("other") puede imponer condiciones para uso comercial; es necesario revisar el archivo LICENSE y NOTICE del repositorio antes de un uso en producción.
- Compatibilidad restringida: el formato MLX solo es utilizable con `mlx-lm >= 0.31.3` en Apple Silicon; no hay soporte declarado para otros entornos de inferencia.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La model card no detalla el dataset de entrenamiento ni el proceso de alineación del modelo base.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Blog de Kakao sobre el desarrollo: https://tech.kakao.com/posts/853
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de visión: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Rama cuantizada w4a16: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/w4a16
- Rama del modelo draft (dflash2): https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/dflash2
- Variantes MLX de Xylolabs: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit, https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit, https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
