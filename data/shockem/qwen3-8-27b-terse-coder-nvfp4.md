# Shockem/Qwen3.8-27b-Terse-Coder-NVFP4

## Resumen

Qwen3.8-27b-Terse-Coder-NVFP4 es una cuantizacion NVFP4 (W4A16) del fine-tune Shockem/Qwen3.8-27b-Terse-Coder, que a su vez deriva de Qwen/Qwen3.8-27B. El modelo base es un transformer denso de Qwen, y este artefacto lo reduce a 4 bits con el objetivo de preservar el efecto del fine-tune: reducir drasticamente los tokens de razonamiento en tareas de codigo manteniendo la correccion. El autor lo presenta como el artefacto final de despliegue de su estudio Terse-Coder.

El problema que aborda es concreto: los modelos de la familia Qwen 3.8 razonan de forma muy verbosa, lo que en hardware de consumo se traduce en esperas de minutos u horas antes de producir salidas o ediciones. Este checkpoint reduce los tokens de razonamiento en un 95% frente a la cuantizacion NVFP4 de NVIDIA y un 52% frente a Signal-3.8-27B, segun las mediciones del autor, manteniendo el rendimiento en benchmarks externos.

Es relevante ahora porque demuestra que es posible comprimir el presupuesto de deliberacion mediante fine-tuning (no solo con plantillas o configuracion) y que ese efecto sobrevive a una cuantizacion agresiva de 4 bits, con decodificacion especulativa MTP incluida y lista para servir en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8), tag `qwen3_5`; incluye 1 capa MTP para decodificacion especulativa |
| Parametros totales | 18.799.063.792 (~18,8 mil millones, segun safetensors) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (modelopt 0.45), atencion en FP8 (absmax), calibracion ponderada por Hessiano en MLP y lm_head; cabeza draft MTP en BF16 con vocabulario truncado a 40960 ids |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 43,0 GB) |

## Arquitectura y entrenamiento

Se trata de un transformer denso de la familia Qwen3.8 (el tag de Hugging Face indica `qwen3_5`), con aproximadamente 18,8 mil millones de parametros reales. Sobre el modelo base se aplico un fine-tune en forma de LoRA que posteriormente se fusiono en una receta propia. El entrenamiento se realizo sobre trazas de razonamiento de Signal-3.8-27B, de la cuantizacion NVFP4 oficial de NVIDIA y de una variante abliterada del propio autor, evaluando contra HumanEval con 600 preguntas por ronda; este checkpoint corresponde a la ronda 7 y se declara como release final del estudio.

La innovacion principal es la compresion del razonamiento: el modelo aprende a generar cadenas de pensamiento mucho mas cortas sin perder correccion. El autor reporta una reduccion del 95% en tokens de razonamiento frente a la cuantizacion de NVIDIA y del 52% frente a Signal. La cuantizacion emplea modelopt 0.45 en W4A16 NVFP4 con PTQ por streaming sobre 400 tensores, atencion en FP8 con escala absmax y calibracion ponderada por Hessiano (capturado sobre 2048 fragmentos de trafico propio) en MLP y lm_head; el autor documenta que una calibracion absmax atenuaria el efecto terse a la mitad (reduccion del 49,5% frente al 92,4% medido). Se incluye una capa MTP en BF16 para que la decodificacion especulativa funcione sin configuracion adicional.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento, pero con presupuesto de deliberacion muy reducido en tareas de codigo.
- Generacion y edicion de codigo en multiples lenguajes, con evaluacion en HumanEval+, MBPP+ y CRUXEval.
- Razonamiento matematico (GSM8K) y cientifico de nivel avanzado (GPQA-Diamond).
- Razonamiento agéntico multi-paso: el autor reporta pruebas internas de instrucciones, contratos de herramientas y JSON, y handoff de compactacion.
- Seguimiento de instrucciones y cumplimiento de contratos de herramientas, condicionado a usar la plantilla de chat recomendada.
- Decodificacion especulativa MTP integrada (aceptacion 0,412 segun el autor).
- Capacidades multilingues: no disponibles.
- Vision y audio: no disponibles.

## Casos de uso

- Asistencia de codigo en local: el modelo puede generar y editar codigo en un equipo con dos GPU de consumo, con tiempos de respuesta mucho menores que el modelo base gracias a la reduccion de tokens de razonamiento.
- Pipelines de CI/CD con agentes de codigo: la ventana de razonamiento corta reduce la latencia por tarea, lo que hace viable ejecutar agentes de correccion o refactorizacion en bucles automatizados.
- Atencion al cliente tecnica: puede gestionar conversaciones multi-turno y llamadas a herramientas con respuestas rapidas; requiere la plantilla de chat recomendada para mantener el comportamiento agéntico.
- Razonamiento sobre problemas cientificos o de dominio: el modelo escala el esfuerzo en problemas dificiles (mediana de 884 tokens, maximo de 16k en GPQA-Diamond), por lo que sirve para consultas que exigen deliberacion sin pagar el coste habitual de 10-20k tokens.
- Evaluacion y prototipado de agentes: el harness interno del autor cubre instrucciones, codigo, razonamiento y contratos de herramientas, lo que lo hace util como banco de pruebas de sistemas agénticos.
- Despliegue con vLLM y decodificacion especulativa: el stack MTP incluido permite servir el modelo con aceleracion de decodificacion sin trabajo adicional de configuracion.
- Generacion de parches y correccion de errores: los benchmarks de HumanEval+ y MBPP+ indican competencia en sintesis de funciones y resolucion de problemas de programacion.

## Benchmarks y rendimiento

Mediciones del autor con vLLM 0.28 sobre 2x RTX 5060 Ti de 16 GB, decodificacion especulativa MTP activada, temperatura 0,6, top_k 20, top_p 0,95 y penalizacion de repeticion 1,05.

| Benchmark | Puntuacion | Tokens de razonamiento (media / mediana) |
|---|---|---|
| GSM8K (n=200) | 98,5% | 93 / 77 |
| GPQA-Diamond (198 completos) | 79,8% | 1.685 / 884 |
| HumanEval+ (164, EvalPlus oficial, greedy) | 91,5% (93,9% base) | 37 / 28 |
| MBPP+ (378, EvalPlus oficial, greedy) | 79,4% (92,9% base) | 88 / 25 |
| CRUXEval (ronda 7, 800 completos) | 92,1% entrada / 92,9% salida | No disponible |
| Sonda interna held-out (40 problemas) | 61% (media ~38 tokens de razonamiento) | No disponible |

El autor indica que todos los benchmarks externos mejoraron respecto a la ronda 7 (98,0 / 78,3 / 90,2 / 78,6). En el harness agéntico interno (30 pruebas x 3 ejecuciones) reporta easy 12/12, medium 27/27 y hard 41/42, con un fallo conocido de codegen LRU. La sonda interna held-out mide 61% en este checkpoint frente a 70% del adaptador servido como LoRA en tiempo de ejecucion y 67,5% de la ronda 7, lo que el autor atribuye a una pequena atenuacion por la fusion en 4 bits.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 43,0 GB en safetensors; el autor lo sirve en 2x RTX 5060 Ti de 16 GB (32 GB totales) con cache KV en FP8 y MTP activado.
- GPU recomendadas: el autor valida el despliegue en 2x RTX 5060 Ti de 16 GB; para una sola GPU se necesitarian al menos 48 GB (A6000, L40S, A100 de 80 GB) o una configuracion equivalente.
- Cabe en GPU de consumo: si, en configuracion multi-GPU con dos tarjetas de 16 GB; en una sola tarjeta de consumo de 24 GB no hay datos que lo confirmen.
- Opciones de despliegue: vLLM 0.28 es la ruta probada, con `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'` y `--kv-cache-dtype fp8`. No se documentan rutas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor afirma que corre a la velocidad de pared del modelo base con aceptacion MTP de 0,412, es decir, la reduccion de razonamiento no anade coste de extremo a extremo. No se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27b-Terse-Coder-NVFP4 (este) | ~18,8B | No disponible | GSM8K 98,5%; HumanEval+ 91,5%; MBPP+ 79,4%; GPQA-D 79,8% | Apache 2.0 | Hugging Face |
| Cuantizacion NVFP4 oficial de NVIDIA (base) | ~18,8B | No disponible | HumanEval+ 93,9%; MBPP+ 92,9% (segun el autor) | No disponible | No disponible |
| Signal-3.8-27B | ~27B (nominal) | No disponible | No disponible | No disponible | Hugging Face (agentionai) |
| Qwen/Qwen3.8-27B | ~27B (nominal) | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los datos aportados por el autor; no hay cifras independientes para Signal ni para el modelo base de Qwen en la informacion disponible.

## Limitaciones y advertencias

- La sonda interna held-out cae al 61% en este checkpoint frente al 70% del adaptador LoRA en tiempo de ejecucion, una atenuacion por la fusion en 4 bits que el autor reconoce y documenta.
- El comportamiento agéntico depende de la plantilla de chat Shockem/froggeric-terse-coder; servir sin ella cambia el comportamiento y puede degradar el cumplimiento de contratos de herramientas.
- Los benchmarks son mediciones del autor, no evaluaciones independientes; deben interpretarse con cautela.
- La cuantizacion a 4 bits introduce perdida de precision respecto al modelo original en BF16, especialmente en tareas fuera de la distribucion de entrenamiento.
- No hay datos publicados de sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la reduccion del razonamiento podria afectar a la deteccion de errores en dominios no codificados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales no detalladas.
- El despliegue probado requiere vLLM 0.28 y dos GPU de 16 GB; no hay soporte documentado para llama.cpp, Ollama o TGI.
- No se especifica la longitud de contexto, lo que impide planificar cargas con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder-NVFP4
- Modelo base del fine-tune: https://huggingface.co/Shockem/Qwen3.8-27b-Terse-Coder
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Plantilla de chat recomendada: https://huggingface.co/Shockem/froggeric-terse-coder
- Plantillas Qwen corregidas: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Signal-3.8-27B (referencia del autor): no disponible enlace directo en la informacion proporcionada
