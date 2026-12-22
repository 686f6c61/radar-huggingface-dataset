# webmp3/Sakura-Muse-Glimmer-1.5-30B-GGUF

## Resumen

Sakura-Muse-Glimmer-1.5-30B-GGUF es una recuantizacion comunitaria, no oficial, del modelo Muse-Glimmer-1.5-30B en formato GGUF, publicada por el usuario webmp3 bajo el prefijo Sakura. El modelo original procede de ggml-org/Muse-Glimmer-1.5-30B-GGUF, que a su vez deriva de los checkpoints meta-models/Muse-Glimmer-1.5-30B y Muse-Glimmer-1.5-30B-assistant. Se trata, por tanto, de una cadena de derivacion en tres saltos: checkpoint original, conversion a GGUF BF16 y recuantizacion a tipos K-quant de llama.cpp.

El modelo cuenta con 27.854.794.240 parametros (aproximadamente 27,9 mil millones) y una arquitectura denominada `muse-glimmer` en los metadatos, con soporte multimodal mediante un proyector de vision separado (`mmproj`). Esta disponible en cuatro niveles de cuantizacion (Q2_K, Q3_K_M, Q4_K_M y Q5_K_M) que reducen el tamano desde los 55,7 GB del BF16 original hasta 10,7 GB en el caso mas agresivo. Su relevancia practica radica en que permite ejecutar un modelo de casi 28.000 millones de parametros en hardware de consumo mediante llama.cpp, LM Studio u Ollama, con licencia Apache 2.0 y soporte declarado de ingles y chino.

La ficha se centra en la recuantizacion publicada por webmp3, pero buena parte de las especificaciones del modelo subyacente (arquitectura, datos de entrenamiento, benchmarks) no estan documentadas en la informacion disponible y se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse-glimmer` (familia declarada en metadatos; no se detalla si es transformer denso, MoE o hibrida) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de servidor usa `-c 8192`) |
| Tipos de cuantizacion | Q2_K (10,7 GB), Q3_K_M (13,7 GB), Q4_K_M (16,9 GB), Q5_K_M (19,8 GB); proyector de vision BF16 (3,9 GB) |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (recuantizado desde GGUF BF16 de 55,7 GB) |

Datos adicionales del repositorio: tamano total del repo 65,0 GB, 7.081 descargas, 1 like, creado el 19 de diciembre de 2026 y actualizado el mismo dia. El pipeline no esta disponible.

## Arquitectura y entrenamiento

La model card solo declara el identificador de arquitectura `muse-glimmer` y que los formatos de origen son GGUF. No se especifica si se trata de un transformer denso, un modelo de mezcla de expertos, una arquitectura hibrida con capas de estado o una variante con atencion lineal. Tampoco se documenta el numero de capas, dimensiones de atencion, cabezas, vocabulario ni si emplea atencion con ventana deslizante o atencion completa.

Respecto al entrenamiento, no hay informacion disponible sobre el numero de tokens, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas como decodificacion especulativa. Lo unico verificable es el proceso de recuantizacion: se parte del fichero `Muse-Glimmer-1.5-30B-BF16.gguf` (SHA-256 `651f3e7ef198452db679b9c8d45f77a04dc74d8a8d60df0a569a4440044deecb`, commit `4d7120d7c9272fb8b6a99856c30d1a551dcbc2aa`) y se aplican los presets K-quant de llama.cpp sin calibracion con matriz de importancia. Los tensores de normalizacion permanecen en F32 (313 tensores en todos los ficheros), de modo que la etiqueta de cuantizacion no describe la precision real de cada tensor: por ejemplo, el Q4_K_M contiene 365 tensores Q4_K y 53 tensores Q6_K, y el Q5_K_M contiene 365 tensores Q5_K y 53 tensores Q6_K.

El soporte multimodal se aporta mediante `mmproj-Muse-Glimmer-1.5-30B-BF16.gguf` (3,9 GB, SHA-256 `96ae317bb6741636efe642451abe709c223b6d435977b0ba3134e0483ad2f057`), copiado sin modificaciones del repositorio original. El autor advierte explicitamente de que la entrada de imagenes no ha sido probada en esta release.

## Capacidades

- Generacion de texto conversacional en ingles y chino, segun los idiomas declarados en la model card.
- Capacidad multimodal potencial mediante el proyector de vision `mmproj` y el ejecutable `llama-mtmd-cli`, aunque el autor indica que la entrada de imagenes no se ha probado en esta recuantizacion.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere uso a traves de APIs compatibles con OpenAI mediante `llama-server`.
- Ejecucion local con llama.cpp, LM Studio y Ollama, siempre que la version incluya soporte para la arquitectura `muse-glimmer`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, modo thinking, audio ni agentes. Cualquier afirmacion al respecto requeriria verificar la model card del modelo original.

## Casos de uso

- Asistente conversacional local en ingles o chino: el modelo puede desplegarse con `llama-server` en un equipo con GPU de consumo usando la cuantizacion Q4_K_M (16,9 GB), ofreciendo una API compatible con OpenAI en `http://127.0.0.1:8080/v1` para integrarse en aplicaciones de chat sin depender de servicios en la nube.
- Prototipado rapido en portatiles o estaciones con 12-16 GB de VRAM: la variante Q2_K (10,7 GB) permite cargar el modelo completo en memoria y ejecutar pruebas de generacion de texto, util para evaluar el comportamiento del modelo antes de invertir en hardware mayor.
- Procesamiento de documentos en chino e ingles: con un contexto configurado a 8.192 tokens (valor usado en el ejemplo oficial), el modelo puede resumir, traducir o extraer informacion de textos bilingues en un entorno local con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: el repositorio publica hashes SHA-256 y recuentos de tensores por tipo para cada fichero, lo que permite a un equipo de investigacion medir la degradacion de calidad entre Q2_K, Q3_K_M, Q4_K_M y Q5_K_M sobre el mismo prompt y ajustar el compromiso tamano-calidad.
- Despliegue en entornos air-gapped: al ser ficheros GGUF autocontenidos con licencia Apache 2.0, el modelo puede distribuirse en redes sin acceso a internet para tareas de generacion de texto, siempre que se respete la atribucion al autor original.
- Integracion en LM Studio u Ollama para flujos de trabajo de desarrollo: la disponibilidad del modelo en el catalogo de LM Studio (pestana Discover) y mediante `ollama run hf.co/webmp3/...` facilita pruebas de integracion en pipelines de desarrollo sin configurar servidores propios.
- Experimentacion con entrada de imagenes: combinando cualquiera de las cuantizaciones con el `mmproj` BF16 y `llama-mtmd-cli`, un equipo puede explorar tareas de descripcion de imagenes, aunque debe asumir que el autor no ha validado este flujo y que los resultados no estan garantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ningun benchmark de codigo, perplejidad ni puntuacion de calidad, y que la unica verificacion realizada es que la estructura GGUF es valida y que cada fichero se cargo en llama.cpp y genero texto al menos una vez. La build de prueba empleada fue `b13335-c873d177e` (SHA-256 del ejecutable `1d59f6415eb55a4ac3a6b5fa6686bffa415e5f53baa769371f2c8271e5c2bd2a`).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas un margen para el contexto y las capas de atencion. Orientativamente, 11-12 GB para Q2_K, 14-15 GB para Q3_K_M, 17-18 GB para Q4_K_M y 20-21 GB para Q5_K_M. Si se usa el proyector de vision, anadir unos 4 GB adicionales.
- GPU recomendadas: para Q4_K_M o Q5_K_M, tarjetas con 24 GB de VRAM como RTX 4090, RTX 3090, A5000 o L40S; para Q2_K y Q3_K_M, tarjetas de 12-16 GB como RTX 4070 Ti, RTX 4080 o RTX 4060 Ti de 16 GB.
- Cabe en GPU de consumo: si, en el rango de 12 a 24 GB segun la cuantizacion elegida. En tarjetas de 8 GB no cabe el modelo completo y requeriria descarga parcial a RAM o CPU, con la penalizacion de latencia correspondiente.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), LM Studio (pestana Discover, buscando `webmp3/Sakura-Muse-Glimmer-1.5-30B-GGUF`), Ollama (`ollama run hf.co/webmp3/Sakura-Muse-Glimmer-1.5-30B-GGUF:Q2_K`). Es imprescindible una build de llama.cpp que soporte la arquitectura `muse-glimmer`; el autor no ha probado LM Studio ni Ollama.
- Latencia y throughput estimados: no disponible. No se han publicado mediciones de tokens por segundo ni de tiempo hasta el primer token.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones detalladas de arquitectura que permitan una comparativa rigurosa con alternativas de la misma categoria. La tabla siguiente recoge unicamente los datos verificables de esta release frente a su fuente directa.

| Modelo | Parametros | Formato | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sakura-Muse-Glimmer-1.5-30B-GGUF (esta release) | 27,9 mil millones | GGUF Q2_K a Q5_K_M | 10,7 a 19,8 GB | no disponible | Apache 2.0 | Hugging Face (webmp3) |
| ggml-org/Muse-Glimmer-1.5-30B-GGUF (fuente) | 27,9 mil millones | GGUF BF16 | 55,7 GB | no disponible | Apache 2.0 (segun esta ficha) | Hugging Face (ggml-org) |
| meta-models/Muse-Glimmer-1.5-30B (checkpoint original) | 27,9 mil millones | no disponible | no disponible | no disponible | no disponible | Hugging Face (meta-models) |

No se identifican en la informacion proporcionada modelos comparables de otros autores con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Recuantizacion no oficial: el autor declara explicitamente que no es una release oficial del autor original. La calidad de la recuantizacion no esta respaldada por evaluaciones de perplejidad ni benchmarks.
- Sin calibracion con matriz de importancia: el proceso aplica presets K-quant de llama.cpp directamente sobre el GGUF BF16, lo que puede degradar mas la calidad en cuantizaciones bajas (especialmente Q2_K) que una recuantizacion calibrada.
- Entrada de imagenes no probada: el proyector de vision se copia sin cambios y el autor advierte de que no ha validado el flujo multimodal en esta release.
- Compatibilidad de herramientas no verificada: LM Studio y Ollama no han sido probados por el autor. Ambas herramientas requieren una version cuyo llama.cpp incluya soporte para `muse-glimmer`; versiones antiguas fallaran al cargar el modelo.
- Idiomas limitados: solo ingles y chino estan declarados. El rendimiento en castellano no esta documentado y no deberia asumirse.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion. Como en cualquier modelo de lenguaje, el riesgo existe y debe mitigarse con verificacion en produccion.
- Sesgos conocidos: no disponible. No hay informacion sobre sesgos demograficos, culturales o linguisticos del modelo original ni de la recuantizacion.
- Longitud de contexto no documentada: la model card no declara la ventana de contexto del modelo. El ejemplo de servidor usa 8.192 tokens, pero no debe interpretarse como el maximo soportado.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero exige conservar avisos de copyright y atribucion. Al ser una obra derivada, deben mantenerse las atribuciones a ggml-org y meta-models.
- Ficheros partidos: si alguna cuantizacion se divide en partes numeradas, deben mantenerse juntas y cargarse desde la primera; de lo contrario la carga fallara.
- Sin datos de rendimiento: no hay mediciones de latencia, throughput ni consumo de memoria publicadas, por lo que las estimaciones de hardware de esta ficha son orientativas.

## Enlaces

- Repositorio de esta recuantizacion: https://huggingface.co/webmp3/Sakura-Muse-Glimmer-1.5-30B-GGUF
- Repositorio original en GGUF: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Model card del original en el commit de referencia: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF/blob/4d7120d7c9272fb8b6a99856c30d1a551dcbc2aa/README.md
- Checkpoint base declarado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint asistente declarado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
