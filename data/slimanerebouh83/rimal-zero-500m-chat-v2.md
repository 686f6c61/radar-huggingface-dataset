# slimanerebouh83/Rimal-Zero-500M-Chat-v2

## Resumen

Rimal-Zero 500M Chat v2 es un modelo de lenguaje de 502,08 millones de parametros, bilingue (ingles y arabe) y orientado a conversacion y codigo, entrenado integramente desde cero por Slimane Rebouh (usuario slimanerebouh83). No parte de ningun checkpoint preentrenado: los pesos se inicializan aleatoriamente y se usa un tokenizador Byte-Level BPE propio de 32.768 tokens entrenado sobre ingles, arabe y codigo Python.

El modelo resuelve el caso de uso de un asistente conversacional ligero con soporte de codigo y capacidad bilingue en un tamano que cabe en GPUs de consumo, lo que lo hace interesante para experimentacion, despliegue en entornos con recursos limitados y estudio academico de pipelines de entrenamiento completos (pretraining y SFT) reproducibles.

Su relevancia actual radica en que documenta un pipeline de dos fases completamente abierto (pretraining de 170,92M de tokens y SFT de 58,98M de tokens) con arquitectura moderna (GQA, RoPE, SwiGLU, QK-Norm), aunque con una ventana de contexto muy reducida (1024 tokens) y sin datos de benchmarks publicados que permitan compararlo objetivamente con alternativas consolidadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA (20 cabezas Q, 4 cabezas KV, head_dim 64), RoPE (theta 100.000), RMSNorm, QK-Norm, SwiGLU (d_ff 3584), weight-tied embeddings |
| Parametros totales | 502.076.928 (502,08M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (el repositorio distribuye pesos en PyTorch; no se mencionan formatos cuantizados) |
| Idiomas soportados | Ingles (en) y arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repositorio de 2,0 GB; no se indica safetensors ni GGUF) |

Detalles adicionales de arquitectura: 26 bloques transformer, hidden size (d_model) de 1280, tokenizador Byte-Level BPE de 32.768 tokens entrenado desde cero.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de 26 capas con Grouped Query Attention (20 cabezas de consulta y 4 de clave/valor), embeddings posicionales rotatorios (RoPE con theta 100.000), normalizacion RMSNorm con QK-Norm, capa feed-forward SwiGLU de dimension 3584 y pesos de embedding compartidos entre entrada y salida. El tokenizador es un Byte-Level BPE propio de 32.768 tokens entrenado sobre ingles, arabe y Python.

El entrenamiento se dividio en dos fases ejecutadas en 2x T4 con DDP. La fase 1 (pretraining desde cero) duro 10,5 horas, con 2.608 pasos y 170,92M de tokens sobre 310.000 documentos de Cosmopedia-v2, FineWeb-Edu, CodeFeedback, Magicoder, Wikipedia en arabe y TinyStories; la perdida final de entrenamiento fue 2,5907 y la mejor de validacion 2,8117. La fase 2 (SFT bilingue de chat e instrucciones) duro 3,7 horas, con 900 pasos y 58,98M de tokens usando enmascaramiento de perdida solo sobre el asistente, con datos de reglas conversacionales curadas en arabe e ingles, UltraChat 200k, OpenAssistant OASST2 (en+ar) y CodeFeedback; la perdida final de SFT fue 1,3857 y la mejor de validacion 1,7758 (perplejidad de validacion 5,91). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles y arabe, con soporte de turnos de system prompt, usuario y asistente.
- Generacion de codigo, principalmente Python, dado que el tokenizador y parte del dataset de entrenamiento incluyen codigo.
- Razonamiento basico y respuesta a instrucciones tras la fase de SFT.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso estructurado.
- Capacidades multilingues limitadas a ingles y arabe.
- Inferencia con KV-cache incluida en el codigo de ejemplo (metodo forward_with_cache).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente conversacional bilingue de bajo coste: el modelo gestiona dialogos multi-turno en ingles y arabe con un system prompt configurable, adecuado para demos o prototipos en entornos con GPU de consumo gracias a sus 502M de parametros.
- Generacion asistida de codigo Python en editor o IDE: el tokenizador entrenado con codigo y la fase de SFT sobre CodeFeedback permiten completar funciones y explicar fragmentos, siempre con contexto de hasta 1024 tokens.
- Educacion y experimentacion academica: el pipeline completo de pretraining y SFT esta documentado (pasos, tokens, perdidas), lo que lo hace util como referencia reproducible para estudiar el entrenamiento desde cero.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de 502M, puede ejecutarse en CPU o en GPUs modestas, util para prototipos offline o integraciones embebidas.
- Fine-tuning especifico de dominio en arabe o ingles: la licencia Apache 2.0 y el peso reducido facilitan el ajuste fino sobre datos propios para tareas de clasificacion o generacion de respuestas.
- Chatbot de soporte interno para documentacion tecnica corta: con prompts bien acotados y respuestas breves, el modelo puede resolver consultas simples en un entorno controlado, aunque requiere validacion por su tendencia a la alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2 GB de pesos mas el KV-cache (26 capas, 4 cabezas KV de dimension 64, contexto 1024; el KV-cache es pequeno, del orden de decenas de MB).
- En fp16/bf16: aproximadamente 1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM (T4, RTX 3060, RTX 4090, A100, H100); el propio autor entreno en 2x T4.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en CPU para inferencia lenta.
- Opciones de despliegue: el repositorio proporciona codigo PyTorch propio (modeling_rimal_zero) con KV-cache; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI porque no se distribuyen pesos en GGUF ni se indica compatibilidad con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rimal-Zero 500M Chat v2 | 502,08M | 1024 | en, ar | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-0.5B-Instruct | ~500M | 32.768 | multilingue (incluye arabe) | Apache 2.0 (mayoria de variantes) | Hugging Face, ampliamente usado |
| SmolLM2-360M-Instruct | ~360M | 8192 | ingles principalmente | Apache 2.0 | Hugging Face |
| Gemma 2 2B IT | ~2B | 8192 | multilingue | Gemma Terms of Use | Hugging Face |

Nota: los datos de los modelos comparables se incluyen como referencia de categoria; no se dispone de benchmarks del modelo Rimal-Zero para comparar rendimiento numerico.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (1024 tokens), lo que limita conversaciones largas, documentos extensos y tareas de codigo con archivos grandes.
- Entrenado con solo 170,92M de tokens de pretraining, muy por debajo de lo habitual en modelos de su tamano; se espera un conocimiento del mundo y una calidad de generacion limitados.
- Riesgo alto de alucinacion y de respuestas incorrectas, especialmente en temas facticos y en arabe, dado el volumen reducido de datos y la ausencia de RLHF/DPO.
- Sesgos conocidos: no documentados por el autor; los datasets empleados (FineWeb-Edu, Cosmopedia-v2, Wikipedia arabe, etc.) pueden introducir sesgos propios de sus fuentes.
- Idiomas limitados a ingles y arabe; no hay soporte para castellano ni otros idiomas.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y aviso de cambios; no obstante, no hay garantia de calidad para produccion.
- El modelo no documenta soporte de tool calling, agentes ni cuantizacion (GGUF), lo que dificulta su integracion en stacks de despliegue estandar (vLLM, Ollama, llama.cpp).
- El repositorio tiene 0 descargas y 0 likes y fue creado recientemente, por lo que no existe validacion comunitaria de su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/slimanerebouh83/Rimal-Zero-500M-Chat-v2
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
