# tahamajs/qwen-2.5-0.5b-routing-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-routing-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (Mohammad Taha Majlesi / Hoosha AI) ha sustituido quirurgicamente parte de los bloques de atencion del decoder por un operador propio denominado `RoutingAttention`, perteneciente al registro `ATTENTION_REGISTRY` del proyecto NeuralOps. El modelo no se distribuye completo: el repositorio contiene unicamente los pesos de atencion (`attention_weights.safetensors`, 59,29 MB) que deben cargarse sobre el modelo base original tras aplicar la cirugia de atencion.

El objetivo es validar una atencion subcuadratica basada en agrupamiento por contenido (clustering) para atencion dispersa, y comprobar si un modelo pequeno de 0,5B parametros puede recuperar su calidad tras reemplazar la atencion cuadratica original mediante destilacion de conocimiento en dos etapas sobre WikiText-2. El resultado declarado es una perplejidad de validacion de 146,99 en `wikitext-2-raw-v1`, partiendo de una linea base post-cirugia de 146.289,08.

Es relevante como pieza de investigacion reproducible sobre atenciones alternativas y destilacion modular, no como modelo listo para produccion: la arquitectura resultante es hibrida (18 de 24 capas con `RoutingAttention` y 6 capas cuadraticas ancla) y el propio modulo declara que no soporta atencion causal autoregresiva nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de Qwen2.5 con atencion hibrida `hybrid_3_1`: 18/24 capas con `RoutingAttention` y 6/24 capas cuadraticas ancla en indices [3, 7, 11, 15, 19, 23] |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B; el repo solo contiene 59,29 MB de pesos de atencion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con `seq_len=512`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (solo `attention_weights.safetensors`; requiere el modelo base `Qwen/Qwen2.5-0.5B`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, con 24 capas, `hidden_size=896`, 14 cabezas de query, 2 cabezas KV y `head_dim=64`. Sobre esa base se aplica un patron de cirugia `hybrid_3_1` mediante el adaptador `QwenAttentionAdapter`, que sustituye 18 de las 24 capas por `RoutingAttention` (expansion automatica 7x de cabezas KV cuando es necesario y contrato de un unico `o_proj`) y conserva 6 capas cuadraticas completas como anclas. El modulo `RoutingAttention` implementa atencion dispersa mediante agrupamiento por contenido, declara soporte bidireccional, cross-attention y GQA nativo, y no declara soporte de atencion causal ni de RoPE.

El entrenamiento consiste en una destilacion de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`). La etapa 1 (alineamiento con backbone congelado) ejecuta 124 pasos en 54,3 s con `lm_head` desactivado y perdida MSE y coseno por capa con peso 0,25. La etapa 2 (destilacion multi-capa de representaciones) ejecuta 283 pasos en 125,6 s con MSE y coseno por capa con peso 0,50. En total son 407 pasos en 180,2 s, con `seq_len=512`, `grad_accum=4` y `topk=64`, usando autocast FP16 con parametros maestros del estudiante en FP32 y un pico de VRAM de 15.066 MB. La perplejidad causal pasa de 146.289,08 antes de la destilacion a 146,99 al finalizar.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base Qwen2.5-0.5B, condicionada a la carga correcta de los pesos de atencion sobre el checkpoint original.
- Razonamiento basico, codigo y matematicas heredados del modelo base, aunque degradados respecto al Qwen2.5-0.5B original por la sustitucion de atencion.
- Conversacion multi-turno (pipeline declarado `text-generation` y tag `conversational`).
- Atencion dispersa por agrupamiento de contenido (`RoutingAttention`) con soporte bidireccional, cross-attention y GQA nativo a nivel de modulo.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun la metadata del repositorio.

## Casos de uso

- Investigacion en atenciones subcuadraticas: reproducir el experimento de cirugia `hybrid_3_1` sobre Qwen2.5-0.5B y medir el impacto en perplejidad frente a la atencion cuadratica original.
- Validacion de pipelines de destilacion modular: usar las dos etapas (alineamiento con backbone congelado y destilacion multi-capa) como referencia para otros modelos del registro NeuralOps.
- Prototipado de operadores de atencion en el ecosistema NeuralOps: cargar el checkpoint con `neuralops.hub.load_surgeried_model` y comparar `RoutingAttention` con otras claves del `ATTENTION_REGISTRY`.
- Experimentos academicos de eficiencia: analizar el coste y la calidad de sustituir 18 de 24 capas por atencion dispersa frente a mantener la atencion cuadratica completa.
- Evaluacion de robustez post-cirugia: medir la caida de calidad en tareas de generacion de texto corto (el entrenamiento usa `seq_len=512`) antes de plantear despliegues mayores.
- Reproducibilidad de resultados: verificar la perplejidad declarada de 146,99 en `wikitext-2-raw-v1` con el script de evaluacion del proyecto NeuralOps.

## Benchmarks y rendimiento

| Modelo | Dataset / split | Metrica | Valor | Verificado |
|---|---|---|---|---|
| qwen-2.5-0.5b-routing-attention-wikitext2 | Salesforce/wikitext (`wikitext-2-raw-v1`, validation) | Perplexity (Causal LM) | 146,99 | No |

Datos adicionales de telemetria declarados por el autor:

| Metrica | Valor |
|---|---|
| Perplejidad causal pre-destilacion (Stage 0) | 146.289,08 |
| Perplejidad causal post-destilacion | 146,99 |
| Delta de perplejidad | -146.142,09 |
| Pasos totales / tiempo | 407 pasos / 180,2 s |
| Pico de VRAM | 15.066 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint de atencion ocupa 59,29 MB y debe sumarse a los pesos completos de Qwen2.5-0.5B (aproximadamente 1 GB en FP16).
- VRAM de entrenamiento declarada: pico de 15.066 MB con autocast FP16 y parametros maestros en FP32.
- GPU recomendadas: no disponible; por tamano del modelo base, cabria en GPU consumer con al menos 4 GB de VRAM en FP16, aunque no se han publicado pruebas.
- Cabe en GPU consumer: previsiblemente si (modelo de 0,5B), sin datos oficiales de latencia ni throughput.
- Opciones de despliegue: `neuralops.hub.load_surgeried_model` (API propia del proyecto) o carga manual con `transformers` + `apply_qwen_attention_surgery` del repositorio NeuralOps. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-routing-attention-wikitext2 | 0,5B | No disponible | 146,99 (validation) | MIT | Hugging Face (solo pesos de atencion) |
| Qwen/Qwen2.5-0.5B | 0,5B | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |
| Otras variantes NeuralOps del registro | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de perplejidad para el modelo base Qwen2.5-0.5B ni para otras variantes del registro NeuralOps en la informacion proporcionada, por lo que no es posible cuantificar la degradacion respecto al original.

## Limitaciones y advertencias

- El modulo `RoutingAttention` declara `supports_causal = No`, lo que plantea dudas sobre la coherencia de la generacion autoregresiva pese a que el checkpoint se presenta como `text-generation`.
- El repositorio no contiene el modelo completo: solo `attention_weights.safetensors` (59,29 MB). Es obligatorio cargar el modelo base `Qwen/Qwen2.5-0.5B` y aplicar la cirugia antes de cargar los pesos.
- La perplejidad de 146,99 no esta verificada (`verified: false` en el model-index) y procede unicamente del autor.
- El entrenamiento se limita a WikiText-2 con `seq_len=512`, por lo que el comportamiento en contextos largos o dominios distintos no esta caracterizado.
- Idioma soportado unicamente ingles; no hay evaluacion multilingue.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.
- Licencia MIT, permisiva para uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe respetarse al combinarlos.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al tratarse de un modelo de 0,5B y con atencion modificada, la fiabilidad en tareas de razonamiento es limitada.
- No es un modelo recomendado para produccion sin validacion previa: es un artefacto de investigacion sobre atencion dispersa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-routing-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de benchmarks: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
