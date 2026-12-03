# PelerinCorp/datasheet-extractor

## Resumen

Datasheet-extractor es un modelo de extracción de información desarrollado por PelerinCorp, un fine-tuning mediante LoRA de Qwen3-4B-Instruct-2507 especializado en una tarea muy concreta: leer la hoja de especificaciones (datasheet) de un componente electrónico y devolver sus parámetros clave como un único registro JSON. Cubre dos familias de componentes: reguladores de tensión LDO (14 campos) y amplificadores operacionales (15 campos), con campos como rango de tensión de entrada, corriente de salida, dropout, corriente de reposo, GBW, slew rate, offset o encapsulados.

El modelo no procesa el PDF completo: el texto se extrae con PyMuPDF, se conservan las primeras páginas y las más densas en especificaciones, las tablas almacenadas por columnas se reordenan por filas y los primeros 12.000 caracteres se envían al modelo con una instrucción fija. Esta dependencia del pipeline de extracción es una característica central del diseño: alimentar el modelo con otra lectura del PDF degrada la precisión.

Su relevancia práctica está en la automatización de bases de datos de componentes, comparación de candidatos e indexación de búsqueda, donde el modelo alcanza un 93,3% de campos correctos en 30 datasheets nuevos de DigiKey. Se distribuye como GGUF de 4 bits (Q4_K_M, 2,5 GB) para llama.cpp y Ollama, con licencia Apache 2.0 y pesos derivados de un modelo base de 4.022 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA (rank 16) fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; en la practica se alimenta con los primeros 12.000 caracteres del texto extraido |
| Tipos de cuantizacion | Q4_K_M (4 bits, 2,5 GB); el modelo base admite otras cuantizaciones GGUF, no documentadas para este fine-tuning |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo `datasheet-extractor-Q4_K_M.gguf`); repositorio de 2,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parámetros, y se adapta mediante LoRA de rango 16 durante 3 épocas sobre 714 datasheets (390 de LDO y 324 de amplificadores operacionales). Las respuestas de entrenamiento fueron generadas por DeepSeek V4.1 Flash (deepseek-ai/DeepSeek-V4.1-Flash-1017, pesos abiertos, licencia MIT) a partir del mismo texto que ve el modelo, a través de Hugging Face Inference Providers, con un coste de 1,33 dólares por 871 datasheets. 21 de las 714 respuestas de entrenamiento incorporan correcciones manuales verificadas en el texto del datasheet.

La innovación técnica no reside en la arquitectura sino en el pipeline de datos: extracción de texto con PyMuPDF 1.28.2, selección de las primeras páginas más las más densas en especificaciones, reconstrucción de tablas leídas por columnas en orden de filas, y truncado a 12.000 caracteres con una instrucción fija. El modelo fue entrenado con esa lectura concreta del PDF, por lo que el autor insiste en reutilizar `extract_specs.py` y `build_dataset.py` del directorio `code/`. No se documenta RLHF ni DPO adicionales sobre el fine-tuning.

## Capacidades

- Extracción estructurada de especificaciones de datasheets de reguladores LDO en 14 campos (rango de tensión de entrada, tipo y tensiones de salida, corriente de salida, dropout, corriente de reposo, rango de temperatura, encapsulados, entre otros).
- Extracción estructurada de especificaciones de amplificadores operacionales en 15 campos (rango de alimentación, GBW, slew rate, offset, corriente de polarización, ruido, corriente de alimentación por amplificador, rail-to-rail, encapsulados, entre otros).
- Salida en JSON válido de forma consistente (el autor reporta JSON válido en todas las evaluaciones sobre 140 datasheets reservados).
- Procesamiento de texto extraído de PDF, no de PDF como imagen: no hay OCR ni capacidad de visión.
- Ejecución local en CPU mediante llama.cpp u Ollama, sin dependencia de API externa.
- Aplicación web de demostración incluida en `code/` que permite arrastrar un PDF, obtener las especificaciones y ver dónde aparece cada valor en el texto leído.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multimodales; es un modelo de tarea única.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Poblar bases de datos de componentes: el modelo convierte el datasheet de un LDO o un op-amp en un registro JSON con campos normalizados, lo que permite ingestas masivas en un catálogo de partes sin transcripción manual campo por campo.
- Comparación de candidatos en selección de componentes: al extraer tensión de entrada, corriente de salida, dropout o GBW de varios datasheets, un ingeniero puede construir una tabla comparativa automática antes de elegir una referencia.
- Indexación de búsqueda de componentes: los campos extraídos alimentan un índice que permite consultas filtradas (por ejemplo, LDO con dropout inferior a 200 mV y corriente de salida superior a 500 mA) sobre una biblioteca de datasheets.
- Pre-relleno de fichas técnicas internas: el modelo propone valores que un ingeniero revisa en la página de demostración, que muestra junto a cada valor el fragmento de texto donde aparece, reduciendo el tiempo de captura.
- Validación y control de calidad de catálogos: comparar los valores extraídos con los ya almacenados para detectar discrepancias o entradas desactualizadas en una base de datos de partes.
- Procesamiento por lotes en local: al ejecutarse como GGUF en CPU con llama.cpp, permite procesar lotes de datasheets en una máquina sin GPU, con un coste de 5 a 10 minutos por datasheet en dos núcleos y tiempos menores con más núcleos o compilación con GPU.
- Asistencia a documentación técnica: generar borradores de tablas de especificaciones para notas de aplicación o comparativas internas a partir de los PDF originales.

## Benchmarks y rendimiento

| Prueba | LDO (15) | Op-amps (15) | Total 30 |
|---|---|---|---|
| Este modelo (4 bits, en portátil) | 92,9% | 93,8% | 93,3% de campos |

Evaluación sobre 30 datasheets de componentes recién listados en DigiKey (15 LDO de 15 fabricantes, 15 op-amps), ninguno presente en los datos de entrenamiento, con cada valor disputado verificado a mano en el PDF. El autor advierte que la muestra es pequeña y que los números deben leerse con un margen de ±3 puntos.

| Prueba (140 datasheets reservados, contra respuestas del profesor) | LDO | Op-amps |
|---|---|---|
| Modelo base Qwen3-4B-Instruct-2507 | 80,5% | 68,7% |
| Tras fine-tuning | 94,0% | 93,4% |

En esta segunda prueba el JSON fue válido en todos los casos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo está especializado en extracción y no se evalúa en esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 2,5 GB; en GPU se requiere algo más de esa cifra para el contexto y buffers de llama.cpp (aproximadamente 3 GB en total).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM puede ejecutar la cuantización de 4 bits; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M en tarjetas de 4 GB o superiores; también funciona en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-cpp-python` y Ollama; el autor indica compatibilidad con endpoints. La aplicación de demostración usa llama-cpp-python en CPU por defecto.
- Latencia y throughput: 5 a 10 minutos por datasheet en CPU con dos núcleos; más rápido con más núcleos o con una compilación de llama-cpp-python con soporte GPU. En Windows hay una wheel precompilada de CPU disponible.
- Almacenamiento: repositorio de 2,5 GB; el GGUF se descarga desde el propio repositorio al arrancar la aplicación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| PelerinCorp/datasheet-extractor | 4.022 M | no disponible (entrada truncada a 12.000 caracteres) | Extracción de especificaciones de LDO y op-amps | Apache 2.0 | GGUF Q4_K_M |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4.022 M | no disponible | Propósito general, instrucciones | Apache 2.0 | safetensors y GGUF |
| DeepSeek-V4.1-Flash-1017 (profesor del entrenamiento) | no disponible | no disponible | Propósito general | MIT | pesos abiertos |

La comparación relevante es con el modelo base: el fine-tuning eleva la precisión de campos de 80,5% a 94,0% en LDO y de 68,7% a 93,4% en op-amps sobre 140 datasheets reservados, a costa de perder generalidad y de depender de un pipeline de extracción concreto. No se dispone de datos de otros modelos especializados en extracción de datasheets de electrónica en la información proporcionada.

## Limitaciones y advertencias

- Un valor que solo aparece más allá de los 12.000 caracteres leídos se pierde; es habitual en datasheets largos con tablas de pedido al final.
- Los PDF escaneados (imágenes de páginas) no producen nada: el modelo necesita texto real, no hay OCR.
- No cubre otras familias de componentes (convertidores DC-DC, MOSFET, etc.): devuelve los campos de la familia elegida sea cual sea el PDF de entrada.
- Aproximadamente 1 de cada 15 campos es incorrecto en datasheets nuevos; hay que verificar cualquier valor del que dependa una decisión en el propio datasheet.
- Errores típicos documentados: tomar una columna de mínimo o máximo como valor típico, dar un valor absoluto máximo como rango de alimentación de operación, tomar una cifra en otra unidad como densidad de ruido, inventar un encapsulado que no aparece o adivinar el fabricante cuando el texto no lo nombra.
- Dependencia fuerte del pipeline de extracción: usar otra lectura del PDF o otro prompt degrada la precisión, ya que el modelo fue entrenado con una extracción y una instrucción concretas.
- Solo inglés: los datasheets y las respuestas están en inglés.
- Uso previsto limitado a pre-rellenar bases de datos, comparar candidatos y alimentar índices de búsqueda; no apto para decisiones críticas de seguridad sin revisión humana.
- Los datasheets y las respuestas de entrenamiento no se publican, lo que limita la reproducibilidad del conjunto de datos.
- Riesgo de alucinación en campos ausentes del texto, como fabricante o encapsulado, según los errores típicos reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PelerinCorp/datasheet-extractor
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Profesor del entrenamiento: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- Wheels de CPU para Windows: https://abetlen.github.io/llama-cpp-python/whl/cpu
- PyMuPDF: https://pymupdf.readthedocs.io
