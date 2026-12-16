# strangelab/stet-9b-GGUF

## Resumen

Stet-9B GGUF es la version cuantizada en formato GGUF de Stet-9B, un modelo de lenguaje de 9.000 millones de parametros desarrollado por Strange Lab y especializado en edicion de prosa en ingles: reescritura, correccion de estilo, proofreading y edicion factual fiel a la fuente. El paquete incluye dos piezas: un editor cuantizado en Q4_K_M (5,63 GB) que redacta el borrador y un adaptador LoRA auditor en F16 (80 MB) que verifica el resultado contra el texto original y puede devolver una version corregida.

La propuesta diferencial es el flujo de dos pasadas con preservacion de hechos: el auditor compara la reescritura con el borrador de origen para detectar omisiones o invenciones, algo especialmente relevante en edicion tecnica donde perder una cifra o una calificacion cambia el significado. Frente a la publicacion original en BF16 (18,07 GB en cinco shards mas el auditor), esta version GGUF reduce la descarga un 68,4% hasta 5,71 GB y mantiene, segun el autor, los mismos resultados en sus pruebas locales.

El modelo esta pensado para ejecucion local en llama.cpp: ambos componentes corren en un unico `llama-server` con el adaptador LoRA cargado. La licencia Apache 2.0 permite uso comercial y modificacion. El soporte linguistico declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante en la informacion disponible) |
| Parametros totales | 9B en el editor (el recuento de 40,1M del Hub corresponde al adaptador auditor, no al editor) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de ejemplo del servidor |
| Tipos de cuantizacion | Q4_K_M para el editor; F16 para el adaptador auditor LoRA |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en BF16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del transformer base ni el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el diseno funcional en dos componentes: un editor de 9B cuantizado a Q4_K_M y un adaptador LoRA en F16 denominado auditor, que se carga dinamicamente sobre el editor mediante `--lora` y `--lora-init-without-apply` en llama.cpp. El auditor actua como segunda pasada: recibe el borrador y la fuente, emite un veredicto (PASS, PASS por regla de restriccion de copyedit, o UNVERIFIED si la auditoria esta malformada o truncada) y puede devolver un pasaje corregido.

El cliente local `stet_local.py` orquesta el flujo: envia notas o borradores al servidor, aplica la auditoria y separa la salida editada (stdout) del veredicto (stderr). El autor indica que probo dos conversiones GGUF de terceros de 3,93 GB y ninguna pudo cargar el auditor sin cambios, por lo que recomienda usar los dos ficheros publicados conjuntamente. No se documentan innovaciones como decodificacion especulativa o atencion lineal; de hecho, la configuracion de ejemplo desactiva el razonamiento (`--reasoning off`) y el tipo especulativo (`--spec-type none`).

## Capacidades

- Reescritura y edicion de prosa en ingles a partir de notas fuente o borradores existentes.
- Copyediting y proofreading con instrucciones especificas ("brief") sobre que preservar: fechas, nombres, excepciones, cifras.
- Edicion factual fiel a la fuente: el auditor verifica que la reescritura no omita hechos materiales ni calificaciones del original.
- Deteccion de borradores defectuosos y reparacion completa sin introducir errores nuevos (2 de 4 en las pruebas del autor).
- Regla de restriccion de copyedit: si el borrador ya es correcto, devuelve una copia exacta con veredicto PASS sin auditoria completa.
- Ejecucion local en llama.cpp con soporte de LoRA y plantilla Jinja (`--jinja`).
- Salida estructurada opcional mediante `--json` (primer borrador, auditoria cruda, texto final, motivo de fin, conteo de tokens y tiempo).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Edicion tecnica de documentacion: convertir notas de release o README en parrafos publicables preservando tamanos, requisitos y recomendaciones, como en el ejemplo del autor con NeuralNote (tres tamanos de modelo y recomendacion de GPU limitada a los dos mayores).
- Redaccion asistida con verificacion factual: el flujo de dos pasadas permite generar un borrador y auditarlo contra la fuente antes de publicar, reduciendo el riesgo de cifras o calificaciones alteradas.
- Copyedit de textos ya correctos: la regla de restriccion evita reescrituras innecesarias cuando el borrador no requiere cambios, util en pipelines de revision masiva.
- Localizacion interna de contenido en ingles: equipos que trabajan con documentacion en ingles pueden mantener un asistente de estilo en su propia infraestructura sin enviar textos a la nube.
- Revision de articulos y notas de prensa: el auditor senala omisiones de hechos materiales y devuelve una version corregida para revision humana.
- Integracion en pipelines editoriales: el cliente devuelve texto por stdout y veredicto por stderr, lo que facilita encadenarlo con scripts de CI o sistemas de gestion de contenido.
- Generacion de parrafos a partir de notas de investigacion: el modo `--notes` transforma apuntes en prosa coherente con instrucciones de preservacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en su prueba local (Strange Lab test, Q4 editor y F16 auditor, cinco ediciones y nueve borradores corregidos con el cliente publicado). Todos los valores estan marcados como no verificados.

| Metrica | Par BF16 original | Par GGUF local |
|---|---|---|
| Descarga combinada de pesos | 18,07 GB | 5,71 GB |
| Ediciones que conservan todos los hechos materiales y calificaciones | 4/5 | 4/5 |
| Borradores defectuosos corregidos por completo sin errores nuevos | 2/4 | 2/4 |
| Borradores limpios aprobados sin reparacion innecesaria | 3/5 | 3/5 |

En el ejemplo publicado, la edicion y auditoria tardaron 6,78 segundos tras la carga en un Mac de 24 GB. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el editor Q4_K_M pesa 5,63 GB y el auditor 80 MB; la memoria en tiempo de ejecucion depende de la configuracion del servidor (contexto de 4096 tokens y un solo slot en el ejemplo).
- GPU recomendadas: no se especifican modelos concretos; el autor demuestra ejecucion en un Mac de 24 GB de memoria unificada.
- Cabe en GPU de consumo: con 5,71 GB de pesos, es viable en tarjetas con 8 GB o mas de VRAM, aunque la informacion disponible no lo confirma con pruebas.
- Despliegue: llama.cpp release b13088 con `llama-server`, cliente Python 3.9+ usando solo la biblioteca estandar, y CLI de Hugging Face para la descarga. No se mencionan vLLM, Ollama ni TGI para este modelo (Ollama se cita para el modelo hermano Byline GGUF).
- Latencia y throughput: 6,78 segundos para edicion y auditoria tras la carga en un Mac de 24 GB; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stet-9B GGUF | 9B (editor) + 40,1M (auditor) | 4096 | Edicion y auditoria factual en ingles | Apache 2.0 | GGUF en Hugging Face |
| Stet-9B (BF16) | 9B (editor) + auditor | no disponible | Mismo modelo sin cuantizar | Apache 2.0 | Shards BF16, 18,07 GB |
| Byline 9B humanizer GGUF | 9B | no disponible | Reescritura extensa de borradores de IA | no disponible | GGUF en Ollama |

La informacion disponible no incluye comparativas con modelos generalistas de tamano similar; la unica alternativa documentada por el autor es Byline GGUF, orientado a reescrituras mas agresivas de borradores generados por IA.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Los benchmarks son mediciones locales del autor, no verificadas y con muestras muy pequenas (5 ediciones y 9 borradores); no deben extrapolarse a produccion sin evaluacion propia.
- El auditor no pudo cargarse sin cambios en dos conversiones GGUF de terceros de 3,93 GB; hay que usar los dos ficheros publicados.
- El recuento de 40,1M parametros del Hub corresponde al adaptador auditor, no al editor; descargar solo ese fichero no produce un modelo funcional.
- Si la auditoria esta malformada o truncada, el cliente devuelve UNVERIFIED con el primer borrador, que debe revisarse antes de usarse.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos; al ser un modelo de reescritura con auditor, el riesgo principal es la perdida de hechos o calificaciones, mitigada pero no eliminada (4/5 en las pruebas).
- La licencia Apache 2.0 permite uso comercial, pero no se documentan clausulas adicionales del modelo base.
- La configuracion de ejemplo limita el contexto a 4096 tokens y un unico slot paralelo; textos muy largos requeriran ajustar el servidor.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/strangelab/stet-9b-GGUF
- Modelo base Stet-9B: https://huggingface.co/strangelab/stet-9b/tree/58c454b36c1d8e046f6fc377a80477cf88f9abb2
- Model card con mediciones y limitaciones: https://huggingface.co/strangelab/stet-9b-GGUF/blob/fb0ff1eddb12406f5cdf002261c7e1e62087d357/README.md
- Byline GGUF (modelo hermano): https://huggingface.co/strangelab/byline-9b-humanizer-GGUF
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Binarios de llama.cpp (release b13088): https://github.com/ggml-org/llama.cpp/releases/tag/b13088
- Fuente del ejemplo (NeuralNote): https://github.com/DamRsn/NeuralNote/blob/c24e34beba602a9628951b9400b33f41577e462a/README.md
