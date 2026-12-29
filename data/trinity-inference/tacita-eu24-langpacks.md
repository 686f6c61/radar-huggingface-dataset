# Trinity-Inference/tacita-eu24-langpacks

## Resumen

Tacita Multilingual Language Packs (30 Languages) es un paquete de datos lexicos, tablas de ortografia y tablas de indexado de lectura en formato binario para 30 idiomas, distribuido por Trinity-Inference como artefacto complementario del motor on-device Tacita. No es un modelo neuronal: el repositorio contiene tablas de frecuencias de palabras, capitalizacion, validacion ortografica y ordenacion, empaquetadas por idioma e indexadas en un `manifest.json` con longitudes exactas en bytes y sumas SHA-256.

El conjunto cubre 24 idiomas europeos (ingles, aleman, espanol, frances, italiano, portugues, polaco, bulgaro, checo, danes, estonio, finlandes, croata, hungaro, lituano, letones, maltes, neerlandes, rumano, ruso, eslovaco, esloveno, sueco y ucraniano) mas arabe, griego, japones, coreano, vietnamita y chino mandarin. Su relevancia practica reside en que permite anadir correccion ortografica, segmentacion de lectura e indexado lexico a aplicaciones offline sin depender de servicios en la nube y con licencias de datos abiertos compatibles con uso comercial.

El tamano del repositorio es de 0,1 GB, lo que lo hace adecuado para distribucion embebida en clientes de escritorio, movil o navegador. Los datos provienen de diccionarios y listas de palabras abiertas, de FineWeb-2, de Unicode Unihan y, para el japones, de Google Mozc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: conjunto de datos lexicos binarios (tablas de frecuencia, capitalizacion, validacion ortografica e indexado), no un modelo neuronal |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | 30: 24 europeos (`en`, `de`, `es`, `fr`, `it`, `pt`, `pl`, `bg`, `cs`, `da`, `et`, `fi`, `hr`, `hu`, `lt`, `lv`, `mt`, `nl`, `ro`, `ru`, `sk`, `sl`, `sv`, `uk`) mas `ar`, `el`, `ja`, `ko`, `vi`, `zh` |
| Licencia | `mixed-open-data` (cada pack en `manifest.json` conserva su licencia de origen: CC BY 3.0, CC BY 4.0, MPL 1.1, BSD 2-Clause, MIT-compatible, ODC-By 1.0, Unicode License v3, BSD-3-Clause) |
| Formato de pesos | No aplica: tablas binarias por carpeta de idioma mas `manifest.json` con longitudes en bytes y checksums SHA-256 |
| Tamano del repositorio | 0,1 GB |
| Descargas | 0 |
| Likes | 0 |
| Creado | 2026-12-26 |
| Actualizado | 2026-12-26 |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Su estructura se organiza en carpetas por idioma, cada una con ficheros binarios de tablas lexicas: frecuencias de palabras, reglas de capitalizacion, validacion ortografica y tablas de lectura ordenadas. Un `manifest.json` central describe cada pack con su longitud exacta en bytes y su SHA-256, lo que permite verificar integridad y cargar las tablas por idioma bajo demanda.

La procedencia de los datos varia por grupo de idiomas. Los packs "Big-6" (`en`, `de`, `es`, `fr`, `it`, `pt`, `pl`) derivan de diccionarios y listas de palabras abiertas con licencias CC BY 3.0, CC BY 4.0, MPL 1.1, BSD 2-Clause y compatibles con MIT. Los otros 21 packs alfabeticos o silabicos proceden de FineWeb-2 bajo ODC-By 1.0. El chino mandarin combina Unicode Unihan (Unicode License v3) y FineWeb-2; el japones combina Google Mozc (BSD-3-Clause, con NAIST Japanese Dictionary/IPAdic e ICOT Free Software sin garantia, y Okinawa Public Domain Dictionary), Unihan y FineWeb-2. No hay proceso de entrenamiento ni ajuste por refuerzo, ya que no se trata de un modelo generativo.

## Capacidades

- Tablas de frecuencia de palabras por idioma para ranking lexico y autocompletado.
- Reglas de capitalizacion especificas por idioma.
- Validacion ortografica basada en listas y tablas de palabras.
- Tablas de indexado de lectura ordenadas para acceso rapido por clave.
- Cobertura de 30 idiomas, incluidos sistemas alfabeticos (latinos, cirilicos, griego, arabe, vietnamita) y sistemas CJK (japones, coreano, chino mandarin).
- Verificacion de integridad mediante checksums SHA-256 y longitudes por fichero en el manifiesto.
- Carga selectiva por idioma, apta para dispositivos con almacenamiento limitado.
- No incluye generacion de texto, razonamiento, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Correccion ortografica y sugerencias en editores y aplicaciones de escritura offline: las tablas de validacion y frecuencia permiten detectar errores y ordenar candidatos sin salida a red, con carga por idioma desde el manifiesto.
- Autocompletado en buscadores embebidos o barras de direccion: las tablas de frecuencia y capitalizacion sirven para ordenar sugerencias locales en clientes de escritorio o movil.
- Teclados predictivos y de correccion en dispositivos desconectados: el tamano total de 0,1 GB permite preinstalar el pack completo o solo los idiomas instalados en el dispositivo.
- Indexado y segmentacion de lectura en lectores electronicos: las tablas de lectura ordenadas facilitan saltos a palabras o terminos concretos y la construccion de indices locales.
- Normalizacion y validacion de entradas multilingues en pipelines de datos: el manifiesto con checksums permite verificar la version exacta de las listas empleadas en un proceso reproducible.
- Procesamiento en entornos con requisitos de residencia de datos o sin conectividad: al ser datos locales con licencias abiertas y compatibles con uso comercial, encaja en despliegues regulados.
- Verificacion de integridad de artefactos de datos en CI/CD: las sumas SHA-256 y longitudes del manifiesto permiten validar descargas o empaquetados antes de publicar o ejecutar un build.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de packs de datos lexicos y no de un modelo neuronal, no se aplican metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: no aplica; no requiere GPU, ya que no ejecuta inferencia neuronal.
- CPU y memoria: el repositorio completo ocupa 0,1 GB; la memoria en tiempo de ejecucion depende del pack cargado y del indexado en memoria del cliente que consuma las tablas.
- Dispositivos: apto para dispositivos de consumo (movil, portatil, navegador, electronica embebida) y para entornos de servidor sin GPU.
- Despliegue: distribucion como artefacto de datos; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen de la implementacion del cliente que cargue las tablas.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada otros conjuntos de datos lexicos comparables ni alternativas de la misma categoria con las que contrastar parametros, cobertura, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no comprende lenguaje natural y no ofrece las capacidades de un LLM.
- Licencia mixta: cada pack conserva su licencia de origen y hay que verificar las condiciones por idioma antes de redistribuir; los packs derivados de FineWeb-2 exigen atribucion bajo ODC-By 1.0 y Unihan bajo Unicode License v3.
- El pack japones incluye componentes distribuidos sin garantia (ICOT Free Software) y de terceros con condiciones especificas (Mozc, NAIST/IPAdic, Okinawa Public Domain Dictionary); revisar el aviso legal antes de uso comercial.
- Sin datos de evaluacion de calidad: no consta informacion sobre cobertura, precision ortografica ni tamano de vocabulario por idioma.
- Sin fechas de actualizacion de las fuentes subyacentes ni politica de mantenimiento declarada.
- Repositorio sin descargas ni likes: no hay evidencia de validacion comunitaria ni de uso en produccion.
- No se especifica compatibilidad con ninguna version concreta del motor Tacita ni formato de carga en documentacion publica del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Trinity-Inference/tacita-eu24-langpacks
- FineWeb-2 (datos de origen): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Unicode Character Database (Unihan): https://www.unicode.org/Public/UCD/latest/ucd/Unihan.zip
- Google Mozc: https://github.com/google/mozc
