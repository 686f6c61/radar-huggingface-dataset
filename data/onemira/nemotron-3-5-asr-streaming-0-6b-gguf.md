# onemira/nemotron-3.5-asr-streaming-0.6b-gguf

## Resumen

El repositorio `onemira/nemotron-3.5-asr-streaming-0.6b-gguf` es un espejo (mirror) en formato GGUF del modelo de reconocimiento automatico del habla (ASR) `nvidia/nemotron-3.5-asr-streaming-0.6b`, publicado por NVIDIA y redistribuido por OneMira para su uso en pipelines de transcripcion offline. El artefacto principal es una copia byte a byte del GGUF oficial de NVIDIA en cuantizacion Q8_0, acompanada de una variante Q4_K derivada mediante `ggml_quantize_chunk` para dispositivos moviles con 4-6 GB de memoria. No se trata de un modelo nuevo ni de un fine-tune: la autoria del modelo original corresponde integramente a NVIDIA.

El modelo resuelve el problema de la transcripcion de voz en streaming con ejecucion local, sin subida obligatoria a la nube y sin limite de minutos recurrentes. Con 648.268.960 parametros totales (aproximadamente 0,6 mil millones), esta disenado para inferencia en dispositivo mediante el runtime `NeMo-Speech.cpp`, lo que lo situa en la categoria de modelos ASR ligeros aptos para portatiles y telefonos de gama alta.

Su relevancia actual radica en la combinacion de tres factores: licencia abierta OpenMDW-1.1, soporte multilingue declarado por el ecosistema OneMira (99 idiomas en la capa de separacion de hablantes) y artefactos pre-cuantizados listos para desplegar. La ficha que sigue documenta exclusivamente lo que consta en la informacion disponible; los datos tecnicos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de NVIDIA; la model card no detalla la topologia interna) |
| Parametros totales | 648.268.960 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (espejo byte a byte del original) y Q4_K (derivada) |
| Idiomas soportados | no disponibles en la model card del mirror; el ecosistema OneMira declara 99 idiomas para la separacion de hablantes |
| Licencia | OpenMDW-1.1 (`license_name: openmdw-1.1`, enlace a openmdw.ai/license/1-1/) |
| Formato de pesos | GGUF (runtime NeMo-Speech.cpp) |

Datos adicionales de los artefactos:

| Fichero | Cuantizacion | Bytes | SHA-256 | Revision upstream |
|---|---|---|---|---|
| `nemotron-3.5-asr-streaming-0.6b.q8_0.gguf` | Q8_0 | 741.548.352 | `a5c435f294eea8f88ce68dd27b8c3bfea7f777cb2fbba04fcd30eaa555f429ae` | `1c8deaecc64b91f034d73e08dd8b64625eb3395d` |
| `nemotron-3.5-asr-streaming-0.6b.q4_k.gguf` | Q4_K | 437.002.560 | `47adb84354fabd93c626d0d77f8ec4a9123092ec553355c4218414606ed8c45e` | `1c8deaecc64b91f034d73e08dd8b64625eb3395d` |

El repositorio ocupa 1,2 GB en total y contiene unicamente los ficheros GGUF seleccionados, no el checkpoint completo de entrenamiento.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo original: no se especifica si es un transformer encoder-decoder, un Conformer, un modelo de atencion lineal ni la composicion de su capa de decodificacion. Lo unico que consta es su naturaleza de modelo ASR orientado a streaming, con 648 millones de parametros y una etiqueta de pipeline `automatic-speech-recognition`. Tampoco se documentan el volumen de datos de entrenamiento, la composicion del corpus, ni si hubo etapas de RLHF, DPO o ajuste supervisado posteriores.

Respecto a las innovaciones tecnicas, la model card del mirror destaca el caracter de streaming del modelo y su ejecucion local mediante `NeMo-Speech.cpp`, runtime que soporta tanto Q8_0 como Q4_K. La variante Q4_K se genero a partir del Q8_0 fijado por revision, usando `ggml_quantize_chunk`, y el proceso queda trazado en `SOURCE_Q4_K.json`. El espejo Q8_0 es byte a byte identico al artefacto oficial de NVIDIA, con verificacion por SHA-256, lo que permite auditar la procedencia. Cualquier detalle adicional sobre atencion, capas o estrategia de decodificacion debe consultarse en la model card upstream, no incluida en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla en modo streaming: el modelo esta etiquetado como `automatic-speech-recognition` y su nombre indica soporte de transcripcion incremental.
- Transcripcion offline en dispositivo: funciona localmente tras la descarga inicial del modelo, sin subida obligatoria a la nube.
- Ejecucion en dos perfiles de memoria: Q8_0 para escritorio y telefonos con 8 GB o mas; Q4_K para telefonos de 4-6 GB.
- Integracion en pipelines de separacion de hablantes: el ecosistema OneMira declara identificacion automatica de multiples hablantes sobre la salida del ASR.
- Soporte multilingue: no confirmado a nivel de modelo en la informacion disponible; el dato de 99 idiomas corresponde a la capa de producto de OneMira.
- Tool calling, function calling, agentes y razonamiento multi-paso: no aplica; es un modelo ASR, no un modelo generativo de proposito general.
- Modo thinking, vision o audio generativo: no disponible.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa audio en streaming y permite obtener actas sin enviar el audio a un servidor, lo que encaja con requisitos de confidencialidad en entornos corporativos.
- Dictado offline en movil: con la variante Q4_K (437 MB) puede ejecutarse en telefonos de 4-6 GB de RAM, habilitando dictado sin conexion y sin limite de minutos.
- Grabadoras de voz dedicadas: el artefacto esta pensado para el dispositivo OneMira C1, que graba de forma autonoma y transcribe en local; el modelo Q8_0 o Q4_K se elige segun la memoria del dispositivo.
- Subtitulado y notas de entrevistas: la combinacion de ASR en streaming con separacion de hablantes permite generar transcripciones atribuidas por interlocutor en entrevistas y llamadas.
- Pipelines de documentacion clinica o legal: al ejecutarse en dispositivo y no requerir subida a la nube, reduce la exposicion de datos sensibles en flujos donde la retencion local es un requisito.
- Procesamiento por lotes en escritorio: con Q8_0 (741 MB) puede integrarse en aplicaciones de escritorio macOS 12+ y Windows 10/11 para transcribir ficheros WAV estereo conservando el audio original.
- Investigacion en ASR ligero: al ser un espejo auditable con hashes y revision fijada, sirve como base reproducible para experimentos de cuantizacion y evaluacion de latencia en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del mirror no incluye cifras de WER, latencia ni throughput, y no se ha proporcionado la model card upstream con posibles evaluaciones.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 741 MB para Q8_0 y 437 MB para Q4_K, segun el tamano de los ficheros GGUF.
- Perfiles objetivo declarados: Q8_0 para escritorio (macOS 12+, Windows 10/11) y iPhone con 8 GB o mas; Q4_K para iPhone de 4-6 GB.
- GPU recomendadas: no disponible. El modelo esta orientado a ejecucion en CPU en dispositivo mediante `NeMo-Speech.cpp`; no se documenta soporte CUDA ni requisitos de GPU dedicada.
- Cabe en GPU de consumo: previsiblemente si por tamano de pesos, pero no hay confirmacion de backend GPU en la informacion disponible.
- Opciones de despliegue: runtime `NeMo-Speech.cpp` con GGUF Q8_0 o Q4_K. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al tratarse de un modelo ASR es probable que no sean aplicables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria, y no se han facilitado datos de rendimiento que permitan establecer una comparacion rigurosa con otros ASR ligeros.

## Limitaciones y advertencias

- El repositorio es un espejo de terceros: la autoria es de NVIDIA y OneMira no implica endorsement por parte de NVIDIA. Para produccion conviene referenciar el repositorio upstream como fuente primaria.
- Solo se distribuyen los ficheros GGUF, no el checkpoint de entrenamiento completo; no es posible reentrenar ni hacer fine-tune a partir de este repositorio tal cual.
- La variante Q4_K es derivada y no oficial: introduce una perdida de precision respecto al Q8_0 que no esta cuantificada en la informacion disponible. No hay cifras de degradacion de WER.
- Idiomas soportados no confirmados a nivel de modelo: el dato de 99 idiomas pertenece a la capa de producto de OneMira y no debe atribuirse automaticamente al ASR.
- Riesgo de alucinacion en transcripcion: no documentado; en modelos ASR se manifiesta como sustituciones o texto inventado en audio ruidoso, pero no hay evaluacion publicada aqui.
- Sesgos: no documentados en la informacion disponible.
- Licencia OpenMDW-1.1: es una licencia abierta con terminos propios; antes de uso comercial debe revisarse el texto en openmdw.ai/license/1-1/ y el fichero `LICENSE.html` incluido en el repositorio.
- Dependencia de runtime: el uso esta ligado a `NeMo-Speech.cpp`; no se garantiza compatibilidad con otros motores de inferencia GGUF.
- Fechas del repositorio: creado el 2026-09-04 y actualizado el 2026-12-07, con 727 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio del mirror: https://huggingface.co/onemira/nemotron-3.5-asr-streaming-0.6b-gguf
- Modelo original en Hugging Face: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b/tree/1c8deaecc64b91f034d73e08dd8b64625eb3395d
- Model card upstream (copia en el repo): `UPSTREAM_MODEL_CARD.md`
- Procedencia Q8_0: `SOURCE.json`
- Procedencia Q4_K: `SOURCE_Q4_K.json`
- Licencia: https://openmdw.ai/license/1-1/ y `LICENSE.html`
- Atribucion: `NOTICE.txt`
- Producto OneMira C1: https://onemira.com/products/c1
- OneMira C1 en Amazon US: https://www.amazon.com/dp/B0HM6YDLJ4
- Comparativas de grabadoras de voz con IA: https://onemira.com/compare
- Guia de grabadora sin suscripcion: https://onemira.com/ai-voice-recorder-without-subscription
- Dataset de TCO: https://huggingface.co/datasets/onemira/ai-voice-recorder-without-subscription-2026
- OKF Wiki MCP Server: https://github.com/onemira-space/okf-wiki-mcp
- Registro MCP: https://registry.modelcontextprotocol.io/v0.1/servers?search=okf-wiki-mcp
- Validador OKF Markdown: https://www.npmjs.com/package/okf-markdown
- MCP Server Card: https://onemira.com/.well-known/mcp/server-card.json
- Plantillas de actas de reunion: https://onemira.com/meeting-minutes-templates
