# NorviTech/armiger-ultra

## Resumen

Armiger Ultra v5.0.0 (Foundry Gen-5) es un clasificador de texto y metadatos desarrollado por NorviTech, disenado especificamente para clasificar nombres de ficheros y arboles de directorios provenientes de torrents y redes BitTorrent/DHT. El modelo combina un runtime en Rust sin dependencias (`cdylib`) con un modelo ONNX INT8 estatico de QOperator, y su proposito principal es la clasificacion de metadatos de medios, la deteccion de contenido no deseado (safety Plane-0) y la desambiguacion de ficheros homonimos mediante geometria de arbol de directorios de 40 dimensiones.

Con un peso activo de 30,2 MB repartido en 18 ficheros core, el modelo es 21,1 veces mas pequeno que la version v3.11 y 7,0 veces menor que v3.18.0. Su relevancia actual radica en que resuelve la inferencia en CPU con huella de memoria muy reducida (119,44 MiB en contenedor de 512 MiB con 1 vCPU), lo que lo hace viable en entornos de bajo recursos para pipelines de indexacion de torrents a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: featurizer de una pasada en Rust + ONNX Static QOperator INT8 + especialista condicional DeepSets/Transformer de 3 capas (Stage-2.5) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 estatico (QOperator), calibrado en entrenamiento |
| Idiomas soportados | en, ja, fr, de, es, it, ru, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (runtime Rust `cdylib` + `MIDX0003` DEFLATE) |

## Arquitectura y entrenamiento

Armiger Ultra v5.0.0 emplea una arquitectura en cascada. La primera etapa es un featurizer de una pasada escrito en Rust que extrae caracteristicas lexicas dispersas (262K Char-WB) y geometria de arbol de directorios de 40 dimensiones. Sobre esa representacion actua un modelo ONNX INT8 estatico con QOperator (ORT 1.19.2) que garantiza invariancia de batch exacta (`0.0000000000` entre B1 y B32). Para el 3,5%-4,0% de filas de margen bajo se activa un especialista condicional Stage-2.5 de 3,55 MB que combina DeepSets sobre el arbol de ficheros con un transformer de 3 capas, con un coste amortizado de +0,014 ms por fila.

El sistema incluye ademas un gate de audio multi-cabeza (tabla hash AniDB-35K de 284 KB), un lector `mmap` `MIDX0003` DEFLATE sin asignaciones de memoria y una capa de seguridad Plane-0 en Rust. Los datos de entrenamiento, el numero de tokens y la composicion del dataset no estan disponibles en la informacion proporcionada. El modelo se distribuye como pesos ONNX mas un runtime Rust compilado, con contenedores multi-arquitectura para CPU publicados en `ghcr.io/spencernorton/armiger-ultra:5.0.2`.

## Capacidades

- Clasificacion de metadatos de ficheros y torrents (categoria, tipo de medio, coherencia de anio).
- Clasificacion de texto multilingue en 9 idiomas (en, ja, fr, de, es, it, ru, ko, zh).
- Deteccion de contenido no deseado mediante Plane-0 safety (veto de homonimos adversariales, trampas de malware Policy-2).
- Desambiguacion de ficheros homonimos mediante geometria de arbol de directorios (MMGL v4.5 de 6 etapas).
- Clasificacion de audio y anime mediante gate multi-cabeza y AudioPxNet de 3 semillas.
- Salidas estructuradas adicionales: `parsed_release`, `trust_flags`, `conformal_set`, `certainty_tier`.
- Inferencia en CPU con runtime Rust sin dependencias y lectura `mmap` de bajo consumo de memoria.
- No se documentan capacidades de generacion de texto, razonamiento generativo, codigo ni tool calling.

## Casos de uso

- Indexacion de torrents a gran escala: el modelo clasifica nombres de ficheros y arboles de directorios en pipelines de indexacion (por ejemplo Bitmagnet o Rats Search) con 119,44 MiB de RAM en contenedor de 512 MiB y 1 vCPU, lo que permite procesar catalogos masivos sin GPU.
- Filtrado de seguridad en plataformas P2P: Plane-0 safety reduce las fugas de contenido `xxx -> media` en un 62,5% frente a v3.18.0 y veta 15/15 homonimos adversariales con 0,00% de falsos positivos, adecuado para moderacion automatica de indices.
- Desambiguacion de releases de medios: la geometria de arbol de directorios de 40 dimensiones y el especialista Stage-2.5 resuelven homonimos y releases ambiguos con un 85,02% de enlazado correcto contra ground truth de MediaInfo.
- Clasificacion de audio y anime: el gate multi-cabeza con tabla AniDB-35K alcanza 98,46% de acierto frente a MediaInfo (N=3.899) y F1 de 90,48% en anime, util para catalogar bibliotecas multimedia.
- Clasificacion multilingue de metadatos: soporta 9 idiomas, lo que permite procesar titulos y nombres de ficheros en ingles, japones, frances, aleman, espanol, italiano, ruso, coreano y chino en un unico modelo.
- Despliegue en entornos de bajo recursos: al ser un `cdylib` Rust sin dependencias con ONNX INT8, puede integrarse en contenedores CPU (Docker Compose, multi-arquitectura) sin GPU ni stack Python, con 12,27 ms de p95 y 0 OOMs.
- Clasificacion de texto generica: el pipeline declarado es `text-classification`, por lo que puede usarse como clasificador de texto corto en los idiomas soportados, aunque el modelo esta optimizado para metadatos de ficheros.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Cat-11 `cal_c` (sealed) | 94,51% | Stage-2.5 activado |
| Cat-11 `R35-live` (sealed) | 95,24% | Clean-10 97,36% |
| Cat-11 `R37-live` (N=395) | +1,78 pp | 17W/10L |
| Audio P(x) `cal_c` | 89,35% | +3,05 pp vs anterior, p=0,0125 |
| Audio P(x) `R36-live` | 94,90% | +5,10 pp, 6W/1L |
| MediaInfo ground truth (N=3.899) | 98,46% | — |
| Anime F1 `cal_c` | 90,48% | +5,48 pp |
| Anime F1 `R35-live` | 87,88% | +5,91 pp |
| Homonymos adversariales Tier-B | 15/15 vetados | 0,00% FP |
| MediaInfo Tier-A work linking | 1.283/1.509 (85,02%) | 100% consistencia de anio |
| Fugas `xxx -> media` `cal_c` | -62,5% vs v3.18.0 | 8 -> 7 -> 3 |
| Fugas `xxx -> media` `R35-live` | 0 | 3 -> 0 |
| Policy-2 malware traps | 6/6 | 2/2 benignos preservados |
| Paridad ORT 1.19.2 | 512/512 (0,0) | — |
| Fuga RSS | 0 B en 4.096 filas | — |
| Latencia p95 | 12,27 ms | Contenedor 512m/1-vCPU |
| RAM incremental | +0,49 MiB | vs +273,02 MiB de Python |

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU.
- GPU recomendadas: no aplica (runtime Rust CPU + ONNX Runtime CPU).
- Consumer GPU: no aplica; el despliegue objetivo es CPU.
- Memoria RAM: 119,44 MiB en contenedor de 512 MiB con 1 vCPU (6 etapas MMGL v4.5), con deriva de -5,18 MiB.
- Opciones de despliegue: contenedores multi-arquitectura `ghcr.io/spencernorton/armiger-ultra:5.0.2`, Docker Compose (Bitmagnet, Rats Search, Standalone), runtime Rust `cdylib` (`libarmiger_core_rs.so`) con ONNX Runtime 1.19.2, y quickstarts Python.
- Latencia y throughput: 12,27 ms p95 en contenedor de 512 MiB/1 vCPU; +0,014 ms por fila amortizado cuando se activa el especialista Stage-2.5.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Armiger Ultra es un clasificador especializado de metadatos de torrents con runtime Rust propio, una categoria muy especifica sin alternativas equivalentes identificadas en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado en clasificacion de metadatos de ficheros y torrents; su uso como clasificador de texto generico puede estar limitado por el dominio de entrenamiento.
- No se documentan datos sobre sesgos, aunque el entrenamiento con datos de torrents puede heredar sesgos de ese dominio.
- Riesgo de alucinacion: no aplica en sentido generativo (es un clasificador), pero la clasificacion puede ser erronea en releases ambiguos; el modelo expone `certainty_tier` y `conformal_set` para gestionar incertidumbre.
- Limitaciones de contexto e idioma: no se documenta longitud de contexto; los idiomas soportados son 9, sin cobertura de otros.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft.
- Es necesario usar software Armiger 5.0.2 o posterior; las versiones 5.0.1 y 5.0.2 corrigen un crash con torrents de ruta vacia y un lote atascado con nombre en blanco (los pesos no cambian).
- Dependencia de ONNX Runtime 1.19.2 para la paridad exacta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/NorviTech/armiger-ultra
- GitHub: https://github.com/spencernorton/armiger
- NorviTech AI Models: https://norvitech.com/ai-models/#armiger-ultra
- Contenedor: `ghcr.io/spencernorton/armiger-ultra:5.0.2`
