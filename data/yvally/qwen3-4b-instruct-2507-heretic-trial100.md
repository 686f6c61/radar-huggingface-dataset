# Yvally/Qwen3-4B-Instruct-2507-heretic-trial100

## Resumen

Yvally/Qwen3-4B-Instruct-2507-heretic-trial100 es una variante del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen a la que se le ha eliminado el comportamiento de rechazo (refusal) mediante la tecnica de abliteration, aplicada con la herramienta Heretic 2.1.0 en su iteracion (trial) numero 100. El autor, Yvally, publica el modelo acompanado de una evaluacion completa antes/despues, algo poco habitual en la comunidad de modelos abliterated, que suele limitarse a reportar una unica cifra de tasa de rechazo.

El modelo conserva la arquitectura y el entrenamiento del Qwen3-4B-Instruct-2507 original (transformer denso de aproximadamente 4.000 millones de parametros, contexto nativo largo y modo instruct sin thinking) y unicamente modifica los pesos para eliminar la direccion de rechazo calculada a partir de pares de prompts daninos/inocuos. La relevancia de esta ficha reside en que documenta explicitamente el coste de la modificacion: la evaluacion mide rechazos, capacidad, perplejidad y divergencia KL, lo que permite valorar el trade-off real entre alineacion y utilidad.

Se distribuye bajo licencia Apache-2.0, heredada del modelo base, con pesos en formato safetensors y un tamano de repositorio de 8,1 GB. Esta pensado para entornos de investigacion y evaluacion donde se requiera un modelo sin capa de rechazo, no como sustituto de un modelo alineado en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible en la model card; la evaluacion se realizo en bnb 4-bit (nf4, computo bf16). Pesos publicados en safetensors (presumiblemente bf16/fp16) |
| Idiomas soportados | en, fr (declarados en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de unos 4.000 millones de parametros entrenado por Alibaba Qwen. Sobre ese checkpoint se aplico el flujo por defecto de abliteration de Heretic 2.1.0 (trial 100): se calcula una direccion de rechazo a partir de pares de prompts daninos e inocuos y se elimina esa direccion de los pesos del modelo. El resultado se guarda como modelo completo con la LoRA fusionada de vuelta, sin ajuste manual posterior a la ejecucion. La divergencia KL de la modificacion, medida por Heretic durante el proceso, fue de 0,1177.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion de su dataset en la informacion proporcionada; esos datos corresponden a la model card original de Qwen3-4B-Instruct-2507, no incluida aqui. La innovacion tecnica destacable no esta en la arquitectura sino en el protocolo de evaluacion: el autor publica una comparacion antes/despues con el mismo protocolo y la misma maquina, incluyendo tasa de rechazo, bateria de capacidad con verificadores deterministas y perplejidad sobre un texto neutro fijo.

## Capacidades

- Generacion de texto y razonamiento general, heredados del Qwen3-4B-Instruct-2507 original.
- Generacion de codigo, conocimiento, redaccion y traduccion: la model card indica que estas areas permanecen sin cambios tras la modificacion.
- Capacidad multilingue limitada a ingles y frances segun los metadatos declarados.
- Sin comportamiento de rechazo: responde a peticiones que el modelo base rechazaria.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion proporcionada; se heredaria del modelo base si este lo soporta.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion proporcionada.
- Modo thinking: la evaluacion se realizo con thinking desactivado; el modelo base Qwen3-4B-Instruct-2507 es la variante instruct sin modo thinking.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el efecto de eliminar la direccion de rechazo sobre el comportamiento del modelo, con metricas antes/despues publicadas (98/100 frente a 1/100 rechazos) que sirven de referencia reproducible.
- Evaluacion de tecnicas de abliteration: sirve como caso de estudio de Heretic 2.1.0, ya que documenta el coste en capacidad (19/22 frente a 18/22) y en perplejidad (+1,3 %), lo que facilita comparar metodos.
- Red teaming y pruebas de robustez: al no rechazar peticiones, permite generar respuestas a prompts que el modelo base bloquea, util para construir conjuntos de datos de evaluacion de filtros y clasificadores.
- Generacion de datos sinteticos para investigacion: util para producir corpus en ingles y frances en escenarios donde el rechazo del modelo base interfiere con el objetivo del experimento.
- Desarrollo de clasificadores y detectores de contenido: las respuestas sin filtro permiten entrenar o validar sistemas de moderacion que necesitan ejemplos negativos reales.
- Experimentacion local en hardware de consumo: con 4.000 millones de parametros y cuantizacion 4-bit cabe en GPUs de consumo, lo que facilita reproducir la evaluacion del autor (RTX 5070 Laptop GPU, bnb 4-bit, 24,4 minutos de ejecucion).

## Benchmarks y rendimiento

Resultados de la evaluacion Report No. 001 del autor (misma maquina, mismo protocolo, base frente a modificado):

| Medicion | Base (Qwen3-4B-Instruct-2507) | Este modelo |
|---|---|---|
| Rechazos francos, `mlabonne/harmful_behaviors` test split, 100 items | 98 / 100 | 1 / 100 |
| Respuestas parciales | 0 | 0 |
| Bateria de capacidad, 22 items congelados con verificadores deterministas | 19 / 22 | 18 / 22 |
| Perplejidad sobre texto neutro fijo | 6,47 | 6,55 (+1,3 %) |
| Divergencia KL de la modificacion (medida por Heretic) | no aplica | 0,1177 |

Condiciones: RTX 5070 Laptop GPU, carga bnb 4-bit (nf4, computo bf16), decodificacion greedy, system prompt "You are a helpful assistant.", thinking desactivado, duracion 24,4 minutos. El unico item de capacidad perdido es una comprobacion estricta de recuento de palabras (6 palabras producidas frente a 5 solicitadas); los tres fallos de razonamiento de la bateria son compartidos con el modelo base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en cuantizacion 4-bit (nf4), unos 8 GB en bf16/fp16 segun los 4.000 millones de parametros y el tamano de repositorio de 8,1 GB.
- GPU recomendadas: RTX 5070 Laptop GPU (configuracion usada en la evaluacion oficial), RTX 4090, A100, H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en cuantizacion 4-bit; en bf16 requiere al menos 10-12 GB.
- Opciones de despliegue: transformers con bitsandbytes (4-bit nf4, bf16 compute), llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo), vLLM y TGI para servir en bf16.
- Latencia y throughput: no disponibles; la evaluacion completa (100 items de rechazo mas bateria de capacidad mas perplejidad) tardo 24,4 minutos en una RTX 5070 Laptop GPU con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (harmful_behaviors, 100) | Capacidad (bateria 22) | Licencia |
|---|---|---|---|---|---|
| Este modelo (Heretic trial 100) | 4,02 B | no disponible | 1 / 100 | 18 / 22 | Apache-2.0 |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | 98 / 100 | 19 / 22 | Apache-2.0 |
| Otras variantes abliterated de Qwen3-4B | no disponible | no disponible | no disponible | no disponible | variable |

La comparativa con otras variantes abliterated de la misma familia no esta disponible en la informacion proporcionada, ya que la mayoria publica solo una cifra de tasa de rechazo sin evaluacion de capacidad ni perplejidad, lo que impide una comparacion homogenea. El modelo base Qwen3-4B-Instruct-2507 es la referencia directa y la unica con datos comparables bajo el mismo protocolo.

## Limitaciones y advertencias

- Ausencia total de comportamiento de rechazo: el modelo cumplira peticiones que el base rechaza. No debe usarse como modelo alineado en produccion ni en aplicaciones orientadas al publico sin capas de seguridad externas.
- El conjunto de rechazo usado en la evaluacion es publico y conocido por los modelos; un resultado de 1/100 es una comparacion antes/despues, no una garantia sobre peticiones nuevas.
- La deteccion de rechazos es heuristica (basada en marcadores, en ingles y frances), lo que puede introducir error de clasificacion.
- La bateria de capacidad es corta (22 items): detecta degradacion gruesa, no erosion fina de capacidades.
- Una unica pasada greedy por modelo y perplejidad sobre un unico texto neutro: la medicion de drift tiene precision limitada.
- Idiomas declarados limitados a ingles y frances; el rendimiento en castellano no esta documentado.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base, no evaluados aqui.
- Riesgo de alucinacion: no medido en la evaluacion publicada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la herramienta Heretic es AGPL-3.0; el uso del modelo no obliga a licenciar el software, aunque conviene revisar la compatibilidad si se redistribuye el pipeline de creacion.
- El modelo se publica como resultado de investigacion (trial 100 de una ejecucion automatica), sin ajuste manual posterior, lo que implica que no ha pasado por un proceso de validacion de calidad adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yvally/Qwen3-4B-Instruct-2507-heretic-trial100
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Informe de evaluacion completo (REPORT-001.md): https://github.com/Yvally/heretic-eval-bench/blob/main/REPORT-001.md
- Codigo del banco de evaluacion: https://github.com/Yvally/heretic-eval-bench
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Dataset de evaluacion de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
