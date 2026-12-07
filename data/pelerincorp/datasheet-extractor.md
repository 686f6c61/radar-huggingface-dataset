# PelerinCorp/datasheet-extractor

## Resumen

Fine Print (publicado en Hugging Face como `PelerinCorp/datasheet-extractor`) es un modelo de extracción de información especializado en leer hojas de datos (datasheets) de componentes electrónicos en PDF y devolver sus especificaciones clave como un único registro JSON. Lo desarrolla PelerinCorp y está construido mediante un ajuste fino con LoRA sobre el modelo base Qwen3-4B-Instruct-2507, de 4.022 millones de parámetros y arquitectura transformer densa.

El modelo resuelve un problema muy concreto del sector electrónico: convertir documentación técnica no estructurada (tablas de especificaciones, rangos de tensión, corriente de salida, ruido, encapsulados) en datos estructurados y consultables. Cubre dos familias de componentes: reguladores de tensión LDO (14 campos) y amplificadores operacionales (15 campos). Se distribuye principalmente como GGUF cuantizado en 4 bits para ejecutarse con llama.cpp u Ollama.

Su relevancia actual radica en la especialización: en lugar de un modelo generalista, se ha entrenado sobre 714 datasheets con un pipeline de extracción de texto fijo, y reporta un 93,3% de campos correctos en 30 datasheets nuevos de DigiKey. Está pensado para pre-rellenar bases de datos de componentes, comparar candidatos y alimentar índices de búsqueda, no para decisiones críticas de seguridad sin revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) con adaptador LoRA (rango 16) fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el pipeline de entrenamiento trunca la entrada a 12.000 caracteres) |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits); el modelo base admite otras cuantizaciones, no documentadas para este ajuste |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`datasheet-extractor-Q4_K_M.gguf`, 2,5 GB); repo de 2,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parámetros, y se ajusta mediante LoRA con rango 16 durante 3 épocas sobre 714 datasheets (390 de LDO y 324 de amplificadores operacionales). Las respuestas de entrenamiento fueron generadas por el modelo profesor DeepSeek V4.1 Flash a partir del mismo texto que ve el alumno, con 21 correcciones manuales sobre las 714 respuestas. No se documenta el uso de RLHF ni DPO; el proceso es destilación supervisada desde un profesor.

La innovación clave no está en la arquitectura sino en el pipeline de datos: el PDF no se pasa entero. Se extrae el texto con PyMuPDF 1.28.2, se conservan las primeras páginas más las más densas en especificaciones, las tablas guardadas por columnas se leen por filas y se envían los primeros 12.000 caracteres al modelo con una instrucción fija. El autor advierte que usar otra extracción o prompt distintos de los de `extract_specs.py` y `build_dataset.py` degrada la precisión, porque el modelo no fue entrenado con esa variante.

## Capacidades

- Extracción de especificaciones estructuradas de datasheets de LDO (14 campos: rango de tensión de entrada, tipo y tensiones de salida, corriente de salida, dropout, corriente de reposo, rango de temperatura, encapsulados, etc.).
- Extracción de especificaciones de amplificadores operacionales (15 campos: rango de alimentación, GBW, slew rate, offset, corriente de polarización, ruido, corriente de alimentación por amplificador, rail-to-rail, encapsulados, etc.).
- Salida en JSON válido de forma consistente (el autor reporta JSON válido en todas las pruebas sobre 140 datasheets reservados).
- Procesamiento de texto extraído de PDF (no visión: no lee PDFs escaneados ni imágenes).
- Capacidad conversacional heredada del modelo base, aunque el uso previsto es la extracción puntual.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso como capacidades objetivo.

## Casos de uso

- Pre-rellenado de bases de datos de componentes: el modelo lee el datasheet y devuelve un registro JSON con los campos del LDO u op-amp, que se puede insertar directamente en una base de datos de inventario o catálogo, reduciendo la introducción manual de datos.
- Comparación de candidatos: dado un conjunto de datasheets, extraer las especificaciones de cada uno y tabularlas para comparar corriente de salida, dropout o GBW entre alternativas antes de seleccionar un componente.
- Alimentación de índices de búsqueda: convertir las especificaciones en campos estructurados indexables para permitir búsquedas por rango (por ejemplo, "LDO con dropout menor de 200 mV y corriente de salida de 1 A").
- Validación de fichas de proveedor: contrastar los valores que un proveedor declara en su catálogo con los que aparecen en el datasheet oficial, marcando discrepancias para revisión.
- Enriquecimiento de documentación interna: procesar lotes de datasheets de una biblioteca de ingeniería y generar resúmenes estructurados consultables por el equipo de diseño.
- Despliegue local en estación de trabajo: al ejecutarse con llama.cpp sobre CPU o GPU de consumo, permite procesar datasheets confidenciales sin enviarlos a servicios externos, con unos 15 segundos por documento en la demo con GPU y 5-10 minutos por datasheet en CPU con dos núcleos.

## Benchmarks y rendimiento

| Conjunto de evaluacion | LDO (15) | Op-amps (15) | Total (30) |
|---|---|---|---|
| Este modelo (4 bits, en portatil) | 92,9% | 93,8% | 93,3% de campos |

| Conjunto de evaluacion (140 datasheets reservados) | Base Qwen3-4B-Instruct-2507 | Tras ajuste fino |
|---|---|---|
| LDO (% de campos correctos) | 80,5% | 94,0% |
| Amplificadores operacionales (% de campos correctos) | 68,7% | 93,4% |

Los 30 datasheets de la primera tabla corresponden a componentes recién listados en DigiKey (15 LDO de 15 fabricantes, 15 op-amps), ninguno en los datos de entrenamiento, con cada valor disputado verificado a mano en el PDF. El autor advierte que en esta muestra pequeña hay que leer los números con un margen de ±3 puntos. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 2,5 GB, por lo que cabe holgadamente en GPUs de consumo con 4 GB o más de VRAM; en CPU funciona sin GPU.
- GPU recomendadas: cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) acelera la inferencia; el autor no especifica modelos concretos ni requisitos mínimos de GPU.
- Cabe en GPU de consumo: sí, con el GGUF de 4 bits.
- Opciones de despliegue: llama.cpp mediante `llama-cpp-python` (por defecto en CPU) y Ollama; el repo incluye una aplicación web local (`code/app.py`) que sirve la página en `http://127.0.0.1:7860`. En Windows hay wheel precompilada de CPU para evitar compilación.
- Latencia y throughput: unos 15 segundos por datasheet en la demo con GPU (hasta 2 minutos si la GPU tiene que despertar); 5 a 10 minutos por datasheet en CPU con dos núcleos, más rápido con más núcleos o con build de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PelerinCorp/datasheet-extractor | 4.022 M | no disponible (entrada truncada a 12.000 caracteres) | Extracción de specs de LDO y op-amps | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | Modelo generalista de instrucciones | Apache 2.0 | Hugging Face |
| DeepSeek V4.1 Flash (profesor) | no disponible | no disponible | Modelo generalista usado como profesor | MIT | Pesos abiertos |

La comparación directa con otros extractores especializados de datasheets no está disponible en la información proporcionada. Frente a su modelo base, el ajuste fino eleva la precisión de campos del 80,5% al 94,0% en LDO y del 68,7% al 93,4% en op-amps sobre 140 datasheets reservados.

## Limitaciones y advertencias

- Un valor que solo aparece más allá de los 12.000 caracteres leídos se pierde (datasheets largos con tablas de pedido al final).
- Los PDFs escaneados (imágenes de páginas) no producen resultado: el modelo necesita texto real.
- No cubre otras familias de componentes (convertidores DC-DC, MOSFET, etc.): devuelve los campos de la familia seleccionada sea cual sea el PDF.
- Aproximadamente 1 de cada 15 campos es erróneo en datasheets nuevos; conviene verificar cualquier valor del que se dependa en el propio datasheet.
- Errores típicos documentados: tomar una columna de mínimo o máximo como valor típico, dar una calificación de máximo absoluto como rango de alimentación operativo, tomar una cifra en otra unidad como densidad de ruido, inventar un nombre de encapsulado que no está en el datasheet o adivinar el fabricante cuando el texto no lo nombra.
- Solo soporta inglés; no se documentan capacidades multilingües.
- El rendimiento depende del pipeline de extracción: usar otra extracción de texto o prompt distintos de los del autor degrada la precisión.
- Uso previsto limitado a pre-rellenado de bases de datos, comparación de candidatos e índices de búsqueda; no apto para decisiones críticas de seguridad sin revisión humana.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia y las del modelo base Qwen3-4B-Instruct-2507.
- Los datasheets y las respuestas de entrenamiento no se publican, lo que limita la reproducibilidad del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PelerinCorp/datasheet-extractor
- Demo online: https://fineprint-pelerin.vercel.app
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo profesor (DeepSeek V4.1 Flash): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- llama-cpp-python (wheels de CPU para Windows): https://abetlen.github.io/llama-cpp-python/whl/cpu
