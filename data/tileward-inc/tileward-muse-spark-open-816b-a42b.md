# Tileward-Inc/Tileward-Muse-Spark-Open-816B-A42B

## Resumen

Tileward-Muse-Spark-Open-816B-A42B es una version cuantizada del modelo base meta-models/Muse-Spark-Open-816B-A42B de Meta, publicada por Tileward con el objetivo de reducir el coste de despliegue. La nomenclatura 816B-A42B indica un modelo de tipo mezcla de expertos (MoE) con 816.000 millones de parametros totales y 42.000 millones activos por token, aunque la ficha no detalla la arquitectura interna.

Tileward publica dos variantes de compresion, TWX3 y TWX2.5, que ocupan 436,4 GB y 388,1 GB en disco respectivamente, frente a los 533,0 GB de la compilacion NVFP4 de Meta y los 1.644,3 GB del modelo en 16 bits. La propuesta de valor es ejecutar el modelo en dos tarjetas B300 en lugar de cuatro (NVFP4) u ocho (16 bits), manteniendo una ventana de contexto de 1.048.576 tokens en la variante TWX2.5 con solo dos tarjetas.

El punto critico es que los pesos no estan publicados en el repositorio de Hugging Face: el modelo se distribuye bajo peticion, lo que limita su evaluacion independiente y su adopcion por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun la nomenclatura 816B-A42B; detalles de arquitectura no disponibles |
| Parametros totales | 816.000 millones (816B) |
| Parametros activos | 42.000 millones (42B) |
| Longitud de contexto | 1.048.576 tokens (ventana completa en TWX2.5; TWX3 requiere 4 tarjetas B300 para la ventana completa) |
| Tipos de cuantizacion | Formato propietario de Tileward: TWX3 (436,4 GB) y TWX2.5 (388,1 GB); el modelo base se publica en 16 bits y en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | muse-model-license (license: other, con enlace al texto de la licencia del modelo base de Meta) |
| Formato de pesos | no disponible (pesos no publicados en el repositorio; distribucion bajo peticion) |

## Arquitectura y entrenamiento

El modelo base es meta-models/Muse-Spark-Open-816B-A42B, de Meta, y esta ficha corresponde a una compresion realizada por Tileward, no a un entrenamiento nuevo. La nomenclatura indica una arquitectura de mezcla de expertos con 816.000 millones de parametros totales y 42.000 millones activos, pero la informacion proporcionada no especifica numero de capas, numero de expertos, mecanismo de atencion ni detalles del preentrenamiento del modelo original.

Tileward aplica dos esquemas de compresion propietarios, TWX3 y TWX2.5, que reducen el peso en disco a 436,4 GB y 388,1 GB respectivamente. Segun sus mediciones, TWX2.5 ocupa un 27% menos que la compilacion NVFP4 de Meta y la fidelidad medida por acuerdo de siguiente palabra respecto al original es del 92,0% en TWX3 y del 89,2% en TWX2.5, frente al 95,0% de NVFP4. No se detalla la tecnica concreta de cuantizacion (precision de pesos, activaciones o clave-valor) ni si hubo calibracion o ajuste posterior.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta 1.048.576 tokens, segun la model card.
- Llamada a herramientas (tool calling): la model card reporta 1.196 llamadas correctas sobre 1.200 en TWX3 y 1.200 sobre 1.200 en TWX2.5.
- Recuperacion de hechos en contextos largos: la model card reporta 80 de 80 hechos ocultos encontrados hasta 1.040.000 tokens en ambos builds.
- Escritura de documentos con baja tasa de hechos inventados: 0,6% medido por Tileward, frente al 0,4% del modelo original.
- Capacidades multilingues: no disponible.
- Vision, audio y modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con historial extenso: la ventana de 1.048.576 tokens permite cargar conversaciones y documentacion de producto completas sin troceado agresivo, manteniendo coherencia en interacciones multi-turno.
- Analisis de repositorios y bases de codigo extensas: el modelo puede recibir ficheros y contexto de proyecto de cientos de miles de tokens en una sola pasada, util para revision de cambios y explicacion de arquitecturas.
- Agentes automatizados con herramientas: con tool calling fiable (1.200 de 1.200 llamadas correctas en TWX2.5 segun Tileward), es adecuado para agentes que encadenan busquedas, consultas a API y ejecucion de tareas en varios pasos.
- Sintesis de documentacion tecnica y normativa: el bajo porcentaje de hechos inventados (0,6%) en tareas de redaccion lo hace apto para generar borradores de informes que luego se revisan.
- Analisis de contratos y registros legales: la combinacion de contexto muy largo y recuperacion de hechos a 1 millon de tokens encaja en tareas de extraccion de clausulas y comparacion entre documentos.
- Investigacion sobre cuantizacion: el material comparativo publicado por Tileward (TWX3, TWX2.5, NVFP4 y 16 bits) sirve como referencia para estudiar el impacto de la compresion en tareas de generacion y tool calling.
- Despliegue en infraestructura reducida: al caber en dos tarjetas B300 en lugar de cuatro u ocho, es una opcion para equipos que quieren servir un modelo de esta escala con presupuesto de GPU limitado.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card y en el model-index. La metrica de MMLU 5-shot del model-index esta marcada como no verificada (verified: false).

| Modelo / build | Tamano en disco | Tarjetas B300 minimas | MMLU (5-shot) |
|---|---|---|---|
| Muse Spark Open (Meta, 16 bits) | 1.644,3 GB | 8 | 90,3 |
| Compilacion NVFP4 de Meta | 533,0 GB | 4 | 90,2 |
| Tileward TWX3 | 436,4 GB | 2 (4 para ventana completa) | 90,1 |
| Tileward TWX2.5 | 388,1 GB | 2 | 89,8 |

Metricas adicionales publicadas por Tileward en una sesion con ocho tarjetas:

| Metrica | Muse Spark Open | Meta NVFP4 | TWX3 | TWX2.5 |
|---|---|---|---|---|
| Hechos inventados al redactar (menor es mejor) | 0,4% | 0,6% | 0,6% | 0,6% |
| Llamadas a herramientas correctas (de 1.200) | 1.197 | 1.199 | 1.196 | 1.200 |
| Hechos ocultos encontrados hasta 1.040.000 tokens (de 80) | 80 | 80 | 80 | 80 |
| Acuerdo de siguiente palabra con el original | – | 95,0% | 92,0% | 89,2% |
| Tokens que caben en cache con ocho tarjetas | 3.515.775 | 18.904.744 | 20.048.116 | 20.718.497 |

No se han publicado en la informacion disponible resultados de benchmarks en MMLU-Pro, HumanEval, GSM8K, GPQA ni en tareas multimodales. Los datos de la tabla estan declarados por el autor y no cuentan con verificacion independiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 436,4 GB para TWX3 y 388,1 GB para TWX2.5 en disco, segun la model card; el modelo base en 16 bits ocupa 1.644,3 GB y la compilacion NVFP4 de Meta 533,0 GB.
- GPU recomendadas: dos tarjetas B300 para TWX2.5 con ventana completa; dos tarjetas B300 para TWX3, aunque la ventana de 1.048.576 tokens exige cuatro tarjetas B300 en TWX3 segun la tabla comparativa.
- GPU de consumo: no cabe en tarjetas consumer (RTX 4090, etc.) por la escala del modelo, incluso en los formatos comprimidos.
- Opciones de despliegue: la informacion disponible no menciona soporte para vLLM, llama.cpp, Ollama ni TGI; los pesos no estan publicados y se distribuyen bajo peticion.
- Latencia y throughput: no disponibles. La model card solo aporta el numero de tarjetas necessarias para cargar cada build y la capacidad de cache de tokens con ocho tarjetas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Spark Open (Meta, 16 bits) | 816B totales / 42B activos | 1.048.576 tokens | 90,3 | muse-model-license | Pesos del modelo base publicados por Meta |
| Compilacion NVFP4 de Meta | 816B totales / 42B activos | no disponible en la informacion | 90,2 | muse-model-license | Build de Meta |
| Tileward TWX3 | 816B totales / 42B activos | 1.048.576 tokens (4 tarjetas B300) | 90,1 | muse-model-license | Bajo peticion, pesos no publicados |
| Tileward TWX2.5 | 816B totales / 42B activos | 1.048.576 tokens (2 tarjetas B300) | 89,8 | muse-model-license | Bajo peticion, pesos no publicados |

No se dispone de datos de benchmarks para comparar con modelos de otros fabricantes de escala similar (por ejemplo, familias MoE de varios cientos de miles de millones de parametros) en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no estan publicados en el repositorio de Hugging Face: el modelo se ofrece bajo peticion mediante una reunion con un ingeniero de Tileward, lo que impide descarga directa, auditoria y reproducibilidad.
- El repositorio figura con un tamano de 0,0 GB, coherente con la falta de pesos publicados.
- La licencia es muse-model-license (license: other), heredada del modelo base de Meta; deben revisarse las restricciones de uso comercial en el texto de la licencia antes de cualquier despliegue en produccion.
- Los resultados de MMLU del model-index estan marcados como no verificados, y todas las metricas proceden del propio autor del modelo.
- La fidelidad respecto al original medida por acuerdo de siguiente palabra cae al 89,2% en TWX2.5, lo que implica divergencias acumulativas en generaciones largas.
- El porcentaje de hechos inventados sube del 0,4% del original al 0,6% en ambos builds de Tileward.
- Los idiomas soportados no se detallan, por lo que el rendimiento en castellano no esta documentado.
- TWX3 no sostiene la ventana completa de 1.048.576 tokens en dos tarjetas B300; requiere cuatro, lo que reduce la ventaja de hardware.
- El modelo base es de Meta y la compresion es de un tercero; la model card no documenta el metodo de cuantizacion ni los datos de calibracion.
- No se especifica el formato de pesos ni si existen variantes en GGUF o safetensors para su uso con herramientas habituales.

## Enlaces

- [Hugging Face: Tileward-Inc/Tileward-Muse-Spark-Open-816B-A42B](https://huggingface.co/Tileward-Inc/Tileward-Muse-Spark-Open-816B-A42B)
- [Modelo base: meta-models/Muse-Spark-Open-816B-A42B](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B)
- [Licencia del modelo base (Muse Model License)](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B/blob/main/LICENSE.md)
- [Tileward](https://tileward.com)
- [Tileward Research: We fit Muse Spark Open on two B300 cards](https://tileward.com/research/a-smaller-muse-spark/)
- [Tileward Research (indice)](https://tileward.com/research/)
- [Reserva de reunion para solicitar acceso](https://calendar.app.google/hg2DzFTxKJgwFWm19)
