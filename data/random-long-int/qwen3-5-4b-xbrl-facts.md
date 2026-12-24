# random-long-int/qwen3.5-4b-xbrl-facts

## Resumen

El modelo `random-long-int/qwen3.5-4b-xbrl-facts` es un adaptador LoRA para el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario `random-long-int` y publicado en Hugging Face. Su proposito es extraer hechos XBRL (etiquetas contables normalizadas) de pasajes de presentaciones de la SEC (formularios 10-K y 10-Q), devolviendo cada numero etiquetado como JSON con cinco campos: el numero tal como aparece impreso, el concepto XBRL, el periodo, la unidad y el valor completo.

El adaptador se entreno con MLX en un Mac mini M4 Pro de 64 GB, lo que lo hace especialmente interesante para desarrolladores que trabajan en hardware Apple Silicon. Frente al modelo base sin ajustar (2,6% de F1 estricto), el adaptador alcanza un 56,6% de F1 estricto en un conjunto de test de 1.539 pasajes y 15.445 hechos extraidos de 154 empresas, acercandose a un modelo de frontera como Claude Sonnet 5.5 (66,0%) en la misma tarea.

Su relevancia actual radica en que demuestra que un ajuste LoRA ligero (0,8% de los pesos, rango 16 en 32 capas) sobre un modelo de 4B puede resolver una tarea de extraccion estructurada de dominio financiero con precision util, y con licencia Apache 2.0 compatible con uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-4B (rango 16, 32 capas) |
| Parametros totales | No disponible (adaptador de ~0,8% de los pesos del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el entrenamiento filtro pasajes > 2.048 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (libreria `mlx`, repo de 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a las 32 capas del modelo base Qwen/Qwen3.5-4B (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). El entrenamiento se realizo con `mlx` 0.33.0 y `mlx-lm` 0.32.2, una sola pasada sobre los datos, tasa de aprendizaje 1e-4 con decaimiento coseno, batch size 1 con acumulacion de gradientes sobre 4 pasajes y perdida calculada unicamente sobre la respuesta. Los hiperparametros completos estan en `adapter_config.json`.

Los datos de entrenamiento consisten en 5.897 pasajes, de los cuales se conservaron 5.264 tras eliminar los que superaban los 2.048 tokens. La composicion es de 3.000 parrafos del dataset AAU-NLP/HiFi-KPI (CC BY 4.0) y 2.897 pasajes extraidos de 300 presentaciones publicas de la SEC de julio a septiembre de 2026. No se emplearon datos no comerciales. El entrenamiento de Qwen3.5 con esa version de `mlx-lm` requirio un pequeno parche de memoria (issue #1956 de mlx-lm), aunque la inferencia no lo necesita.

Una innovacion destacable es el uso de lineas de pista (hints) opcionales antes del pasaje: una con los conceptos XBRL que la empresa uso en pasajes similares de su presentacion anterior y otra con las fechas de periodo usadas en presentaciones previas. El adaptador se entreno con la linea de conceptos (hint v1) y se evaluo con ambas lineas (hint v2) sin reentrenar, obteniendo la mejor puntuacion. Tambien admite una linea `Preceding text:` con hasta 400 caracteres previos al pasaje, donde suele aparecer la nota "(in thousands)" de las tablas.

## Capacidades

- Extraccion de hechos XBRL desde pasajes de presentaciones SEC (tablas o prosa), devolviendo JSON con los campos `span`, `concept`, `period`, `unit` y `value`.
- Generacion de JSON valido en el 99,7% de las respuestas en el conjunto de test.
- Localizacion de numeros etiquetados (span F1) del 94,5%.
- Precision por campo cuando el numero se localiza: concepto 76,3%, periodo 81,5%, unidad 98,5%, valor 91,9%.
- Procesamiento de tablas escritas una fila por linea con ` | ` como separador de celdas.
- Aprovechamiento de pistas de contexto (conceptos y periodos de presentaciones previas) para mejorar la precision.
- Soporte de modo sin razonamiento explicito mediante `enable_thinking=False` en la plantilla de chat.
- No dispone de capacidades de vision, audio, tool calling ni agentes multi-paso documentadas.

## Casos de uso

- Extraccion automatizada de KPIs financieros en pipelines de analisis fundamental: el modelo lee pasajes de 10-K y 10-Q y devuelve hechos estructurados listos para ingestar en una base de datos o en un motor de comparacion entre empresas, con un F1 estricto del 56,6% que reduce drasticamente la revision manual.
- Normalizacion de estados financieros para informes regulatorios: al devolver el concepto XBRL junto al valor y el periodo, permite mapear cifras impresas a taxonomias us-gaap y detectar discrepancias entre presentaciones.
- Revision de calidad de datos financieros: integrado en un pipeline de validacion, el modelo puede comparar los hechos extraidos de un formulario con los ya almacenados y marcar inconsistencias de periodo o unidad (98,5% de acierto en unidad).
- Desarrollo de herramientas en Apple Silicon: al estar empaquetado en formato MLX y entrenado en un Mac mini M4 Pro, es directamente desplegable en portatiles y equipos de escritorio con chip M-series sin necesidad de GPUs dedicadas.
- Prototipado rapido de asistentes de analisis financiero: el tamano de 4B y el adaptador de 0,1 GB permiten iterar sobre prompts y pistas de contexto en local con latencia baja.
- Generacion de conjuntos de datos etiquetados para entrenar modelos mayores: el modelo puede usarse como etiquetador automatico de pasajes SEC con revision humana posterior, aprovechando el 94,5% de span F1.
- Investigacion academica en extraccion de informacion financiera: la licencia Apache 2.0 y la disponibilidad del adaptador junto al dataset HiFi-KPI facilitan la reproducibilidad y la comparacion con otros enfoques.

## Benchmarks y rendimiento

Conjunto de test: 1.539 pasajes y 15.445 hechos de 154 empresas, construido a partir de presentaciones publicas de la SEC y usado una sola vez. F1 estricto cuenta un hecho solo si los cinco campos son correctos. Una ejecucion por linea, decodificacion greedy, limite de 3.000 tokens en la respuesta.

| Modelo | F1 estricto |
|---|---|
| Qwen/Qwen3.5-4B sin ajustar, 4 ejemplos resueltos | 2,6% |
| Este adaptador | 56,6% |
| Claude Sonnet 5.5 sin ajustar, 4 ejemplos resueltos, con pistas de concepto y periodo | 66,0% |

Desglose de este adaptador: respuestas JSON validas 99,7%, span F1 94,5%, y cuando el numero se localiza: concepto correcto 76,3%, periodo 81,5%, unidad 98,5%, valor 91,9%. Las metricas completas estan en `test.metrics.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al tratarse de un adaptador LoRA sobre un modelo de 4B, el requisito es el del modelo base Qwen3.5-4B mas el adaptador (0,1 GB).
- GPU recomendadas: no disponibles de forma explicita; el modelo se entreno en un Mac mini M4 Pro de 64 GB con MLX, por lo que el hardware Apple Silicon es el entorno de referencia.
- Compatibilidad con GPU consumer: no disponible; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: `mlx_lm` (libreria `mlx`), con carga mediante `load("Qwen/Qwen3.5-4B", adapter_path=...)` y generacion con `generate(...)`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 estricto (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen3.5-4B) | Adaptador ~0,8% de 4B | No disponible | 56,6% | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3.5-4B sin ajustar | 4B | No disponible | 2,6% | Apache 2.0 | Hugging Face |
| Claude Sonnet 5.5 sin ajustar (con pistas) | No disponible | No disponible | 66,0% | Propietaria | API comercial |
| `random-long-int/qwen3.5-4b-xbrl-facts-research` | Adaptador sobre Qwen3.5-4B | No disponible | No disponible | No comercial (datos de entrenamiento distintos) | Hugging Face |

## Limitaciones y advertencias

- Los conceptos especificos de cada empresa son dificiles: aproximadamente un 30% de recall estricto.
- La prosa obtiene puntuaciones inferiores a las tablas.
- Persisten errores de periodo (calendarios fiscales, trimestre frente a acumulado del ano).
- Medido unicamente en presentaciones estadounidenses (10-K y 10-Q) de finales de 2026, con una ejecucion por configuracion.
- No es una fuente de verdad financiera: cualquier hecho extraido debe verificarse contra la presentacion original.
- El rendimiento depende en gran medida de las lineas de pista de concepto y periodo; sin pistas se espera una puntuacion mucho menor (un modelo entrenado sin pistas paso de 27,9% a 43,0% en dev al anadir la linea de conceptos).
- El formato MLX limita el despliegue a entornos Apple Silicon; no se documentan conversiones a GGUF u otros formatos.
- Solo soporta ingles.
- La licencia Apache 2.0 cubre el adaptador y el modelo base; los datos de entrenamiento incluyen HiFi-KPI (CC BY 4.0, requiere atribucion) y pasajes de la SEC. La model card aclara que es la lectura del autor de las licencias, no asesoramiento legal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/random-long-int/qwen3.5-4b-xbrl-facts
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset HiFi-KPI: https://huggingface.co/datasets/AAU-NLP/HiFi-KPI
- Hermano no comercial: `random-long-int/qwen3.5-4b-xbrl-facts-research` (referenciado en la model card)
- Issue de mlx-lm sobre el parche de memoria: mlx-lm issue #1956 (referenciado en la model card)
