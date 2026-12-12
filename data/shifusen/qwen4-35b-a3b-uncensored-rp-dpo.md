# Shifusen/Qwen4-35B-A3B-Uncensored-RP-DPO

## Resumen

Qwen4-35B-A3B-Uncensored-RP-DPO es un ajuste fino del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de la familia Qwen4 de Alibaba. El autor, Shifusen, ha fusionado (merge) un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo SFT orientado a roleplay y contenido sin censura. El resultado es un modelo de arquitectura MoE con capacidades de vision-lenguaje, publicado bajo licencia Apache 2.0 y disponible únicamente en inglés.

El modelo es relevante como caso práctico de fine-tuning con DPO sobre un MoE multimodal, pero también como ejemplo documentado de errores de entrenamiento: la propia model card incluye una sección "What went wrong" donde se detalla el sobreentrenamiento del run, la ausencia de evaluación held-out en el checkpoint publicado y la falta de evaluación de calidad de generación. Es, por tanto, un checkpoint experimental más que un modelo listo para producción.

Con 56.823 millones de parámetros totales (aunque el nombre comercial indica "35B-A3B", lo que sugiere 35B totales y 3B activos en el MoE), el repositorio ocupa 113,7 GB en safetensors BF16. El checkpoint fusionado corresponde al paso 100 de un entrenamiento DPO que se detuvo en el paso ~720 de 1.233 por sobreentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision tower y MTP head |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan GGUF ni otras) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 24 shards) |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repo | 113,7 GB |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored |
| Tensores modificados | 250 de 1.466 (capas 0-39 del language model) |
| LoRA | rank 64, alpha 64, dropout 0, 76,7M parametros entrenables |
| Objetivo DPO | sigmoid loss, beta 0.1 |
| Datos DPO | 22.764 pares sobre 7.402 prompts unicos (split train) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE multimodal de la familia Qwen4, con un vision tower para entrada image-text-to-text y una MTP head (multi-token prediction). El ajuste DPO se aplicó mediante un adaptador LoRA de rango 64 sobre las proyecciones de atención (q, k, v, o), las proyecciones de atención lineal (in_proj_qkv, in_proj_z, out_proj) y las proyecciones del experto compartido del MLP (gate, up, down). El merge se realizó como W' = W + B·A con alpha/r = 64/64, en float32 y almacenado en BF16 con redondeo estocástico.

El entrenamiento DPO usó 22.764 pares de preferencia (7.402 prompts únicos) con pérdida sigmoide, beta 0.1, AdamW con LR pico 5e-6, warmup lineal de 50 pasos y decaimiento coseno hasta el 10%. Se ejecutó en 2× B300 con torch 2.15.0, transformers 5.27.1 y peft 0.22.0. Innovaciones técnicas destacables: el merge con redondeo estocástico (frente al round-to-nearest, que perdía aproximadamente la mitad del efecto del adaptador) y el uso de gradiente solo a través de los tokens de completion, reutilizando el estado del prompt para todos sus pares. El checkpoint publicado es el paso 100, con pérdida DPO de 0,353 (partiendo de 0,693), margen medio frente a la referencia de +16,6 nats y 85% de pares mejorados.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de razonamiento configurable (reasoning effort `high` asumido en el entrenamiento).
- Procesamiento image-text-to-text: el pipeline declarado es multimodal, con vision tower intacto tras el merge.
- Roleplay y conversación orientada a personajes, objetivo principal del ajuste.
- Contenido sin censura (uncensored/abliterated): el modelo base ha sido modificado para reducir rechazos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo de razonamiento sugiere capacidad de cadena de pensamiento, pero no se documenta.
- Capacidades multilingües: solo inglés declarado.
- Capacidad de preferencia alineada mediante DPO: el adaptador favorece las completions elegidas sobre las rechazadas en el dataset de preferencias.

## Casos de uso

- Roleplay conversacional en inglés: el ajuste DPO se entrenó específicamente sobre pares de preferencia de roleplay, por lo que el modelo está orientado a mantener personajes y respuestas coherentes en conversaciones multi-turno.
- Investigación sobre DPO y merges LoRA: el checkpoint y su documentación detallada (métricas de margen, log-probs, redondeo estocástico) lo convierten en un caso de estudio reproducible para quienes investigan alineación con preferencias.
- Experimentación con modelos sin censura: útil para estudiar el comportamiento de modelos abliterated en tareas creativas o de ficción donde los modelos alineados rechazan contenido.
- Prototipado de asistentes multimodales: al conservar el vision tower, puede emplearse en pruebas de image-text-to-text, aunque sin evaluación de calidad publicada.
- Generación creativa de ficción y narrativa: el modo de razonamiento y el entrenamiento en roleplay favorecen respuestas elaboradas en inglés.
- Evaluación comparativa de checkpoints DPO: sirve como referencia negativa o de control en estudios sobre sobreentrenamiento y saturación de la pérdida DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de entrenamiento del DPO en el paso 100 (pérdida 0,353, margen +16,6 nats, 85% de pares mejorados) y una verificación del merge sobre 16 pares de evaluación (margen +29,7 nats frente a +26,8 del base + adaptador). No hay MMLU, HumanEval, GSM8K ni evaluaciones de generación.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 56,8B parámetros requieren aproximadamente 114 GB solo para pesos, más overhead de activaciones y KV cache; en torno a 130-150 GB en total según contexto.
- GPU recomendadas: 2× B300 (usadas en entrenamiento), A100 80GB en paralelo (2-3 unidades), H100 80GB (2 unidades). Para una sola GPU de 80 GB no cabe en BF16.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en BF16; requeriría cuantización agresiva no documentada (no se publican GGUF).
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura qwen4_moe en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-RP-DPO (este) | 56,8B totales | no disponible | Apache 2.0 | Si | Checkpoint DPO experimental, sin eval de generacion |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | no disponible | no disponible | Apache 2.0 (heredada) | Si | Modelo SFT sin el adaptador DPO |
| Qwen4-35B-A3B (original) | no disponible | no disponible | Apache 2.0 | Si | Modelo base de Alibaba, alineado y censurado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sobreentrenamiento documentado: el run DPO saturó la pérdida hacia el paso 150-250 y el checkpoint publicado (paso 100) se eligió solo por estadísticas de entrenamiento, no por calidad de generación.
- Sin evaluación held-out en el paso 100: la primera evaluación se hizo en el paso 250; nadie ha revisado la calidad de lo que escribe este checkpoint.
- Sin evaluación de calidad de generación de ningún checkpoint.
- El prompt no recibe gradiente: el adaptador se entrenó solo a través de tokens de razonamiento y respuesta, lo que no es DPO estándar y su efecto no se midió.
- El nivel de reasoning effort `high` es una suposición, no un dato del dataset.
- Redondeo estocástico ruidoso: el error de redondeo tiene 2,99× la norma de la actualización, con coseno 0,22-0,64 (mediana 0,30); las completions elegidas puntúan ~5 nats menos que con base + adaptador.
- Riesgo de alucinación: no evaluado; al ser un modelo sin censura y orientado a roleplay, la veracidad factual no es un objetivo del ajuste.
- Idiomas: solo inglés declarado; no hay soporte documentado de castellano.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de calidad y los errores documentados desaconsejan su uso en producción sin validación propia.
- Contenido sin censura: puede generar material sensible; requiere moderación externa en aplicaciones públicas.
- Arquitectura qwen4_moe: el soporte en herramientas de inferencia (vLLM, llama.cpp) no está confirmado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Shifusen/Qwen4-35B-A3B-Uncensored-RP-DPO
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Licencia Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
