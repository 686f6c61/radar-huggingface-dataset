# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs y optimizada especificamente para su ejecucion sobre aceleradores Tenstorrent Tensix. El modelo base es un transformer hibrido de NVIDIA con arquitectura NemotronH (atencion y capas Mamba-2 combinadas) y diseno MoE, con 31.577.940.288 parametros totales y aproximadamente 3.000 millones de parametros activos por token (el sufijo A3B indica esa activacion dispersa).

El problema que resuelve esta variante concreta es el despliegue eficiente del modelo en hardware NPU de Tenstorrent: los pesos se han reempaquetado en formatos de coma flotante por bloques propios del silicio Tensix (bfloat4_b para los expertos enrutados y bfloat8_b para atencion, Mamba-2 y el experto compartido), reduciendo el peso empaquetado a 19,533 GB frente a los 63,16 GB del BF16 original. La ficha es relevante ahora porque demuestra que la cuantizacion BFP4 con GPTQ puede mantener una divergencia KL de 0,0328 frente al BF16, ligeramente mejor que la referencia Q4_K_M de llama.cpp (0,0346), con un ahorro de memoria sustancial.

La relevancia practica esta en el ecosistema: permite servir un modelo de ~31.600 millones de parametros con activacion de ~3.000 millones en placas Tenstorrent mediante tt-metal y ttnn, manteniendo el soporte multilingue del modelo original (ingles, espanol, frances, aleman, italiano y japones) y la licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido NemotronH (atencion + capas Mamba-2) con mezcla de expertos (MoE); cuantizacion BFP4/BFP8 por bloques para Tensix |
| Parametros totales | 31.577.940.288 (~31,6 B) |
| Parametros activos | ~3 B por token (designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (expertos enrutados), bfloat8_b (atencion, Mamba-2 in/out y experto compartido), bf16/float32 para el resto; referencia Q4_K_M en llama.cpp |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con metadatos de cuantizacion en `quant4.json` e indice `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura NemotronH de NVIDIA, un transformer hibrido que intercala capas de atencion con capas de estado espacial Mamba-2, y una capa MoE con expertos enrutados mas un experto compartido. El checkpoint de Xylolabs conserva esa topologia pero reempaqueta los pesos para el silicio Tensix: los expertos enrutados se almacenan en bfloat4_b (formato de coma flotante por bloques de 4 bits con exponente compartido por bloque) y las proyecciones de atencion, las entradas y salidas de Mamba-2 y el experto compartido en bfloat8_b. Los tensores MTP opcionales se han excluido y `num_nextn_predict_layers` se fija a cero.

La cuantizacion se realizo con la herramienta tensix-bfp-gptq v0.1.0 (licencia Apache 2.0), que aplica GPTQ para adaptar los pesos al formato BFP antes del empaquetado. La calidad se midio como divergencia KL frente al BF16 sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,0328 para el paquete bfp4, frente a 0,0346 de Q4_K_M. No se dispone de informacion sobre el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni las fases de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en seis idiomas (en, es, fr, de, it, ja).
- Razonamiento y respuesta conversacional multi-turno, con plantilla de chat aplicable mediante `apply_chat_template`.
- Capacidades de mezcla de expertos con activacion dispersa (~3 B activos), lo que reduce el coste computacional por token frente a un denso de 31,6 B.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades de vision o audio: no disponibles en esta variante (pipeline text-generation).
- Modo thinking explicito: no confirmado en la informacion disponible.
- Inferencia sobre Tenstorrent Tensix mediante ttnn y tt-metal, con empaquetado y verificacion round-trip incluidos.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el paquete bfp4 esta pensado para cargarse en NPUs Tensix con ttnn, permitiendo servir un modelo de 31,6 B en placas que no admitirian el BF16 de 63,16 GB. Se usaria `pack_tensix.py` y `verify_grid.py` para validar el empaquetado antes de produccion.
- Servicio de chat multilingue: al cubrir en, es, fr, de, it y ja, puede atender un asistente conversacional europeo y japones con un unico checkpoint, aplicando la plantilla de chat del tokenizer.
- Generacion de texto en ingles con contexto de calidad: util para resumen, redaccion y extraccion de informacion donde la fidelidad al BF16 importa; la KL de 0,0328 indica una degradacion acotada frente al modelo original.
- Prototipado en investigacion de cuantizacion: sirve como referencia para comparar BFP4 con GPTQ frente a Q4_K_M en terminos de KL, con scripts reproducibles de empaquetado y verificacion.
- Evaluacion de hardware alternativo: equipos que prueban aceleradores no-GPU pueden usar este checkpoint para medir latencia y throughput reales en Tensix sin reentrenar ni recuantizar.
- Integracion en pipelines de transformers: la carga con `AutoModelForCausalLM` y `dtype="bfloat16"` y `device_map="auto"` permite usarlo como cualquier modelo de la libreria, util para pruebas de regresion antes de pasar a la NPU.
- Generacion de codigo: no confirmado de forma especifica en la informacion disponible; el modelo base podria soportarlo, pero esta variante no documenta esa capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la divergencia KL frente al BF16:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| bfp4 (esta variante) | 19,533 | 0,0328 |
| Q4_K_M (llama.cpp) | 25,431 | 0,0346 |
| BF16 (modelo base) | 63,16 | 0 |

La KL se calculo sobre 8.188 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Requisitos de hardware

- VRAM/NPU: el paquete bfp4 ocupa 19,533 GB empaquetado, por lo que requiere al menos ~20 GB de memoria del dispositivo para los pesos, mas overhead de activaciones y cache KV.
- GPU: puede cargarse en GPUs con suficiente memoria via transformers (`device_map="auto"`), aunque el objetivo principal es Tenstorrent Tensix; no se especifican modelos de GPU concretos en la informacion disponible.
- Consumer GPU: no confirmado; 19,5 GB de pesos exceden la VRAM de la mayoria de GPUs de consumo de 16 GB, aunque podrian caber en variantes de 24 GB o superiores si el runtime lo permite (no verificado).
- Despliegue: transformers 5.23.0 o superior con `NemotronHForCausalLM`; en Tensix, ttnn y tt-metal con `pack_tensix.py` y `verify_grid.py`; opcion alternativa Q4_K_M para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta variante (Xylolabs) | 31,6 B totales / ~3 B activos | no disponible | safetensors BFP4/BFP8 | OpenMDW-1.1 | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,6 B totales / ~3 B activos | no disponible | safetensors BF16 | OpenMDW-1.1 | Hugging Face |
| Q4_K_M (llama.cpp) del mismo base | 31,6 B totales / ~3 B activos | no disponible | GGUF Q4_K_M | OpenMDW-1.1 | Hugging Face / llama.cpp |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada; las unicas alternativas documentadas son el BF16 original y la cuantizacion Q4_K_M del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia respecto al BF16 (KL 0,0328); en tareas sensibles a la precision puede degradarse la calidad frente al modelo original.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; los cambios de esta variante se documentan en `NOTICE` y los scripts en `CODE_LICENSE` (Apache 2.0).
- El checkpoint esta optimizado para Tensix; usarlo en GPU o CPU requiere el camino de transformers y no aprovecha el empaquetado BFP, por lo que el rendimiento puede no ser representativo.
- Los tensores MTP se han excluido y `num_nextn_predict_layers` es cero, lo que desactiva la decodificacion especulativa multi-token si el modelo base la soportaba.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son heredados del modelo base, que no se detalla aqui.
- Longitud de contexto no especificada en esta ficha; conviene consultar la model card del modelo base antes de disenar aplicaciones con contexto largo.
- Soporte de tool calling, agentes y modo thinking no confirmado en esta variante.
- El idioma coreano se uso en la evaluacion KL pero no figura en la lista oficial de idiomas soportados (en, es, fr, de, it, ja).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
