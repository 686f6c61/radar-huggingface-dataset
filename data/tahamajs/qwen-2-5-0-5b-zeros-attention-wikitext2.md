# tahamajs/qwen-2.5-0.5b-zeros-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-zeros-attention-wikitext2` es un checkpoint experimental publicado por tahamajs (Hoosha AI) sobre el modelo base Qwen2.5-0.5B de Alibaba. En lugar de ser un fine-tuning convencional, el repositorio contiene únicamente pesos de atención: se ha aplicado una "cirugía" arquitectónica que sustituye los bloques de atención originales del decoder por el operador `ZeroSAttention` (Zero-Mean Linear Attention, una atención lineal subcuadrática) del registro `ATTENTION_REGISTRY` de la librería NeuralOps. El patrón de sustitución es híbrido 3:1, con 18 de las 24 capas transplantadas y 6 capas cuadráticas originales conservadas como anclas en los índices 3, 7, 11, 15, 19 y 23.

Tras la cirugía, el modelo se reentrenó mediante destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split de validación), reduciendo la perplejidad de 406888,29 a 656,20 en 221 pasos (180,2 segundos de entrenamiento). El resultado es una pieza de investigación sobre atención subcuadrática y destilación de representaciones, no un modelo listo para producción: la perplejidad final sigue siendo muy alta para un LM de 0,5B y el checkpoint requiere cargar el modelo base Qwen2.5-0.5B y aplicar la cirugía antes de inyectar los pesos.

Su relevancia es metodológica: demuestra un flujo reproducible para evaluar operadores de atención alternativos dentro de un transformer preentrenado, con telemetría completa de las dos fases de destilación y pesos de solo 114,86 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 con atención híbrida 3:1: 18/24 capas con `ZeroSAttention` (atención lineal de media cero) y 6/24 capas con atención cuadrática original en índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | Heredados de Qwen2.5-0.5B (no se indica cifra exacta en la información disponible; el artefacto de pesos de atención pesa 114,86 MB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card (el entrenamiento usó `seq_len=512`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 114,86 MB), más `config.json` (2,2 KB), `tokenizer.json` (10,89 MB) y `training_metrics.json` (372 B) |

Detalles de la configuración de atención: 14 cabezas de query, 2 cabezas KV, `head_dim=64`, `hidden_size=896`, con expansión automática 7x de cabezas KV mediante `QwenAttentionAdapter` y contrato de bypass de `o_proj` único.

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder causal con GQA (14 query heads / 2 KV heads) y RoPE. Sobre él se aplica `apply_qwen_attention_surgery` con el patrón `hybrid_3_1`: cada bloque de tres capas sustituidas va seguido de una capa cuadrática intacta, lo que mantiene 6 capas de atención estándar como anclas. El módulo `ZeroSAttention` soporta causalidad autoregresiva, bidireccionalidad, cross-attention, GQA nativo y RoPE, y es un operador de atención personalizado (`is_custom_attention`).

El entrenamiento es una destilación de conocimiento en dos etapas, sin RLHF ni DPO. La etapa 0 (baseline tras la cirugía, sin entrenar) alcanza una perplejidad causal de 406888,29 en `wikitext-2-raw-v1`. La etapa 1 (alineación con backbone congelado) ejecuta 67 pasos en 54,3 segundos con `lm_head` bypassado y pérdida de MSE + coseno por capa a peso 0,25. La etapa 2 (destilación de representaciones multicapa) ejecuta 154 pasos en 125,6 segundos con MSE + coseno a peso 0,50. En total, 221 pasos en 180,2 segundos con `seq_len=512`, `grad_accum=4` y `topk=64`, usando autocast FP16 con parámetros maestros del estudiante en FP32 y un pico de VRAM de 17333 MB. La perplejidad final es 656,20 (delta de -406232,09).

## Capacidades

- Generación de texto causal autoregresiva en inglés, con la misma interfaz que Qwen2.5-0.5B una vez aplicada la cirugía y cargados los pesos.
- Conversación de un solo turno o multi-turno básica (pipeline `text-generation`, tags `conversational`), aunque la calidad está degradada respecto al modelo base.
- Atención lineal subcuadrática en 18 de 24 capas, lo que reduce la complejidad asintótica frente a la atención cuadrática en las capas sustituidas.
- Soporte de GQA nativo y RoPE en el operador `ZeroSAttention`.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre atención subcuadrática: el checkpoint permite reproducir y auditar la sustitución de atención en un transformer preentrenado con telemetría completa (PPL pre y post destilación, pasos, tiempos, VRAM), útil para comparar operadores del registro `ATTENTION_REGISTRY`.
- Benchmarking de operadores de atención: sirve como punto de partida para medir coste y calidad de `ZeroSAttention` frente a atención cuadrática en un modelo de 0,5B, con WikiText-2 como referencia reproducible.
- Destilación de conocimiento experimental: las dos etapas (alineación con backbone congelado y destilación multicapa) son un recipe reutilizable para recuperar modelos tras cirugía arquitectónica, aplicable a otros modelos base de la familia Qwen.
- Docencia y formación técnica: ejemplo didáctico de cómo se inyecta un módulo de atención alternativo en un modelo de Hugging Face mediante `QwenAttentionAdapter` y `load_surgeried_model`.
- Prototipado de inferencia eficiente en entornos con poca memoria: el artefacto de pesos de atención ocupa 114,86 MB y el modelo completo cabe en una GPU consumer, lo que facilita experimentos de latencia y throughput sin infraestructura grande.
- Evaluación de la degradación por cirugía: permite cuantificar cuánta perplejidad se pierde al sustituir 18 de 24 capas de atención y cuánta se recupera con 221 pasos de destilación, como referencia para decidir si merece la pena el operador en modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Causal Language Modeling | `Salesforce/wikitext` (`wikitext-2-raw-v1`, validation) | Perplejidad | 656,20 |

Telemetría de entrenamiento declarada:

| Métrica / etapa | Valor | Notas |
|---|---:|---|
| PPL causal pre-KD (etapa 0) | 406888,29 | Baseline zero-shot tras la cirugía |
| PPL causal post-KD | 656,20 | Perplejidad final de validación |
| Delta de perplejidad | -406232,09 | Recuperación tras destilación |
| Etapa 1 (alineación con backbone congelado) | 67 pasos (54,3 s) | `lm_head` bypassado; MSE + coseno por capa (0,25) |
| Etapa 2 (destilación multicapa) | 154 pasos (125,6 s) | MSE + coseno por capa (0,50) |
| Pasos y tiempo totales | 221 pasos / 180,2 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico de GPU | 17333 MB | Autocast FP16 con parámetros maestros en FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-0.5B en FP16 ocupa aproximadamente 1 GB de pesos; con overhead de activaciones y KV cache, la inferencia cabe holgadamente en 2-4 GB de VRAM. La cifra de 17333 MB corresponde al pico de entrenamiento (destilación), no a inferencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en FP16; el entrenamiento de destilación registrado usó una GPU con al menos 17,3 GB (clase RTX 4090 o superior).
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores en FP16; también en cuantizaciones de 4 bits si se generan (no se distribuyen cuantizaciones en el repositorio).
- Opciones de despliegue: la carga estándar requiere `transformers` más `apply_qwen_attention_surgery` del repositorio NeuralOps, o la API `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos es un safetensors parcial de atención, no un checkpoint completo de HF, por lo que estas herramientas no lo cargarían directamente.
- Latencia y throughput estimados: no disponibles. El único dato de tiempo es el entrenamiento (180,2 s para 221 pasos con `seq_len=512`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-zeros-attention-wikitext2` | Base Qwen2.5-0.5B (cifra exacta no disponible) | No disponible | 656,20 (validation, declarada por el autor) | MIT | Hugging Face, requiere cirugía con NeuralOps |
| Qwen/Qwen2.5-0.5B | 0,5B (aprox.) | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face, carga directa con `transformers` |
| Otros modelos de 0,5B con atención subcuadrática | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el modelo base Qwen2.5-0.5B no es posible con los datos disponibles: la model card no incluye la perplejidad de WikiText-2 del base, por lo que no se puede cuantificar la pérdida exacta atribuible a la cirugía más allá del delta interno de destilación. Tampoco se han identificado en la información proporcionada alternativas públicas equivalentes con atención lineal en el mismo tamaño.

## Limitaciones y advertencias

- La perplejidad final de 656,20 en WikiText-2 es muy alta para un modelo de 0,5B, lo que indica una calidad de generación degradada respecto a un LM entrenado de forma convencional; no es adecuado para producción sin validación adicional.
- El repositorio contiene solo pesos de atención (`attention_weights.safetensors`), no un checkpoint completo: es obligatorio cargar Qwen/Qwen2.5-0.5B y aplicar `apply_qwen_attention_surgery` con el patrón `hybrid_3_1` antes de cargar los pesos, y el código de cirugía vive en el repositorio NeuralOps, no en el paquete estándar de `transformers`.
- El entrenamiento se realizó únicamente sobre WikiText-2 con `seq_len=512` y 221 pasos; no hay evidencia de generalización a otras distribuciones ni de capacidades de instrucción o conversación.
- Idiomas: solo inglés según los metadatos; el soporte multilingüe de Qwen2.5 no está garantizado tras la cirugía y la destilación.
- Riesgo de alucinación: alto, derivado de la perplejidad elevada y del entrenamiento limitado a un corpus pequeño.
- Sesgos: no se documentan sesgos específicos en la información disponible; al heredar el tokenizador y el modelo base de Qwen2.5-0.5B, es razonable esperar los sesgos del corpus original, pero no hay análisis publicado.
- Licencia MIT: permite uso comercial según los términos del repositorio, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse por separado antes de cualquier uso comercial.
- La métrica de perplejidad está marcada como `verified: false` en el model-index; no ha sido verificada de forma independiente.
- No se documenta compatibilidad con herramientas de despliegue estándar (vLLM, TGI, llama.cpp, Ollama) ni se distribuyen cuantizaciones.
- El pico de VRAM de entrenamiento (17333 MB) es elevado para un modelo de 0,5B y refleja el coste de la destilación con parámetros maestros en FP32, no el de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-zeros-attention-wikitext2
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
