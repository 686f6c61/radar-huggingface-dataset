# Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4

## Resumen

Esta ficha describe `Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4`, una cuantizacion del modelo `ibm-granite/granite-4.2-30b` de IBM, adaptada especificamente para su ejecucion en aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole). El trabajo lo firma Xylolabs, que publica los pesos cuantizados en formato block floating point de 4 bits (bfloat4_b) junto con utilidades de empaquetado y verificacion para el stack `tt-metal`/`ttnn`.

El modelo base es un transformer de 29.276.770.304 parametros (aproximadamente 29,3 mil millones), orientado a generacion de texto y con soporte para doce idiomas. La contribucion de esta version no es arquitectonica sino de despliegue: reduce el peso de 58,55 GB en BF16 a 17,651 GB empaquetado, manteniendo una divergencia KL media de 0,09391 frente al BF16 de referencia, lo que la situa en un rango de calidad comparable a una cuantizacion Q4_K_M de llama.cpp (0,07629).

Es relevante para desarrolladores que trabajan con hardware de Tenstorrent, ya que permite servir un modelo de casi 30B en NPUs Tensix con un formato nativo del hardware y sin depender de GPUs NVIDIA. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base IBM Granite 4.2); pesos cuantizados en block floating point bfloat4_b |
| Parametros totales | 29.276.770.304 (29,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; resto de tensores en bf16; referencia Q4_K_M incluida como comparacion |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con `quant4.json` e `model.safetensors.index.json` para el mapeo de shards |

## Arquitectura y entrenamiento

El modelo subyacente es `ibm-granite/granite-4.2-30b`, un transformer denso de 29,3B parametros publicado por IBM. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; estos datos deben consultarse en la model card del modelo base.

La innovacion de esta version es el pipeline de cuantizacion `tensix-bfp-gptq` de Xylolabs, que aplica block floating point de 4 bits a las matrices de atencion y MLP mientras mantiene el resto de tensores en bf16. El formato bfloat4_b es nativo de las NPUs Tensix, lo que permite cargar los pesos directamente en `ttnn` con `TILE_LAYOUT` y `DRAM_MEMORY_CONFIG`. El repositorio incluye `pack_tensix.py` y `verify_grid.py` para empaquetar las matrices y verificar el round-trip de los valores empaquetados contra el tensor original en float.

## Capacidades

- Generacion de texto en doce idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Razonamiento y respuesta a instrucciones heredados del modelo base Granite 4.2.
- Generacion de codigo y matematicas (capacidades del modelo base, no verificadas de forma independiente en esta cuantizacion).
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Compatibilidad con `transformers` mediante `AutoModelForCausalLM` en modo bfloat16.
- Ejecucion nativa en NPUs Tenstorrent Tensix (Wormhole y Blackhole) a traves de `ttnn` y `tt-metal`.
- Tool calling y capacidades de agente: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar el modelo en NPUs Wormhole o Blackhole usando `ttnn.as_tensor` con `bfloat4_b`, aprovechando el formato nativo del hardware para servir inferencia sin GPUs NVIDIA.
- Sustitucion de cuantizaciones Q4_K_M en entornos con NPU: el modelo ofrece un tamano empaquetado de 17,651 GB y una KL media de 0,09391, cercana a la referencia Q4_K_M (0,07629), lo que lo hace viable cuando el objetivo es reducir huella de memoria sin salir del ecosistema Tensix.
- Generacion de texto multilingue: con doce idiomas soportados, se puede usar en pipelines de traduccion, resumen o redaccion asistida para mercados europeos y asiaticos.
- Prototipado en `transformers`: la carga en bfloat16 con `device_map="auto"` permite validar el comportamiento del modelo en GPU antes de portarlo a la NPU.
- Verificacion de cuantizaciones: los scripts `pack_tensix.py` y `verify_grid.py` permiten auditar que los valores empaquetados coinciden con el tensor original, util en pipelines de validacion de modelos cuantizados.
- Investigacion en eficiencia de inferencia: sirve como banco de pruebas para comparar BFP4 frente a Q4_K_M en terminos de divergencia KL y calidad de generacion sobre WikiText-2 y Wikipedia en coreano.
- Servicio de chat con plantilla: al soportar `apply_chat_template`, se puede integrar en asistentes conversacionales que requieran contexto multi-turno.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL frente al BF16 de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| `bfp4/` (esta version) | 17,651 | 0,09391 |
| BF16 (base) | 58,55 | 0 |
| Q4_K_M (llama.cpp) | 17,721 | 0,07629 |

La KL se calcula sobre 16.216 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con y sin plantilla de chat. El limite de aceptacion fijado por el autor es 1,5 veces la KL de la referencia Q4_K_M.

## Requisitos de hardware

- VRAM/DRAM estimada: 17,651 GB para los pesos BFP4 empaquetados; en modo `transformers` con `dtype="bfloat16"` se necesita espacio para la representacion en bf16, considerablemente mayor.
- GPU recomendadas: no disponible; el destino principal es NPU Tenstorrent Tensix (Wormhole, Blackhole).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el tamano de 17,651 GB empaquetado no cabe en GPUs de 8-12 GB y requiere al menos 24 GB para la version BFP4 en memoria.
- Opciones de despliegue: `transformers` (bfloat16), `ttnn`/`tt-metal` sobre Tensix, scripts `pack_tensix.py` y `verify_grid.py`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.2-30b-Tenstorrent-Tensix-BFP4 | 29,3B | no disponible | BFP4 safetensors | Apache 2.0 | Hugging Face |
| granite-4.2-30b (base, BF16) | 29,3B | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face |
| granite-4.2-30b Q4_K_M (llama.cpp) | 29,3B | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos de 30B con cuantizacion para Tensix.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,09391 frente al BF16, superior a la de Q4_K_M (0,07629); puede haber degradacion en tareas sensibles a la precision.
- El formato bfloat4_b es especifico de las NPUs Tensix; no es portable a GPUs sin reconversion.
- No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que la calidad real en tareas downstream no esta cuantificada.
- No se detalla la longitud de contexto soportada ni el comportamiento en contextos largos.
- Riesgo de alucinacion y sesgos heredados del modelo base Granite 4.2; no se documentan mitigaciones adicionales en esta version.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero `NOTICE` por los cambios introducidos por Xylolabs.
- La fecha de creacion del repositorio (2026-11-12) y la actualizacion (2026-12-04) deben verificarse contra el estado actual del modelo base antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix/blob/main/LICENSE
