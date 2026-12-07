# TMaxxx/tmax-8b-v1.1

## Resumen

TMax v1.1 8B es un modelo de agente de terminal (terminal agent) desarrollado por TMaxxx, un proyecto de investigacion centrado en el entrenamiento de modelos capaces de operar en entornos de linea de comandos. Se obtiene mediante aprendizaje por refuerzo con DPPO (Direct Preference Policy Optimization, segun la nomenclatura del autor) a partir de allenai/tmax-sft-8b, un checkpoint de ajuste supervisado (SFT) construido sobre Qwen3-8B. El resultado es un modelo de 8.190 millones de parametros disenado especificamente para resolver tareas en una shell Linux mediante interaccion multi-turno con herramientas.

La relevancia del modelo radica en su especializacion: no es un modelo generalista, sino un agente entrenado sobre el conjunto de tareas TMax-13K v1.1 y evaluado con el arnes TB-Lite y Terminal-Bench 2.1. El checkpoint publicado (step 500) alcanza un 17,78 % en TB-Lite y un 6,44 % en Terminal-Bench 2.1, lo que lo situa como una referencia util para investigacion en agentes de terminal y razonamiento de multiples pasos con tool calling.

Arquitectonicamente hereda la estructura transformer densa de Qwen3-8B, con una ventana de contexto de 40.960 tokens y licencia Apache 2.0, lo que permite uso comercial y experimentacion sin restricciones adicionales. Su interes actual reside en la escasez de modelos abiertos especificamente entrenados con RL para tareas de terminal y en la publicacion de checkpoints intermedios que permiten estudiar la dinamica del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors es compatible con cuantizacion estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de allenai/tmax-sft-8b, un checkpoint de ajuste supervisado sobre Qwen3-8B, y se entrena con DPPO (metodo de aprendizaje por refuerzo indicado por el autor) utilizando el conjunto de tareas TMax-13K v1.1. La arquitectura subyacente es un transformer denso de Qwen3-8B, con soporte nativo de tool calling mediante el parser Hermes y una ventana de contexto de 40.960 tokens. No se detalla en la informacion disponible la composicion exacta del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron etapas adicionales de RLHF o DPO mas alla del DPPO descrito.

El proceso de entrenamiento publica checkpoints en los pasos 100, 200, 300, 400 y 500, con seleccion del checkpoint final basada en TB-Lite (no en Terminal-Bench 2.1). El checkpoint principal corresponde al paso 500, que obtiene la puntuacion mas alta de la barrida completada. La evaluacion se realiza con el arnes fijo Vanillux 0.2.3 a traves de Harbor con Sandfleet, tres intentos por tarea sobre 96 tareas de TB-Lite. El repositorio incluye `release_manifest.json` con las revisiones fuente inmutables y los resultados por checkpoint, asi como `campaign_provenance.json` cuando esta disponible.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a tareas de terminal.
- Ejecucion de comandos en shell Linux mediante tool calling (parser Hermes).
- Soporte de function calling y agentes con interaccion multi-turno.
- Razonamiento sobre estado del sistema de archivos, procesos y configuracion de servicios.
- Capacidad de resolver tareas de configuracion (por ejemplo, `configure-git-webserver`, excluida de la evaluacion reportada).
- Capacidades multilingues limitadas: el modelo esta entrenado y declarado unicamente para ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Automatizacion de tareas de administracion de sistemas: el modelo puede recibir una descripcion en lenguaje natural y emitir secuencias de comandos para configurar servicios, gestionar permisos o inspeccionar logs, aprovechando su entrenamiento especifico en entornos de terminal.
- Agente de CI/CD para diagnostico de fallos: integrado en un pipeline, puede interpretar la salida de un build fallido y proponer o ejecutar comandos de reparacion dentro de un contenedor, con contexto de hasta 40.960 tokens para conservar trazas largas.
- Asistente de depuracion interactiva: en sesiones multi-turno, el modelo mantiene el estado de la conversacion y del entorno para reproducir errores, inspeccionar variables y aplicar correcciones paso a paso.
- Generacion de scripts de automatizacion: a partir de una especificacion, produce scripts de shell o comandos encadenados, con soporte de tool calling para validar la sintaxis antes de ejecutar.
- Investigacion en agentes de RL: los checkpoints intermedios (100 a 500) permiten estudiar la evolucion del rendimiento y la estabilidad del entrenamiento con DPPO en tareas de terminal.
- Evaluacion comparativa de agentes: sirve como linea base reproducible en TB-Lite y Terminal-Bench 2.1 para comparar nuevas recetas de RL o de SFT en el mismo dominio.
- Formacion y prototipado de entornos sandbox: al ser Apache 2.0 y caber en una sola GPU, es adecuado para desplegar entornos de practica donde el modelo opera sobre un contenedor aislado.

## Benchmarks y rendimiento

| Checkpoint | TB-Lite (%) ± SE (pp) | Seleccion |
|---|---:|---|
| step 100 | 11,52 ± 1,47 | |
| step 200 | 14,81 ± 1,50 | |
| step 300 | 12,01 ± 1,46 | |
| step 400 | 12,98 ± 1,40 | |
| step 500 | 17,78 ± 1,12 | main |

El checkpoint seleccionado (step 500) obtiene un 6,44 ± 1,00 % en Terminal-Bench 2.1 (88 tareas, tres intentos por tarea, excluyendo `configure-git-webserver`). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 16,4 GB solo para pesos, mas overhead de KV cache; en la practica se recomienda 24 GB o mas para contexto largo.
- Cuantizacion a 8 bits: aproximadamente 8,2 GB de pesos, viable en GPUs de 12-16 GB.
- Cuantizacion a 4 bits: aproximadamente 4,1 GB de pesos, viable en GPUs consumer de 8 GB o mas (RTX 3060, RTX 4060, RTX 3070).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue con contexto completo; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado; RTX 3090/4080 para cuantizacion.
- Despliegue: vLLM 0.32.0 con Python 3.12, PyTorch 2.13.0 y CUDA 13.0 (entorno probado por el autor); tambien compatible con llama.cpp, Ollama y TGI mediante conversion a GGUF.
- Configuracion de referencia: `--tensor-parallel-size 1`, `--max-model-len 40960`, `--enable-auto-tool-choice`, `--tool-call-parser hermes`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TMax v1.1 8B | 8,19 B | 40.960 | Agente de terminal con RL (DPPO) | Apache 2.0 | Hugging Face |
| allenai/tmax-sft-8b | 8 B (Qwen3-8B) | no disponible | Agente de terminal con SFT | no disponible | Hugging Face |
| Qwen3-8B | 8 B | 40.960 (segun model card de TMax) | Modelo generalista | Apache 2.0 | Hugging Face |

La comparacion directa con modelos de proposito general no es equivalente: TMax v1.1 esta especializado en tareas de terminal y su rendimiento en benchmarks generales no se ha publicado. Frente a su predecesor SFT, la contribucion del RL con DPPO se refleja en la mejora de TB-Lite a lo largo de los checkpoints, aunque con fluctuaciones (por ejemplo, el paso 300 baja respecto al 200).

## Limitaciones y advertencias

- Entrenado y declarado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Especializado en tareas de terminal; su utilidad fuera de ese dominio es limitada y no se han publicado evaluaciones generales.
- Riesgo de alucinacion en la generacion de comandos: puede producir instrucciones plausibles pero incorrectas o peligrosas si se ejecutan sin supervision.
- El checkpoint final se selecciona sobre TB-Lite, no sobre Terminal-Bench 2.1; el rendimiento en tareas fuera de la distribucion de TB-Lite puede diferir.
- El rendimiento absoluto es bajo en Terminal-Bench 2.1 (6,44 %), por lo que no es adecuado para produccion sin validacion humana y aislamiento (sandbox) de las ejecuciones.
- Requiere un arnes especifico (Vanillux 0.2.3 con Harbor/Sandfleet) para reproducir los resultados reportados; otros arneses pueden dar cifras distintas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad sobre comandos ejecutados recae en el integrador.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TMaxxx/tmax-8b-v1.1
- Checkpoint step 500: https://huggingface.co/TMaxxx/tmax-8b-v1.1/tree/step-0500
- Checkpoint step 100: https://huggingface.co/TMaxxx/tmax-8b-v1.1/tree/step-0100
- Checkpoint step 200: https://huggingface.co/TMaxxx/tmax-8b-v1.1/tree/step-0200
- Checkpoint step 300: https://huggingface.co/TMaxxx/tmax-8b-v1.1/tree/step-0300
- Checkpoint step 400: https://huggingface.co/TMaxxx/tmax-8b-v1.1/tree/step-0400
- Coleccion TMax v1.1: https://huggingface.co/collections/TMaxxx/tmax-v11
- Dataset TMax-13K v1.1: https://huggingface.co/datasets/TMaxxx/tmax-13k-v1.1
- Modelo base SFT: https://huggingface.co/allenai/tmax-sft-8b
- Codigo: https://github.com/hamishivi/tmax
- Paper: https://arxiv.org/abs/2606.23321
- Blog: https://wai-org.com/blog/tmax/
- Guia de instalacion de vLLM: https://docs.vllm.ai/en/v0.32.0/getting_started/installation/gpu/
