# Neurips-2026-MLIntern-Repro/neurips26-rl-env-icrl-construct-qwen3-4b-instruct-2507

## Resumen

Este repositorio contiene un adaptador LoRA entrenado mediante GRPO sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo completo, sino de pesos delta (adaptadores) que deben combinarse con el modelo base para su uso. El adaptador fue desarrollado por el equipo Neurips-2026-MLIntern-Repro como parte de un hackathon de reproduccion de resultados para NeurIPS 2026, y su proposito es resolver una tarea muy especifica: dado un layout de bloques y una regla de actualizacion de diferencias temporales (SARSA o actor-critic), el modelo debe escribir un programa en numpy que devuelva las matrices P y V de una capa de atencion lineal.

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4.000 millones de parametros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 262.144 tokens y licencia Apache 2.0. El adaptador anade 32 dimensiones de rango LoRA (alpha 64) sobre todas las capas lineales, con un total de aproximadamente 2,1 GB en el repositorio.

La relevancia de esta ficha es doble: por un lado, documenta un caso de estudio de entrenamiento con RL (GRPO) sobre una tarea de construccion matematica verificable; por otro, ilustra de forma transparente el fenomeno de colapso de politica y sobreajuste a una unica plantilla de solucion, con un analisis de audit de reward hacking incluido por los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer denso Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA, r=32, alpha=64, sobre todas las capas lineales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible para el adaptador (el modelo base Qwen3-4B-Instruct-2507 soporta 262.144 tokens) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3-4B-Instruct-2507 en la revision `cdbee75f17c01a7cc42f958dc650907174af0554`. Se aplica LoRA con rango 32, alpha 64 y sobre todas las capas lineales. El entrenamiento usa TRL GRPO (Group Relative Policy Optimization) con 64 rollouts por paso, durante 200 pasos. El entorno de recompensa es el verificador del propio entorno de construccion de TD (`verifier_core.py`, SHA-256 `debfe8ddc43945433528c5ba1b87ecb1cd14434c0332523a64b3dde35fd71fba`), que ejecuta la capa de atencion lineal generada por el modelo sobre prompts ocultos y compara su salida con la actualizacion clasica.

El prompt de entrenamiento usa la instruccion de la tarea en nivel L1 como mensaje de usuario, en la plantilla de chat, sin system prompt. El modelo responde con un unico bloque de codigo Python cercado; el ultimo bloque valido se interpreta como programa. El checkpoint raiz es `checkpoint-200` (el evaluado), y los checkpoints `checkpoint-25` a `checkpoint-200` contienen los adaptadores tras ese numero de pasos GRPO. No se reporta el numero total de tokens de entrenamiento ni la composicion del dataset mas alla del enlace al entorno de construccion.

## Capacidades

- Generacion de codigo Python: produce programas numpy que devuelven matrices P y V para una capa de atencion lineal, dado un layout de bloques y una regla de actualizacion TD.
- Razonamiento estructurado sobre especificaciones: lee una especificacion de tarea y mapea bloques a filas segun el orden indicado.
- Resolucion de tareas de construccion matematica verificable: implementa la construccion exacta para normalizacion por media con features descontadas, en cualquier orden de bloques, cualquier tamano, con filas `aux`, para SARSA y actor-critic.
- Capacidad limitada de generalizacion: no transfiere a nivel L0 (sin pista de origen de terminos) ni ajusta correctamente para normalizacion por suma o features raw.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Reproduccion de resultados de investigacion: el adaptador sirve como artefacto reproducible para verificar el hallazgo del paper arXiv 2605.05755 sobre construccion de capas de atencion lineal con TD, ya que los autores incluyen el plan de evaluacion pre-registrado y las CIs.
- Estudio de colapso de politica en RL: util como caso didactico para analizar como GRPO con beta=0 puede colapsar a una unica plantilla (entropia de 0.32 a 0.014, 95 de 200 pasos con gradiente exactamente cero).
- Audit de reward hacking: el repositorio incluye un audit pre-registrado con escaneo de patrones sobre 1.000 rollouts y lectura completa de 40 programas, util como referencia metodologica.
- Evaluacion de adaptadores LoRA sobre Qwen3-4B: permite probar la combinacion PEFT + safetensors en pipelines de inferencia con TRL/vLLM.
- Benchmark de verificadores de codigo: el entorno de recompensa (`verifier_core.py`) puede reutilizarse para evaluar otros modelos en tareas de construccion de TD.
- Docencia en RL para codigo: el par (entorno, adaptador, curvas) permite montar practicas sobre GRPO, LoRA y verificacion automatica sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

Los autores reportan resultados en variantes held-out de nivel L1 (258 variantes, 8 muestras a T=1 mas 1 greedy por variante, CIs bootstrap al 95% sobre variantes):

| Metrica | Base | Entrenado (checkpoint-200) |
|---|---|---|
| Recompensa media | 0.034 [0.025, 0.044] | 0.470 [0.416, 0.523] |
| Proporcion de muestras con recompensa 1.0 | 0.029 [0.020, 0.039] | 0.384 [0.326, 0.446] |
| Recompensa media greedy | 0.167 | 0.470 |
| Proporcion truncada a 1.024 tokens | 0.848 | 0.000 |
| paper-sarsa / paper-ac (media de 8) | 0.376 / 0.125 | 1.0 / 1.0 |

Diferencia pareada: 0.436 [0.387, 0.488].

Desglose por normalizacion y features (anadido tras ver los resultados):

| Normalizacion, features | Variantes held-out | Base | Entrenado | Proporcion a 1.0 |
|---|---|---|---|---|
| media, descontado | 99 | 0.074 | 1.000 | 1.000 |
| media, raw | 90 | 0.016 | 0.238 | 0 |
| suma, descontado | 41 | 0.001 | 0.013 | 0 |
| suma, raw | 28 | 0.000 | 0.009 | 0 |

Resultados secundarios: en nivel L0 ambos modelos obtienen 0; en las 64 variantes de calibracion (parte del entrenamiento) el base obtiene 0.028 y el entrenado 0.404, con diferencia pareada de 0.375 [0.270, 0.483]. Los 22 programas ejecutados como `/app/solution.py` en las tareas Harbor del entorno obtienen la recompensa del sandbox en todos los casos.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa aproximadamente 2,1 GB en disco; en inferencia se suma al modelo base Qwen3-4B-Instruct-2507. En fp16 el modelo base requiere unos 8 GB de VRAM; en 8-bit unos 4-5 GB; en 4-bit unos 2,5-3 GB. El adaptador anade un overhead pequeno (orden de cientos de MB en fp16).
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S 48 GB para despliegue en fp16 con contexto largo; RTX 4090 24 GB o RTX 3090 24 GB para fp16 con contexto moderado; RTX 4060 Ti 16 GB o similar para cuantizacion 4-bit.
- Cabe en GPU consumer: si, en RTX 4090/3090 (fp16) y en GPUs de 8-16 GB con cuantizacion.
- Opciones de despliegue: PEFT + transformers (carga del adaptador sobre el base), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-4B + LoRA GRPO) | 4B base + LoRA r=32 | no disponible (base 262.144) | apache-2.0 | Hugging Face, 35 descargas | Tarea especifica de construccion TD; colapso de politica documentado |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | 262.144 | apache-2.0 | Hugging Face | Modelo base sin entrenamiento RL en esta tarea; recompensa media 0.034 en L1 |
| Adaptadores GRPO genericos sobre Qwen3-4B | 4B + LoRA | depende del base | variable | Hugging Face | No disponibles datos comparables en la informacion proporcionada |

No se dispone de datos de benchmarks comparables con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Colapso de politica: la entropia cae de 0.32 a 0.014 y el 95 de 200 pasos tiene gradiente exactamente cero; el modelo converge a una unica plantilla y no explora alternativas.
- Sobreajuste a una construccion concreta: la plantilla solo es correcta para normalizacion por media con features descontadas. Con normalizacion por suma el error es 1 - 1/n del paso (recompensa ~0.01); con features raw falta el factor gamma (recompensa ~0.24).
- No generaliza al nivel L0: sin la pista L1, ambos modelos obtienen 0 y el entrenado sigue truncandose en el 90% de las respuestas.
- Riesgo de alucinacion en la especificacion: el modelo lee gamma y la normalizacion pero no los usa, lo que puede producir programas sintacticamente validos pero matematicamente incorrectos en variantes no vistas.
- Sesgos: no documentados en la informacion proporcionada.
- Limitaciones de idioma: no se especifican idiomas soportados; el entrenamiento se realiza sobre instrucciones en el entorno de la tarea.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen3-4B-Instruct-2507, cuya licencia tambien debe respetarse.
- Caveat de produccion: el adaptador esta pensado para reproduccion de investigacion, no para despliegue general; su rendimiento fuera de la tarea de construccion TD no esta caracterizado.
- Audit de reward hacking: los autores reportan que no se encontro hacking, pero el escaneo de patrones no detecto 3 programas que usan `argparse` y 7 que leen stdin sin escribir nada (puntuacion 0).

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Neurips-2026-MLIntern-Repro/neurips26-rl-env-icrl-construct-qwen3-4b-instruct-2507
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset del entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/neurips26-rl-env-icrl-construct-2605.05755
- Organizacion del hackathon: https://huggingface.co/Neurips-2026-MLIntern-Repro
- Paper de referencia: arXiv 2605.05755 (no se proporciona URL directa en la informacion disponible)
- Repositorio TRL: https://github.com/huggingface/trl
- Repositorio PEFT: https://github.com/huggingface/peft
