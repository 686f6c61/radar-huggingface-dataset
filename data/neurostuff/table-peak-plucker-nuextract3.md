# neurostuff/table-peak-plucker-nuextract3

## Resumen

table-peak-plucker-nuextract3 es un ajuste fino del modelo NuExtract3 de Numind, desarrollado por el equipo de neurostuff para una tarea muy concreta dentro del dominio de la neuroimagen: extraer de forma estructurada las coordenadas cerebrales que aparecen en las tablas de resultados de articulos cientificos y decidir a que analisis estadistico pertenece cada coordenada. El modelo no es de proposito general; es un extractor especializado que convierte tablas impresas en representaciones estructuradas con espacio de coordenadas, etiquetas de estadisticos y agrupacion por analisis.

El modelo parte de la arquitectura de NuExtract3 (etiquetada como `qwen3_5` en los metadatos de Hugging Face) y cuenta con aproximadamente 4.540 millones de parametros en pesos safetensors, con un repositorio de 36,3 GB que incluye las distintas versiones publicadas como tags. Se distribuye bajo licencia Apache 2.0 y esta pensado para integrarse en la etapa `analyses` del pipeline ns-pond de ingestion de literatura neurocientifica, con una peticion por tabla.

Su relevancia actual radica en que resuelve un problema de curacion de datos dificil de automatizar: la agrupacion correcta de coordenadas en analisis estadisticos distintos, un paso que en las meta-analisis de neuroimagen suele requerir revision manual. La version v24 prioriza explicitamente la agrupacion, alcanzando un 96,1% de acierto en agrupacion sobre la mitad de test de neurometabench, con un 73,8% de recall a 2 mm de tolerancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3_5` en Hugging Face; incluye capas Mamba con tensores `A_log`, `dt_bias`, convoluciones y normas) |
| Parametros totales | 4.539.265.536 (aprox. 4,54 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con `--max-tokens 24000`; la tabla mas larga del dataset tiene 15.876 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados, no adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de `numind/NuExtract3` (revision `c99dc8f5641b866aa0192b6ea78f84bf9f3535f1`), un modelo multimodal image-text-to-text. La model card indica que los pesos publicados son pesos fusionados: el entrenamiento con LoRA actualiza 177 tensores sobre los que LoRA no tiene control (los `A_log`, `dt_bias`, convoluciones y normas de las capas Mamba), por lo que cargar solo el adaptador produciria resultados silenciosamente incorrectos. La tarea se formula como extraccion estructurada conversacional, con una peticion por tabla.

El entrenamiento de la version v24 se realizo sobre el dataset `neuro-tables` v24 (commit `4c18e9132f24363b9df33b58f6c3c6ef24153bd1`), con 6.612 ejemplos que ensenan decisiones de agrupacion: filas "Cluster N" que numeran los clusters de un mismo resultado, bloques de columnas lado a lado que se separan cuando sus cabeceras nombran grupos o sesiones y se mantienen cuando son Left y Right de un mismo resultado, y columnas de etiquetas (Contrast, Group, ROI) que inician un nuevo analisis frente a columnas de lobulo o hemisferio que no lo hacen. Unas 4.000 muestras son gemelos generados que cambian solo la cabecera o columna decisiva. Se entrenó en 3 A100 con `--max-tokens 24000` y los pesos publicados corresponden al paso 1.800 de 2.398, elegido sobre la mitad de tuning de neurometabench antes de puntuar la mitad de test. Cada release incluye un `provenance.json` que fija el commit exacto del dataset.

## Capacidades

- Extraccion estructurada de coordenadas cerebrales impresas en tablas de resultados de articulos de neuroimagen.
- Agrupacion de coordenadas por analisis estadistico: identifica que coordenadas pertenecen a un mismo resultado.
- Deteccion y notificacion del espacio de coordenadas (por ejemplo, MNI) de cada tabla.
- Etiquetado de cada estadistico asociado a las coordenadas.
- Comprension de tablas con estructuras complejas: filas "Cluster N", bloques de columnas con cabeceras de grupo o sesion, columnas de etiquetas frente a columnas anatomicas.
- Salida conversacional estructurada compatible con `structured_outputs` (gramatica) en vLLM.
- Capacidad multimodal image-text-to-text heredada del modelo base.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Curacion automatizada de meta-analisis de neuroimagen: el modelo procesa cada tabla de resultados de un corpus de papers y devuelve las coordenadas agrupadas por analisis, reduciendo la revision manual necesaria para construir bases de datos como Neurosynth o BrainMap.
- Pipeline de ingestion de literatura (ns-pond): se integra como etapa `analyses` con una peticion por tabla, sirviendo bajo vLLM con un nombre versionado (`nu-v24`) que queda fijado en la huella del pipeline para reproducibilidad.
- Extraccion de coordenadas de estudios de semillas (seed-based) y centros de ROI: la version v23 trata cada fila de tres numeros como un punto, incluyendo semillas, centros de ROI, picos de otros estudios, indices de voxel y objetivos de estimulacion, y un paso posterior asigna roles.
- Normalizacion de tablas heterogeneas: maneja tablas con bloques de columnas lado a lado, cabeceras de grupo o sesion y columnas de etiquetas, agrupando correctamente segun la semantica de la cabecera.
- Verificacion y auditoria de bases de datos existentes: al puntuar con tolerancia de 2 mm, permite contrastar coordenadas ya extraidas contra las tablas originales y detectar errores de agrupacion.
- Procesamiento por lotes con reintento controlado: las tablas cuya respuesta entra en bucle o no parsea se reintentan bajo plantilla como gramatica con `repetition_penalty` 1.1, lo que permite automatizar el procesamiento de corpus grandes sin intervencion manual en la mayoria de casos.

## Benchmarks y rendimiento

Resultados en la mitad de test de neurometabench (204 papers, 451 tablas), con el prompt de produccion, decodificacion greedy y tolerancia de 2 mm:

| Metrica | v23 | v24 |
|---|---|---|
| Recall | 74,0% | 73,8% |
| Agrupacion | 94,8% | 96,1% |
| Bucles | 1 | 1 |
| Tablas de semilla nuevas (exactas) | 86,7% | 88,0% |
| Tablas de anatomia nuevas (exactas) | 100% | 100% |
| Recall con reintento restringido | 74,5% | 73,8% |
| Agrupacion con reintento restringido | 94,8% | 96,1% |

En los 179 papers de test sin tabla en los datos de entrenamiento de ninguno de los dos modelos, v24 obtiene 75,6% de recall y 95,9% de agrupacion, frente a 75,2% y 94,4% de v23.

Sobre 200 tablas de produccion elegidas por errores de agrupacion (40 por forma de tabla, respuesta juzgada a ciegas):

| Forma de tabla | v23 agrupa bien | v24 agrupa bien |
|---|---|---|
| Filas "Cluster N" | 34 | 37 |
| Columna de etiquetas | 33 | 36 |
| Bloques de columnas con cabeceras de grupo | 28 | 31 |
| Bloques bajo subcabeceras identicas | 28 | 29 |
| Columnas o bloques izquierda/derecha | 28 | 34 |
| Total | 151 | 167 |

El recall en esas tablas es equivalente: 94,8% para v24 y 94,7% para v23. v24 corrige 19 y rompe 3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 4,54 mil millones de parametros, una estimacion orientativa en FP16 seria de unos 9-10 GB de pesos, y en cuantizacion de 8 bits unos 5 GB, aunque no se confirma ningun formato de cuantizacion.
- GPU de entrenamiento documentadas: 3 x A100.
- Despliegue documentado: vLLM, con soporte de `structured_outputs` (gramatica) y `repetition_penalty`.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el tamano de parametros sugiere que podria caber en GPUs de consumo con suficiente VRAM, pero no se aportan datos.
- Latencia y throughput: no disponibles. La model card solo menciona que el entrenamiento uso `--max-tokens 24000` para no descartar filas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| table-peak-plucker-nuextract3 (v24) | ~4,54 mil millones | no disponible | Extraccion de coordenadas en tablas de neuroimagen | Apache 2.0 | Hugging Face |
| paragraph-peak-picker-nuextract3 | no disponible | no disponible | Extraccion de coordenadas escritas en frases | no disponible | Hugging Face |
| numind/NuExtract3 (base) | no disponible | no disponible | Extraccion de informacion estructurada general | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento cuantitativa.

## Limitaciones y advertencias

- Perdida de recall en tablas cuyos bloques comparten una subcabecera ("t x y z") mientras la fila superior nombra un contraste distinto para cada bloque: v24 descarta bloques en esos casos.
- En un paper de tuning (24814646) el modelo entra en bucle incluso con el reintento restringido y pierde 108 coordenadas.
- Pierde algunos signos menos que solo aparecen como relleno en la tabla.
- Ambos modelos desplazan una columna en filas cortas.
- En las tablas de produccion evaluadas, v24 rompe 3 casos: fusiona clusters de componentes EEG, coloca un punto en el bloque equivocado y lee una tabla de distancias como coordenadas.
- Es un modelo especializado: no debe usarse como extractor general ni como modelo conversacional de proposito general.
- Los pesos son fusionados; cargar solo el adaptador LoRA produce resultados incorrectos de forma silenciosa.
- Las versiones son tags del mismo repositorio, no repositorios separados; es necesario fijar la revision (`revision="v24"`) para reproducibilidad.
- No se documentan sesgos, limitaciones de idioma ni restricciones adicionales de licencia mas alla de Apache 2.0.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el reintento con gramatica y `repetition_penalty` 1.1 mitiga bucles y salidas no parseables, no la invencion de coordenadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neurostuff/table-peak-plucker-nuextract3
- Modelo base NuExtract3: https://huggingface.co/numind/NuExtract3
- Modelo hermano para coordenadas en prosa: https://huggingface.co/neurostuff/paragraph-peak-picker-nuextract3
- Dataset de entrenamiento (tag v24): https://huggingface.co/datasets/neurostuff/table-peak-plucker-nuextract3/tree/v24
- Dataset de entrenamiento (tag v23): https://huggingface.co/datasets/neurostuff/table-peak-plucker-nuextract3/tree/v23
- Repositorio ns-pond: https://github.com/neurostuff/ns-pond-ingestion-workflow
