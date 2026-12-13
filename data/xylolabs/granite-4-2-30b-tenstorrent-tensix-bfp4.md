# Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4

## Resumen

Granite-4.2-30b-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo ibm-granite/granite-4.2-30b, desarrollada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura y los pesos del modelo base de IBM en formato BF16, pero sustituye las matrices de atencion y de las capas MLP por representaciones en block floating point de 4 bits (bfloat4_b), reduciendo el peso empaquetado a 17,651 GB frente a los 58,6 GB del repositorio completo.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de lenguaje de 29.276.770.304 parametros (unos 29,3 mil millones) con licencia Apache 2.0 y soporte para doce idiomas; por otro, muestra el estado actual de la cuantizacion de bajo rango de bits orientada a hardware no-GPU, un nicho en el que Tenstorrent compite con soluciones de NVIDIA y AMD. La cuantizacion BFP4 se valida con una divergencia KL media de 0,09391 frente a BF16 sobre 16.216 posiciones de texto en ingles y coreano.

El modelo esta pensado para inferencia de generacion de texto en entornos con NPU Tensix, no para GPU convencional, aunque los pesos pueden cargarse en Transformers con dtype bfloat16 y device_map automatico. La ficha cubre especificaciones, arquitectura, capacidades, casos de uso, requisitos de hardware y limitaciones, indicando explicitamente cuando un dato no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ibm-granite/granite-4.2-30b); cuantizacion block floating point BFP4 en atencion y MLP |
| Parametros totales | 29.276.770.304 (29,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) en atencion y MLP; resto de pesos en bf16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta bfp4/), con metadatos quant4.json e index de safetensors |
| Tamano empaquetado | 17,651 GB (BFP4); repositorio completo 58,6 GB |
| Divergencia KL media vs BF16 | 0,09391 (16.216 posiciones, WikiText-2 y Wikipedia coreana) |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Libreria | transformers, ttnn, tt-metal, tt-forge |
| Descargas | 145 |
| Likes | 0 |
| Creado | 2026-11-12 |
| Actualizado | 2026-12-12 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de IBM (familia Granite 4.2) con 29,3 mil millones de parametros. Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento de tipo GPTQ con representacion block floating point de 4 bits (bfloat4_b) sobre las matrices de atencion y de las capas MLP, manteniendo el resto de tensores en bf16. El resultado se empaqueta para el formato de tiles de ttnn (TILE_LAYOUT) y se distribuye en safetensors con un fichero quant4.json que describe el formato por capa y un indice de pesos.

La validacion de la cuantizacion se realiza midiendo la divergencia KL frente al modelo BF16 en 16.216 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia), tanto en texto plano como aplicando la plantilla de chat. El limite de aceptacion es 1,5 veces la KL de referencia de Q4_K_M; el valor obtenido (0,09391) queda por debajo de ese umbral. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO, por lo que esos datos se consideran no disponibles en esta ficha.

La innovacion tecnica principal es el uso de block floating point de 4 bits compartiendo exponente por bloque, lo que reduce el peso y se adapta a la aritmetica de los nucleos Tensix. El repositorio incluye scripts pack_tensix.py y verify_grid.py para empaquetar matrices y verificar la ida y vuelta de valores en el dispositivo.

## Capacidades

- Generacion de texto en doce idiomas: en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh.
- Razonamiento y respuesta conversacional con plantilla de chat (apply_chat_template).
- Generacion de codigo y matematicas: capacidad heredada del modelo base Granite 4.2, no verificada de forma independiente en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline declarado es text-generation.
- Modo thinking: no disponible en la informacion proporcionada.
- Ejecucion en NPU Tensix mediante ttnn con dtype bfloat4_b y bfloat8_b.
- Carga en Transformers con dtype bfloat16 y device_map automatico.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo esta empaquetado para Wormhole y Blackhole, por lo que encaja en granjas de NPU Tensix donde se quiera servir generacion de texto sin GPU NVIDIA. Se usaria con ttnn y tt-metal cargando la carpeta bfp4/.
- Atencion al cliente multilingue: al soportar doce idiomas y plantilla de chat, puede gestionar conversaciones multi-turno en ingles, castellano, aleman, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino; la ventana de contexto concreta no esta disponible.
- Generacion de codigo en pipelines internos: el modelo base Granite se usa habitualmente para tareas de codigo; esta version cuantizada permite integrarlo en flujos de CI/CD que ya dispongan de NPU Tensix, aunque el soporte de tool calling no esta confirmado.
- Prototipado de bajo coste en hardware no-GPU: con 17,651 GB empaquetados, el modelo cabe en un nodo Tensix y permite experimentar con cuantizacion BFP4 sin depender de GPUs de gama alta.
- Investigacion en cuantizacion: los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y medir la divergencia KL, util para estudiar el impacto de BFP4 en tareas de texto en ingles y coreano.
- Evaluacion comparativa de NPU frente a GPU: sirve como referencia para comparar latencia y calidad de un mismo modelo base ejecutado en Tensix frente a CUDA, siempre que se disponga de la version BF16 del modelo.
- Traduccion y resumen multilingue: con doce idiomas declarados, puede emplearse para resumir o traducir documentos en esos idiomas, aunque la calidad por idioma no se ha verificado en esta ficha.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media vs BF16 | 0,09391 |
| Posiciones evaluadas | 16.216 (WikiText-2 test y Wikipedia coreana) |
| Limite de aceptacion | 1,5 veces la KL de referencia Q4_K_M |
| Tamano empaquetado BFP4 | 17,651 GB |
| Resultados en Blackhole (TT-QuietBox 2) | no disponible (el autor indica que no hay resultado principal aun) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU: el modelo empaquetado ocupa 17,651 GB; en BF16 completo el repositorio es de 58,6 GB.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole (TT-QuietBox 2).
- GPU consumer: no se documenta soporte oficial en GPU consumer; la carga en Transformers con dtype bfloat16 requeriria memoria suficiente para el modelo completo, no confirmada en esta ficha.
- Opciones de despliegue: ttnn / tt-metal / tt-forge para Tensix; Transformers con device_map automatico para carga en bf16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-4.2-30b-Tenstorrent-Tensix-BFP4 | 29,3 mil millones | no disponible | BFP4 (bfloat4_b) | Apache 2.0 | Hugging Face, 145 descargas |
| ibm-granite/granite-4.2-30b (base) | 29,3 mil millones | no disponible | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas cuantizadas Q4_K_M | no disponible | no disponible | Q4_K_M | no disponible | no disponible |

La comparativa con modelos de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada; solo se dispone de la referencia al modelo base y al formato Q4_K_M usado como umbral de validacion.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce divergencia respecto a BF16 (KL media 0,09391); no es equivalente al modelo original y puede degradar tareas sensibles.
- No hay resultados de benchmarks de tareas publicados, por lo que el rendimiento real en MMLU, HumanEval o GSM8K es desconocido.
- No se documenta soporte de tool calling, agentes ni modo thinking; no debe asumirse su disponibilidad.
- El modelo esta optimizado para Tensix; en GPU convencional el rendimiento y el soporte no estan garantizados.
- No hay resultado principal en Blackhole (TT-QuietBox 2); el autor lo indica explicitamente.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, pero inherentes al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE por los cambios introducidos por Xylolabs.
- La longitud de contexto no esta disponible, lo que limita la planificacion de cargas con documentos largos.
- El modelo se creo en 2026-11-12 y se actualizo en 2026-12-12; el ecosistema Tensix es joven y puede requerir versiones especificas de ttnn y tt-metal.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix/blob/main/LICENSE
