# OpenDeaf/OpenDeaf1-35B-A3B-Pro

## Resumen

OpenDeaf1-35B-A3B-Pro es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por OpenDeaf, especializado en discurso semantico para lengua de signos de Hong Kong (HKSL) y procesamiento de discurso en cantonés. Cuenta con 35.000 millones de parametros totales y 3.000 millones activos, distribuidos en 256 expertos enrutados y 40 expertos compartidos, y emplea un vocabulario de 248.077 tokens compartido con los modelos OpenDeaf1-4B y OpenDeaf1-0.8B.

El modelo parte de Qwen/Qwen4-35B-A3B y ha sido post-entrenado en BF16 sin cuantizar sobre una unica NVIDIA DGX Spark de 128 GB de memoria unificada en 77 minutos. Su proposito principal es servir como motor de analisis semantico en la pipeline de documentos civicos de OpenDeaf, orientada a parsear PDFs oficiales del gobierno de Hong Kong, extraer eventos dirigidos y clasificar el estado gramatical del cantonés y de 60 idiomas.

El modelo es relevante porque combina un ajuste especifico en una tarea de nicho (lengua de signos, discurso cantonés y documentos administrativos) con una licencia Apache 2.0 permisiva, despliegue on-premise y un consumo estimado de unos 20 GB en cuantizacion Q4. No obstante, sus resultados declaran verificacion automatica pero no validacion humana con firmantes sordos ni interpretes certificados de HKSL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Qwen/Qwen4-35B-A3B, con 256 expertos enrutados y 40 expertos compartidos |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el post-entrenamiento se realizo en BF16; se menciona un consumo aproximado de ~20 GB en Q4) |
| Idiomas soportados | yue (cantonés), zh, en, multilingual (evaluacion en 60 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 105.84 GiB en BF16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE de su base Qwen/Qwen4-35B-A3B, con 256 expertos enrutados y 40 expertos compartidos que movilizan 3B parametros activos por token sobre un total de 35B. El vocabulario es de 248.077 tokens y se comparte con los modelos mas pequenos de la familia (OpenDeaf1-4B y OpenDeaf1-0.8B). El post-entrenamiento se realizo en BF16 sin cuantizar sobre una unica NVIDIA DGX Spark con 128 GB de memoria unificada, en 77 minutos y sin valores NaN, segun declara el autor. Para hacerlo viable se aplico offload NVMe mediante `os.pread` de la tabla Per-Layer Embedding (38.15 GiB), que se mantuvo con 0.00 GiB en RAM, se eliminaron 2.43 GiB de pesos de vision y MTP no utilizados, y se gestiono el page cache con `posix_fadvise(POSIX_FADV_DONTNEED)`.

La model card indica el uso de SimPO (tag `simpo`) como tecnica de preferencia durante el post-entrenamiento, orientado a tareas de discurso semantico y consistencia gramatical. El modelo se integra en una pipeline de documentos civicos (`opendeaf_doc_translator`, Apache 2.0) que aplica indexado no destructivo de PII (PCPD), numeracion racional exacta en base 10.000, trazabilidad de spans a nivel de caracter y un verificador determinista de 6 puntos con escalado a revision humana. El modelo alimenta a su vez modelos de motion (`OpenDeaf1-Motion-32M-Fast` y `OpenDeaf1-VAE-10M`) que generan salidas `.od3m` a 30 FPS.

## Capacidades

- Clasificacion del estado gramatical en cantonés con seis categorias y consistencia entre variantes de redaccion.
- Clasificacion de estado gramatical en 60 idiomas.
- Determinacion de direccion del actor (actor direction) en 60 idiomas.
- Extraccion estructurada de eventos dirigidos sobre oraciones con actor, receptor y relacion.
- Generacion de texto en yue, zh, en y contexto multilingue.
- Soporte de razonamiento de multiples pasos y verificacion determinista dentro de la pipeline civica.
- Integracion con despliegue vLLM segun la libreria declarada.
- Tags de model card que indican capacidades de lengua de signos (HKSL), cantonés y uso on-premise.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- **Parseo de documentos oficiales en Hong Kong**: la pipeline `opendeaf_doc_translator` procesa PDFs gubernamentales de 4 paginas (por ejemplo, la *Elderly Health Care Voucher* del Department of Health) en 20.6 ms, extrayendo 190 clausulas y 129 obligaciones numericas verificadas con trazabilidad de spans. El modelo es adecuado porque combina extraccion estructurada con verificacion determinista.
- **Extraccion de eventos dirigidos**: ante textos que describen interacciones entre actores (por ejemplo, en actas o comunicados), el modelo extrae eventos con actor, receptor y relacion con un F1 estricto de 0.8059 sobre 833 oraciones. Es adecuado para pipelines de informacion estructurada donde la precision en pares actor-receptor es critica.
- **Clasificacion de estado gramatical en cantonés**: en tareas de control de calidad de textos o etiquetado linguistico, el modelo acierta 359/360 en formulacion original y 360/360 en formulacion hablada. Resulta adecuado por su entrenamiento especifico y su consistencia entre variantes.
- **Procesamiento multilingue en 60 idiomas**: para clasificacion de estado gramatical y direccion del actor en entornos multilingues, el modelo obtiene 356/360 y 344/360 respectivamente. Es util en sistemas de moderacion o analisis de contenido que operen en varios idiomas.
- **Despliegue on-premise en entornos con memoria unificada**: gracias a su arquitectura MoE con 3B activos y un consumo estimado de ~20 GB en Q4, el modelo cabe en una DGX Spark de 128 GB o en hardware equiparable, lo que permite instalaciones sin conexion para administraciones publicas.
- **Generacion de subtitulos y discurso para HKSL**: los tags `sign-language`, `hksl` y `cantonese` indican uso en generacion de discurso semantico que alimenta modelos de motion y produce salidas `.od3m` a 30 FPS. Es adecuado en proyectos de accesibilidad para la comunidad sorda.
- **Asistencia en la revision de obligaciones numericas**: el motor de numeracion racional exacta y la trazabilidad por spans permiten auditar cantidades y fechas en documentos administrativos (por ejemplo, «2023 年 11 月 13 日», «65 歲»). Resulta adecuado para validacion documental con auditoria.

## Benchmarks y rendimiento

Resultados declarados por el autor (sin verificacion independiente; `verified: false`):

| Tarea | Dataset | Metrica | OpenDeaf1-35B-A3B-Pro | Qwen4-35B-A3B (base) |
|---|---|---|---|---|
| Estado gramatical en cantonés (formulacion original) | OpenDeaf Frozen Zero-Overlap Cantonese Status (360 x 2) | Accuracy | 0.9972 (359/360) | 357/360 |
| Estado gramatical en cantonés (formulacion hablada) | OpenDeaf Frozen Zero-Overlap Cantonese Status (360 x 2) | Accuracy | 1.0000 (360/360) | 353/360 |
| Estado gramatical en cantonés (ambas formulaciones) | OpenDeaf Frozen Zero-Overlap Cantonese Status (360 x 2) | Accuracy | 0.9972 (359/360) | 351/360 |
| Estado gramatical en 60 idiomas | OpenDeaf 60-Language Status Probe (360) | Accuracy | 0.9889 (356/360) | 342/360 |
| Direccion del actor en 60 idiomas | OpenDeaf 60-Language Actor Direction (360) | Accuracy | 0.9556 (344/360) | no disponible |
| Extraccion de eventos dirigidos | OpenDeaf Directed-Event Benchmark (833) | Strict Event F1 | 0.8059 | 0.3506 |
| Discurso natural en cantonés | no disponible | Accuracy | 170/178 (95.5%) | 169/178 |
| F1 hablado (107) | no disponible | F1 | 0.7470 | 0.2083 |

Otros datos declarados: F1 gramatical de 0.9738, 723/833 coincidencias exactas y solo 2 pares actor-receptor incorrectos sobre 833. En la prueba documental se procesa un PDF oficial de 853 KB en 20.6 ms, obteniendo 11 bloques estructurales, 190 clausulas y 129 obligaciones numericas verificadas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB en cuantizacion Q4 (dato del autor). En BF16 el modelo completo ocupa 105.84 GiB repartidos en 33 shards.
- Memoria alternativa: el post-entrenamiento se realizo sobre una unica NVIDIA DGX Spark con 128 GB de memoria unificada, aplicando offload NVMe de la tabla PLE (38.15 GiB).
- GPU recomendadas: no disponibles en la informacion; el despliegue se documento sobre DGX Spark.
- Compatibilidad con GPU de consumo: no disponible explicitamente, aunque un consumo estimado de ~20 GB en Q4 sugiere compatibilidad con GPU de 24 GB.
- Opciones de despliegue: vLLM (libreria declarada en la model card), integracion con la pipeline `opendeaf_doc_translator`. Otras opciones como llama.cpp, Ollama o TGI no estan documentadas.
- Latencia y throughput: parseo de PDF de 4 paginas en 20.6 ms; generacion de motion a 36.5 ms por paso y 30 FPS en la pipeline asociada. No se informa throughput de generacion de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenDeaf1-35B-A3B-Pro | 35B totales / 3B activos | no disponible | 0.8059 F1 en eventos dirigidos; 360/360 en cantonés | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 0.3506 F1 en eventos dirigidos; 351-357/360 en cantonés | no disponible | modelo base |
| OpenDeaf1-4B | no disponible | no disponible | no disponible | no disponible | familia OpenDeaf |
| OpenDeaf1-0.8B | no disponible | no disponible | no disponible | no disponible | familia OpenDeaf |

Los modelos OpenDeaf1-4B y OpenDeaf1-0.8B comparten vocabulario con la version Pro, pero no se han publicado resultados comparativos en la informacion disponible. No se dispone de comparativas con otros modelos de lengua de signos o de discurso cantonés.

## Limitaciones y advertencias

- **Validacion humana pendiente**: la model card declara `"human_or_deaf_validation": false`. No existe validacion ciega formal con firmantes sordos ni con interpretes certificados de HKSL; la evaluacion humana sigue abierta en https://opendeaf.ai/eval/.
- **Resultados no verificados**: todos los benchmarks figuran con `verified: false` y son declarados por el autor.
- **Sesgos**: no se documentan sesgos conocidos; el entrenamiento se centra en Hong Kong, cantonés y documentos oficiales de esa region, lo que puede introducir sesgos de dominio.
- **Riesgo de alucinacion**: no cuantificado en la informacion. El modelo recomienda verificacion determinista de 6 puntos y escalado a revision humana para documentos civicos.
- **Idiomas**: aunque se evalua en 60 idiomas, los idiomas declarados oficialmente son yue, zh, en y multilingual. No hay datos de calidad fuera de las tareas evaluadas.
- **Contexto**: la longitud de contexto no esta disponible, lo que limita estimar el comportamiento en conversaciones o documentos extensos.
- **Licencia**: Apache 2.0 permite uso comercial con atribucion y distribucion de derivados, pero debe conservarse el aviso de licencia y las patentes siguen las condiciones del texto.
- **Integracion**: la pipeline documental asume un entorno controlado con verificador determinista; desplegar el modelo aislado sin esa capa puede reducir la fiabilidad en tareas de extraccion.
- **Estado del modelo**: 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenDeaf/OpenDeaf1-35B-A3B-Pro
- Validacion humana y evaluacion: https://opendeaf.ai/eval/
