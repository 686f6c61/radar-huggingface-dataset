# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts es una cuantizacion del modelo nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 realizada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (NPUs). El modelo base es un transformer hibrido de NVIDIA con arquitectura NemotronH (atencion, Mamba-2 y mezcla de expertos), con 31.577.940.288 parametros totales y 3.000 millones de parametros activos por token, lo que lo situa en la categoria de modelos MoE de tipo "A3B".

La contribucion de esta version es el formato de pesos: los expertos enrutados se almacenan en bfloat4_b (block floating point de 4 bits) y las capas de atencion, las proyecciones de entrada y salida de Mamba-2 y el experto compartido en bfloat8_b, mientras que el resto de tensores permanece en bf16 o float32. El paquete resultante ocupa 19,533 GB frente a los 63,16 GB del modelo BF16 original, con una divergencia media de KL de 0,0328 respecto al BF16 sobre 8.188 posiciones de texto en ingles y coreano.

Es relevante ahora porque permite desplegar un MoE de 30B con 3B activos en hardware Tenstorrent con una perdida de calidad medible y acotada, y porque el repositorio incluye las herramientas de empaquetado (pack_tensix.py) y verificacion (verify_grid.py) necesarias para reproducir el formato. La licencia OpenMDW-1.1 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido NemotronH (atencion + Mamba-2 + MoE), clase NemotronHForCausalLM |
| Parametros totales | 31.577.940.288 |
| Parametros activos | 3.000 millones (aproximado, segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) para expertos enrutados; BFP8 (bfloat8_b) para atencion, Mamba-2 in/out y experto compartido; bf16/float32 para el resto |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (empaquetado Tensix, carpeta bfp4/) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura NemotronH de NVIDIA, que combina capas de atencion con capas de espacio de estado Mamba-2 y capas de mezcla de expertos (MoE) en un mismo backbone. El repositorio declara explicitamente tensores de "mixer" (in_proj) y un experto compartido ademas de los expertos enrutados, lo que confirma la presencia de routing con experto compartido. Los tensores MTP (multi-token prediction) opcionales han sido excluidos y num_nextn_predict_layers se fija a cero, de modo que esta version no soporta decodificacion especulativa basada en MTP.

El proceso de cuantizacion es propio de Xylolabs (tensix-bfp-gptq v0.1.0): los expertos enrutados se comprimen a bfloat4_b y las partes sensibles (atencion, Mamba-2, experto compartido) se mantienen en bfloat8_b, preservando el resto en bf16/float32. La validacion reportada mide la divergencia KL frente al BF16 sobre WikiText-2 test y Wikipedia en coreano (8.188 posiciones), con un valor de 0,0328, comparable al 0,0346 de una cuantizacion Q4_K_M de llama.cpp. No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni la composicion del dataset.

## Capacidades

- Generacion de texto en seis idiomas: ingles, castellano, frances, aleman, italiano y japones.
- Razonamiento y conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Capacidades de codigo y matematicas heredadas del modelo base Nemotron 3.5 Lightning (no verificadas en esta cuantizacion).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta version cuantizada.
- Razonamiento agentico multi-paso: no confirmado en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.
- Vision y audio: no disponibles (pipeline declarado text-generation).
- Ejecucion en NPUs Tenstorrent Tensix mediante ttnn con dtypes bfloat4_b y bfloat8_b.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. El formato bfp4/ esta disenado para cargarse directamente en Tensix mediante ttnn.as_tensor con dtype bfloat4_b o bfloat8_b, lo que permite servir el modelo en NPUs en lugar de GPUs.
- Inferencia de bajo coste en produccion: con 19,5 GB empaquetados y 3B parametros activos por token, el coste computacional por token es mucho menor que el de un denso de 30B, adecuado para servicios de generacion de texto con alta concurrencia.
- Asistencia conversacional multilingue: cubre seis idiomas europeos y japones, util para atencion al cliente en mercados de la UE y Japon con una sola instancia de modelo.
- Generacion de codigo en pipelines: el modelo base esta orientado a tareas de codigo; esta version permite integrarlo en entornos con aceleradores Tenstorrent para autocompletado o generacion de tests.
- Investigacion en cuantizacion: el repositorio incluye pack_tensix.py y verify_grid.py, lo que lo convierte en una referencia reproducible para estudiar el impacto de BFP4 en MoE frente a Q4_K_M.
- Prototipado en entornos con restricciones de memoria: el paquete de 19,5 GB cabe en nodos con DRAM limitada en comparacion con los 63,16 GB del BF16, facilitando pruebas locales.
- Fine-tuning ligero o evaluacion comparativa: la licencia OpenMDW-1.1 permite reutilizar los pesos, y la divergencia KL documentada sirve como linea base para medir degradacion en tareas downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de calidad reportado es la divergencia KL frente al modelo BF16:

| Metrica | bfp4/ (esta version) | Q4_K_M (llama.cpp) | BF16 (referencia) |
|---|---|---|---|
| Tamano empaquetado (GB) | 19,533 | 25,431 | 63,16 |
| KL media vs BF16 | 0,0328 | 0,0346 | 0 |

La KL se calcula sobre 8.188 posiciones de WikiText-2 test (ingles) y Wikipedia en coreano.

## Requisitos de hardware

- VRAM/DRAM estimada: 19,5 GB para los pesos empaquetados en bfp4/; el modelo se carga con dtype="bfloat16" en Transformers, por lo que el consumo en memoria del framework puede ser mayor que el tamano del paquete.
- Acelerador objetivo: NPUs Tenstorrent Tensix mediante tt-metal y ttnn; el repositorio incluye el script pack_tensix.py para empaquetar matrices y verify_grid.py para validar el round-trip.
- GPU: no se documenta soporte especifico de GPU en la model card; la carga via Transformers con device_map="auto" es posible pero no es el objetivo del formato.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el paquete de 19,5 GB esta cerca del limite de GPUs de 24 GB, pero el formato bfloat4_b no es nativo de CUDA.
- Opciones de despliegue: Transformers 5.23.0 (obligatorio, por la implementacion NemotronHForCausalLM), ttnn/tt-metal sobre Tensix, y llama.cpp solo como referencia comparativa (Q4_K_M), no con estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|---|
| Este modelo (Tensix BFP4) | 31,58B | ~3B | no disponible | BFP4/BFP8 safetensors | openmdw-1.1 | Tenstorrent Tensix |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,58B | ~3B | no disponible | BF16 safetensors (63,16 GB) | openmdw-1.1 | GPU/NPU generico |
| Version Q4_K_M del mismo base | 31,58B | ~3B | no disponible | GGUF (25,43 GB) | openmdw-1.1 | CPU/GPU via llama.cpp |

La comparativa se limita al mismo modelo base en distintos formatos porque la informacion disponible no incluye datos de rendimiento frente a otros MoE de tamano similar.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible (KL 0,0328) que puede degradar tareas sensibles como matematicas o codigo; no hay evaluacion downstream publicada.
- El formato esta acoplado a Tenstorrent Tensix; no es portable a CUDA sin conversion y el repositorio no documenta ese camino.
- Requiere Transformers 5.23.0 o superior por la implementacion NemotronHForCausalLM; versiones anteriores no cargaran el modelo.
- Los tensores MTP estan excluidos, por lo que no hay decodificacion especulativa multi-token en esta version.
- La validacion de calidad solo cubre ingles y coreano; los demas idiomas declarados (es, fr, de, it, ja) no tienen metrica de divergencia publicada.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- Licencia OpenMDW-1.1: es necesario revisar sus terminos para uso comercial; el repositorio incluye LICENSE y NOTICE con los cambios respecto al base.
- El modelo tiene 0 likes y 149 descargas, por lo que carece de validacion comunitaria amplia.
- El nombre del repositorio ha cambiado (antes ...-Tenstorrent-Tensix-BFP4); los enlaces antiguos pueden estar obsoletos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tensix-BFP4-Experts
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
