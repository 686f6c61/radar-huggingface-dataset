# Shockem/Qwen3.8-27b-Terse-Coder-LoRA

## Resumen

Qwen3.8-27b-Terse-Coder-LoRA es un adaptador LoRA de rango 16 entrenado mediante DPO (Direct Preference Optimization) sobre el modelo denso Qwen3.8-27B de 27.000 millones de parametros. Lo desarrolla el usuario Shockem y su objetivo es reducir la verbosidad del razonamiento en tareas de programacion sin degradar la tasa de acierto en los tests automaticos. El problema que aborda es concreto: el modelo base tiende a generar cadenas de razonamiento muy largas (del orden de 700 tokens de media) antes de producir codigo, lo que en hardware de consumo se traduce en esperas de minutos u horas.

El adaptador se apoya en pares de preferencia seleccionados de forma objetiva: trazas concisas pero correctas, elegidas mediante ejecucion automatizada de tests y poda de pasos basada en entropia, sin juicio humano ni de otro LLM. Segun la model card, la ronda 8 (la version publicada en la raiz del repositorio) reduce los tokens de razonamiento un 95% respecto a la cuantizacion NVFP4 de NVIDIA, pasando de unos 700 a unos 41 tokens de media, con una tasa de acierto practicamente identica (70,0% frente a ~72% del base en un conjunto held-out de 40 problemas).

El modelo es relevante porque demuestra que el control de la longitud del razonamiento se puede conseguir por fine-tuning en lugar de mediante plantillas o configuracion de inferencia, y porque el efecto es acumulativo: se suma a la concision que ya tenga el modelo base sobre el que se aplique. La ronda 8 es la final del estudio Terse-Coder y no hay rondas posteriores previstas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre transformer denso Qwen3.8-27B; libreria PEFT |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no debe inferirse el tamano de los pesos a partir de el) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compatible con bases FP16, NVFP4 y W4A16; el autor recomienda calibracion ponderada por Hessian en MLP y lm_head para W4A16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (etiqueta del repo) |

Datos adicionales del repositorio: tamano del repo 2,0 GB, 324 descargas, 11 likes, creado el 17 de septiembre de 2026 y actualizado el 20 de diciembre de 2026. Modelos base declarados: Qwen/Qwen3.8-27B, agentionai/Signal-3.8-27B y Shockem/Signal-3.8-27b-Heretic-ara.

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 entrenado con DPO sobre el modelo base Qwen3.8-27B, que es un transformer denso de 27.000 millones de parametros. El entrenamiento se realizo sobre pares de preferencia construidos de forma objetiva: se seleccionan trazas de razonamiento concisas pero correctas mediante ejecucion automatizada de tests (HumanEval, 600 preguntas por ronda) y poda de pasos guiada por entropia, sin intervencion de jueces humanos ni de otros LLM. El adaptador se puede cargar en tiempo de inferencia (por ejemplo, con vLLM en modo LoRA) o fusionar en los pesos del modelo base.

El efecto de reduccion de razonamiento es acumulativo y depende de la calibracion de la cuantizacion base: sobre la cuantizacion NVFP4 de NVIDIA se observa una reduccion del 94,7% de tokens de razonamiento (p = 0,0001, mediana de 3 ejecuciones), mientras que sobre una cuantizacion absmax W4A4 de los mismos pesos la reduccion cae al 49,5%. El autor atribuye la diferencia a la calibracion ponderada por Hessian en las capas MLP y lm_head, que replica la resolucion Local-Hessian de NVIDIA. Sobre bases de la linea Signal la reduccion es del 40,0% con mejora de la tasa de acierto (64,2% a 65,8%), y sobre Signal Heretic-ara del 42,2% con una ligera perdida de acierto (62,5% a 60,0%). En todos los casos probados se mantiene la direccion del efecto y la neutralidad en acierto.

## Capacidades

- Generacion de texto y razonamiento en modo think, con control de la longitud de la cadena de razonamiento: el adaptador acorta las trazas y produce respuestas casi directas en problemas de programacion.
- Generacion de codigo con preservacion de correccion: la tasa de acierto en tests automaticos se mantiene practicamente igual a la del modelo base.
- Razonamiento matematico y de sentido comun: evaluado en GSM8K-200 (98,5%) y GPQA-Diamond (79,8%) sobre la build fusionada.
- Soporte de tool calling y function calling: heredado del modelo base Qwen3.8-27B (no detallado en la model card del adaptador).
- Soporte de agentes y razonamiento multi-paso: heredado del base; el adaptador reduce el coste en tokens de los pasos intermedios.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con despliegue como adaptador en tiempo de ejecucion (vLLM con LoRA y KV en FP8) o como modelo fusionado en los repositorios Terse-Coder y Terse-Coder-NVFP4.

## Casos de uso

- Programacion asistida en local sobre GPU de consumo: al reducir los tokens de razonamiento de unos 700 a unos 41 de media, el adaptador hace viable la generacion de codigo interactiva en hardware donde el modelo base tardaria minutos u horas en responder.
- Autocompletado y edicion de codigo en IDE: la respuesta casi directa en problemas de programacion encaja en flujos donde el usuario espera retorno inmediato tras enviar una consulta.
- Pipelines de CI/CD con tests automaticos: el adaptador mantiene la tasa de acierto (70,0% held-out, 80,4% MBPP+, 91,5% HumanEval+), por lo que se puede integrar en generacion y validacion de parches sin degradar la calidad.
- Agentes de codigo multi-paso: al recortar el razonamiento en cada paso, el coste total en tokens y latencia de una tarea agéntica se reduce de forma acumulativa.
- Servicio de inferencia con vLLM y adaptadores LoRA: el adaptador se carga en tiempo de ejecucion sobre una base cuantizada NVFP4, permitiendo servir varias tareas con un solo modelo base en memoria.
- Evaluacion y benchmark de modelos de razonamiento: el estudio Terse-Coder (8 rondas, 600 preguntas por ronda) sirve como referencia metodologica para medir el efecto de la concision en el razonamiento sobre tareas de codigo.
- Despliegue en entornos con presupuesto de tokens limitado: la reduccion del 40% adicional sobre bases Signal resulta util cuando el coste por token de salida es el cuello de botella.

## Benchmarks y rendimiento

Resultados de la ronda 8 (adaptador LoRA cargado en tiempo de ejecucion sobre nvidia/Qwen3.8-27B-NVFP4, vLLM 0.28, LoRA, KV en FP8; 40 problemas held-out, 20 HumanEval y 20 MBPP-sanitized, temp 0,6 / top_k 20 / top_p 0,95 / rep-penalty 1,05; pass@1 por ejecucion automatizada de tests):

| Metrica | Valor |
|---|---|
| Held-out-40 pass | 70,0% (28/40; base ~72%) |
| Held-out-40 tokens de razonamiento | media 41, mediana 32 |
| MBPP+ (EvalPlus oficial, 378 tareas, greedy) | 80,4% |
| HumanEval+ (build fusionada fp32 a fp16 a v3-NVFP4, greedy) | 91,5% |
| GSM8K-200 (build fusionada) | 98,5% |
| GPQA-Diamond, n=198 (build fusionada) | 79,8% |

Ronda 7 (raiz anterior, ahora en archive/r7/; mediana de ejecuciones, n >= 3 por problema, permutacion emparejada):

| Base (todas NVFP4) | Servido | Tokens de razonamiento | p | pass@1 base a +LoRA |
|---|---|---|---|---|
| nvidia/Qwen3.8-27B-NVFP4 (stock) | LoRA, 3 ejecuciones | -94,7% | 0,0001 | 72,5% a 70,8% |
| House stock NVFP4 v3 (resolucion Hessian estilo NVIDIA) | LoRA, 6 ejecuciones | -92,4% | 0,0001 | 69,2% a 67,9% |
| House stock NVFP4 v2 (absmax W4A4) | LoRA, 3 ejecuciones | -49,5% | 0,0001 | 70,8% a 69,2% |
| Signal (sin ajuste heretic) | LoRA, 3 ejecuciones | -40,0% | 0,0002 | 64,2% a 65,8% |
| Signal Heretic-ara | quant fusionada, 6 ejecuciones | -42,2% | 0,0001 | 62,5% a 60,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo (2,0 GB) corresponde al adaptador LoRA, no al modelo base de 27.000 millones de parametros; no debe usarse para inferir la VRAM.
- GPU recomendadas: no disponibles. La model card menciona GPU de consumo y cuantizaciones NVFP4 y W4A16, pero no especifica modelos de GPU.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el autor afirma que el modelo base es un avance para modelos alojados localmente en hardware de consumo.
- Opciones de despliegue: vLLM 0.28 con adaptadores LoRA y KV en FP8 (protocolo de evaluacion usado por el autor); modelos fusionados disponibles en fp16 y en NVFP4 (receta v3 W4A16); el repo incluye etiqueta GGUF.
- Latencia y throughput estimados: no disponibles. El autor indica que la reduccion de tokens de razonamiento de ~700 a ~41 media evita esperas de minutos u horas en hardware de consumo, pero no publica cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shockem/Qwen3.8-27b-Terse-Coder-LoRA (este) | Adaptador LoRA rango 16 sobre base de 27B | No disponible | 70,0% held-out-40; 80,4% MBPP+; 91,5% HumanEval+; ~41 tokens de razonamiento | Apache 2.0 | Hugging Face (324 descargas, 11 likes) |
| Qwen/Qwen3.8-27B (base stock) | 27B denso | No disponible | ~72% held-out-40; ~700 tokens de razonamiento en la cuantizacion NVFP4 | Apache 2.0 (segun el adaptador) | Hugging Face y nvidia/Qwen3.8-27B-NVFP4 |
| agentionai/Signal-3.8-27B | 27B denso (linea de entrenamiento) | No disponible | 64,2% a 65,8% con LoRA; razonamiento ya corto (-40% adicional) | No disponible | Hugging Face |
| Shockem/Signal-3.8-27b-Heretic-ara | 27B denso (variante ablacionada) | No disponible | 62,5% a 60,0% con LoRA (-42,2% de razonamiento) | No disponible | Hugging Face |
| Shockem/Qwen3.8-27b-Terse-Coder (fusionado ronda 7) | 27B denso | No disponible | 67,5% pass con ~38 tokens de razonamiento | Apache 2.0 | Hugging Face (fp16 y NVFP4) |

## Limitaciones y advertencias

- La tasa de acierto del adaptador es ligeramente inferior a la del base en el conjunto held-out (70,0% frente a ~72%), aunque el autor la califica de practicamente neutral.
- Sobre la base Signal Heretic-ara la ronda 8 reduce el acierto (62,5% a 60,0%); para esa base concreta el autor recomienda la ronda 6 de archive/r6/ (-36%, acierto intacto).
- El tamano del efecto depende fuertemente de la calibracion de la cuantizacion base: -94,7% sobre NVFP4 de NVIDIA frente a -49,5% sobre absmax W4A4 con los mismos pesos. Con cuantizaciones W4A16 propias se necesita calibracion ponderada por Hessian en MLP y lm_head para obtener el efecto completo.
- Las ejecuciones individuales tienen colas pesadas: las medias de ejecucion oscilan +/-20%, por lo que las cifras de la ronda 7 se reportan como mediana de n >= 3 ejecuciones con permutacion emparejada.
- Riesgo de alucinacion: no evaluado de forma especifica en la informacion disponible; el autor senala que el razonamiento verboso del base le permitia recuperarse de alucinaciones, por lo que un razonamiento mas corto podria reducir esa capacidad de autocorreccion.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles; el modelo base declara soporte multilingue pero el adaptador no documenta idiomas.
- Restricciones de licencia: Apache 2.0; no se documentan restricciones adicionales para uso comercial.
- La ronda 8 es la final del estudio y no hay rondas posteriores previstas; el repositorio raiz contiene un checkpoint de rescate de la epoca 1.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para estimar tamano de pesos ni VRAM.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Base cuantizada de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Base de la linea Signal: https://huggingface.co/agentionai/Signal-3.8-27B
- Base Heretic-ara: https://huggingface.co/Shockem/Signal-3.8-27b-Heretic-ara
- Modelo fusionado ronda 7 (fp16): https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder
- Modelo fusionado ronda 7 (NVFP4): https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-NVFP4
