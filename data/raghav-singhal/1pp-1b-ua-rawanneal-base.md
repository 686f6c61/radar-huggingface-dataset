# Raghav-Singhal/1pp-1b-ua-rawanneal-base

## Resumen
`1pp-1b-ua-rawanneal-base` es un modelo de lenguage decoder-only de 0,98B parametros desarrollado por Raghav-Singhal (EPFL DLAB) dentro del proyecto de investigacion One Persona Pretraining (1PP). Experimenta con una condicion de preentrenamiento concreta: entrenar primero sobre documentos originales (DCLM-edu) y despues hacer un cooldown final sobre conversaciones reescritas a partir de esos mismos documentos, aplicando la perdida tanto a los turnos del usuario como a los del asistente.

Es una variante de mid-training respecto al run de produccion `1pp-1b-raw-base`: conserva los primeros 28.600 pasos del run raw (hasta el ultimo paso a learning rate maximo) y sustituye los ultimos 3.177 pasos de cooldown por las conversaciones 1PP alineadas por paso con los documentos originales. Forma parte de un estudio 3x3 (0,5B, 1B y 1,7B por tres condiciones) sobre los mismos 47,8M de documentos, lo que permite comparar de forma controlada el efecto de la condicion de datos.

Arquitectura Llama-style de 24 capas, hidden 1.536, FFN 6.144 con SwiGLU, 12 cabezas de atencion y 4 KV heads, secuencia de 4.096 tokens, licencia Apache-2.0. No es un asistente de proposito general, sino un artefacto de investigacion para medir hasta que punto un cooldown solo con conversaciones recupera el efecto 1PP completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RMSNorm, RoPE, SwiGLU, sin QK-norm ni bias, embeddings no atados) |
| Parametros totales | 981.545.472 (~0,98B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible en la model card (pesos safetensors en bf16; repo de 2,0 GB) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
Decoder estilo Llama de 24 capas, dimension oculta 1.536, FFN de 6.144 con activacion SwiGLU, 12 cabezas de atencion con 4 KV heads (head dim 128), RMSNorm, RoPE con base 10.000, embeddings no atados y sin biases ni QK-norm. El tokenizador es el vocabulario de SmolLM2 (49.152 tokens) mas `<|pad|>`; `<|endoftext|>` marca fin de documento.

El entrenamiento tiene dos fases. Los primeros 28.600 pasos usan documentos DCLM-edu originales con perdida sobre todos los tokens del documento y sobre `<|endoftext|>`. Los ultimos 3.177 pasos (cooldown) usan conversaciones 1PP reescritas a partir exactamente de los documentos que el run raw veia en ese mismo paso, con perdida sobre turnos de usuario y asistente y sin perdida sobre `<|endoftext|>`. Un solo paso sobre 47,8M de documentos (66,2B tokens como documentos originales; 63,0B tokens como conversaciones), 31.777 pasos con batch global de 512 x 4.096 tokens, enmascarado de atencion entre documentos y packing best-fit con asignacion alineada por paso. Optimizador Muon (matrix LR 0,005) con Adam para embeddings y normas, warmup de 2.000 pasos, decay lineal sobre el ultimo 10 % hasta 1/100, weight decay 0,1 y bf16.

Perdida de validacion al checkpoint final (2.433 documentos held-out): 1.569 sobre texto de asistente, 1.459 sobre texto de usuario y 3.023 sobre texto de documento. Los pesos HF se verificaron contra el checkpoint original de Megatron (diferencias absolutas de 0,0014 y 0,0013 en dos conjuntos de validacion).

## Capacidades
- Generacion de texto autoregresiva en formato de conversacion ChatML sin turno de sistema: `<|im_start|>user\n{message}<|im_end|>\n<|im_start|>assistant\n{reply}<|im_end|>\n`.
- El `chat_template` incluido renderiza exactamente ese formato y la generacion se detiene en `<|im_end|>` (id 2) o `<|endoftext|>` (id 0).
- Modelo base, no ajustado con instrucciones ni RLHF: la condicion de conversaciones produce texto con formato de chat, pero no garantiza seguir instrucciones complejas.
- No se reportan capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles (`en` como unico idioma declarado).

## Casos de uso
- Investigacion comparative sobre condiciones de preentrenamiento: replicar o extender el estudio 1PP comparando este cooldown conversacional con `1pp-1b-raw-base` y `1pp-1b-ua-base` sobre perdidas de validacion y formatos de salida.
- Analisis del efecto de reescritura de documentos en el ajuste del modelo: medir como cambia la perdida de documentos (3.023) frente a la de turnos de asistente (1.569) tras el cooldown.
- Suite de evaluacion de modelos base de ~1B: usar el checkpoint como referencia de bajo coste en benchmarks de perplejidad o generacion abierta en ingles.
- Fine-tuning downstream para tareas de chat en ingles: partir de las conversaciones ya presentes en el cooldown como punto de inicio para SFT, con un coste de computo reducido por el tamano de 0,98B.
- Estudio de tokenizacion y packing: reutilizar el tokenizador SmolLM2 (49.152) y el enmascarado entre documentos para experimentos de atribucion de datos.
- Reproduccion de infraestructura Megatron: validar conversiones HF-Megatron con los valores de perdida reportados (1,5673 y 3,0240 sobre los conjuntos segmentados).
- Generacion de texto en ingles de baja latencia en entornos con recursos limitados (protocolo base con prompt con formato ChatML), siempre con revision humana por ser un modelo experimental.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de evaluacion reportados son perdidas de validacion por token al checkpoint final:

| Conjunto | Perdida (per token) |
|---|---|
| Texto de asistente | 1.569 |
| Texto de usuario | 1.459 |
| Texto de documento | 3.023 |

Verificacion HF frente a Megatron:

| Conjunto | Perdida HF | Referencia Megatron | Diferencia absoluta |
|---|---|---|---|
| val50m segments [3] | 1.5673 | 1.5687 | 0.0014 |
| raw_val50m segments [8] | 3.0240 | 3.0226 | 0.0013 |

## Requisitos de hardware
- Inferencia en bf16: ~2 GB de VRAM solo para pesos (981,5M parametros), mas margen para cache KV de 4.096 tokens y activaciones; en la practica cabe holgadamente en cualquier GPU consumer de 8 GB o superior.
- Cuantizacion a 8 bits: ~1 GB de pesos; a 4 bits: ~0,5 GB, si se convierte a GGUF o se aplica cuantizacion dinamica en transformers (no se publican ficheros cuantizados).
- GPU recomendadas: innecesarias para inferencia; cualquiera con 8 GB basta. Para entrenamiento o fine-tuning, A100/H100 o GPUs con >=24 GB (RTX 4090) segun batch y longitud de secuencia.
- Despliegue: `transformers` (libreria declarada), `text-generation-inference` y endpoints compatibles segun los tags del repositorio; `vLLM` y `llama.cpp`/Ollama son viables tras conversion/quantizacion, aunque no estan confirmados en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1pp-1b-ua-rawanneal-base | ~0,98B | 4.096 | Cooldown conversacional 1PP sobre run raw | Apache-2.0 | HF (Raghav-Singhal) |
| 1pp-1b-raw-base | ~0,98B | 4.096 | Run raw con documentos originales | Apache-2.0 | HF (Raghav-Singhal) |
| 1pp-1b-ua-base | ~0,98B | 4.096 | Run 1PP completo (documentos + conversaciones) | Apache-2.0 | HF (Raghav-Singhal) |
| SmolLM2-1.7B (referencia de tokenizador) | ~1,7B | 8.192 (no disponible en esta ficha) | LLM base multilingue | Apache-2.0 | HF (HuggingFaceTB) |

Los tres modelos 1PP son directamente comparables por diseno (mismos datos, mismo orden, mismo batch), por lo que la comparativa mas informativa es interna al estudio. No hay datos de benchmarks publicados para ninguno de ellos en la informacion disponible.

## Limitaciones y advertencias
- Artefacto de investigacion: la model card senala explicitamente que no es un asistente de proposito general; no ha pasado por RLHF, DPO ni evaluaciones de seguridad.
- Solo ingles: el unico idioma declarado es `en`; el rendimiento en castellano o en otros idiomas no esta caracterizado.
- Ventana de contexto de 4.096 tokens: limita tareas de contexto largo.
- Riesgo de alucinacion y reproduccion de sesgos de DCLM-edu: no se han publicado evaluaciones de toxicidad, sesgos ni fiabilidad factual.
- El formato de chat no incluye turno de sistema (los modelos nunca vieron uno); introducir un turno `system` supone una condicion fuera de distribucion.
- Licencia Apache-2.0: uso comercial permitido con atribucion; no se documentan restricciones adicionales.
- Descargas muy bajas (13) y 0 likes: ecosistema de soporte reducido, sin ficheros cuantizados ni recetas de despliegue estandarizadas publicadas.
- Los valores de perdida son internos al experimento y no equivalen a rendimiento en tareas downstream.

## Enlaces
- Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-1b-ua-rawanneal-base
- Coleccion 1PP: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Run raw de referencia: https://huggingface.co/Raghav-Singhal/1pp-1b-raw-base
- Run 1PP completo: https://huggingface.co/Raghav-Singhal/1pp-1b-ua-base
- Logs de entrenamiento (wandb): https://wandb.ai/raghav_singhal/1pp-training
- Logs SFT (wandb): https://wandb.ai/raghav_singhal/1pp-sft
