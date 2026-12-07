# Openwist/Logistes-1.0-GGUF

## Resumen

Logistes 1.0 es un modelo de lenguaje de 1.170 millones de parametros (1,2B) especializado en contabilidad y finanzas de empresa, desarrollado por Openwist. Se distribuye como derivado afinado del modelo base LiquidAI/LFM2.5-1.2B-Instruct de Liquid AI, y esta optimizado para tareas de aritmetica financiera, contabilidad por partida doble y automatizacion de hojas de calculo mediante tool calling. El repositorio documentado aqui contiene exclusivamente la cuantizacion Q8_0 en formato GGUF, pensada para su ejecucion local con llama.cpp y Ollama.

El modelo resuelve un nicho concreto: asistentes que deben generar asientos contables con cargos y abonos equilibrados, calcular margenes, amortizaciones o intereses indicando los supuestos, y operar sobre hojas de calculo mediante un conjunto cerrado de cinco herramientas (`read_range`, `write_cells`, `add_formula`, `create_table` y `create_report`). Su tamano reducido permite desplegarlo en hardware modesto, incluidos equipos de sobremesa, lo que resulta relevante para despachos y pymes que no pueden asumir costes de inferencia en la nube.

La relevancia actual del modelo reside en su enfoque de dominio estrecho combinado con un contexto de herramienta bien definido: en lugar de competir en capacidades generales, el autor reporta una mejora de 2,9 puntos porcentuales sobre el modelo base en el benchmark propio de Openwist (75,7 frente a 72,8 de precision media en nueve tareas). La licencia LFM Open License v1.0 permite uso comercial solo a organizaciones con ingresos anuales inferiores a 10 millones de dolares, una restriccion que condiciona su adopcion empresarial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de LiquidAI/LFM2.5-1.2B-Instruct; detalles internos no disponibles) |
| Parametros totales | 1.170.340.608 (1,17B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repositorio) |
| Idiomas soportados | Ingles (segun la model card y los tags) |
| Licencia | LFM Open License v1.0 (lfm1.0); uso comercial permitido a organizaciones con ingresos anuales inferiores a 10 millones de USD |
| Formato de pesos | GGUF (archivo `Logistes-1.0-Q8_0.gguf`) y pesos Transformers en el repositorio base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Se sabe que es un modelo denso de 1,17B parametros construido como derivado afinado de LiquidAI/LFM2.5-1.2B-Instruct, desarrollado por Liquid AI. El repositorio GGUF no incluye datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO durante el ajuste. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion alternativa.

El ajuste propio de Openwist se orienta a tres frentes: aritmetica de negocio (margenes, markups, amortizaciones, intereses de prestamos, ratios y punto de equilibrio, siempre con supuestos explicitados), contabilidad por partida doble (asientos con cargos y abonos iguales) y resumenes documentales anclados que solo usan cifras presentes en el texto de entrada. La unica innovacion documentada de forma explicita es la integracion de definiciones de herramientas de hoja de calculo dentro del `Modelfile` de Ollama, lo que facilita el despliegue del tool calling sin configuracion adicional por parte del usuario.

## Capacidades

- Aritmetica de negocio: calculo de margenes, markups, amortizaciones, intereses de prestamos, ratios financieros y punto de equilibrio, indicando los supuestos asumidos.
- Contabilidad por partida doble: generacion de asientos contables con cargos y abonos equilibrados.
- Tool calling sobre hojas de calculo: cinco herramientas integradas (`read_range`, `write_cells`, `add_formula`, `create_table` y `create_report`).
- Resumenes documentales anclados: sintesis que solo emplean cifras presentes en el texto suministrado y que declaran explicitamente cuando falta un dato.
- Conversacion general y seguimiento de instrucciones al nivel del modelo base LFM2.5-1.2B-Instruct.
- Capacidades multilingues: limitadas al ingles segun la model card; no se documentan otros idiomas.
- No se documentan capacidades de vision, audio, modo de razonamiento extendido ni soporte de agentes multi-paso mas alla del uso de herramientas.

## Casos de uso

- Automatizacion de asientos contables: el modelo recibe una descripcion de una transaccion (por ejemplo, una factura de compra o un cobro de cliente) y devuelve el asiento de partida doble con cargos y abonos equilibrados, adecuado para integrarse en flujos de precontabilizacion antes de la revision humana.
- Generacion de formulas en hojas de calculo: mediante `add_formula` y `write_cells`, el modelo puede poblar plantillas de presupuestos, hojas de amortizacion o cuadros de ratios a partir de instrucciones en lenguaje natural, reduciendo el trabajo manual en modelos financieros repetitivos.
- Analisis de margenes y punto de equilibrio: para equipos comerciales o de control de gestion, el modelo calcula margenes, markups y umbrales de rentabilidad explicitando los supuestos, lo que facilita la revision y trazabilidad de cada cifra.
- Resumen de informes financieros con anclaje de cifras: en la revision de estados financieros o extractos, el modelo resume usando solo las cifras presentes en el documento y senala las ausentes, lo que reduce el riesgo de cifras inventadas en informes de sintesis.
- Asistente contable local para pymes y despachos: al ser un modelo de 1,2B en Q8_0, puede ejecutarse con Ollama en un portatil o estacion de trabajo sin enviar datos financieros a servicios externos, lo que ayuda a cumplir requisitos de confidencialidad.
- Generacion automatizada de informes y tablas: con `create_table` y `create_report`, el modelo puede estructurar resultados de un rango de celdas en tablas resumen o informes periodicos dentro de la propia hoja de calculo.
- Soporte en plataformas de gestion financiera: el modelo puede actuar como capa de interpretacion de instrucciones en lenguaje natural sobre una API de hojas de calculo o ERP, traduciendo peticiones del usuario a llamadas de herramienta concretas.

## Benchmarks y rendimiento

El autor reporta una precision media de 75,7 en las nueve tareas de Openwist Models Benchmark v1, frente a 72,8 del modelo base (pesos Transformers). No se publican en la informacion disponible los resultados por tarea, ni mediciones en benchmarks estandar como MMLU, HumanEval o GSM8K.

| Benchmark | Logistes 1.0 (GGUF) | Modelo base (Transformers) |
|---|---|---|
| Openwist Models Benchmark v1 (precision media, 9 tareas) | 75,7 | 72,8 |

Los resultados por tarea, graficos y limitaciones detalladas se encuentran en la model card del modelo base, no en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB con cuantizacion Q8_0 (1,17B parametros a 8 bits), sin contar la cache KV, que depende de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para Q8_0; tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, e incluso iGPU con memoria unificada suficiente).
- Opciones de despliegue: Ollama (`ollama run Openwist/logistes`), llama.cpp (`llama-cli -m Logistes-1.0-Q8_0.gguf --jinja -cnv`) y cualquier runtime compatible con GGUF. El repositorio incluye un `Modelfile` con el prompt de sistema y las definiciones de herramientas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas objetivas.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Logistes 1.0 (GGUF) | 1,17B | No disponible | LFM Open License v1.0 (comercial bajo umbral de 10 M USD) | Contabilidad y finanzas con tool calling de hojas de calculo |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | No disponible | No disponible | Modelo base generalista de instrucciones |
| Alternativas de 1-2B generalistas | 1-2B | Variable | Variable | Proposito general, sin especializacion contable |

La ventaja diferencial de Logistes 1.0 frente a modelos generalistas del mismo tamano es su ajuste especifico para aritmetica financiera, partida doble y herramientas de hoja de calculo; su desventaja es la menor cobertura tematica general y el soporte limitado al ingles.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un modelo base generalista, puede heredar sesgos de este.
- Riesgo de alucinacion: aunque el modelo esta disenado para anclar cifras al texto de entrada y declarar datos ausentes, sigue siendo un modelo de 1,2B y sus calculos deben verificarse antes de usarse en contabilidad oficial o presentacion de impuestos.
- Limitaciones de idioma: la model card solo declara ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Longitud de contexto: no documentada; conviene validar el comportamiento con documentos largos antes de desplegarlo en produccion.
- Restricciones de licencia: la LFM Open License v1.0 solo permite uso comercial a organizaciones con ingresos anuales inferiores a 10 millones de USD; por encima de ese umbral se requiere autorizacion adicional de Liquid AI.
- Ambito estrecho: fuera de tareas contables y financieras, su rendimiento equivale al del modelo base de 1,2B, inferior al de modelos mayores.
- Este repositorio contiene unicamente la cuantizacion Q8_0; no se ofrecen otras cuantizaciones (Q4_K_M, Q5_K_M, etc.) que reduciran aun mas los requisitos de memoria.
- El benchmark reportado es propio del autor (Openwist Models Benchmark v1) y no ha sido validado de forma independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Openwist/Logistes-1.0-GGUF
- Modelo base (pesos Transformers): https://huggingface.co/Openwist/Logistes-1.0
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Benchmark: https://huggingface.co/datasets/Openwist/openwist-models-benchmark
- Ollama: https://ollama.com/Openwist/logistes
- Web del autor: https://openwist.com
- Plataforma: https://platform.openwist.com
- Perfil del autor en Hugging Face: https://huggingface.co/Openwist
