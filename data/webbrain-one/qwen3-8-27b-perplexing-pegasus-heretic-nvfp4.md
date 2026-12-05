# webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-NVFP4

## Resumen

Qwen3.8-27B-Perplexing-Pegasus-Heretic-NVFP4 es una cuantización de precisión mixta (NVFP4 + FP8) del checkpoint BF16 webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic, publicado por webbrain-one. Se trata de un derivado "abliterated" (sin censura, técnica Heretic/ARA) del modelo AveLabs/Qwen3.8-27B-Perplexing-Pegasus, que a su vez combina las decisiones tipadas de perplexity-ai/pplx-decider-v1-27b con el chat, modo thinking, visión multimodal, tool calling y Multi-Token Prediction (MTP) de Qwen/Qwen3.8-27B.

El checkpoint está orientado a inferencia en GPUs NVIDIA Blackwell (sm_100 / sm_120) mediante vLLM y el formato compressed-tensors generado con llm-compressor. La cuantización aplica NVFP4 (W4A4, micro-scaling por grupo de 16) a las capas MLP 0-55, FP8 dinámico a la atención y a los últimos bloques MLP (56-63), y FP8 estático a la KV cache, manteniendo en BF16 el `lm_head`, el módulo visual, `linear_attn.in_proj_{a,b}` y los 15 tensores `mtp.*`.

Es relevante porque permite ejecutar un modelo multimodal de ~20.300 millones de parámetros con decodificación especulativa MTP y lectura de decisiones estructuradas en un único acelerador Blackwell, reduciendo el peso del repositorio a 24,7 GB (22,99 GB de safetensors) frente al BF16 original. La licencia es Apache 2.0 y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención híbrida (self-attention + linear-attention), cabezal de visión y Multi-Token Prediction (MTP); linaje qwen3_5 |
| Parametros totales | 20.294.595.344 (~20,3 mil millones) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 131.072 tokens (configuración de servicio recomendada `--max-model-len 131072`) |
| Tipos de cuantizacion | NVFP4 W4A4 (MLP 0-55), FP8_DYNAMIC (atención, linear-attention, MLP 56-63), KV cache FP8 static_minmax, BF16 preservado en `lm_head`, `model.visual.*`, `linear_attn.in_proj_{a,b}` y `mtp.*` |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (repo de 24,7 GB; safetensors de 22,99 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.8-27B: un transformer multimodal con capas de self-attention clásica combinadas con capas de linear-attention, un codificador visual (`model.visual.*`) para entrada image-text-to-text, y un cabezal de Multi-Token Prediction (15 tensores `mtp.*`) que permite decodificación especulativa en vLLM. Sobre esa base, el linaje Perplexing-Pegasus incorpora el comportamiento de "typed decisions" de pplx-decider: un directorio `decision/` con `decision_config.json` y `readout.safetensors` que permite leer logprobs de decisiones de un solo token mediante códigos predefinidos.

El proceso de cuantización lo realizó webbrain-one con la receta Blackwell de `llm-compressor` (AWQ + GPTQ) sobre calibración perfectblend train[:512] con secuencias de 4096 tokens. Las capas MLP 0-55 se cuantizan a NVFP4 con micro-scaling por grupo de 16; la atención, la linear-attention y los bloques MLP 56-63 pasan a FP8 dinámico; la KV cache a FP8 estático. Se preservan sin cuantizar el `lm_head` (para no degradar la lectura del decider), el módulo visual y los tensores MTP. El checkpoint base fue sometido a un proceso de abliteración Heretic (ARA, Trial 7) con divergencia KL de 0,0618 y reducción de rechazos del clasificador de 102/104 a 6/104. No se detallan en la información disponible el volumen de tokens de preentrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Modo thinking con etiquetas think, desactivable mediante `enable_thinking=False`.
- Razonamiento multi-paso y resolución de tareas complejas.
- Entrada multimodal image-text-to-text mediante el módulo visual preservado en BF16.
- Tool calling y function calling (parsers `qwen3_coder` y `--enable-auto-tool-choice` en vLLM).
- Decisiones tipadas estructuradas: lectura de logprobs de un solo token con códigos definidos en `decision_config.json`.
- Decodificación especulativa MTP con 3 tokens especulativos.
- Comportamiento "uncensored" / abliterated: los probes de rechazo medidos dan 0/8 rechazos con thinking desactivado.
- Capacidades de agente y automatización de navegador (el autor lo promociona junto a WebBrain, su agente de navegador open source).

## Casos de uso

- Clasificación y enrutamiento estructurado: usar la lectura de typed decisions (`decision/readout.safetensors`) para obtener una decisión de un solo token con logprob asociado, útil en pipelines de moderación, triaje o enrutamiento de consultas donde se necesita una etiqueta discreta y calibrada en lugar de texto libre.
- Automatización de navegador y agentes: el modelo encaja en flujos de agente con tool calling y contexto de 131.072 tokens, permitiendo mantener el historial de una sesión de navegación junto con capturas de pantalla procesadas por el módulo visual.
- Asistencia sobre documentos y PDFs con imágenes: al ser image-text-to-text, puede procesar páginas escaneadas, gráficos y tablas junto con el texto extraído, respondiendo preguntas sobre el contenido combinado.
- Despliegue de bajo coste en Blackwell: con 22,99 GB de safetensors en NVFP4 + FP8, cabe en una RTX 5090 o RTX PRO 6000 Blackwell y permite servir un modelo de 20B multimodal con MTP en una sola GPU consumer de gama alta.
- Generación de código con tool calling: los parsers `qwen3_coder` de vLLM permiten integrar el modelo en pipelines de CI/CD o asistentes de IDE que necesitan invocar funciones y ejecutar comandos estructurados.
- Investigación sobre alineación y abliteración: al estar publicado con métricas de rechazo y divergencia KL frente al modelo original, sirve como referencia para estudiar el efecto de la abliteración Heretic sobre el comportamiento de rechazo y la fidelidad de las decisiones tipadas.
- Prototipado de asistentes conversacionales sin censura: para entornos de investigación donde se requiere estudiar respuestas sin filtros de rechazo, con la advertencia de los riesgos asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de verificación propias:

| Metrica | Resultado medido |
|---|---|
| Probes de rechazo rechazados (`enable_thinking=False`) | 0 / 8 |
| Acuerdo de typed decisions vs Pegasus original (30 probes) | 100,0 % |
| TVD media de decisiones vs Pegasus original | 0,06123 |
| TVD máxima de decisiones vs Pegasus original | 0,28388 |
| Divergencia KL (Heretic Trial 7 ARA, checkpoint BF16) | 0,0618 |
| Rechazos del clasificador (BF16) | 6 / 104 (frente a 102 / 104 del baseline) |

## Requisitos de hardware

- VRAM estimada para inferencia: ~23 GB de pesos en NVFP4 + FP8, más KV cache FP8 y overhead de activaciones; se recomienda al menos 32 GB de VRAM para contexto largo.
- GPU objetivo: NVIDIA Blackwell con sm_100 / sm_120 (RTX PRO 6000 Blackwell, RTX 5090, B200, GB200). No es compatible con arquitecturas anteriores (Ampere, Ada) por el formato NVFP4.
- Cabe en GPU consumer: sí, en RTX 5090 (32 GB) y RTX PRO 6000 Blackwell; no en RTX 4090 por falta de soporte NVFP4.
- Opciones de despliegue: vLLM con `compressed-tensors` y decodificación especulativa MTP (`--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`), parsers `qwen3` y `qwen3_coder`. Para otras plataformas existen variantes del mismo autor: GGUF (llama.cpp, LM Studio, Ollama) y AutoRound INT4 (Intel Arc Pro B70 y CUDA).
- Latencia y throughput: no disponibles en la información proporcionada; el uso de MTP con 3 tokens especulativos está pensado para mejorar el throughput en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-NVFP4 | ~20,3 B | 131.072 | NVFP4 + FP8 (compressed-tensors) | Apache 2.0 | Hugging Face (este repo) |
| webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic (BF16) | ~20,3 B | 131.072 | BF16 safetensors | Apache 2.0 | Hugging Face |
| webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-AutoRound-INT4 | ~20,3 B | 131.072 | INT4 W4A16 | Apache 2.0 | Hugging Face |
| webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-GGUF | ~20,3 B | 131.072 | GGUF Q8_0 a IQ3_XXS + mmproj F16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated y sin censura: los filtros de rechazo han sido reducidos deliberadamente (0/8 en probes), lo que implica riesgo de generar contenido dañino, ofensivo o ilegal sin salvaguardas. No recomendado para aplicaciones de cara al público sin capas adicionales de moderación.
- Único idioma declarado: inglés. El rendimiento en castellano u otros idiomas no está verificado y probablemente sea inferior.
- Riesgo de alucinación: inherente a los modelos de ~20B sin benchmarks públicos de fidelidad; las decisiones tipadas conservan un 100 % de acuerdo en 30 probes, pero la TVD máxima de 0,28388 indica desviaciones puntuales frente al original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base y de los componentes (Qwen, pplx-decider) debe verificarse por separado; la abliteración puede afectar a la garantía de los autores originales.
- Dependencia de hardware: el formato NVFP4 solo es utilizable en GPUs NVIDIA Blackwell con vLLM reciente; fuera de ese ecosistema hay que recurrir a las variantes GGUF o AutoRound INT4.
- La cuantización NVFP4 puede degradar ligeramente la calidad frente al BF16 en tareas sensibles; el autor preserva `lm_head` y el módulo visual en BF16 precisamente para mitigarlo, pero no se publican evaluaciones de calidad post-cuantización más allá de las métricas de decisión.
- Contexto de 131.072 tokens: el uso de la ventana completa requiere VRAM adicional significativa para la KV cache FP8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-NVFP4
- Checkpoint base BF16: https://huggingface.co/webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic
- Variante AutoRound INT4: https://huggingface.co/webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-AutoRound-INT4
- Variante GGUF: https://huggingface.co/webbrain-one/Qwen3.8-27B-Perplexing-Pegasus-Heretic-GGUF
- Modelo de origen (AveLabs): https://huggingface.co/AveLabs/Qwen3.8-27B-Perplexing-Pegasus
- Decider original (Perplexity): https://huggingface.co/perplexity-ai/pplx-decider-v1-27b
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- WebBrain (agente de navegador del autor): https://webbrain.one/
- Repositorio WebBrain en GitHub: https://github.com/webbrain-one/webbrain
