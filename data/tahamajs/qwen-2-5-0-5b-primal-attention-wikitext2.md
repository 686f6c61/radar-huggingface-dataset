# tahamajs/qwen-2.5-0.5b-primal-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-primal-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decodificador por el operador `primal_attention` del registro `ATTENTION_REGISTRY` de NeuralOps. El objetivo es validar una atención subcuadrática de tipo kernel asimétrico en representación primal dentro de un transformer causal ya entrenado, midiendo la recuperación de perplejidad tras una destilación de conocimiento en dos etapas sobre WikiText-2.

El modelo mantiene la arquitectura base de Qwen2.5-0.5B (transformer causal con 24 capas, 14 cabezas de consulta y 2 cabezas KV, `head_dim=64`, `hidden_size=896`) pero con un patrón híbrido 3:1 que conserva 6 capas de atención cuadrática completa como anclas en los índices 3, 7, 11, 15, 19 y 23. La perplejidad de validación final es 26,12 en `wikitext-2-raw-v1`, frente a 139,84 tras la cirugía sin destilación.

Su relevancia es metodológica más que de producto: sirve como referencia reproducible de cómo injertar operadores de atención alternativos en modelos preentrenados y cuantificar el coste de recuperación con destilación por capas, todo con licencia MIT y artefactos de pesos de solo 123,89 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2.5 con atencion hibrida 3:1 (`primal_attention` en 18/24 capas, atencion cuadratica completa en 6/24) |
| Parametros totales | No disponible de forma explicita; el checkpoint derivado de Qwen2.5-0.5B ronda los 0,5 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la destilacion se realizo con `seq_len=512`) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (123,89 MB), mas `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugia" de atención mediante `QwenAttentionAdapter`, que mapea las proyecciones de `Qwen2Attention` (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) con expansión automática 7x de cabezas KV cuando es necesario y un contrato de derivación de `o_proj` único. El patrón `hybrid_3_1` intercala tres capas con `primal_attention` por cada capa de atención cuadrática completa, dejando intactas las capas 3, 7, 11, 15, 19 y 23. `PrimalAttention` es un operador neuronal basado en SVD de kernel asimétrico en representación primal; soporta modo causal, bidireccional y cross-attention, pero no GQA nativo ni RoPE.

El entrenamiento consistió en una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`): una primera etapa de alineación con backbone congelado (126 pasos, 54,5 s) que omite `lm_head` y aplica MSE y coseno por capas con peso 0,25, y una segunda etapa de destilación multi-capa de representaciones (288 pasos, 125,4 s) con peso 0,50. En total, 414 pasos en 180,1 s con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando un pico de VRAM de 15.638 MB en autocast FP16 con parámetros maestros del estudiante en FP32. La perplejidad causal pasó de 139,84 (línea base cero-shot tras la cirugía) a 26,12 tras la destilación, una delta de -113,71.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Razonamiento básico y respuesta conversacional de un modelo de 0,5B, limitada por su escala.
- Soporte de modo causal, bidireccional y cross-attention a nivel de operador de atención (según la ficha del módulo).
- No soporta GQA nativo en el operador `primal_attention` (la expansión 7x se gestiona en el adaptador).
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- No se documenta modo de razonamiento extendido ni capacidades de visión o audio.
- Capacidad multilingüe no disponible: la ficha declara únicamente inglés.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint permite reproducir la sustitución de capas de atención en un transformer causal y medir el impacto en perplejidad con un coste de cómputo bajo (414 pasos, 180 s).
- Validación de adaptadores de atención: útil para probar `QwenAttentionAdapter` y el contrato de `o_proj` único antes de aplicar la misma cirugía a modelos mayores de la familia Qwen2.5.
- Experimentos de destilación de conocimiento: sirve como línea base reproducible para comparar estrategias de destilación por capas (MSE, coseno, pesos) sobre un modelo pequeño.
- Benchmarking de perplejidad en WikiText-2: referencia rápida de PPL (26,12) para comparar variantes de atención en el mismo backbone.
- Prototipado de modelos híbridos 3:1: permite estudiar el equilibrio entre capas subcuadráticas y capas cuadráticas de anclaje en tareas de lenguaje.
- Evaluación educativa de operadores de atención: ejemplo didáctico de cómo un operador de kernel SVD primal se integra en un stack Qwen2.5 sin reentrenar desde cero.
- Generación de texto en inglés de baja latencia en entornos con recursos limitados, siempre que se acepte la pérdida de calidad frente al modelo base.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| qwen-2.5-0.5b-primal-attention-wikitext2 | Salesforce/wikitext (`wikitext-2-raw-v1`, validation) | Perplejidad | 26,12 | No |
| qwen-2.5-0.5b-primal-attention-wikitext2 (post-cirugia, pre-destilacion) | Salesforce/wikitext (`wikitext-2-raw-v1`) | Perplejidad | 139,84 | No |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento consumio 15.638 MB de pico en FP16 con parametros maestros FP32. Para inferencia en FP16 de un modelo de 0,5B se espera un consumo muy inferior (del orden de 1-2 GB), aunque no esta documentado.
- GPU recomendadas: no disponible. El entrenamiento se ejecuto en una GPU con al menos 16 GB de VRAM.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 4-8 GB o mas, aunque no hay datos oficiales.
- Opciones de despliegue: `neuralops.hub.load_surgeried_model` para carga directa desde el Hub; tambien es posible cargar el modelo base `Qwen/Qwen2.5-0.5B` con `transformers`, aplicar `apply_qwen_attention_surgery` y cargar `attention_weights.safetensors`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-primal-attention-wikitext2 | ~0,5B | No disponible | PPL 26,12 en WikiText-2 | MIT | Hugging Face (433 descargas) |
| Qwen/Qwen2.5-0.5B (base) | ~0,5B | 32.768 tokens (segun documentacion de Qwen2.5) | No disponible en la informacion proporcionada | Apache 2.0 (segun Qwen2.5) | Hugging Face |
| Otros checkpoints de NeuralOps Attention Zoo | ~0,5B | No disponible | No disponible | MIT | Hugging Face |

No se dispone de datos comparativos de perplejidad del modelo base en las mismas condiciones, por lo que no es posible cuantificar la degradacion exacta frente a Qwen2.5-0.5B original.

## Limitaciones y advertencias

- El checkpoint contiene unicamente pesos de atencion (`attention_weights.safetensors`); requiere cargar el modelo base Qwen2.5-0.5B y aplicar la cirugia de atencion antes de la inferencia.
- La destilacion se realizo exclusivamente sobre WikiText-2 en ingles; el rendimiento en otros dominios o idiomas no esta validado y previsiblemente sera inferior.
- `PrimalAttention` no soporta GQA nativo ni RoPE; la expansion de cabezas KV y el manejo posicional dependen del adaptador, lo que puede introducir discrepancias frente al modelo original.
- La perplejidad de 26,12 no esta verificada (`verified: false`) y corresponde a una unica metrica; no hay evaluaciones de generacion, razonamiento ni codigo.
- El modelo base es de 0,5B, por lo que su capacidad de razonamiento y conocimiento factual es limitada.
- Riesgo de alucinacion propio de un modelo pequeno sin alineacion documentada (no se menciona RLHF ni DPO).
- Licencia MIT en el checkpoint derivado; conviene revisar la licencia del modelo base Qwen2.5-0.5B antes de uso comercial.
- No se documenta compatibilidad con motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que puede complicar el despliegue en produccion.
- El repositorio ocupa 0,1 GB y tiene 433 descargas y 1 like; es un artefacto de investigacion, no un modelo listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-primal-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Politica de uso de IA (TM-AIP v1.1): https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
