# OpenMOSE/RWKV-7-llm-jp-4.1-8b-thinking

## Resumen

RWKV-7-llm-jp-4.1-8b-thinking es un checkpoint de investigación desarrollado por OpenMOSE que transforma el modelo japonés llm-jp-4.1-8b-thinking (decoder de estilo Llama, 32 capas, 8,6B parámetros) en una arquitectura híbrida de atención lineal. Concretamente, sustituye las 32 capas de self-attention softmax por un mecanismo recursivo time-mix de la familia RWKV-7 denominado cxa07X, eliminando por completo la atención cuadrática. Las capas sustituidas se entrenan por destilación desde el modelo profesor, mientras que embeddings, normalizaciones, MLP y cabeza de salida permanecen congelados con los pesos originales.

El modelo resuelve un problema de eficiencia: al reemplazar la atención por un estado recurrente de tamaño fijo (unos 68,5 MB para batch 1 en las 32 capas), el coste de generación deja de crecer con la longitud de contexto. Esto lo hace atractivo para despliegues con contextos largos o generación sostenida donde la memoria de la KV cache convencional sería prohibitiva. Incluye además un drafter MTP de 276,9M parámetros para decodificación especulativa, que acelera la generación sin alterar la distribución de salida.

Es relevante ahora porque demuestra que es posible convertir un transformer denso ya entrenado en un modelo lineal-recurrente mediante destilación selectiva, manteniendo un rendimiento cercano al profesor en modelado de lenguaje hasta 8k posiciones, a costa de degradar la recuperación precisa en contextos largos. Es un checkpoint explícitamente orientado a investigación, no a producción crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama con las 32 capas de self-attention sustituidas por time-mix recursivo RWKV-7 (cxa07X); sin atención softmax |
| Parametros totales | 8.864.706.560 (8,865B): 7.248B congelados del profesor + 1.617B de time-mix entrenado; drafter MTP aparte con 276,9M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado y evaluado hasta 8k posiciones; el estado recurrente es de tamaño fijo e independiente de la longitud |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos publicados en bf16); el runtime RWKV-Infer-Next menciona soporte de cuantización sin detallar formatos |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 17,7 GB el modelo principal; 555 MB el MTP); repo de 18,3 GB |

## Arquitectura y entrenamiento

La estructura del decoder sigue el esquema pre-norm del profesor: embedding sin normalizar, 32 capas con RMSNorm, time-mix y SwiGLU MLP, y cabeza de salida separada (vocabulario de 196.608 tokens, embed y lm_head no compartidos). La dimensión oculta es 4096, el MLP intermedio 14336, con 32 cabezas de query y 8 de key/value (GQA, cada kv-head compartida por 4 heads) y dimensión de cabeza 128. El time-mix sustituye la atención con: proyecciones receptance/key/value/output inicializadas desde q/k/v/o del profesor, convolución causal depthwise de kernel 4, RoPE con θ=500000 aplicado a r y k, value residual desde la capa 0, coeficientes dinámicos de decaimiento, tasa de aprendizaje in-context y puerta de salida generados por proyecciones de bajo rango (LoRA de rangos 576/128/256), y un estado matricial por cabeza de 128×128 en fp32 actualizado con la regla delta generalizada de RWKV-7. Cada capa time-mix tiene 50,52M parámetros frente a los 41,94M de la atención original, un incremento del 3,2% total.

El entrenamiento es por destilación en dos etapas: la Stage 1 alinea el comportamiento del time-mix con el profesor, y el checkpoint publicado corresponde a la Stage 2b con 393M tokens procesados. Solo se entrenan las capas time-mix; el resto queda congelado. El drafter MTP-3 (variante f2) se entrena con 500M tokens y se usa únicamente para decodificación especulativa, sin modificar la distribución del modelo principal. El formato de chat replica el Harmony del profesor con canales analysis y final.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con formato de chat Harmony (canales analysis y final).
- Razonamiento en modo thinking, heredado del profesor llm-jp-4.1-8b-thinking.
- Modelado de lenguaje hasta 8k posiciones con calidad cercana al profesor (según la model card).
- Decodificación especulativa mediante el drafter MTP incluido, que acelera la generación sin alterar la distribución.
- Generación con estado recurrente de tamaño fijo, lo que permite contextos largos sin crecimiento de memoria de estado.
- Inferencia con `trust_remote_code` en transformers y con el runtime propio RWKV-Infer-Next (cuantización, batching continuo, MTP).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Investigación en arquitecturas lineales-recurrentes: comparar el time-mix cxa07X frente a atención softmax sobre el mismo profesor, midiendo degradación en tareas de recuperación y modelado, gracias a que el checkpoint aísla la variable arquitectónica.
- Generación de texto en japonés e inglés con contextos largos y memoria acotada: el estado fijo de 68,5 MB permite mantener conversaciones extensas sin que la memoria crezca con el turno, útil en entornos con VRAM limitada.
- Destilación de arquitecturas: servir como referencia metodológica para convertir otros transformers densos en modelos recurrentes mediante sustitución selectiva de capas y congelación del resto.
- Evaluación de decodificación especulativa: el drafter MTP-3 permite medir ganancias de throughput frente a decodificación autoregresiva estándar sin cambiar la distribución de salida.
- Prototipado de asistentes conversacionales en japonés: el formato Harmony y el modo thinking permiten separar razonamiento interno de respuesta final en aplicaciones de chat.
- Benchmarking de runtimes de inferencia: comparar RWKV-Infer-Next frente a transformers en latencia, batching continuo y cuantización sobre un modelo de 8,8B con estado recurrente.
- Docencia y experimentación académica: modelo de tamaño manejable (8,8B) con licencia Apache-2.0 que permite estudiar atención lineal y reglas delta en un caso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que el modelado de lenguaje hasta 8k posiciones se aproxima al profesor, pero la recuperación precisa en contextos largos es notablemente inferior, sin cifras concretas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 18 GB solo para pesos, más estado recurrente (~68,5 MB en batch 1) y overhead de activaciones; en la práctica, 24 GB o más para inferencia cómoda.
- VRAM estimada en cuantización de 8 bits: alrededor de 9-10 GB para pesos, más estado y overhead; en 4 bits, en torno a 5-6 GB, aunque los formatos exactos no están documentados.
- GPU recomendadas: A100 40/80 GB o H100 para serving de alta concurrencia; RTX 4090 (24 GB) para bf16 en batch pequeño; RTX 3090/4080 para cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 con batch reducido, y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers con `trust_remote_code`, y el runtime RWKV-Infer-Next (cuantización, batching continuo, MTP). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el MTP está pensado para mejorar la velocidad de generación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| RWKV-7-llm-jp-4.1-8b-thinking (este) | 8,865B (+276,9M drafter) | 8k evaluado | Llama + time-mix RWKV-7 | Apache-2.0 | Estado fijo, sin atención softmax |
| llm-jp-4.1-8b-thinking (profesor) | ~8,6B | No disponible | Transformer Llama con atención softmax | No disponible en la información | Referencia de calidad; mejor recuperación en contexto largo |
| RWKV-7 (modelos base oficiales) | No disponible | No disponible | RWKV-7 puro | No disponible | Entrenados desde cero, no destilados desde un transformer |

## Limitaciones y advertencias

- Checkpoint de investigación: la propia model card lo declara no apto para uso crítico en producción.
- Recuperación en contexto largo degradada: el estado matricial comprime el pasado y no permite referenciar posiciones arbitrarias con precisión, a diferencia de la atención softmax.
- La atención implícita no está normalizada y puede tener signo, lo que dificulta la interpretabilidad y puede producir comportamientos distintos a los de un transformer ante entradas adversariales.
- Idiomas limitados a japonés e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Riesgo de alucinación heredado del profesor y de la destilación parcial; no se han publicado evaluaciones de sesgo ni de seguridad.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de benchmarks y de garantías desaconseja su empleo en sistemas expuestos sin evaluación propia.
- Dependencia de `trust_remote_code` en transformers, lo que implica ejecutar código del autor; conviene auditar `modeling_llmjp_rwkv.py`.
- El drafter MTP solo afecta a la velocidad, no a la calidad; su entrenamiento (500M tokens) es limitado y su tasa de aceptación no está documentada.
- No se documenta soporte en ecosistemas estándar de serving (vLLM, TGI, llama.cpp), lo que limita su integración en infraestructuras existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMOSE/RWKV-7-llm-jp-4.1-8b-thinking
- Modelo profesor: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Runtime de inferencia RWKV-Infer-Next: https://github.com/OpenMOSE/RWKV-Infer-Next
- Paper referenciado (arXiv:2503.14456): https://arxiv.org/abs/2503.14456
