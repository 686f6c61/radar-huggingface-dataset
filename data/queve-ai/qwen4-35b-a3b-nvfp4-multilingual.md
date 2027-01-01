# queve-ai/Qwen4-35B-A3B-NVFP4-multilingual

## Resumen

Qwen4-35B-A3B-NVFP4-multilingual es un merge de pesos publicado por el usuario queve-ai que combina tres piezas de terceros: el modelo base Qwen4-35B-A3B de Qwen (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun el propio identificador), la cuantizacion NVFP4 realizada por RadixArk y una LoRA de correccion multilingue de LPFchan, ya fusionada en los pesos. El problema que aborda es concreto: el modelo base mezcla ocasionalmente palabras de otro idioma (casi siempre chino o ingles) dentro de respuestas en castellano, y esta build reduce esa tasa de forma medible sin necesidad de cargar una LoRA en runtime, algo que los motores de inferencia no siempre soportan sobre mezclas de expertos.

Es relevante porque permite desplegar el modelo en motores como vLLM con cuantizacion de 8 bits (NVFP4/ModelOpt) y plantillas de tool calling y razonamiento ya definidas, con pesos que incorporan la correccion de idioma de serie. La autoria del modelo subyacente es de Qwen; queve-ai solo fusiona y mide el resultado. La ficha detalla las metricas publicadas por el autor, incluida la advertencia de que la LoRA empeora la mezcla de idiomas en ingles con razonamiento activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun el identificador qwen4_moe y las etiquetas del repo |
| Parametros totales | 35.000 millones (segun el identificador Qwen4-35B-A3B; recuento sin verificar por el autor del repo) |
| Parametros activos | 3.000 millones (segun el identificador A3B) |
| Longitud de contexto | Hasta 262.144 tokens en la configuracion de 1Cat-vLLM; hasta 131.072 tokens con `--max-model-len 131072` en la receta de vLLM para GB10 |
| Tipos de cuantizacion | NVFP4 (formato de 4 bits para GPUs NVIDIA Blackwell y posteriores) con ModelOpt; capas `lm_head` sin cuantizar en BF16 |
| Idiomas soportados | Espanol e ingles (declarados en la model card); el comportamiento en otros idiomas no esta medido |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 ficheros de pesos; 46,9 GB de tamano total del repo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. Incluye una cabeza de prediccion multi-token (MTP) que acelera la generacion y se conserva intacta tras el merge; el autor indica que la tasa de aceptacion de la decodificacion especulativa no cambia. Las capas `lm_head` se mantienen en BF16 y no fueron cuantizadas en el proceso NVFP4.

El proceso de creacion consistio en aplicar la LoRA de correccion multilingue de LPFchan (revision v3.2, `b34eb577a3a488f593a992c8f7a2f82cbf940a67`) sobre la base NVFP4 de RadixArk (revision `b5e5f103d0413640b83981af5b9cb932fd0e6d53`) mediante la formula `W + scale · (alpha / r) · B · A` con escala 1,0. La LoRA solo afecta a `lm_head`, por lo que solo cambia el fichero `model-00010-of-00011.safetensors` (SHA-256 antes: `090252248c2837f16c172572f091256ec74f6af20f6911c111b66f9273f3168e`; despues: `1219f0b6fb524bfed89c2d7722b9c7bdd3c4cc3c8a9cfe4a4b0365c1e97612c6`). Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en espanol e ingles con soporte de modo de razonamiento explicito (plantillas con `enable_thinking`).
- Capacidad de vision por imagen, segun la etiqueta de pipeline image-text-to-text del repositorio.
- Tool calling y function calling mediante los parsers `qwen4` (vLLM reciente) y `qwen3_coder` (1Cat-vLLM), con `--enable-auto-tool-choice`.
- Soporte de agentes multi-paso; el autor menciona pruebas con 216 tareas de agente, con 212 resueltas frente a 208 sin la LoRA en una V100S.
- Decodificacion especulativa con MTP (`num_speculative_tokens` entre 3 y 4 en las recetas publicadas).
- Cache de prefijos y cache KV en fp8 en el despliegue con vLLM.
- Capacidad multilingue limitada en la practica: la LoRA reduce la mezcla de idiomas en castellano, pero el autor solo ha medido espanol e ingles.

## Casos de uso

- Atencion al cliente en castellano: el uso principal que motiva la correccion es evitar que se cuelen palabras en chino o ingles en respuestas al usuario; el autor mide una reduccion de la tasa de mezcla del 29,9 % al 6,7 % en castellano sin razonamiento.
- Despliegue en DGX Spark u otras estaciones GB10: la receta publicada para vLLM con 30 GiB de cache KV y `--kv-cache-dtype fp8` esta pensada para estos equipos.
- Inferencia sobre GPUs Volta (Tesla V100S 32 GB): existe una receta concreta con `queveai/vllm-volta:1.6.1`, `--dtype half` y `--tp 2` que permite servir el modelo en dos tarjetas.
- Agentes y automatizacion con tool calling: el modelo se ha evaluado en tareas de agente (216 tareas, 212 resueltas) con casi el mismo resultado que sin la LoRA.
- Generacion de codigo asistida con spec decoding: la cabeza MTP se mantiene y su aceptacion no cambia segun el autor, lo que permite decodificacion especulativa con `num_speculative_tokens` de 3 a 4.
- Flujos con razonamiento activado en castellano: el modo reasoning con LoRA reduce la mezcla de idiomas del 29,4 % al 7,7 % en las pruebas del autor.
- Tareas con contexto muy largo: soporta hasta 262.144 tokens en 1Cat-vLLM, lo que permite ingestar documentos extensos o historiales de conversacion largos (requiere memoria KV suficiente).
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), aunque no hay metricas publicadas del comportamiento multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay cifras de MMLU, HumanEval, GSM8K ni similares). El autor si publica mediciones de mezcla de idiomas y de calidad de tareas de agente:

| Metrica | Sin LoRA | Con LoRA (estos pesos) | Hardware |
|---|---|---|---|
| Espanol, sin razonamiento | 29,9 % | 6,7 % | Tesla V100S (705 y 1.410 respuestas) |
| Espanol, con razonamiento | 29,4 % | 7,7 % | Tesla V100S (705 y 705) |
| Ingles, sin razonamiento | 3,6 % | 2,8 % | Tesla V100S (1.410 y 1.410) |
| Ingles, con razonamiento | 6,2 % | 11,5 % | Tesla V100S (1.410 y 1.410) |
| Espanol, sin razonamiento | 68,8 % | 12,9 % | GB10 (80 y 240) |
| Tareas de agente | 208 resueltas | 212 resueltas | Tesla V100S (216 tareas) |
| Mismo subconjunto de 80 preguntas libres | 59,6 % | 13,1 % | Tesla V100S |

Las metricas de mezcla de idiomas en castellano provienen del detector automatico; las de ingles se revisaron manualmente para eliminar falsos positivos. En un conjunto de 250 preguntas y 8 tareas pequenas de agente el autor no aprecio diferencias de calidad. Con `presence_penalty` 1,5 la mezcla empeora (16,0 % en V100S y 26,3 % en GB10 en castellano sin razonamiento).

## Requisitos de hardware

- El repositorio ocupa 46,9 GB en safetensors NVFP4. No se especifica la VRAM exacta de inferencia en la informacion disponible; las recetas publicadas usan dos Tesla V100S de 32 GB con tensor parallelism 2, y una GPU GB10 (DGX Spark y similares) con 30 GiB asignados a cache KV.
- Recomendadas segun las recetas: GB10 para vLLM con NVFP4, o dos V100S 32 GB con `queveai/vllm-volta:1.6.1` y `--dtype half`. No hay datos de despliegue en RTX 4090 ni en A100/H100.
- Cabe en consumer GPU: no hay informacion especifica; la cuantizacion NVFP4 exige GPUs Blackwell para el formato nativo y las V100 se usan con `--dtype half` y tensor parallelism.
- Opciones de despliegue: vLLM (imagen reciente con parsers `qwen4`, la 0.35.0 no los incluye) o 1Cat-vLLM (`queveai/vllm-volta:1.6.1`) para Volta.
- La tabla de n-gramas del modelo ocupa alrededor de 20 GB de memoria de sistema en vLLM (33,5 GB de memoria compartida en uso con el modelo cargado) y unos 19 GiB en 1Cat-vLLM entre sus dos procesos.
- Latencia y throughput: el autor registra de 10 a 30 tokens/s con cuatro peticiones simultaneas cuando los pesos solo estan en disco, y unos 350 tokens/s una vez cargados en memoria de sistema (en 1Cat-vLLM). Con la configuracion de 12 GiB de cache KV y 8 chats sin pausas mas 4 agentes, en la peor hora 1 de cada 100 respuestas tardo mas de 30 s en arrancar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| queve-ai/Qwen4-35B-A3B-NVFP4-multilingual | 35.000 millones (3.000 activos) | hasta 131.072 en GB10 y 262.144 en 1Cat-vLLM | reduce mezcla de idiomas en castellano; empeora en ingles con razonamiento | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 (base NVFP4) | 35.000 millones (3.000 activos) | no disponible | sin correccion multilingue | Apache 2.0 (hereda del base) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base original) | 35.000 millones (3.000 activos) | no disponible | referencia del autor; recomendado para ingles con razonamiento | Apache 2.0 | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA (solo `lm_head`) | no disponible | corrige la mezcla de idiomas | no disponible | Hugging Face |

Los datos de contexto y rendimiento de los repositorios base y de la LoRA no aparecen en la informacion proporcionada. El propio autor recomienda usar el modelo original si el uso principal es ingles con razonamiento.

## Limitaciones y advertencias

- La LoRA no elimina la mezcla de idiomas: en castellano queda entre un 6,7 % y un 12,9 % segun la configuracion y el hardware medido.
- En ingles con razonamiento activado la LoRA empeora la mezcla de idiomas (6,2 % sin LoRA frente a 11,5 % con LoRA). El autor recomienda el modelo original para ese caso.
- Dejar `presence_penalty` a 0; con 1,5 empeora sensiblemente la mezcla (16,0 % en V100S y 26,3 % en GB10 en castellano sin razonamiento).
- Solo se ha medido el comportamiento en espanol e ingles; la eficacia de la LoRA en otros idiomas no esta evaluada.
- Las cifras de castellano provienen de un detector automatico; las de ingles se revisaron manualmente por si habia falsos positivos.
- Riesgo de alucinacion: no hay datos publicados en la informacion disponible.
- La cuantizacion NVFP4 tiene soporte nativo en GPUs NVIDIA Blackwell; en Volta se usa `--dtype half` con tensor parallelism.
- El despliegue requiere imagenes de vLLM con parsers `qwen4` (la 0.35.0 no los incluye); con 1Cat-vLLM se usan la version 1.6.0/1.6.1 y parsers `qwen3`.
- Con los pesos solo en disco la primera generacion es muy lenta (10-30 tokens/s con cuatro peticiones); conviene leer los `.safetensors` antes de servir.
- La tabla de n-gramas consume alrededor de 20 GB de memoria de sistema y debe tenerse en cuenta en el dimensionamiento del servidor.
- Licencia Apache 2.0: el uso comercial esta permitido, pero el modelo base es de Qwen y el autor solo fusiona pesos; conviene revisar la licencia y las condiciones de los repositorios de origen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/queve-ai/Qwen4-35B-A3B-NVFP4-multilingual
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- LoRA de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Estudio y recetas de despliegue: https://queve-ai.github.io/engines-models/latest/
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
