# Openwist/Logistes-1.0

## Resumen

Logistes 1.0 es un modelo de lenguaje causal de aproximadamente 1.200 millones de parametros (1.170.340.608 segun los pesos en safetensors) desarrollado por Openwist y especializado en asistencia contable y de negocio. Se obtiene mediante un ajuste fino con LoRA (rango 16, alpha 32) sobre LiquidAI/LFM2.5-1.2B-Instruct, cuyos pesos se fusionan en un unico modelo publicado en formato Transformers. Su proposito es resolver tareas de aritmetica financiera, contabilidad por partida doble y manipulacion de hojas de calculo mediante llamadas a herramientas.

La propuesta diferencial del modelo es el soporte de un conjunto cerrado de herramientas de hoja de calculo (`read_range`, `write_cells`, `add_formula`, `create_table` y `create_report`), que le permiten escribir celdas, anadir formulas y generar informes en lugar de limitarse a producir texto. Segun la model card, mejora a su modelo base en cuatro de las nueve tareas del Openwist Models Benchmark v1 (conocimiento general, razonamiento cientifico, negocio y contabilidad, y conducta), empata en dos y queda por debajo en tres: problemas matematicos de enunciado (-2,7), tool calling (-6,7) y calculos de ingenieria (-5,0).

Es relevante ahora porque demuestra que un modelo de 1,2B puede especializarse de forma util en un dominio vertical regulado mediante LoRA fusionado, con un coste de inferencia reducido y capacidad de ejecutarse en hardware de consumo. La contrapartida es un alcance estrecho: solo ingles, entrenado con secuencias de hasta 2.048 tokens y sin evaluacion del comportamiento en contexto largo, pese a que el modelo base soporta 128K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de LFM2.5; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 128K tokens en el modelo base; ajustado con secuencias de hasta 2.048 tokens y sin evaluacion de contexto largo |
| Tipos de cuantizacion | GGUF Q8_0 publicado; el resto de cuantizaciones no disponible |
| Idiomas soportados | ingles (principal) |
| Licencia | LFM Open License v1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (Transformers) y GGUF (repositorio separado) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-1.2B-Instruct, un modelo causal de unos 1,2B parametros, y se ajusta con LoRA de rango 16 y alpha 32 sobre ese modelo base. Los adaptadores se fusionan en los pesos originales, de modo que el repositorio contiene un unico conjunto de pesos safetensors sin adaptadores separados. La model card no especifica la arquitectura interna de LFM2.5 (atencion, capas hibridas o SSM) ni el volumen o la composicion del dataset de ajuste.

El entrenamiento se realizo con secuencias de hasta 2.048 tokens, muy por debajo de la ventana de 128K del modelo base, y el autor indica explicitamente que el comportamiento en contexto largo no se evaluo. No se documentan fases de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal mas alla de las que aporte el modelo base. El ajuste se orienta a tres ejes: aritmetica de negocio con supuestos explicitados, contabilidad por partida doble con cargos y abonos equilibrados, y emision de llamadas a herramientas de hoja de calculo en el formato entrenado.

## Capacidades

- Aritmetica de negocio: margenes, markups, amortizacion, intereses de prestamos, ratios y punto de equilibrio, con declaracion de supuestos.
- Contabilidad por partida doble: generacion de asientos contables con cargos y abonos iguales y balance equilibrado.
- Llamada a herramientas de hoja de calculo: `read_range`, `write_cells`, `add_formula`, `create_table` y `create_report`, con respuestas en el formato `<|tool_call_start|>[...]<|tool_call_end|>`.
- Resumenes de documentos fundamentados: utiliza solo cifras presentes en el texto de origen e indica cuando falta un dato.
- Conversacion general y seguimiento de instrucciones al nivel del modelo base.
- Capacidades multilingues limitadas al ingles.
- Sin soporte declarado de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Automatizacion de asientos contables: el modelo recibe una descripcion de transacciones y devuelve asientos por partida doble con cargos y abonos equilibrados, lo que permite precargar borradores en un ERP para revision humana.
- Generacion de formulas en hojas de calculo: mediante `add_formula` y `write_cells`, puede construir plantillas de amortizacion, calculo de margenes o ratios financieros directamente sobre un rango de celdas existente.
- Analisis de estados financieros: con `read_range` puede leer un rango de balance o cuenta de resultados y producir resumenes que solo citan cifras presentes en la hoja, reduciendo el riesgo de cifras inventadas.
- Informes de negocio automatizados: con `create_table` y `create_report` genera tablas e informes estructurados a partir de datos de entrada, adecuados para informes internos de gestion.
- Asistente de soporte en herramientas de contabilidad: al ejecutarse en 1,2B parametros y con cuantizacion Q8_0, puede desplegarse en local dentro de una aplicacion de escritorio o web para asistir al usuario en la introduccion de datos.
- Calculo de amortizaciones e intereses: resuelve problemas como la depreciacion lineal de un activo con valor residual y vida util, mostrando el supuesto de calculo, util para simulaciones rapidas antes de validacion contable.
- Extraccion de cifras de documentos: resume facturas o contratos usando exclusivamente las cifras del texto y senalando las ausentes, como paso previo a la conciliacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (Openwist Models Benchmark v1 y evaluaciones propias):

| Evaluacion | Logistes 1.0 | Modelo base |
|---|---|---|
| Tareas mejoradas (conocimiento general, razonamiento cientifico, negocio y contabilidad, conducta) | mejora en 4 de 9 tareas | referencia |
| Tareas empatadas | 2 de 9 | referencia |
| Problemas matematicos de enunciado | -2,7 respecto al base | referencia |
| Tool calling | -6,7 respecto al base | referencia |
| Calculos de ingenieria | -5,0 respecto al base | referencia |
| 150 problemas de negocio generados con respuesta calculada | 75,3% | 58,7% |
| Matematicas con herramientas de hoja de calculo | 70,0 | 62,0 |
| Ingenieria con herramientas de hoja de calculo | 65,0 | 35,0 |
| Negocio con herramientas de hoja de calculo | 47,5 | 32,5 |
| Ranking por precision media (9 modelos) | 5 de 9 | no disponible |

Las diferencias con los modelos inmediatamente superior e inferior en el ranking quedan dentro del error de muestreo, segun el autor. No se publican resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 2,4 GB solo para pesos; en Q8_0, alrededor de 1,3 GB; en cuantizaciones de 4 bits, por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 con contexto moderado; A100, H100 o L40S para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU mediante llama.cpp con cuantizacion.
- Opciones de despliegue: Transformers, llama.cpp, Ollama (existe un modelo publicado en Ollama), vLLM y TGI no estan confirmados en la informacion disponible; el autor solo documenta Transformers y GGUF Q8_0.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Logistes 1.0 | 1,17B | 128K en base; ajustado a 2.048 | Contabilidad y negocio con tool calling de hoja de calculo | LFM Open License v1.0 | Hugging Face y Ollama |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,2B | 128K | Proposito general, instrucciones | LFM Open License v1.0 | Hugging Face |
| Modelos de 1-2B de proposito general (p. ej., Qwen o Llama de tamano similar) | 1-2B | variable | Proposito general | variable | Hugging Face |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el autor solo compara contra su modelo base en las nueve tareas del benchmark propio.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Ajustado con secuencias de hasta 2.048 tokens: el contexto largo del modelo base (128K) no se evaluo y puede degradarse.
- Rendimiento inferior al modelo base en tool calling (-6,7), matematicas de enunciado (-2,7) y calculos de ingenieria (-5,0), lo que indica una especializacion con perdida de capacidades generales.
- Riesgo de alucinacion en cifras: aunque se le instruye a usar solo datos del documento, no hay garantia de que todas las cifras citadas existan en la fuente.
- Fuera de alcance declarado: presentaciones oficiales, opiniones de auditoria y asesoramiento fiscal sin revision por un profesional cualificado.
- Requiere aportar las herramientas de hoja de calculo desde la aplicacion; no las ejecuta por si mismo.
- Los resultados de tool calling pueden desbordar el contexto si las respuestas de las herramientas son muy largas.
- Licencia LFM Open License v1.0: es necesario revisar sus terminos antes de un uso comercial; el campo de licencia aparece como `other`.
- No se documentan sesgos conocidos ni evaluaciones de seguridad mas alla de la tarea de conducta del benchmark propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Openwist/Logistes-1.0
- Version GGUF: https://huggingface.co/Openwist/Logistes-1.0-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Web del autor: https://openwist.com
- Plataforma: https://platform.openwist.com
- Ollama: https://ollama.com/Openwist/logistes
- Benchmark: https://huggingface.co/datasets/Openwist/openwist-models-benchmark
- Perfil del autor: https://huggingface.co/Openwist
- Licencia: LICENSE (incluida en el repositorio)
