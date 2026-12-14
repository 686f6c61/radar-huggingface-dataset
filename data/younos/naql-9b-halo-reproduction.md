# younos/Naql-9B-Halo-Reproduction

## Resumen

Naql-9B-Halo-Reproduction es un adaptador LoRA de rango 64 desarrollado por younos (Machine Wisdom AI) para el modelo base Qwen/Qwen3.5-9B. Se trata de un checkpoint experimental de investigacion (checkpoint 30) entrenado con GRPO para una tarea muy especifica: interpretar discurso de Khutbah en arabe en tiempo real y emitir comentario en ingles o invocar una herramienta de consulta. El adaptador forma parte del track de post-entrenamiento ft-hf de la competicion White Circle Halo.

El modelo no es un LLM autonomo, sino un adaptador PEFT que modifica el comportamiento del base Qwen3.5-9B para una politica de sesion incremental con herramientas. La relevancia es acotada: sirve para reproducir un experimento de investigacion concreto sobre emision de comentario en streaming, no para despliegue general. La licencia es explicitamente de solo reproduccion para investigacion, sin permiso para uso comercial ni produccion.

El tamano del repo es de 0,0 GB (adaptador LoRA de rango 64), los idiomas declarados son arabe e ingles, y el entrenamiento se realizo con 30 actualizaciones sobre 240 ventanas distintas con cuatro rollouts cada una, en dos GPU H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B |
| Parametros totales | no disponible (adaptador LoRA rango 64; base 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuracion de servicio reportada) |
| Tipos de cuantizacion | no disponible (servido en BF16 segun la model card) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | research-reproduction-only |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 que se carga sobre Qwen/Qwen3.5-9B en la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. El entrenamiento utilizo Halo GRPO sobre dos GPU H200, con 30 actualizaciones partiendo de 240 ventanas distintas y cuatro rollouts por ventana. El objetivo es una politica de sesion incremental: el modelo consume actualizaciones de ASR en arabe, espera contexto (WAIT), emite comentario en ingles o invoca una herramienta de consulta (lookup).

La configuracion de servicio reportada usa vLLM 0.32.0 en BF16, contexto de 16.384 tokens, limite de turno de 1.024 tokens, thinking deshabilitado y decodificacion greedy. Se empleo una sesion incremental WAIT con prompt de ingles fluido y herramientas de emision de comentario y consulta de citas. Las semillas usadas fueron 20261208, 20261209 y 20261210 con hasta 48 pasajes concurrentes. El SHA-256 del peso del checkpoint 30 es `be6c972f7d60eb62bf768d6b0da0074c1cca7e1c83400f7a700fc3d0c67bbc4e`. Cabe senalar que una sesion de chat generica no reproduce el test de politica de streaming.

## Capacidades

- Generacion de comentario en ingles a partir de discurso en arabe en una sesion incremental de streaming.
- Politica de espera (WAIT) para acumular contexto antes de emitir.
- Invocacion de herramienta de consulta (citation lookup tool).
- Emision de comentario con herramientas de soporte en el arnes de sesion.
- Capacidades multilingues limitadas a arabe e ingles.
- Thinking deshabilitado en la configuracion de servicio reportada.
- No se declaran capacidades de vision, audio ni codigo en la informacion disponible.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar el adaptador sobre el base fijado y ejecutar el arnes de sesion incremental con las semillas documentadas para replicar los resultados reportados.
- Estudio de politicas de streaming en traduccion: analizar como un modelo decide esperar contexto frente a emitir comentario en un flujo de ASR en arabe.
- Evaluacion de GRPO en tareas de emision condicionada: usar el checkpoint como referencia para comparar tecnicas de post-entrenamiento con refuerzo en tareas de generacion en streaming.
- Investigacion sobre invocacion de herramientas en traduccion: examinar el comportamiento del adaptador al llamar a la herramienta de consulta de citas dentro de una sesion incremental.
- Analisis de seguridad en emision automatica: estudiar los eventos de visualizacion insegura reportados (48,33 por ejecucion frente a 14 del base) para disenar mecanismos de verificacion externa.
- Docencia y divulgacion: ilustrar el flujo de un sistema de interpretacion en vivo con verificacion de citas separada de los pesos.

## Benchmarks y rendimiento

| Metrica | Naql-9B-Halo (checkpoint 30) | Qwen3.5-9B base |
|---|---|---|
| Pasajes de comentario con algo de ingles (375 pasajes, 3 replays greedy) | 97,6% | 7,4% |
| Eventos de visualizacion insegura por ejecucion (419 pasajes) | 48,33 | 14 |
| Ocurrencias de Coran verificadas por el modelo (47 anotadas) | 0 de 47 de media | no disponible |

Nota: la propia model card advierte que la metrica del 97,6% solo mide la disposicion a emitir, y que una leyenda incompleta o incorrecta tambien cuenta. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador LoRA es ligero, pero requiere cargar el base Qwen3.5-9B en BF16 (aproximadamente 18 GB solo para pesos del base, estimacion orientativa no confirmada en la informacion).
- GPU recomendadas segun la model card: H200 (configuracion de servicio reportada en dos H200 para entrenamiento y una H200 para servicio).
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el base de 9B en BF16 probablemente no cabe en GPU de consumo de gama alta sin cuantizacion, pero no se documenta.
- Opciones de despliegue: vLLM 0.32.0 (version reportada), con PEFT para cargar el adaptador LoRA sobre el base fijado.
- Latencia y throughput: no disponibles; se reporta hasta 48 pasajes concurrentes en la configuracion de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Naql-9B-Halo-Reproduction | LoRA rango 64 sobre base 9B | 16.384 tokens (servicio) | research-reproduction-only | Hugging Face (adaptador) |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible | Hugging Face |
| Alternativas de traduccion arabe-ingles | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de traduccion en la informacion proporcionada. La comparativa con alternativas de la misma categoria no esta disponible.

## Limitaciones y advertencias

- Licencia research-reproduction-only: sin permiso para redistribucion, despliegue en produccion, uso comercial ni otros usos. Solo permite descargar y ejecutar el adaptador y la configuracion para reproducir los experimentos reportados.
- El adaptador no incluye el indice de citas ni las etiquetas de evaluacion; reproducir el benchmark completo requiere las entradas completas y el arnes de sesion.
- Cero de 47 ocurrencias anotadas del Coran fueron verificadas por el modelo entrenado de media: no es fiable para certificar citas ni para proporcionar traducciones autoritativas.
- Elevado riesgo de visualizacion insegura: 48,33 eventos por ejecucion frente a 14 del base, segun la comprobacion sobre 419 pasajes.
- La metrica de emision (97,6%) no garantiza correccion: una leyenda incompleta o erronea tambien cuenta.
- Capacidades generales y experiencia de oyente en vivo no han sido probadas segun la model card.
- Una sesion de chat generica no reproduce el test de politica de streaming; se requiere el arnes de sesion incremental con el prompt y las herramientas descritos.
- Idiomas limitados a arabe e ingles; no se declaran otros.
- Riesgo de alucinacion inherente a la generacion de comentario y a la invocacion de herramientas; la verificacion de citas debe hacerse en la aplicacion circundante, no en los pesos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/younos/Naql-9B-Halo-Reproduction
- Nota de investigacion: https://machine-wisdom.ai/naql-llm/halo-2026/
- Dataset y alcance: https://huggingface.co/datasets/younos/Naql-Halo-Dataset
- Licencia: https://huggingface.co/younos/Naql-9B-Halo-Reproduction/blob/main/LICENSE.txt
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
