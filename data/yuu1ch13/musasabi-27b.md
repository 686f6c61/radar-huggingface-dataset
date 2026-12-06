# yuu1ch13/Musasabi-27B

## Resumen

Musasabi-27B es un ajuste fino (post-entrenamiento) orientado a programacion y agentes de codigo, desarrollado por yuu1ch13 sobre el modelo base Qwen/Qwen3.8-27B. Se distribuye como adaptadores LoRA/QLoRA (no como pesos completos) bajo licencia Apache-2.0, heredada del modelo base. Su proposito es mejorar el rendimiento en tareas de generacion de codigo, razonamiento sobre ejecucion y flujos de agente, empaquetado para integrarse en el proyecto MomongaCode.

El modelo se entrena en dos etapas: un SFT con QLoRA y un refinamiento posterior con GRPO (optimizacion de politica por gradiente con recompensas) en modo "contrast-only". El repositorio incluye ambos adaptadores, los datasets decontaminados empleados y las metricas de entrenamiento. Al ser un adaptador PEFT sobre un modelo de 27B, requiere cargar el modelo base Qwen/Qwen3.8-27B para su uso.

La relevancia actual radica en su enfoque de post-entrenamiento especializado en codigo con un conjunto de evaluacion propio (Momonga Holdout) y resultados competitivos frente al modelo base y a otros ajustes similares en benchmarks como HumanEval+, CRUXEval y BigCodeBench-Hard, con un formato de salida correcto del 100% en las pruebas reportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Qwen/Qwen3.8-27B); adaptador PEFT LoRA/QLoRA |
| Parametros totales | 27B (modelo base); el adaptador anade un numero reducido de parametros (no disponible) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y UD-Q4_K_M disponibles en el repo GGUF; adaptadores en safetensors (precisión original) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores `adapter_model.safetensors`); GGUF en repositorio separado |

## Arquitectura y entrenamiento

Musasabi-27B no es un modelo completo, sino un adaptador PEFT sobre Qwen/Qwen3.8-27B. El entrenamiento consta de dos etapas: primero un SFT con QLoRA (adaptador en `sft/`, con `sft_metrics.json`), y despues un refinamiento con GRPO en modo "contrast-only" (adaptador en `grpo/`, con `grpo_metrics.json`). La tecnica GRPO optimiza la politica del modelo comparando respuestas frente a un grupo de referencia, lo que en este caso se aplica sobre tareas de codigo y agente.

Los datos de entrenamiento se incluyen en el repositorio: JSONLs decontaminados de SFT y validacion (474 ejemplos de entrenamiento y 53 de validacion), una suite de tareas GRPO de tipo frontier (150 tareas) y un resumen de recoleccion (`collection_summary.json`). No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de estas cifras.

## Capacidades

- Generacion de codigo en multiples lenguajes, con enfasis en tareas de programacion competitiva y funciones aisladas (HumanEval+, MBPP+).
- Razonamiento sobre ejecucion de codigo (CRUXEval-I y CRUXEval-O), es decir, prediccion de entradas y salidas de fragmentos de codigo.
- Resolucion de tareas complejas de codigo (BigCodeBench-Hard).
- Capacidades de agente de codigo y flujos multi-paso, segun la orientacion del proyecto MomongaCode.
- Formato de salida estructurado fiable (100% de precision de formato en las pruebas reportadas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Generacion de codigo en produccion: el adaptador se integra sobre Qwen3.8-27B para autocompletar y generar funciones con un formato de salida fiable (100% de precision de formato reportada), adecuado para pipelines automatizados.
- Razonamiento sobre ejecucion de codigo: util para herramientas que predicen la salida de un fragmento o generan entradas que lo ejercitan, gracias a sus resultados en CRUXEval-I (91,6%) y CRUXEval-O (91,2%).
- Agentes de codigo multi-paso: el ajuste esta orientado a flujos de agente (proyecto MomongaCode), por lo que sirve para tareas que requieren planificacion y ejecucion iterativa sobre repositorios.
- Asistente de revision de codigo: puede evaluar fragmentos y proponer correcciones aprovechando su entrenamiento en tareas de codigo y su formato estructurado.
- Resolucion de problemas de programacion complejos: su rendimiento en BigCodeBench-Hard (23,6%) lo hace util para tareas de dificultad alta donde el modelo base rinde peor (18,9%).
- Despliegue local en equipos de 32 GB de RAM: al existir pesos GGUF Q4_K_M orientados a Ollama/llama.cpp con objetivo de 32 GB de RAM, es viable en estaciones de trabajo sin GPU de gran memoria.
- Evaluacion comparativa de ajustes de codigo: el repositorio incluye datasets y metricas que permiten reproducir la evaluacion en entornos de investigacion.

## Benchmarks y rendimiento

Resultados reportados en la model card con cuantizacion Q4_K_M / UD-Q4_K_M:

| Modelo | Momonga Holdout | Fmt Acc | HumanEval+ | MBPP+ | CRUXEval-I | CRUXEval-O | BigCodeBench-Hard |
|---|---:|---:|---:|---:|---:|---:|---:|
| Musasabi-27B | 58,3% (7/12) | 100,0% | 89,0% (146/164) | 76,5% (289/378) | 91,6% (733/800) | 91,2% (730/800) | 23,6% (35/148) |
| DaisyRose-27B | 33,3% (4/12) | 75,0% | 87,2% (143/164) | 78,6% (297/378) | 66,9% (535/800) | 81,9% (655/800) | 19,6% (29/148) |
| Qwen3.8-27B | 50,0% (6/12) | 91,7% | 87,8% (144/164) | 77,5% (293/378) | 70,2% (562/800) | 83,5% (668/800) | 18,9% (28/148) |
| Qwen4-35B-A3B (ref. 35,2 GB) | 83,3% (10/12) | 100,0% | 89,0% (146/164) | 77,5% (293/378) | 89,4% (715/800) | 90,8% (726/800) | 23,0% (34/148) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador sobre un modelo de 27B, los requisitos son los del modelo base. La model card indica pesos GGUF Q4_K_M orientados a un objetivo de 32 GB de RAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; el objetivo declarado es 32 GB de RAM con GGUF, lo que sugiere despliegue en CPU/GPU mixto en estaciones de trabajo.
- Opciones de despliegue: Ollama y llama.cpp mediante los pesos GGUF del repositorio yuu1ch13/Musasabi-27B-GGUF; los adaptadores safetensors requieren PEFT sobre el modelo base (vLLM, TGI u otros no confirmados).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Momonga Holdout | HumanEval+ | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Musasabi-27B | 27B (base) | no disponible | 58,3% | 89,0% | Apache-2.0 | Adaptadores PEFT + GGUF |
| DaisyRose-27B | 27B | no disponible | 33,3% | 87,2% | no disponible | GGUF Q4_K_M |
| Qwen3.8-27B | 27B | no disponible | 50,0% | 87,8% | no disponible | GGUF UD-Q4_K_M |
| Qwen4-35B-A3B | 35B (A3B) | no disponible | 83,3% | 89,0% | no disponible | GGUF UD-Q4_K_M (2 partes) |

## Limitaciones y advertencias

- Al ser un adaptador PEFT, no es autonomo: requiere descargar y cargar Qwen/Qwen3.8-27B, lo que anade complejidad de despliegue frente a pesos completos.
- Los benchmarks de la model card se realizaron con cuantizacion Q4_K_M; el rendimiento en otras cuantizaciones o en precision completa puede diferir.
- El conjunto Momonga Holdout es pequeno (12 tareas), por lo que sus porcentajes tienen alta varianza y deben interpretarse con cautela.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos; se heredan los del modelo base, no documentados aqui.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- No se documentan capacidades de tool calling, agentes multi-paso fuera del contexto de codigo ni modos especiales (thinking, vision, audio).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuu1ch13/Musasabi-27B
- Pesos GGUF: https://huggingface.co/yuu1ch13/Musasabi-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Proyecto MomongaCode: https://github.com/yuuichieguchi/MomongaCode
