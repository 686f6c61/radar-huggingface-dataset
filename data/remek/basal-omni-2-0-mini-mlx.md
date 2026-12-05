# Remek/basal-omni-2.0-mini-MLX

## Resumen

basal-omni-2.0-mini-MLX es un port a 8 bits en formato MLX del modelo basal-omni-2.0-mini, desarrollado por Remek sobre la base de Gemma 4 E4B. Esta pensado para ejecutarse en Apple Silicon mediante el motor de inferencia basal en modo MLX, y su proposito no es la generacion de texto libre sino la toma de decisiones tipadas: clasificacion, eleccion entre opciones, puntuacion y calibracion de confianza. El modelo tiene 7.463.013.376 parametros y un repositorio de 8,6 GB en safetensors.

La caracteristica definitoria del modelo original es que lee el estado dos veces (en ambas direcciones) antes de responder, lo que mejora de forma sustancial la precision en tareas de decision. Sin embargo, el modo MLX del motor basal solo lee en una direccion (de izquierda a derecha), por lo que este port ejecuta los mismos pesos con un comportamiento mas debil. El propio autor lo marca explicitamente como experimental y no recomendado para produccion, y remite al repositorio principal para obtener la precision completa.

Es relevante ahora porque ilustra un caso poco habitual: una cuantizacion que no degrada la precision respecto a su modo de lectura (99,3% de coincidencia en la respuesta superior frente a bf16 de una via), pero cuyo rendimiento global queda por debajo del modelo original por una limitacion del runtime, no de los pesos. Para desarrolladores en Apple Silicon que necesiten decisiones calibradas con umbrales de error controlados, ofrece una via de despliegue local con memoria unificada de 8,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4 E4B), port MLX |
| Parametros totales | 7.463.013.376 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base admite bf16 |
| Idiomas soportados | pl, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 8 bits |

## Arquitectura y entrenamiento

El modelo deriva de Gemma 4 E4B, un transformer de aproximadamente 7,5 mil millones de parametros, y se distribuye como port MLX cuantizado a 8 bits para Apple Silicon. La innovacion central del modelo original no reside en la arquitectura sino en el procedimiento de inferencia: el motor basal lee el estado dos veces, en ambas direcciones, antes de emitir una decision. Este esquema de lectura bidireccional es el que sostiene las cifras de precision publicadas en el repositorio principal.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. Si se documenta el proceso de calibracion: el port incluye un fichero CALIBRATION.mlx.json ajustado especificamente para la lectura de una sola via, con temperaturas y umbrales para preguntas de tipo noul. Los umbrales para preguntas de tipo choice no alcanzaron sus objetivos y no se incluyen, por lo que esas preguntas quedan diferidas. El CALIBRATION.json del modelo original no se incluye porque fue ajustado sobre lecturas bidireccionales y no es valido para este port.

## Capacidades

- Toma de decisiones tipadas: soporta los tipos de tarea choice, noul, score, multi, act, tool y los tipos de tarea del motor basal, con hasta 255 opciones por decision.
- Clasificacion con calibracion de confianza: umbrales ajustados para decidir automaticamente solo cuando el error observado se mantiene dentro del objetivo.
- Generacion de texto y respuesta conversacional (pipeline text-generation).
- Soporte de tool calling mediante el tipo de tarea tool.
- Razonamiento multi-paso a traves del tipo de tarea multi.
- Capacidades multilingues limitadas a polaco (pl) e ingles (en).
- Solo texto: los codificadores de imagen y audio del modelo base no estan incluidos en esta carpeta.

## Casos de uso

- Clasificacion automatica de documentos en polaco con control de error: usando los umbrales noul ajustados para este port, al 1% de objetivo se decide automaticamente el 32,4% de las preguntas con un error observado del 0,4% (cota superior del 95%: 0,9%). Adecuado para triaje donde el coste de un error es alto.
- Enrutamiento de tickets de soporte: el modelo elige entre un conjunto acotado de categorias (hasta 255 opciones) y permite diferir a revision humana cuando la confianza no alcanza el umbral.
- Extraccion de decisiones estructuradas en pipelines locales: al ejecutarse en Apple Silicon con 8,6 GB de memoria unificada, encaja en flujos de procesamiento por lotes sin GPU dedicada.
- Evaluacion de respuestas con puntuacion (score): util para anotar pares pregunta-respuesta en conjuntos de validacion en ingles o polaco.
- Automatizacion de agentes con tool calling: el tipo de tarea tool permite seleccionar la herramienta adecuada dentro de un agente, siempre que se acepte la precision reducida de la lectura de una via.
- Prototipado e investigacion sobre calibracion: el fichero de calibracion puede reajustarse con basal-calibrate sobre datos etiquetados propios, lo que lo convierte en banco de pruebas para estudiar el efecto de la lectura unidireccional.
- Verificacion de documentos reales en polaco: en el conjunto PL-Real de 300 documentos reales, la lectura de una via obtiene 0,950 frente a 0,970 de la bidireccional, suficiente para cribados con revision posterior.

## Benchmarks y rendimiento

Resultados del modelo original servido de dos formas (motor basal 3.0.2, build 1bd1bba2, una NVIDIA H100, modo fast, bf16):

| Benchmark | Dos vias (repo principal) | Una via (lectura de este port) | Misma respuesta superior |
|---|---|---|---|
| PL decisions (test held-out, 7.081 items) | 0,961 | 0,869 | 88,3% |
| PL general (conocimiento, examenes, lectura; 3.079 items) | 0,753 | 0,738 | 84,6% |
| PL-Real (300 documentos polacos reales) | 0,970 | 0,950 | 96,7% |
| EN corpus test (1.479 items) | 0,720 | 0,677 | 84,0% |
| EN external panel (10 tareas publicas de decision, 3.842 items) | 0,819 | 0,760 | 84,8% |

Resultados del port MLX medidos en un Apple M4 Pro (24 GB) sobre las 8.560 decisiones held-out:

| Lectura | Precision | Misma respuesta superior que dos vias (bf16) | Misma respuesta superior que una via (bf16) |
|---|---|---|---|
| Dos vias, motor basal, bf16 (repo principal) | 0,919 | – | 87,5% |
| Una via, motor basal, bf16 | 0,833 | 87,5% | – |
| Una via, MLX 8 bits (este port) | 0,834 | 87,5% | 99,3% |

La cuantizacion a 8 bits no introduce perdida apreciable: el port coincide en el 99,3% de las respuestas superiores con la lectura de una via en bf16. La diferencia de precision frente al modelo original proviene exclusivamente del modo de lectura.

## Requisitos de hardware

- VRAM/memoria: 8,6 GB de memoria unificada para los pesos; los estados largos requieren memoria adicional por encima de esa cifra.
- GPU recomendadas: Apple Silicon con al menos 24 GB de memoria unificada (verificado en un Apple M4 Pro de 24 GB). Para el modelo original en dos vias se empleo una NVIDIA H100.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se documenta soporte para GPU de consumo NVIDIA en este port.
- Despliegue: motor basal con el extra mlx, invocando basal-serve --model Remek/basal-omni-2.0-mini-MLX --mode mlx. Requiere Python 3.11 o superior nativo arm64 (uname -m debe imprimir arm64). Verificado con mlx 0.32.4 y mlx-lm 0.32.2.
- Alternativa recomendada por el autor: servir el repositorio principal con basal-serve --model Remek/basal-omni-2.0-mini --mode eager --device mps en Apple Silicon (PyTorch sobre Metal en bf16, mas lento, unos 16 GB de pesos), o con --mode fast en GPU NVIDIA Hopper o Blackwell.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en decisiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal-omni-2.0-mini-MLX (este port) | 7,46 B | no disponible | 0,834 (una via, MLX 8 bits) | apache-2.0 | Hugging Face, MLX |
| basal-omni-2.0-mini (original) | no disponible | no disponible | 0,919 (dos vias, bf16) | apache-2.0 | Hugging Face, motor basal |
| Gemma 4 E4B (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de Gemma 4 E4B ni de otros modelos comparables de toma de decisiones en la informacion proporcionada.

## Limitaciones y advertencias

- Marcado por el autor como experimental y no recomendado: la lectura de una via reduce la precision entre 0,03 y 0,09 puntos absolutos segun el benchmark frente al modelo original.
- Solo texto: los codificadores de imagen y audio del modelo base no estan incluidos en esta carpeta.
- Los umbrales de calibracion para preguntas de tipo choice no alcanzaron sus objetivos y no se distribuyen, por lo que las preguntas choice y score se difieren en lugar de decidirse automaticamente.
- La calibracion esta ajustada para un unico orden de opciones (el predeterminado); cambiar el orden invalida los umbrales.
- El fichero CALIBRATION.json del modelo original no es valido para este port; debe usarse CALIBRATION.mlx.json o reajustar con basal-calibrate sobre datos propios.
- Cobertura linguistica limitada a polaco e ingles; no se documenta soporte de castellano.
- Riesgo de alucinacion: no se han publicado metricas especificas de fidelidad factica; los benchmarks miden precision en decisiones, no veracidad del texto generado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia apache-2.0, que permite uso comercial; conviene verificar las condiciones del modelo base Gemma 4 E4B antes de desplegar en produccion.
- Requiere Python nativo arm64; un terminal bajo Rosetta rompe la instalacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-omni-2.0-mini-MLX
- Modelo base (recomendado): https://huggingface.co/Remek/basal-omni-2.0-mini
- Repositorio del motor de inferencia: https://github.com/rkinas/basal
- Sitio web del proyecto: https://basal.si5.pl/
- Release del motor basal v3.0.3: https://github.com/rkinas/basal/archive/refs/tags/v3.0.3.tar.gz
