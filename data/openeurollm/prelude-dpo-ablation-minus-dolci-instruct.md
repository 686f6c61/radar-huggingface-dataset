# openeurollm/prelude-dpo-ablation-minus-dolci-instruct

## Resumen

prelude-dpo-ablation-minus-dolci-instruct es un checkpoint de investigación publicado por OpenEuroLLM, un consorcio europeo centrado en el desarrollo de modelos de lenguaje abiertos. Se trata de un ajuste por preferencias mediante DPO (Direct Preference Optimization) sobre el modelo prelude-sft-ablation-minus-dolci-instruct, que a su vez deriva de prelude-base. El modelo emplea una arquitectura transformer decoder-only de tipo qwen3 con 9.090 millones de parámetros, 36 capas y un contexto de entrenamiento de hasta 16.384 tokens.

El modelo forma parte de un experimento de ablación sobre mezclas de datos de SFT y DPO. Concretamente, evalúa el efecto de aplicar DPO a un modelo SFT entrenado sin los datos Dolci en su etapa instruct, manteniendo el resto de la configuración constante respecto a los otros tres modelos de la familia. Es, por tanto, una pieza de un estudio comparativo más amplio y no un modelo final destinado a producción.

Su relevancia es fundamentalmente metodológica: permite a investigadores analizar cómo influye la composición del dataset de preferencias (pares de reward modeling, Dolci y seguridad) en el comportamiento final, con transparencia total sobre hiperparámetros, datos y hardware empleado (8 nodos de 4 H100 en MareNostrum 5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, tipo qwen3 |
| Parametros totales | 9.093.567.488 (9,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (secuencia más larga en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repo) |
| Idiomas soportados | no disponible (el dataset DPO incluye Dolci-Instruct en inglés y pares de reward modeling) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 36 capas, tamaño oculto de 4096 y feed-forward de 12288. La atención usa 32 cabezas con grouped-query attention de 8 cabezas key-value. Los embeddings de entrada y salida no están atados. El tokenizador es el OpenEuroLLM de 256k entradas, con los tokens especiales de Qwen3 (aproximadamente 262k entradas en total) y plantilla de chat en formato Qwen3.

El entrenamiento DPO se aplicó sobre todos los pesos con pérdida sigmoide y beta 0.01, durante 1 época (1962 pasos) con lotes de 128 pares de preferencia y secuencia máxima de 16.384 tokens. Se usó learning rate 1e-6 con decaimiento coseno y warmup del 3%, optimizador AdamW sin weight decay, precisión bfloat16 y semilla 42. El modelo de referencia fue el checkpoint SFT de partida, con log-probabilidades precalculadas una sola vez. El software empleado fue TRL 1.17.1 (DPOTrainer), PyTorch FSDP2, Accelerate y Flash Attention 3. La pérdida pasó de 0.693 al inicio a 0.229 al final (media de los últimos 10 pasos).

Los datos de preferencia totalizan aproximadamente 251.146 pares: 123.073 del subconjunto difícil de pares de reward modeling de Prelude (tau 0.2, descontaminado), 123.073 de Dolci-Instruct-DPO en inglés (descontaminado) y 5.000 pares de seguridad de WildGuardMix (mitad prompts dañinos, mitad benignos). Los pares con prompts de 16.384 tokens o más fueron eliminados. El modo de razonamiento proviene de la etapa SFT; la etapa DPO no utilizó instrucción de thinking.

## Capacidades

- Generación de texto conversacional con plantilla de chat en formato Qwen3.
- Modo de razonamiento explícito mediante etiquetas think, activable o desactivable con instrucciones `/think` y `/no_think` al final del system prompt (por defecto razona).
- Razonamiento multi-paso derivado de la etapa SFT, aunque no reforzado específicamente en DPO.
- Alineación con preferencias humanas en estilo de respuesta, merced al entrenamiento DPO.
- Comportamiento de seguridad reforzado mediante los pares de WildGuardMix.
- Soporte multilingüe: no confirmado explícitamente; el dataset DPO incluye principalmente inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Investigación sobre alineación: el modelo sirve como punto de comparación en estudios de ablación para medir el impacto de excluir datos Dolci del SFT sobre el resultado del DPO. Es su uso principal y previsto.
- Análisis de mezclas de datos de preferencias: permite aislar el efecto de los pares de reward modeling frente a los de Dolci y seguridad en el comportamiento final del modelo.
- Evaluación de seguridad en modelos abiertos: los pares de WildGuardMix permiten estudiar la respuesta ante prompts dañinos y benignos en un contexto controlado.
- Reproducibilidad de pipelines DPO: la documentación exhaustiva de hiperparámetros, hardware y datos facilita replicar el entrenamiento en entornos con FSDP2 y TRL.
- Experimentos académicos de razonamiento: el modo think permite comparar respuestas con y sin cadena de razonamiento sobre el mismo checkpoint.
- Generación de texto en inglés para tareas conversacionales de investigación: adecuado para prototipos y evaluación interna, no para producción sin validación adicional.
- Estudio de degradación generativa: la existencia de la variante antidegen permite comparar el efecto de pares anti-degeneración sobre este mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, en torno a 20-24 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 9-10 GB de pesos; en 4 bits, alrededor de 5-6 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas para bf16: NVIDIA A100 (40/80 GB), H100 (80 GB), L40S (48 GB) o RTX 4090 (24 GB, justo para contextos cortos).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con bf16 y contexto limitado, o en GPUs de 16 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF (no se proporciona GGUF en el repo).
- Latencia y throughput estimados: no disponibles. El entrenamiento se realizó en 8 nodos de 4 H100 (64 GB) durante aproximadamente 10 horas para 1962 pasos de DPO.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Etapa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prelude-dpo-ablation-minus-dolci-instruct (este) | 9,09B | 16.384 | DPO sobre SFT sin Dolci instruct | Apache 2.0 | Hugging Face |
| prelude-dpo-ablation-all-data | 9,09B (misma arquitectura) | 16.384 | DPO sobre SFT con todos los datos | Apache 2.0 | Hugging Face |
| prelude-dpo-ablation-minus-dolci-think | 9,09B (misma arquitectura) | 16.384 | DPO sobre SFT sin Dolci think | Apache 2.0 | Hugging Face |
| prelude-dpo-ablation-minus-dolci-instruct-antidegen | 9,09B (misma arquitectura) | 16.384 | DPO con pares anti-degeneración adicionales | Apache 2.0 | Hugging Face |

La comparación más informativa es interna a la familia de ablación de OpenEuroLLM, ya que comparten arquitectura, tokenizador y configuración DPO, y solo difieren en el punto de partida SFT o en los datos de preferencia. No se dispone de benchmarks públicos que permitan comparar con modelos externos de tamaño similar.

## Limitaciones y advertencias

- Es un checkpoint de investigación de una etapa intermedia de entrenamiento; el propio autor indica explícitamente que no es un modelo final.
- No se han publicado evaluaciones de benchmarks, por lo que se desconoce su rendimiento real en tareas estándar.
- Riesgo de alucinación inherente a modelos de 9B sin evaluación específica de factualidad.
- Idiomas soportados no documentados; el dataset DPO es mayoritariamente en inglés, lo que puede degradar el rendimiento en castellano u otras lenguas.
- Sesgos potencialmente heredados de los datos de reward modeling, Dolci y WildGuardMix, sin auditoría publicada.
- El modo de razonamiento proviene del SFT y no fue reforzado en DPO; su calidad puede variar.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación no se recomienda su despliegue en producción sin validación adicional.
- La información de la model card está truncada en la sección de límites, por lo que pueden existir advertencias adicionales no recogidas aquí.
- Sin soporte documentado de tool calling ni capacidades de agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude-dpo-ablation-minus-dolci-instruct
- Modelo SFT de partida: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-dolci-instruct
- Modelo base del SFT: https://huggingface.co/openeurollm/prelude-base
- Variante con todos los datos: https://huggingface.co/openeurollm/prelude-dpo-ablation-all-data
- Variante sin Dolci think: https://huggingface.co/openeurollm/prelude-dpo-ablation-minus-dolci-think
- Variante antidegeneración: https://huggingface.co/openeurollm/prelude-dpo-ablation-minus-dolci-instruct-antidegen
- SFT con todos los datos: https://huggingface.co/openeurollm/prelude-sft-ablation-all-data
- SFT sin Dolci think: https://huggingface.co/openeurollm/prelude-sft-ablation-minus-dolci-think
