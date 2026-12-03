# SZLHOLDINGS/SZL-Khipu-1.5B-GGUF

## Resumen

SZL-Khipu-1.5B-GGUF es la version cuantizada en formato GGUF (Q4_K_M) del modelo SZL-Khipu-1.5B, publicado por SZLHOLDINGS. Se trata de un modelo de generacion de texto conversacional de aproximadamente 1.543 millones de parametros (1,5B), distribuido bajo licencia "other" y orientado a inferencia local mediante llama.cpp. La cuantizacion fue realizada por el propio autor el 2 de diciembre de 2026 en un entorno con GPUs A6000, segun indica la model card.

El modelo se presenta con un conjunto de resultados de evaluacion medidos (denominado EVAL-TEN) sobre diez benchmarks estandar, ejecutados con temperature 0 mediante un arnes propio sobre una RTX 5050 de 8 GB usando Ollama. Estos resultados muestran un rendimiento heterogeneo: valores relativamente altos en BBH (75,0) y ARC-Challenge (71,0), pero bajos en MMLU (32,0) y Winogrande (34,0), lo que sugiere un modelo pequeno con capacidades limitadas en conocimiento factual y sentido comun.

La relevancia actual del modelo radica en su tamano reducido y su empaquetado GGUF, que permiten ejecucion en hardware de consumo, pero la informacion publica es escasa: la model card no describe arquitectura, datos de entrenamiento ni proceso de alineacion, y declara explicitamente "facts only; no capability claims". El unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se detallan otras variantes |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la documentacion proporcionada. La model card no especifica si se trata de un transformer denso, un modelo MoE ni ninguna otra variante, y tampoco detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni funcion de activacion. El dato disponible es unicamente el recuento de parametros totales (1.543.714.304), obtenido de los pesos en safetensors del modelo base.

Respecto al entrenamiento, la informacion publica no incluye el numero de tokens utilizados, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. La unica referencia tecnica concreta es el proceso de cuantizacion: el modelo GGUF Q4_K_M fue generado a partir de SZLHOLDINGS/SZL-Khipu-1.5B durante la "estate acceleration campaign 1" sobre GPUs A6000 el 2 de diciembre de 2026. No se documentan innovaciones arquitectonicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y los tags incluyen "conversational", con soporte de endpoint de chat como interfaz de referencia segun la model card.
- Razonamiento basico: los resultados medidos en BBH (75,0) y ARC-Challenge (71,0) indican cierta capacidad en tareas de razonamiento de opcion multiple, aunque el rendimiento en MMLU (32,0) y Winogrande (34,0) es bajo.
- Codigo: HumanEval (mini) con 46,0 sugiere capacidad limitada de generacion de codigo.
- Matematicas: GSM8K con 53,0 y MATH (mini) con 47,0 indican un rendimiento moderado-bajo en problemas aritmeticos y matematicos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas del repositorio.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local de asistentes conversacionales: al estar en formato GGUF Q4_K_M y con 1,5B de parametros, puede ejecutarse en equipos de consumo mediante llama.cpp u Ollama para validar flujos de chat antes de migrar a modelos mayores.
- Experimentacion educativa con cuantizacion: util para estudiar el impacto de la cuantizacion Q4_K_M en un modelo pequeno, comparando sus resultados medidos (EVAL-TEN) con los del modelo base en safetensors.
- Tareas de clasificacion y respuesta de opcion multiple: sus resultados en ARC-Challenge (71,0) y BBH (75,0) lo hacen apto para prototipos de respuesta cerrada en entornos con recursos limitados.
- Generacion de codigo en entornos de prueba: con HumanEval (mini) de 46,0, puede emplearse como asistente de autocompletado en pruebas internas, no en produccion critica.
- Razonamiento aritmetico sencillo: GSM8K de 53,0 permite usarlo en demos de resolucion de problemas matematicos de nivel escolar, con supervision humana.
- Despliegue en dispositivos con 8 GB de VRAM: la model card documenta su ejecucion en una RTX 5050 de 8 GB via Ollama, lo que lo hace adecuado para entornos de borde o estaciones de trabajo modestas.
- Evaluacion comparativa de arneses: el modelo incluye "receipts" y celdas de resultados en datasets propios (SZLHOLDINGS/evalten-results-20261129), lo que facilita su uso como sujeto de prueba en pipelines de evaluacion reproducibles.

## Benchmarks y rendimiento

Resultados medidos por el autor (EVAL-TEN, 2026-12-02, temperature 0, n=100 por suite salvo indicacion, ejecutado en RTX 5050 8 GB via Ollama):

| Benchmark | Puntuacion | Nota |
|---|---|---|
| TruthfulQA (MC1) | 50,0 | |
| ARC-Challenge | 71,0 | |
| HellaSwag | 56,0 | |
| MMLU (primeros 100) | 32,0 | |
| Winogrande (XL) | 34,0 | |
| BBH (mini split) | 75,0 | |
| HumanEval (mini) | 46,0 | |
| GSM8K | 53,0 | |
| MATH (mini) | 47,0 | |
| PIQA | 36,0 | Medicion estricta g342_piqa_strict_v1; sustituye el valor legacy de 61,0 considerado artefacto |

Nota metodologica del autor: PIQA se midio con muestra determinista de los primeros 100 ejemplos congelada por sha256, prompt de eleccion forzada, parser exacto 1-o-2, temperature 0, seed 42, num_predict 4 y ejecucion solo en CPU. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion Q4_K_M y 1,5B de parametros, la huella de pesos ronda los 1 GB; el consumo total depende del contexto y del runtime, pero cabe holgadamente en GPUs de 4-8 GB. El autor documenta ejecucion en una RTX 5050 de 8 GB.
- GPUs recomendadas: cualquier GPU de consumo con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 5050, etc.); tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en la mayoria de GPUs consumer actuales; la model card documenta incluso una ejecucion solo en CPU para la prueba PIQA.
- Opciones de despliegue: llama.cpp (libreria declarada) y Ollama (usado en las evaluaciones del autor). No se confirma soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A continuacion se indica la comparacion a nivel de ficha tecnica con alternativas de tamano similar, marcando los campos no verificados:

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B-GGUF | 1,5B | no disponible | other | GGUF | EVAL-TEN medido (ver tabla) |
| Alternativas de ~1,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Rendimiento bajo en conocimiento factual y sentido comun: MMLU de 32,0 y Winogrande de 34,0 estan proximos o por debajo del azar en tareas de opcion multiple, lo que limita su uso en aplicaciones que requieran conocimiento enciclopedico.
- Riesgo de alucinacion: no se documentan mecanismos de mitigacion ni datos de TruthfulQA mas alla de un 50,0 en MC1, valor que no permite descartar respuestas factualmente incorrectas.
- Idioma: solo se declara soporte de ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- Contexto: se desconoce la longitud de ventana, lo que impide garantizar conversaciones multi-turno largas o procesamiento de documentos extensos.
- Licencia "other": no se detallan los terminos; es imprescindible revisar las condiciones del autor antes de cualquier uso comercial.
- Informacion tecnica incompleta: la model card no describe arquitectura, datos de entrenamiento ni alineacion, lo que dificulta la evaluacion de sesgos y la reproducibilidad.
- Resultados de evaluacion autoinformados: los benchmarks proceden de un arnes propio del autor y no de evaluaciones independientes; ademas, PIQA fue revisado a la baja (de 61,0 a 36,0) tras detectarse un artefacto, lo que aconseja cautela con el resto de cifras.
- Uso en produccion: por su tamano y sus resultados, no se recomienda para tareas criticas sin supervision humana ni validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF
- Modelo base: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- Dataset de resultados EVAL-TEN: SZLHOLDINGS/evalten-results-20261129 (referenciado en la model card; URL directa no disponible)
- Repositorio de receipts: SZLHOLDINGS/wave-logs mesh/2026-12-02/ouroboros/g340-v6-fleet/ (referenciado en la model card; URL directa no disponible)
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
