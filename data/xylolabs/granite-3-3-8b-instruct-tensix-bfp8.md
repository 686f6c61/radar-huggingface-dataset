# Xylolabs/granite-3.3-8b-instruct-Tensix-BFP8

## Resumen

Xylolabs/granite-3.3-8b-instruct-Tensix-BFP8 es una cuantizacion del modelo instructivo IBM Granite 3.3 8B, adaptada especificamente para su ejecucion en aceleradores Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo firma Xylolabs, un estudio independiente que publica pesos optimizados para hardware no convencional. El modelo base resuelve tareas de generacion de texto, razonamiento, codigo y soporte de herramientas en un rango de 8.000 millones de parametros, y esta cuantizacion mantiene esa funcionalidad reduciendo el peso empaquetado a 8,871 GB.

La relevancia de esta ficha radica en que no es una cuantizacion generica: emplea formato block-floating-point bfloat8_b en las capas de atencion y MLP, dejando el resto en bf16, y se distribuye con scripts de empaquetado y verificacion para tt-metal/ttnn. Esto permite desplegar el modelo en NPUs de Tenstorrent con una divergencia medida frente a BF16 de 0,00262 de KL medio sobre 15.840 posiciones de texto en ingles y coreano.

El modelo conserva la licencia Apache 2.0 del modelo base y la arquitectura original de IBM Granite 3.3 8B (transformer denso, contexto largo), de modo que las capacidades funcionales son las del modelo instructivo original; la aportacion de este repositorio es el formato de pesos y el pipeline de ejecucion en Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base IBM Granite 3.3 8B instruct) |
| Parametros totales | 8.372.219.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y MLP, resto bf16); el codigo de empaquetado contempla tambien bfp4 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetados para Tensix (ttnn); tamano empaquetado 8,871 GB; repo 16,7 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de IBM Granite 3.3 en variante instruct, con 8.372.219.904 parametros. Esta publicacion no reentrena ni ajusta el modelo: aplica cuantizacion de punto flotante por bloques (block-floating-point) en las matrices de atencion y MLP, que quedan en bfloat8_b, mientras el resto de tensores permanece en bf16. El formato sigue la representacion nativa de Tensix (ttnn.bfloat8_b) y se acompaña de scripts `pack_tensix.py` y `verify_grid.py` para empaquetar matrices y verificar el round-trip en dispositivo.

La validacion de calidad se hace por divergencia KL frente a BF16: 0,00262 de media sobre 15.840 posiciones que combinan WikiText-2 (ingles) y Wikipedia en coreano, tanto en texto plano como dentro de la plantilla de chat, con un limite de 1,5 veces la referencia Q4_K_M. El repositorio incluye un `quant4.json` que describe el formato por capa, lo que permite reconstruir la asignacion de precision. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento original, RLHF/DPO ni innovaciones de decodificacion del modelo base.

## Capacidades

- Generacion de texto instructiva y conversacional multi-turno, heredada del modelo IBM Granite 3.3 8B instruct.
- Razonamiento y respuesta a preguntas en formato chat mediante plantilla de mensajes (`apply_chat_template`).
- Generacion de codigo y tareas de transformacion de texto, segun las capacidades del modelo base.
- Soporte de tool calling y function calling propio del modelo instructivo original (no verificado en esta cuantizacion en la informacion disponible).
- Ejecucion en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn.
- Ejecucion alternativa en transformers sobre GPU/CPU cargando los pesos bfp8 con `dtype="bfloat16"` y `device_map="auto"`.
- Capacidades multilingues: no disponibles de forma explicita; la evaluacion de divergencia cubre ingles y coreano.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar los pesos empaquetados en una NPU Wormhole o Blackhole para servir generacion de texto sin GPU, usando el pipeline `pack_tensix.py` + `verify_grid.py` para validar la integridad de las matrices antes de poner el servicio en produccion.
- Inferencia de bajo coste energetico en edge: al ejecutarse en aceleradores Tensix con pesos de 8,871 GB, encaja en escenarios donde el consumo y la disponibilidad de GPU son restrictivos, como estaciones locales de asistencia al desarrollador.
- Evaluacion de cuantizacion block-floating-point: servir como referencia para medir el impacto de bfloat8_b frente a BF16 en tareas de chat, usando la metrica KL publicada (0,00262) como linea base reproducible.
- Asistente conversacional interno: desplegar el modelo con la plantilla de chat de Granite para atencion a empleados o documentacion tecnica, aprovechando el formato instruct y la licencia Apache 2.0 para uso comercial sin restricciones adicionales.
- Generacion y revision de codigo en pipelines locales: integrar el modelo en un flujo de CI/CD que resuma diffs o genere pruebas, ejecutandolo en Tensix para liberar las GPUs del cluster.
- Prototipado de agentes con herramientas: usar el soporte de function calling del modelo base para construir agentes multi-paso en un entorno de laboratorio con NPUs Tenstorrent, validando primero la fidelidad de la cuantizacion en las llamadas a herramientas.
- Investigacion en formatos de pesos: emplear el repositorio como caso de estudio de empaquetado ttnn y de verificacion de round-trip bit a bit en dispositivo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 (BFP8) | 0,00262 |
| Posiciones evaluadas | 15.840 (WikiText-2 test + Wikipedia coreano, plano y con plantilla de chat) |
| Limite de referencia | 1,5 veces el KL de Q4_K_M |
| Tamano empaquetado | 8,871 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; el repositorio remite a `BENCHMARKS.md` para la comparacion completa con otras cuantizaciones.

## Requisitos de hardware

- VRAM/DRAM: los pesos empaquetados ocupan 8,871 GB; en transformers con `dtype="bfloat16"` se necesita memoria suficiente para los tensores en bf16, aproximadamente 16-17 GB, por lo que una GPU de 24 GB (RTX 4090, A10G) es el minimo comodo en ese modo.
- NPUs objetivo: Tenstorrent Wormhole y Blackhole con tt-metal/ttnn; el modelo esta disenado para residir en la DRAM del dispositivo Tensix.
- GPU recomendadas para el modo transformers: RTX 4090 (24 GB), L40S (48 GB), A100 (40/80 GB), H100 (80 GB); en GPUs de 16 GB no cabe en bf16 y requeriria otra cuantizacion.
- Despliegue: transformers con `device_map="auto"`; en Tensix, mediante ttnn y los scripts incluidos. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-3.3-8b-instruct-Tensix-BFP8 | 8,37 B | no disponible | BFP8 Tensix / safetensors | Apache 2.0 | Hugging Face, 167 descargas |
| ibm-granite/granite-3.3-8b-instruct (base) | 8,37 B | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face, oficial de IBM |
| Cuantizaciones GGUF Q4_K_M del mismo base | 8,37 B | no disponible | GGUF | Apache 2.0 | Hugging Face (referencia de KL usada por el autor) |

La comparativa se limita al modelo base y a la referencia Q4_K_M citada por el autor; no se dispone de datos de rendimiento de tareas para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia medible (KL 0,00262) frente a BF16; en tareas sensibles a la precision, como generacion de codigo largo o razonamiento aritmetico, conviene validar contra el modelo base.
- El formato esta pensado para Tensix; fuera de ese hardware se carga en transformers como bf16, con lo que se pierde la ventaja de tamano y no se aprovecha el empaquetado.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma especificas de esta cuantizacion; deben asumirse los del modelo IBM Granite 3.3 8B instruct.
- La longitud de contexto no se indica en la informacion disponible; no debe asumirse un valor concreto sin consultar la model card del modelo base.
- El repositorio tiene 0 likes y 167 descargas, y el autor es un tercero independiente de IBM; para produccion conviene verificar la integridad con `verify_grid.py` y contrastar con los pesos oficiales.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar el aviso de licencia y el fichero `NOTICE` con los cambios realizados.
- El modelo fue renombrado el 2026-11-27 y los ficheros se movieron a `bfp8/`; los scripts o enlaces antiguos que apunten a la raiz del repo pueden fallar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmark completo: BENCHMARKS.md dentro del repositorio de Hugging Face
