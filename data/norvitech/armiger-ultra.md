# NorviTech/armiger-ultra

## Resumen

Armiger Ultra v5.0.0 (Foundry Gen-5) es un clasificador de metadatos de archivos orientado a ecosistemas BitTorrent y DHT, desarrollado por NorviTech. No es un modelo generativo de lenguaje: se trata de un pipeline de clasificación de texto y metadatos que combina un featurizer en Rust sin dependencias (`libarmiger_core_rs.so`), un especialista condicional Transformer DeepSets de 3 capas y un modelo ONNX estático cuantizado a INT8. Su proposito es etiquetar automaticamente ficheros y releases (categoria, tipo de medio, consistencia de año, seguridad) a partir de nombres de archivo, estructura de carpetas y metadatos asociados.

La relevancia de esta version radica en la eficiencia: los pesos activos ocupan 30,2 MB (18 ficheros core, sin contar el catalogo opcional `.midx`), lo que supone un 21,1x menos que v3.11 y 7,0x menos que v3.18.0. Todo el pipeline corre en CPU pura dentro de contenedores de 512 MiB, con inferencia ONNX Runtime 1.19.2 y determinismo exacto por lote (invariante B1 frente a B32).

El modelo esta publicado bajo licencia Apache-2.0, con pesos en formato ONNX INT8 y un runtime Rust distribuido como `cdylib`. La model card reporta mejoras medibles en la clasificacion de categorias dificiles, audio y anime, asi como una reduccion drastica del consumo de RAM frente a generaciones anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: featurizer Rust (single-pass + geometria de arbol de ficheros de 40 dimensiones) + especialista condicional DeepSets + Transformer de 3 capas + ONNX estatico INT8 (QOperator) |
| Parametros totales | no disponible (pesos activos 30,2 MB en 18 ficheros core; especialista Stage-2.5 de 3,55 MB; tabla de hash anime de 284 KB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 estatico (Static QOperator, calibrado en entrenamiento) |
| Idiomas soportados | en, ja, fr, de, es, it, ru, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (INT8) + runtime Rust `cdylib` (`libarmiger_core_rs.so`) + catalogos `.midx` (MIDX0003, DEFLATE) y JSON auxiliares |

## Arquitectura y entrenamiento

Armiger Ultra no es un transformer generativo al uso, sino un sistema de clasificacion por etapas. La primera etapa es un featurizer en Rust sin dependencias que procesa el nombre del fichero y la ruta en una sola pasada, aplicando seguridad Plane-0 y extrayendo geometria del arbol de ficheros en 40 dimensiones. Sobre esa representacion actua un modelo ONNX estatico cuantizado a INT8 (QOperator, ORT 1.19.2) calibrado en entrenamiento, con invariancia de lote declarada de 0.0000000000 entre B1 y B32.

La innovacion principal de la generacion Gen-5 es el especialista condicional Stage-2.5 (3,55 MB, INT8 estatico): un Transformer de 3 capas con agregacion DeepSets sobre el arbol de ficheros que solo se activa en el 3,5%-4,0% de filas de margen bajo, con un coste amortizado de +0,014 ms por fila. Ademas, se incorporan un gate multi-cabeza de anime con tabla de hash AniDB-35K (284 KB), un modelo de audio AudioPxNet con 3 semillas y 262K caracteres de lexico disperso, y un lector `mmap` MIDX0003 con DEFLATE que sustituye el catalogo en RAM por acceso mapeado. La model card no detalla el volumen de tokens ni la composicion exacta del dataset de entrenamiento.

## Capacidades

- Clasificacion de metadatos de ficheros y releases BitTorrent en categorias (incluida la categoria 11, `unknown`).
- Clasificacion de medios (audio, video, anime) con gates especializados y verificacion de ground truth via MediaInfo.
- Deteccion de consistencia de año en enlaces de trabajo (work linking) con verificacion de coincidencia.
- Seguridad Plane-0: veto de homonimos adversariales y trampas de malware (6/6 Policy-2 malware traps, 2/2 benign spared).
- Clasificacion multilingue en 9 idiomas (en, ja, fr, de, es, it, ru, ko, zh).
- Salidas estructuradas: `parsed_release`, `trust_flags`, `conformal_set`, `certainty_tier` y priors desacoplados (`grab_outcome_priors_v5.json`, 14,8 KB).
- Inferencia en CPU pura, sin GPU, con runtime Rust sin dependencias y contenedores multi-arch.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador, no un LLM.

## Casos de uso

- Indexacion de trackers BitTorrent: el modelo clasifica automaticamente releases y ficheros en categorias con una tasa de acierto del 94,51%-95,24% en categoria 11, lo que permite poblar catalogos sin intervencion manual.
- Filtrado de contenido en buscadores tipo Bitmagnet o Rats Search: se integra via Docker Compose y etiqueta resultados en tiempo real con latencia p95 de 12,27 ms en contenedor de 512 MiB y 1 vCPU.
- Deteccion de homonimos y releases fraudulentos: el veto adversarial (15/15, 0,00% falsos positivos) descarta ficheros que intentan suplantar titulos conocidos.
- Verificacion de consistencia de año: el work linking con MediaInfo alcanza 1.283/1.509 (85,02%) con 100% de consistencia de año, util para normalizar metadatos de catalogo.
- Clasificacion de audio y anime: los gates especializados elevan la precision de audio P(x) a 94,90% en datos post-freeze y el F1 de anime en +5,91 pp, adecuado para plataformas de medios que necesitan separar tipos de contenido.
- Despliegue en entornos con recursos limitados: al correr en CPU con 30,2 MB de pesos activos y delta anonimo de +0,49 MiB, es viable en VPS pequenos, contenedores edge o Raspberry Pi sin GPU.
- Moderacion y seguridad de descargas: las trampas de malware Policy-2 (6/6) y la reduccion de fugas `xxx -> media` (-62,5%) permiten usarlo como capa de saneamiento previa a la exposicion de resultados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Categoria 11 (`cal_c`, sealed) | 94,51% (`unknown` +8,11 pp vs v4.0.0, 56,45% -> 64,56%) |
| Categoria 11 (`R35-live`, sealed) | 95,24% (Clean-10: 97,36%) |
| Categoria 11 (`R37-live`, N=395, post-freeze) | +1,78 pp (17W/10L) |
| Clean-10 (`R37-live`) | +1,97 pp |
| Audio P(x) (`cal_c`) | 89,35% (+3,05 pp, p=0,0125) |
| Audio P(x) (`R36-live`) | 94,90% (+5,10 pp, 6W/1L) |
| MediaInfo ground truth (N=3.899) | 98,46% |
| Anime F1 (`cal_c`) | 90,48% (+5,48 pp) |
| Anime F1 (`R35-live`) | 87,88% (+5,91 pp) |
| Invariancia Cert-2 subtitulos | 0/1.000 offline, 0/200 HTTP |
| Homonymos adversariales Tier-B | 15/15 vetados (0,00% FP) |
| Work linking MediaInfo Tier-A | 1.283/1.509 (85,02%), 100% consistencia de año |
| Fugas `xxx -> media` (`cal_c`) | -62,5% vs v3.18.0 (8 -> 7 -> 3) |
| Fugas `xxx -> media` (`R35-live`) | 0 (3 -> 0) |
| Malware traps Policy-2 | 6/6 (2/2 benign spared) |
| Paridad ORT 1.19.2 | 512/512 a 0,0 |
| Fuga RSS | 0 B en 4.096 filas de 64 ficheros |
| Latencia p95 (contenedor 512m/1 vCPU) | 12,27 ms |
| RAM incremental del catalogo | +0,49 MiB (vs +273,02 MiB en Python, 557x menos) |

## Requisitos de hardware

- VRAM: no aplica; inferencia exclusivamente en CPU.
- RAM: contenedor de referencia de 512 MiB con 1 vCPU (119,44 MiB live, -5,18 MiB de deriva, 0 OOMs).
- Pesos activos: 30,2 MB en 18 ficheros core; especialista de 3,55 MB; tabla anime de 284 KB; priors de 14,8 KB.
- GPU: no necesaria ni soportada de forma nativa; el pipeline es CPU-only.
- Cabe en cualquier consumer hardware: VPS pequenos, contenedores edge, Raspberry Pi y similares.
- Despliegue: contenedores multi-arch desde `ghcr.io/spencernorton/armiger-ultra:5.0.0`, Docker Compose (Bitmagnet, Rats Search, Standalone), runtime Rust `cdylib` y ONNX Runtime 1.19.2.
- Latencia: p95 de 12,27 ms por fila en el contenedor de referencia; coste amortizado del especialista de +0,014 ms por fila.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Armiger Ultra v5.0.0 | Clasificador de metadatos (Rust + ONNX INT8) | 30,2 MB pesos activos | no disponible | Cat-11 94,51%-95,24%; audio 94,90% | Apache-2.0 | Hugging Face, ghcr.io, GitHub |
| Armiger Ultra v3.18.0 | Generacion anterior del mismo modelo | ~7x mayor que v5.0.0 | no disponible | Inferior en Cat-11 y audio | Apache-2.0 | Hugging Face, GitHub |
| Armiger Ultra v3.11 | Generacion anterior del mismo modelo | ~21,1x mayor que v5.0.0 | no disponible | Inferior en Cat-11 y audio | Apache-2.0 | Hugging Face, GitHub |
| Clasificadores genericos de texto (BERT/distilados) | Transformer encoder | 60M-340M | 512 tokens | No especializados en metadatos BitTorrent | variable | Hugging Face |

No se dispone de comparaciones con clasificadores especializados de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso, y no debe evaluarse como un LLM.
- El rendimiento esta acotado al dominio BitTorrent/DHT y metadatos de ficheros; fuera de ese ambito su utilidad es limitada.
- La model card no detalla sesgos conocidos ni composicion del dataset de entrenamiento, por lo que no es posible auditar sesgos de forma independiente.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en filas de margen bajo; el especialista Stage-2.5 solo cubre el 3,5%-4,0% de esos casos.
- La cobertura linguistica declarada es de 9 idiomas, pero no se especifica el rendimiento por idioma.
- Aunque la licencia es Apache-2.0 (permite uso comercial), conviene verificar los terminos de los catalogos auxiliares (AniDB-35K, MediaInfo) y de los contenedores distribuidos.
- El determinismo exacto depende de ONNX Runtime 1.19.2; otras versiones pueden romper la invariancia declarada.
- El catalogo `.midx` es opcional pero necesario para algunas funciones de work linking; su ausencia degrada capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/NorviTech/armiger-ultra
- GitHub: https://github.com/spencernorton/armiger
- NorviTech AI Models: https://norvitech.com/ai-models/#armiger-ultra
- Contenedor: ghcr.io/spencernorton/armiger-ultra:5.0.0
- Imagenes de rendimiento: assets/chart1_v500_systems_pareto.png, assets/chart2_v500_accuracy_safety_mmgl.png, assets/chart3_v500_capability_matrix.png, assets/chart4_v500_v40_v45_v50_scorecard.png (dentro del repo de Hugging Face)
