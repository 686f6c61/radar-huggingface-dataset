# prithivMLmods/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-MTP-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-MTP-GGUF es una cuantización en formato GGUF del modelo `xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic`, publicado por el usuario prithivMLmods. El modelo subyacente es una versión "decensored" (abliterated) del fine-tune de razonamiento `Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B`, construido sobre Qwen3.5-9B y destilado de DeepSeek-V4-Pro en modo Max Effect sobre unas 250.000 muestras de matemáticas y STEM. La ablación de rango arbitrario (capas 9 a 24) se realizó con Heretic v2.0.0.dev0 y, según la model card, reduce los rechazos de 100/100 a 3/100 con una divergencia KL de 0,0422 respecto al original.

Este repositorio concreto aporta el empaquetado GGUF con soporte de Multi-Token Prediction (MTP) integrado en los pesos, lo que permite decodificación especulativa sin un modelo draft separado. Con 9.197.093.888 parámetros totales, está pensado para inferencia local en GPUs de consumo y estaciones de trabajo, con variantes desde IQ3_S (4,53 GB) hasta BF16 (18,4 GB). Es relevante para quienes necesitan un modelo de razonamiento matemático sin restricciones de contenido y con aceleración de decodificación en hardware modesto.

La licencia declarada es Apache 2.0. El modelo es multimodal (pipeline image-text-to-text) y solo declara inglés como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-encoder + LLM) con soporte MTP; tags de MoE y expert-routing no verificados |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_M (y superiores segun repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo base en safetensors/transformers) |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de razonamiento de Qwen3.5-9B destilado de DeepSeek-V4-Pro en modo Max Effect sobre aproximadamente 250.000 muestras de matemáticas y STEM. El entrenamiento consistió en SFT seguido de una etapa ligera de RL con GSPO, sin datos de código. Los tags del repositorio mencionan mixture-of-experts, expert-routing, vision-encoder y multimodal, aunque la model card no detalla la configuración de expertos ni el codificador visual; el conteo de parámetros (9,2B) es coherente con un modelo denso de ese tamaño.

La innovación destacable de este repositorio es el empaquetado MTP: los ficheros GGUF incluyen cabezas de predicción adicionales dentro de la arquitectura que predicen varios tokens futuros en un único forward pass, habilitando decodificación especulativa sin modelo draft. Las cuantizaciones usan calibración por importance matrix (imatrix) y los tags apuntan a formatos NVFP4/FP4 para hardware NVIDIA Blackwell (sm120, GB202, B200, B300, RTX Pro 6000). La versión "heretic" aplica ablación de rango arbitrario en las capas 9 a 24 para eliminar rechazos.

## Capacidades

- Generación de texto y razonamiento matemático y STEM, con formato de respuesta muy disciplinado.
- Comprensión de imágenes (pipeline image-text-to-text, vision-encoder).
- Tool calling / function calling (según tags; la model card califica las mejoras como preliminares).
- Razonamiento multi-paso y agentes, con modo de razonamiento y etiquetas think.
- Decodificación especulativa nativa vía MTP.
- Multilingüe: limitado a inglés según la model card.
- Contenido sin censura (abliterated): responde a peticiones que el modelo original rechazaría.

## Casos de uso

- Resolución de problemas matemáticos y de física/química: el modelo reporta 94,50% en GSM8K y 90,53% de media en una muestra de 1.500 preguntas de MMLU-Pro de Matemáticas/Física/Química, con formato de respuesta de letra única el 97,2% de las veces, lo que lo hace adecuado para evaluación automatizada y pipelines de corrección.
- Tutoría STEM local: al ejecutarse en GGUF con cuantización IQ4, puede desplegarse en una estación de trabajo para generar explicaciones paso a paso sin conexión.
- Análisis de imágenes técnicas: como modelo image-text-to-text, puede procesar diagramas, gráficos o capturas y responder preguntas sobre ellos.
- Generación de datos sintéticos de razonamiento: su alta adherencia al formato y su naturaleza sin censura permiten generar conjuntos de entrenamiento diversos, incluidos temas sensibles.
- Investigación sobre alineación y abliteration: sirve para estudiar el efecto de la ablación de rangos en capas 9 a 24 comparando con el modelo original.
- Inferencia local acelerada: con MTP y cuantizaciones de 4-6 GB, encaja en GPUs de consumo para prototipado de asistentes conversacionales.
- Automatización con function calling: integrable en flujos de agentes que requieran invocar herramientas, aunque la model card advierte que estas mejoras son preliminares.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo original, no a esta versión decensored ni a los GGUF.

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K | 94,50% | Media de cuatro ejecuciones, NVFP4 en vLLM |
| MMLU-Pro (Matemáticas/Física/Química, 1.500 preguntas) | 90,53% | +0,93 puntos sobre Qwen3.5-9B |
| Cumplimiento de formato (respuesta de letra única) | 97,2% | Frente a 37,3% de Qwen3.5-9B |
| Eficiencia de tokens de razonamiento | 36% menos tokens por respuesta correcta | Frente a Qwen3.5-9B |
| Tasa de rechazos (versión heretic) | 3/100 | Frente a 100/100 del original; KL 0,0422 |

## Requisitos de hardware

- VRAM estimada: IQ3_S ~4,5 GB; IQ4_XS ~5,4 GB; Q4_K_M ~5,8 GB; Q5_K_M ~6,6 GB; BF16 ~18,4 GB (más overhead de contexto y del codificador visual).
- GPU de consumo: cabe en tarjetas de 8 GB con cuantizaciones IQ3/IQ4; 12-16 GB permiten Q5 o Q6 con contexto amplio.
- GPU profesionales: A100, H100, B200, B300 y RTX Pro 6000 (sm120) para BF16 y NVFP4; los tags indican soporte específico para Blackwell.
- Despliegue: llama.cpp (llama-cli, llama-server), Ollama, y vLLM/TGI para los pesos base en safetensors. La decodificación especulativa MTP requiere un runtime compatible con las cabezas MTP.
- Latencia y throughput: no disponible (la model card no aporta cifras para los GGUF; solo indica aceleración por MTP).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GGUF) | 9,2B | no disponible | GSM8K 94,50%; MMLU-Pro 90,53% (original) | Apache 2.0 | Hugging Face, GGUF |
| Qwen3.5-9B (base) | 9B | no disponible | 0,93 puntos menos en MMLU-Pro; 37,3% de formato | no disponible | Hugging Face |
| Modelo original (safetensors) | 9,2B | no disponible | Mismos benchmarks; rechazos 100/100 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks se ejecutaron sobre el modelo original, no sobre esta versión decensored ni sobre los GGUF; el rendimiento real puede diferir.
- La ablación heretic altera el comportamiento de seguridad: el modelo puede generar contenido dañino o sensible sin filtros.
- Solo declara inglés; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación no cuantificado; la model card pide verificación independiente de las salidas.
- Las mejoras en código y tool calling se describen como pequeñas y preliminares; no hay datos de código en el entrenamiento.
- La longitud de contexto no se especifica en la información disponible.
- El soporte de decodificación especulativa MTP depende del runtime; no todos los backends lo implementan.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y del fine-tune intermedio antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-MTP-GGUF
- Modelo base (decensored): https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Fine-tune original: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Heretic (herramienta de abliteration): no disponible en la información proporcionada
- DeepSeek-V4-Pro: no disponible en la información proporcionada
