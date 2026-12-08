# neusemi/Qwen4-35B-A3B-w8a8

## Resumen

Qwen4-35B-A3B-w8a8 es un checkpoint publicado en Hugging Face por el usuario neusemi bajo el identificador `neusemi/Qwen4-35B-A3B-w8a8`. Por su nomenclatura, el modelo corresponde a una variante de la familia Qwen4 con arquitectura Mixture of Experts (MoE), aproximadamente 35.000 millones de parametros totales y unos 3.000 millones de parametros activos por token (el sufijo "A3B" asi lo indica). El sufijo "w8a8" sugiere una cuantizacion de pesos y activaciones a 8 bits, orientada a reducir el espacio en memoria y acelerar la inferencia en hardware compatible.

El repositorio ocupa 84,4 GB, un tamano coherente con un modelo MoE de ~35B parametros almacenado en precision de 8 bits junto con posibles artefactos adicionales (tokenizador, configuracion, ficheros auxiliares). El checkpoint fue creado el 7 de diciembre de 2026 y actualizado un dia despues, sin que se hayan publicado descargas ni una model card sustantiva en el momento de redactar esta ficha.

La relevancia de este modelo radica en su formato cuantizado w8a8: si la cuantizacion esta bien implementada, permite desplegar un MoE de gran capacidad en GPUs con menos VRAM que la version en bf16, manteniendo un throughput alto gracias a la activacion dispersa de expertos. No obstante, al tratarse de una publicacion de un tercero (no oficial de Alibaba/Qwen), conviene tratarla con cautela hasta verificar procedencia, licencia y calidad de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun nomenclatura del nombre |
| Parametros totales | ~35.000 millones (inferido del nombre) |
| Parametros activos | ~3.000 millones (inferido del sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w8a8 (pesos y activaciones a 8 bits), segun nombre del repositorio |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 84,4 GB; presumiblemente safetensors u otro formato compatible con el runtime de cuantizacion) |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura interna mas alla de lo que sugiere el nombre: un transformer con capas MoE, aproximadamente 35B parametros totales y ~3B activos por token. El sufijo "w8a8" indica cuantizacion de pesos y activaciones a 8 bits, una tecnica habitual para reducir el coste de memoria y aprovechar kernels enteros en GPUs modernas (por ejemplo, a traves de librerias como vLLM, TensorRT-LLM o SGLang con soporte de cuantizacion INT8/FP8).

No hay informacion disponible sobre el dataset de entrenamiento, numero de tokens, composicion, ni sobre si se aplicaron tecnicas de RLHF, DPO u otros ajustes de alineamiento en este checkpoint concreto. Tampoco se detalla si la cuantizacion w8a8 se realizo con calibracion estatica, dinamica o mediante un esquema de precision mixta, ni que framework se empleo para generarla. Al ser una publicacion de un tercero, se desconoce si los pesos derivan de un checkpoint oficial de Qwen4 o de una variante intermedia.

## Capacidades

- Generacion de texto y razonamiento general, asumiendo que hereda las capacidades del modelo base Qwen4 en el que se basa.
- Capacidad de procesamiento de codigo y matematicas, presumiblemente equivalente al modelo original, aunque no verificado en este checkpoint.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles; el modelo base Qwen suele cubrir varios idiomas, pero no se especifica en esta publicacion.
- Modo thinking o razonamiento extendido: no confirmado.
- Vision o audio: no disponible.

## Casos de uso

- Despliegue en produccion con VRAM limitada: la cuantizacion w8a8 reduce el peso en memoria frente a bf16, lo que permite servir un MoE de ~35B en GPUs de 40-48 GB con margen para cache KV, si el contexto lo permite.
- Servicio de inferencia de alto throughput: al activar solo ~3B parametros por token, el coste computacional por token es bajo, adecuado para APIs con muchas peticiones concurrentes.
- Procesamiento por lotes de documentos largos: si el contexto es amplio (no confirmado), podria emplearse para resumen y extraccion sobre corpus extensos.
- Asistente de codigo en IDE o pipelines CI/CD: si hereda las capacidades del base, podria integrarse en tareas de autocompletado, revision y generacion de tests.
- Razonamiento asistido en entornos con requisitos de latencia moderada: util para clasificacion, extraccion estructurada y generacion de respuestas en dominios acotados.
- Experimentacion e investigacion: como checkpoint cuantizado para estudiar el impacto de w8a8 en calidad y velocidad frente al modelo original.
- Fine-tuning ligero o adaptadores: si el formato lo permite, servir como base para LoRA/QLoRA sobre tareas especificas, aunque la cuantizacion puede limitar opciones de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 84,4 GB, aunque el peso efectivo en memoria al cargar en w8a8 seria menor; aun asi, para servir el modelo con cache KV es probable que se requieran al menos 40-48 GB de VRAM en un unico dispositivo, o bien sharding en varias GPUs.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o multiples GPUs consumer de 24 GB (RTX 4090) con tensor parallelism.
- ¿Cabe en consumer GPU? Probablemente no en una sola RTX 4090 (24 GB) sin cuantizacion adicional y sin contexto reducido; podria requerir dos o mas GPUs.
- Opciones de despliegue: vLLM, SGLang o TensorRT-LLM si soportan el esquema w8a8 del checkpoint; llama.cpp/Ollama solo si existe una conversion GGUF, no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-w8a8 (este) | ~35B | ~3B | no disponible | no disponible | Hugging Face (neusemi) |
| Qwen3-30B-A3B | ~30B | ~3B | 32k-128k segun variante | Apache 2.0 (variantes oficiales) | Hugging Face (Qwen) |
| Mixtral 8x7B | ~46B | ~12B | 32k | Apache 2.0 | Hugging Face (Mistral) |
| DeepSeek-V2-Lite | ~16B | ~2,4B | 32k | MIT | Hugging Face (DeepSeek) |

Nota: la comparativa se basa en categorias de tamano y arquitectura MoE; los datos de rendimiento del checkpoint evaluado no estan disponibles y no se ha verificado su equivalencia con el modelo base Qwen4.

## Limitaciones y advertencias

- Procedencia no oficial: el checkpoint lo publica un tercero (neusemi), no el equipo oficial de Qwen; no hay garantia sobre la integridad de los pesos ni sobre la fidelidad al modelo original.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base antes de cualquier despliegue en produccion.
- Riesgo de degradacion por cuantizacion: w8a8 puede introducir perdida de calidad frente a bf16, especialmente en tareas de razonamiento o codigo; no hay evaluaciones publicadas que lo cuantifiquen.
- Sin model card: no hay informacion sobre datos de entrenamiento, sesgos conocidos, idiomas soportados ni limitaciones declaradas por el autor.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluaciones especificas no se puede acotar su magnitud.
- Compatibilidad de despliegue incierta: no se especifica el formato exacto de pesos ni los kernels necesarios para aprovechar w8a8; puede requerir configuracion manual en vLLM/SGLang.
- Repositorio de gran tamano (84,4 GB): descarga y almacenamiento costosos; considerar verificacion de checksums.
- Sin descargas ni validacion comunitaria: 0 descargas en el momento de la ficha, lo que reduce la confianza en su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/neusemi/Qwen4-35B-A3B-w8a8
