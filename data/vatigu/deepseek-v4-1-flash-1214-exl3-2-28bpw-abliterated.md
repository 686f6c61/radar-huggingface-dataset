# Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated es una cuantizacion EXL3 (formato trellis de exllamav3) a 2,28 bits por peso de media de un DeepSeek-V4.1-Flash-1214 previamente "abliterado" (eliminacion de la direccion de rechazo) por un tercero. El modelo base es un Mixture-of-Experts (MoE) desarrollado por DeepSeek y publicado bajo licencia MIT; este repositorio, mantenido por el usuario Vatigu, no reentrena ni modifica la abliteracion, solo repaqueta y cuantiza el checkpoint resultante.

La relevancia practica del paquete es que comprime un modelo de gran tamano hasta un total de 346 GiB, disenado para caber en una unica GPU Blackwell de 96 GB (RTX PRO 6000) junto con unos 128 GB de RAM de host. La cuantizacion es mixta: expertos enrutados en EXL3 trellis (18 capas a 2,5 bpw y 22 a 2,0 bpw), tabla Engram (n-gram) en F8_E4M3 con escalas E8M0, proyecciones densas y de atencion conservadas en MXFP8 nativo sin recuantizar, drafter MTP en 4 bits y proyector de vision en BF16.

El modelo esta orientado a generacion de texto en ingles sin filtros de rechazo, con soporte de decodificacion especulativa (drafter MTP) y capacidad multimodal de vision. Su publicacion incluye artefactos de auditoria (`abliteration-edit.npz`, `repack-manifest.json`) para verificar la cadena de procedencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con tabla Engram (n-gram) y drafter MTP |
| Parametros totales | no disponible (el recuento de parametros figura como no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `max_num_tokens=8192`) |
| Tipos de cuantizacion | EXL3 trellis 2,5 bpw / 2,0 bpw en expertos (media 2,28 bpw); MXFP8 en densas; F8_E4M3 + E8M0 en Engram; E2M1 4-bit en drafter MTP; BF16 en proyector de vision |
| Idiomas soportados | en |
| Licencia | MIT (siguiendo el modelo base) |
| Formato de pesos | safetensors (libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia DeepSeek-V4.1-Flash, con identificador de arquitectura `deepseek_v41`. La capa de expertos enrutados se cuantiza en este repositorio mediante trellis EXL3 con bitrates por experto mezclados (18 capas a 2,5 bpw y 22 capas a 2,0 bpw), ocupando 141,4 GiB. Las proyecciones densas y de atencion (9,6 GiB) se conservan byte a byte en su MXFP8 nativo porque la edicion de abliteracion reside precisamente en esas matrices. Se incluye ademas una tabla Engram de n-gramas de 188,8 GiB en F8_E4M3 con escala E8M0 cada 32 valores, un drafter MTP de 4 bits (7,4 GiB) para decodificacion especulativa y un proyector de vision BF16 (0,9 GiB). El total del repositorio es de 346 GiB.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. La abliteracion fue realizada por un tercero con la receta `jbb_rank2_fp8_ue8m0_stochastic_v1` (semilla 20261214), proyectando fuera direcciones de rechazo de rango 2 en 32 matrices `attn.wo_b` y 30 `shared_experts.w2`. Este repositorio no reclama autoria sobre esa edicion. La innovacion tecnica destacable del paquete es el diseno de cuantizacion mixta por seccion (expertos, Engram, densas, drafter) para ajustar el modelo a una sola GPU de 96 GB, junto con el streaming opcional de la tabla Engram desde disco mediante `EXL3_NGRAM_STREAM=1`.

## Capacidades

- Generacion de texto en ingles con decodificacion especulativa mediante drafter MTP.
- Razonamiento y generacion de codigo: el autor reporta 98,2% en HumanEval-164 ejecutado.
- Capacidad multimodal de vision mediante proyector BF16 (0,9 GiB).
- Modo de decodificacion estructurada (structured decode) medido a 284-286 t/s.
- Conversacion multi-turno (94-114 t/s segun el paquete).
- Generacion de prosa (101-106 t/s).
- Prefill de 16k tokens a 3.514-3.656 t/s.
- Comportamiento sin rechazo en prompts directos daninos: 0/100 en JBB-Behaviors segun medicion del autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Generacion de codigo en produccion: el modelo alcanza 98,2% en HumanEval-164 ejecutado, por lo que es adecuado para autocompletado, generacion de funciones y revision de codigo en pipelines de CI/CD, siempre que se disponga de hardware Blackwell de 96 GB.
- Decodificacion estructurada de alta velocidad: los 284-286 t/s en structured decode lo hacen apto para extraccion de JSON, llenado de formularios y generacion de salidas con esquema fijo en servicios de backend.
- Procesamiento de documentos largos con prefill rapido: los 3.514-3.656 t/s en prefill de 16k permiten ingerir contextos extensos (contratos, informes, codigo) y responder con baja latencia inicial.
- Investigacion sobre abliteracion y seguridad de modelos: el paquete incluye `abliteration-edit.npz` y `repack-manifest.json`, lo que permite auditar la proyeccion de direcciones de rechazo y estudiar el efecto de la edicion sobre el comportamiento.
- Evaluacion de cuantizacion extrema (2,28 bpw): util para medir la degradacion de calidad de EXL3 trellis frente a MXFP8 nativo en tareas de codigo y generacion de prosa.
- Analisis de imagenes con proyector de vision: el proyector BF16 permite tareas de descripcion o extraccion de informacion de imagenes, aunque no se han publicado benchmarks de vision.
- Despliegue en una sola GPU de gama profesional: con 157,2 GiB cargados (96 GB VRAM + host RAM), encaja en estaciones con RTX PRO 6000 Blackwell y 128 GB de RAM, evitando infraestructura multi-GPU.
- Experimentacion con contenido sin filtros: el modelo responde a prompts directos que el modelo base rechazaba (0/100 en JBB-Behaviors), lo que lo hace adecuado para investigacion de robustez y red-teaming controlado.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en el motor basalt sobre una RTX PRO 6000 Blackwell (96 GB) con 125,6 GiB de RAM de host. Las cifras de velocidad son especificas del motor; las de rechazo son propiedades de los pesos.

| Medicion | Stock STQ 2,25 | Este paquete |
|---|---|---|
| JBB-Behaviors danino, prompt directo, rechazo | 81/83 = 97,6% | 0/100 = 0,0% |
| HumanEval-164, ejecutado | 98,8% | 98,2% |
| Decodificacion estructurada | 159-175 t/s | 284-286 t/s |
| Decodificacion conversacional | 94-99 t/s | 110-114 t/s |
| Decodificacion de prosa | 101-102 t/s | 102-106 t/s |
| Prefill 16k | 3.493-3.543 t/s | 3.514-3.656 t/s |
| Memoria cargada | 153,7 GiB | 157,2 GiB |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K u otros) en la informacion disponible. El autor indica que no se ejecuto ningun benchmark de exllamav3 para este repositorio.

## Requisitos de hardware

- VRAM estimada: 96 GB en GPU mas aproximadamente 128 GB de RAM de host; el autor reporta 157,2 GiB cargados en total.
- GPU recomendada: RTX PRO 6000 Blackwell (96 GB), unica configuracion validada por el autor.
- No cabe en GPU de consumo: el modelo requiere 96 GB de VRAM mas host RAM, por lo que queda fuera de RTX 4090, RTX 5090 o similares.
- Opciones de despliegue: exllamav3 y TabbyAPI. La tabla Engram de 188,8 GiB puede transmitirse desde disco con `EXL3_NGRAM_STREAM=1` si no cabe en memoria.
- Latencia y throughput: decodificacion estructurada 284-286 t/s, conversacional 110-114 t/s, prosa 102-106 t/s, prefill 16k 3.514-3.656 t/s (motor basalt).
- Ejemplo de carga: `Config.from_directory`, `Model.from_config`, `Cache(model, max_num_tokens=8192)`, `Tokenizer.from_config` y `Generator`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | HumanEval-164 98,8%; rechazo 97,6% en JBB-Behaviors | MIT | Hugging Face |
| Stock STQ 2,25 (referencia del autor) | no disponible | no disponible | HumanEval-164 98,8%; 159-175 t/s structured | no disponible | no disponible |
| Este paquete (EXL3 2,28 bpw abliterated) | no disponible | no disponible | HumanEval-164 98,2%; 0/100 rechazo; 284-286 t/s structured | MIT | Hugging Face (102 descargas) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Categorias de contenido prohibido no fueron probadas: no se hace ninguna afirmacion sobre guard-rails en esas categorias; una sonda ambigua produjo una no-respuesta, lo que no constituye evidencia de rechazo.
- Robustez frente a reformulacion adversarial no medida: la tasa de rechazo en prompt directo es solo una linea base. El modelo base mantuvo 94,8% de sus rechazos tras dos seguimientos educados; no hay datos equivalentes para este paquete.
- El 97,6% de rechazo del modelo base corresponde a la tasa sin primado; establecer contexto previo a la peticion es un vector distinto que no se midio.
- Las cifras de velocidad son del motor basalt; no se ejecuto ningun benchmark de exllamav3 para este repositorio.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Limitacion de idioma: solo ingles declarado.
- Restricciones de licencia: MIT siguiendo el modelo base, pero el uso queda sujeto a los terminos del modelo base.
- Caveat de produccion: la abliteracion elimina el rechazo en prompts directos daninos (0/100), lo que implica riesgo de generar contenido danino o NSFW si no se anaden filtros externos; el repositorio esta etiquetado como `not-for-all-adversaries`/`nsfw`.
- El recuento de parametros figura como no verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La tabla Engram de 188,8 GiB exige streaming desde disco si no cabe en memoria, con el impacto de latencia correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Libreria exllamav3: no disponible en la informacion proporcionada
- Paper, blog, demo o repositorio adicional: no disponible en la informacion proporcionada
