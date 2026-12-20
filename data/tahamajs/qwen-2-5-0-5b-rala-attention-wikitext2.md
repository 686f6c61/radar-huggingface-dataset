# tahamajs/qwen-2.5-0.5b-rala-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-rala-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder por el operador `RALALinearAttention` (Rank-Augmented Linear Attention, RALA) del registro `ATTENTION_REGISTRY` de NeuralOps. El objetivo del experimento es evaluar si una atención subcuadrática de rango aumentado puede reemplazar la atención cuadrática estándar de Qwen2 manteniendo la funcionalidad del modelo tras un proceso de destilación de conocimiento en dos etapas.

El modelo se entrena sobre WikiText-2 (`Salesforce/wikitext`, split `wikitext-2-raw-v1`) y publica únicamente los pesos de atención (`attention_weights.safetensors`, 124,39 MB), no un checkpoint completo listo para usar de forma autónoma: para ejecutarlo hay que cargar la base Qwen2.5-0.5B, aplicar la cirugía de atención con `apply_qwen_attention_surgery` y cargar después los pesos. La perplexity declarada en validación es de 121.980.150,39, un valor que indica que el proceso de destilación no ha convergido y que el modelo no es apto para uso en producción.

Es relevante ahora como artefacto de investigación sobre arquitecturas de atención eficiente y como ejemplo reproducible de sustitución modular de bloques de atención en modelos preentrenados, no como alternativa funcional a Qwen2.5-0.5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 con atención híbrida: 18/24 capas con `RALALinearAttention` y 6/24 capas con atención cuadrática completa (índices 3, 7, 11, 15, 19, 23), patrón `hybrid_3_1` |
| Parametros totales | No disponible (heredados de Qwen2.5-0.5B; el repo solo publica pesos de atención de 124,39 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero el checkpoint no declara contexto propio) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; la model card usa FP16 en el ejemplo de carga) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (solo pesos de atención), más `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen2.5-0.5B, un transformer decoder con 24 capas, `hidden_size=896`, 14 cabezas de query, 2 cabezas KV (GQA) y `head_dim=64`. Sobre esa base se aplica una cirugía de atención con patrón `hybrid_3_1`: se transplantan 18 de las 24 capas con `rala_attention` mediante `QwenAttentionAdapter`, que expande las cabezas KV 7x (de 2 a 14) cuando es necesario y aplica el contrato de bypass de `o_proj` única. Las 6 capas restantes conservan atención cuadrática completa como anclas. `RALALinearAttention` soporta causalidad, bidireccionalidad y cross-attention, pero no GQA nativo ni RoPE.

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre WikiText-2: una etapa 1 de alineación con backbone congelado (4 pasos, 55,1 s, con `lm_head` bypassado y pérdida MSE + coseno por capa con peso 0,25) y una etapa 2 de destilación de representaciones multicapa (9 pasos, 128,1 s, peso 0,50). En total, 13 pasos de optimización en 183,8 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 21.553 MB en FP16 autocast y parámetros maestros en FP32. El delta de perplexity entre el estado previo y posterior a la destilación es +0,00, es decir, la destilación no mejora el resultado base tras la cirugía.

## Capacidades

- Generación de texto causal autorregresiva (pipeline `text-generation`), heredada de la base Qwen2.5-0.5B.
- Atención causal, bidireccional y cross-attention a nivel de módulo `RALALinearAttention`.
- Capacidad multilingüe: limitada al inglés según la model card.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- El estado de entrenamiento (13 pasos, perplexity de 1,22e8) sugiere que las capacidades prácticas de generación están gravemente degradadas respecto a la base.

## Casos de uso

- Investigación en atención subcuadrática: servir como punto de partida reproducible para estudiar si RALA puede sustituir atención cuadrática en modelos Qwen2 y cómo afecta al rendimiento por capa.
- Experimentos de cirugía modular de atención: el patrón `hybrid_3_1` y el adaptador `QwenAttentionAdapter` permiten comparar configuraciones alternativas (por ejemplo, más o menos capas ancla) sobre la misma base.
- Benchmarking de operadores de atención: usar el checkpoint como entrada en pipelines que midan perplexity, latencia y memoria de `RALALinearAttention` frente a `Qwen2Attention` en condiciones controladas.
- Docencia y divulgación técnica: ilustrar cómo se realiza una sustitución quirúrgica de bloques en un transformer preentrenado y qué métricas de telemetría se registran (PPL pre/post, pasos, VRAM).
- Validación de infraestructura NeuralOps: probar la carga vía `load_surgeried_model` y el flujo de pesos parciales (`strict=False`) en entornos de desarrollo.
- Reproducción de experimentos de destilación: reutilizar la configuración de dos etapas (alineación con backbone congelado y destilación multicapa) como plantilla para otros modelos pequeños.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling | `Salesforce/wikitext` (`wikitext-2-raw-v1`, validation) | Perplexity | 121.980.150,39 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El valor de perplexity es varios órdenes de magnitud superior al de Qwen2.5-0.5B base, lo que confirma que el modelo no ha recuperado su calidad tras la cirugía y la destilación.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma específica para el checkpoint. Como referencia, la base Qwen2.5-0.5B en FP16 ocupa aproximadamente 1 GB de pesos; el proceso de destilación reportado consumió un pico de 21.553 MB en FP16 autocast con parámetros maestros en FP32.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cargar la base en FP16 junto con los pesos de atención; el entrenamiento documentado requiere una GPU de gama alta (el pico de 21,5 GB sugiere A100 40GB, H100 o similar).
- Cabe en GPU de consumo: sí, la inferencia de la base de 0,5B cabe en RTX 3060, RTX 4060, RTX 4090 y similares; el entrenamiento no.
- Opciones de despliegue: carga vía `transformers` + `apply_qwen_attention_surgery` + `safetensors`, o mediante `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el operador RALA es personalizado y los pesos publicados son parciales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-rala-attention-wikitext2` | Base 0,5B (pesos de atención de 124,39 MB) | No disponible | 121.980.150,39 (validation) | MIT | Hugging Face, requiere cirugía previa |
| `Qwen/Qwen2.5-0.5B` | 0,49B | 32.768 tokens | No disponible en la información | Apache 2.0 | Hugging Face, checkpoint completo |
| `Qwen/Qwen2.5-1.5B` | 1,54B | 32.768 tokens | No disponible en la información | Apache 2.0 | Hugging Face, checkpoint completo |
| `meta-llama/Llama-3.2-1B` | 1,24B | 131.072 tokens | No disponible en la información | Llama 3.2 Community License | Hugging Face, checkpoint completo |

La comparativa relevante es frente a la base Qwen2.5-0.5B: este checkpoint no la supera y no es autónomo (necesita la base para cargarse). Frente a alternativas de tamaño similar, carece de benchmarks públicos más allá de la perplexity y su licencia MIT es más permisiva que la de Llama 3.2, pero su estado de entrenamiento lo desaconseja para cualquier uso práctico.

## Limitaciones y advertencias

- Perplexity de validación de 121.980.150,39: el modelo no ha convergido y la generación de texto será de baja calidad o incoherente.
- Delta de perplexity tras la destilación de +0,00: las dos etapas de KD no han producido mejora medible.
- Solo se publican pesos de atención (`attention_weights.safetensors`); el checkpoint no es autónomo y requiere cargar Qwen2.5-0.5B y aplicar la cirugía antes de la inferencia.
- `RALALinearAttention` no soporta GQA nativo ni RoPE; el adaptador fuerza una expansión 7x de cabezas KV, lo que puede alterar el comportamiento posicional respecto a la base.
- Idiomas: solo inglés declarado; no hay evaluación multilingüe.
- Riesgo de alucinación: alto por el estado de entrenamiento; no usar en producción.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero la base Qwen2.5-0.5B tiene su propia licencia Apache 2.0 que debe respetarse al combinarlos.
- Caveat de producción: el operador de atención es personalizado y depende de la librería `neuralops`; no hay soporte documentado en motores de inferencia estándar.
- El autor del modelo y la organización citada en la model card (Hoosha AI) no coinciden con el usuario del repositorio (`tahamajs`); conviene verificar la procedencia antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-rala-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
