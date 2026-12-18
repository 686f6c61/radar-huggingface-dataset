# WildanFrananda/indonesian-address-crf

## Resumen

`WildanFrananda/indonesian-address-crf` es un modelo de etiquetado de tokens basado en un campo aleatorio condicional (CRF) de cadena lineal, entrenado con la librería `crfsuite` mediante el optimizador L-BFGS. Lo desarrolla Wildan Frananda y su objetivo es descomponer direcciones postales indonesias escritas en texto libre y con ruido en nueve campos estructurados: `street`, `number`, `rt`, `rw`, `village`, `district`, `city`, `province` y `postal_code`.

No es un modelo neuronal ni un LLM: el artefacto principal es un binario CRFSuite de unos 836 KB, acompañado de un gazetteer JSON de 914 KB con 83.202 regiones administrativas indonesias y ficheros de manifiesto y evaluación. El entrenamiento y la inferencia se realizan en R puro, sin ficheros `.rds`, lo que evita riesgos de deserialización como CVE-2024-27322. Es relevante para pipelines de normalización de direcciones y pre-rellenado de formularios en Indonesia, donde la nomenclatura administrativa (RT/RW, kelurahan, kecamatan) y las abreviaturas informales dificultan el parseo con reglas simples.

El modelo se entrenó sobre un dataset sintético propio y se evaluó frente a direcciones reales de OpenStreetMap, con una brecha notable entre ambos dominios (F1 macro de 0,9851 en sintético frente a 0,6849 en OSM real).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRF de cadena lineal (CRFSuite, L-BFGS) |
| Parametros totales | No disponible (modelo no neuronal; binario de 836 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa por documento tokenizado; sin ventana declarada) |
| Tipos de cuantizacion | No aplica (binario nativo CRFSuite) |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | ODbL 1.0 |
| Formato de pesos | Binario nativo CRFSuite (`address.crfsuite`) + `gazetteer.json`, `manifest.json`, `eval_report.json` |

## Arquitectura y entrenamiento

El modelo es un CRF de cadena lineal entrenado con CRFSuite usando L-BFGS, con hiperparámetros `c1 = 0.1`, `c2 = 0.1`, `feature.minfreq = 3` y `max_iterations = 100`. El pipeline de características construye 41 columnas de atributos por token a partir de la tokenización de la dirección y de un gazetteer de regiones administrativas indonesias en minúsculas (83.202 regiones: villages, districts, cities y provinces). Todo el código de entrenamiento y servicio está en R puro, con la versión de R 4.6.1 registrada en el manifiesto y marca temporal de entrenamiento UTC 2026-12-07T03:56:43Z.

El entrenamiento se realizó sobre el dataset sintético `WildanFrananda/indonesian-address-synthetic`. La evaluación se hizo con un holdout estricto anti-fuga: se eliminaron 3.279 nombres de calles reales del conjunto de calles sintéticas de entrenamiento, y se comparó contra 5.000 direcciones reales de OpenStreetMap (`test_osm_real`) y 5.000 direcciones sintéticas de validación. No se emplearon técnicas de RLHF ni DPO, al no tratarse de un modelo generativo.

## Capacidades

- Etiquetado de tokens (token classification) para extraer nueve campos de una dirección: `street`, `number`, `rt`, `rw`, `village`, `district`, `city`, `province` y `postal_code`.
- Normalización de abreviaturas y ruido propios de direcciones informales indonesias (por ejemplo, `jln` → `Jl.`, `jakpus` → `Jakarta Pusat`, `rt3/rw5` → `003`/`005`).
- Resolución de entidades administrativas mediante gazetteer de 83.202 regiones.
- Inferencia en R puro con `crfsuite::as.crf` y funciones de dominio compartidas (`tokenize_address`, `prepare_gazetteer_sets`, `build_crf_token_features`, `build_crf_attribute_matrix`, `assemble_tagged_address`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe: únicamente indonesio.

## Casos de uso

- Pre-rellenado de formularios de envío: el modelo descompone una dirección escrita por el usuario en los campos estructurados del formulario, que se presentan como sugerencia para confirmación humana antes de guardar.
- Normalización para geocodificación: los campos extraídos (`village`, `district`, `city`, `province`, `postal_code`) alimentan un geocodificador o una consulta a un servicio de mapas, mejorando la tasa de acierto frente a pasar la cadena cruda.
- Limpieza de bases de datos de clientes: procesar en lote direcciones almacenadas como texto libre para separar calle, número y región, con revisión posterior de los casos de baja confianza.
- Enriquecimiento de registros de OpenStreetMap: extraer campos estructurados de etiquetas `addr:*` para detectar duplicados o incoherencias administrativas, aunque con la advertencia de la brecha sintético-real.
- Validación de direcciones en comercio electrónico: comprobar que la provincia y la ciudad declaradas son coherentes con el código postal y la región extraídos, marcando envíos sospechosos.
- Demo interactiva en Shiny for R: el autor publica un espacio de demostración para probar el parseo de direcciones antes de integrarlo en un pipeline.

## Benchmarks y rendimiento

Evaluación sobre 5.000 direcciones reales de OpenStreetMap (`test_osm_real`) y 5.000 direcciones sintéticas de validación:

| Modelo | Conjunto | Muestras | F1 macro | Exact-Match Share |
|---|---|---:|---:|---:|
| Baseline gazetteer + regex | `test_osm_real` | 5.000 | 0,5090 | 0,1460 |
| CRFSuite (`address.crfsuite`) | `test_osm_real` | 5.000 | 0,6849 | 0,6026 |
| Baseline gazetteer + regex | `validation_synthetic` | 5.000 | 0,7038 | 0,1420 |
| CRFSuite (`address.crfsuite`) | `validation_synthetic` | 5.000 | 0,9851 | 0,9030 |

F1 por campo en `test_osm_real`:

| Campo | Soporte | F1 baseline | F1 CRFSuite | Delta |
|---|---:|---:|---:|---:|
| `street` | 5.000 | 0,2669 | 0,7804 | +0,5135 |
| `number` | 3.274 | 0,7069 | 0,8446 | +0,1377 |
| `village` | 90 | 0,0149 | 0,1144 | +0,0995 |
| `district` | 778 | 0,1577 | 0,4997 | +0,3420 |
| `city` | 3.051 | 0,6398 | 0,7429 | +0,1031 |
| `province` | 970 | 0,7850 | 0,8225 | +0,0375 |
| `postal_code` | 2.263 | 0,9916 | 0,9899 | -0,0017 |

En `validation_synthetic`, `rt` y `rw` tienen soporte de 2.275 cada uno y alcanzan F1 de 1,0000 frente a 0,9132 y 0,9148 del baseline. Los registros `addr:*` de OSM en Indonesia no incluyen etiquetas `rt`/`rw`.

## Requisitos de hardware

- VRAM: no aplica; es un modelo CRF no neuronal que se ejecuta en CPU.
- Memoria: el binario del modelo ocupa 836 KB y el gazetteer 914 KB; el consumo total en memoria es del orden de unos pocos MB.
- GPU: no requiere GPU; funciona en cualquier máquina con R 4.6.1 y el paquete `crfsuite`.
- Cabe en cualquier equipo, incluidos portátiles de gama baja y contenedores pequeños.
- Despliegue: inferencia en R puro (paquete `crfsuite`, `jsonlite`); demo con Shiny for R. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, por no ser un modelo de pesos neuronales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `WildanFrananda/indonesian-address-crf` | CRF de cadena lineal | 836 KB + gazetteer 914 KB | Indonesio | ODbL 1.0 | Hugging Face |
| Baseline gazetteer + regex del autor | Reglas y diccionario | No disponible | Indonesio | No disponible | Incluido en `eval_report.json` |
| Modelos NER multilingües tipo transformer (p. ej. XLM-R) | Transformer | Cientos de millones de parámetros | Multilingüe | Variable | No comparados en la información disponible |

No se han publicado comparativas frente a modelos neuronales de NER o de parseo de direcciones en la información disponible. La única comparación documentada es contra el baseline gazetteer + regex del propio autor, con los resultados de la tabla de benchmarks.

## Limitaciones y advertencias

- Brecha sintético-real: F1 macro cae de 0,9851 en sintético a 0,6849 en OSM real. La precisión de `village` en OSM es de 0,0652 (F1 0,1144) porque `addr:suburb`/`addr:village` está poco etiquetado (90 de 5.000 registros) y se mezcla con `addr:district`.
- Solo indonesio (`id`); las direcciones en otros idiomas quedan fuera de alcance.
- Los descriptores de edificio o unidad (nombres de centros comerciales, `Lt. 3 Blok B`) y las referencias a puntos de interés (`dekat Indomaret`) no son campos objetivo y pueden acabar asignados a `street` o a `O`.
- `rt`/`rw` solo está validado en datos sintéticos (F1 1,0000); en OSM no hay etiquetas de ese tipo para evaluarlo.
- Uso previsto: pre-rellenado asistido y normalización para geocodificación con confirmación humana. No se debe sobrescribir direcciones de forma silenciosa en operaciones críticas de envío o facturación.
- Licencia ODbL 1.0: impone obligaciones de atribución y compartición derivadas de OpenStreetMap (© OpenStreetMap contributors); las tablas administrativas proceden de `cahyadsn/wilayah` (MIT).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede asignar etiquetas incorrectas en direcciones ambiguas o con regiones ausentes del gazetteer.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WildanFrananda/indonesian-address-crf
- Dataset sintético: https://huggingface.co/datasets/WildanFrananda/indonesian-address-synthetic
- Código de entrenamiento y servicio: https://github.com/WildanFrananda/kinetix-insight-service
- Funciones de dominio en R: https://github.com/WildanFrananda/kinetix-insight-service/tree/main/R/domain
- Demo interactiva (Shiny for R): https://huggingface.co/spaces/WildanFrananda/indonesian-address-parser
- Tablas administrativas de origen: `cahyadsn/wilayah` (MIT, commit `c2eff0881e3c75b8822f8c84ea9d23affc11aadb`)
