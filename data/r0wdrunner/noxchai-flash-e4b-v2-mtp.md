# r0wdrunner/noxchai-flash-e4b-v2-mtp

## Resumen

NoxchAI-Flash-E4B v2 MTP es un modelo borrador (*drafter*) de 4 capas para decodificacion especulativa basado en Multi-Token Prediction (MTP), desarrollado por el usuario r0wdrunner. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que un modelo objetivo de mayor tamano —en concreto `r0wdrunner/noxchai-flash-e4b-v2`— verifica en paralelo, acelerando la inferencia sin alterar la distribucion de salida del modelo grande.

Con 23,17 millones de parametros (27,55 MB en GGUF Q8_0), el modelo se ha entrenado de extremo a extremo con auto-condicionamiento KV acoplado en dos pasos sobre 23.488 trayectorias on-policy de traduccion al checheno. Su relevancia radica en que demuestra que un drafter de bajo coste puede elevar la tasa de acierto Top-1 del paso 1 del 22,72 % al 69,93 % respecto al campeon previo, lo que se traduce directamente en menos pasos de verificacion y mayor throughput.

La arquitectura es un transformer de 4 capas con `lm_head` exacto de 48.000 tokens (`use_ordered_embeddings = false`), que corrige un fallo de divisibilidad por centroides de 2.048 en vocabularios de 48K presente en versiones anteriores. La licencia es Apache 2.0, heredada de `google/gemma-4-E4B-it-assistant`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas con Multi-Token Prediction (MTP) y auto-condicionamiento KV acoplado en 2 pasos |
| Parametros totales | 23.172.612 (23,17 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF, 27,55 MB); safetensors en el repo |
| Idiomas soportados | Checheno (ce), ingles (en), aleman (de), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo de 4 capas que implementa Multi-Token Prediction con auto-condicionamiento KV acoplado exacto en dos pasos. En el paso 1, la entrada combina el embedding del token actual con el estado oculto previo (`[E(x_t), h_{t-1}]`) y estados KV compartidos (`shared_kv_states`). En el paso 2, se aplica una rollout con `post_projection` para predecir el token siguiente de forma condicionada por la propia prediccion del paso 1. Este diseno permite que el drafter proponga dos tokens por iteracion con una coherencia interna superior a la de un MTP convencional.

El entrenamiento se realizo de extremo a extremo sobre 23.488 trayectorias on-policy generadas por `NoxchAI-Flash-E4B v2.0` en tareas de traduccion al checheno. La `lm_head` es exacta sobre un vocabulario de 48.000 tokens, con `use_ordered_embeddings = false`, lo que elimina el fallo de divisibilidad por centroides de 2.048 que afectaba a vocabularios de 48K en implementaciones upstream. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Prediccion especulativa de tokens (drafter) para el modelo objetivo `r0wdrunner/noxchai-flash-e4b-v2`.
- Multi-Token Prediction en dos pasos con auto-condicionamiento KV acoplado.
- Generacion de texto condicionada por el contexto del modelo objetivo (no autonomo).
- Soporte multilingue limitado a checheno, ingles, aleman y ruso, con foco principal en traduccion al checheno.
- Integracion en pipelines de decodificacion especulativa (por ejemplo, vLLM con speculative decoding o llama.cpp con drafter MTP).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Aceleracion de inferencia en produccion: el modelo actua como drafter en un pipeline de decodificacion especulativa junto a `noxchai-flash-e4b-v2`, reduciendo el numero de pasos de verificacion del modelo objetivo. Su tasa de acierto Top-1 del 69,93 % en el paso 1 lo hace adecuado para cargas de generacion de texto en tiempo real.
- Traduccion automatica al checheno: al haberse entrenado sobre trayectorias de traduccion a ese idioma, el drafter propone tokens especialmente alineados con la distribucion del modelo objetivo en esta tarea, acelerando la generacion de traducciones largas.
- Servicio de bajo coste en GPU consumer: con 27,55 MB en Q8_0, el drafter cabe en cualquier GPU moderna y puede desplegarse junto al modelo objetivo en una unica RTX 4090 o incluso en GPUs de gama media, sin penalizacion de memoria apreciable.
- Evaluacion de tecnicas de decodificacion especulativa: sirve como referencia reproducible para investigar MTP con auto-condicionamiento KV, comparando tasas de acierto Top-1 y Top-3 frente a drafters convencionales.
- Despliegue en entornos con latencia estricta: en aplicaciones de chat o atencion al cliente donde el modelo objetivo debe responder en menos de un segundo, el drafter reduce el tiempo por token al anticipar dos tokens por iteracion.
- Investigacion multilingue de bajos recursos: el modelo puede emplearse para estudiar como la decodificacion especulativa se comporta en idiomas de bajos recursos como el checheno, donde los drafters genericos suelen tener tasas de acierto bajas.
- Prototipado de pipelines de inferencia en llama.cpp: al distribuirse en GGUF Q8_0, se integra facilmente en flujos de prueba con llama.cpp y Ollama para validar configuraciones de speculative decoding antes de pasar a produccion.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las tasas de acierto del drafter frente al campeon previo:

| Metrica | Campeon previo | NoxchAI-Flash-E4B v2 MTP |
|---|---|---|
| Step-1 Top-1 match | 22,72 % | 69,93 % |
| Step-1 Top-3 match | No disponible | 84,93 % |
| Step-2 self-conditioned Top-1 match | 22,0 % | 66,72 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 27,55 MB en Q8_0 GGUF; en safetensors, alrededor de 46 MB en FP16 (23,17 M parametros x 2 bytes).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre puede alojar el drafter; se recomienda una RTX 4090, A100 o H100 cuando se ejecuta junto al modelo objetivo `noxchai-flash-e4b-v2`.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090), ya que el drafter ocupa decenas de megabytes.
- Opciones de despliegue: llama.cpp (formato GGUF Q8_0), vLLM con speculative decoding, Ollama y TGI si el backend soporta drafters MTP.
- Latencia y throughput estimados: no disponibles. La mejora de throughput depende del modelo objetivo y de la tasa de aceptacion real, que la model card situa en torno al 69,93 % en el paso 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoxchAI-Flash-E4B v2 MTP | 23,17 M | No disponible | Top-1 69,93 % (step 1) | Apache 2.0 | Hugging Face |
| Drafters MTP genericos para Gemma | No disponible | No disponible | No disponible | No disponible | No disponible |
| Drafters EAGLE / EAGLE-2 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de drafters comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- El modelo no es autonomo: solo funciona como drafter de `noxchai-flash-e4b-v2`; usarlo con otro modelo objetivo degrada la tasa de acierto.
- El entrenamiento se limita a 23.488 trayectorias de traduccion al checheno, por lo que su rendimiento fuera de esa tarea y de los idiomas ce, en, de y ru no esta garantizado.
- Riesgo de alucinacion: al ser un drafter, los tokens propuestos se verifican contra el modelo objetivo, pero una tasa de aceptacion baja incrementa la latencia en lugar de reducirla.
- No se documentan sesgos conocidos, pero el sesgo del modelo base `google/gemma-4-E4B-it-assistant` puede propagarse a traves de las trayectorias de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones heredadas del modelo base de Google.
- Caveat de produccion: la correccion `use_ordered_embeddings = false` es especifica para vocabularios de 48K; en otros vocabularios puede no ser necesaria o incluso perjudicial.
- No hay informacion sobre longitud de contexto soportada ni sobre el comportamiento con secuencias muy largas.

## Enlaces

- Hugging Face: https://huggingface.co/r0wdrunner/noxchai-flash-e4b-v2-mtp
- Modelo objetivo: https://huggingface.co/r0wdrunner/noxchai-flash-e4b-v2
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-assistant
