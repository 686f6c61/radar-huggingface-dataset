# yaoyinZhang/OSCP-Qwen2.5-7B-Instruct-ALFWorld

## Resumen

OSCP-Qwen2.5-7B-Instruct-ALFWorld es un checkpoint de política para agentes de lenguaje desarrollado por Yaoyin Zhang y colaboradores (StepFun, Fudan University y University of Hong Kong). Se obtiene aplicando aprendizaje por refuerzo con GRPO combinado con OSCP (Ordered State-Change Prediction) sobre el modelo base Qwen2.5-7B-Instruct, entrenado durante 155 iteraciones de RL específicamente en el entorno ALFWorld de tareas domésticas interactivas.

El problema que aborda es el de alinear un modelo de lenguaje como política de agente en entornos con estados estructurados, sin necesidad de un modelo del mundo separado ni de consultas auxiliares en tiempo de inferencia. OSCP reutiliza trayectorias exitosas recogidas durante el propio RL, extrae los cambios de estado relevantes desde el entorno y entrena al modelo compartido para predecirlos de forma ordenada mediante una pérdida auxiliar de entropía cruzada sobre tokens objetivo (coeficiente 0,01, presupuesto de 128 muestras por actualización). En inferencia, la política genera acciones directamente a partir de las observaciones.

Es relevante porque demuestra una mejora medible en generalización fuera de distribución sobre ALFWorld: el checkpoint publicado alcanza un 89,55 % de éxito en 134 tareas no vistas (120/134), frente al 84,6 % de media con desviación de 4,4 puntos porcentuales reportado en el paper con tres semillas. El modelo tiene 7.615.616.512 parámetros, arquitectura transformer densa derivada de Qwen2.5 y una ventana de contexto de 32.768 tokens heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (`max_position_embeddings`); evaluacion ALFWorld con prompt maximo de 2.048 y respuesta maxima de 512 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors; el autor verifica carga en bfloat16) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso de aproximadamente 7,6 mil millones de parametros, y se especializa mediante RL con GRPO sobre el entorno ALFWorld. El entrenamiento se ejecuta durante 155 actualizaciones en 8 GPUs, con la configuracion `oscp.targets=oscp_trace`, `oscp.coef=0.01` y `oscp.max_samples_per_update=128`. La innovacion central, OSCP, consiste en reutilizar trayectorias online exitosas del propio proceso de RL, extraer de los estados estructurados del entorno los cambios de estado relevantes para la tarea y anadir una perdida auxiliar de entropia cruzada sobre tokens objetivo que entrena al modelo compartido a predecir esos cambios ordenados hasta la finalizacion de la tarea.

La clave practica es que esta senal auxiliar solo se usa durante el entrenamiento: en inferencia la politica genera acciones directamente desde las observaciones, sin consulta auxiliar de prediccion de estado ni modelo del mundo separado. El checkpoint publicado corresponde a la mejor semilla de entrenamiento (`seed=0`, paso 155), seleccionada por tasa de exito en tareas no vistas de ALFWorld entre tres ejecuciones independientes. La configuracion de decodificacion del paper usa vLLM con `do_sample=True`, `temperature=0.4`, `top_p=1.0` y `top_k` desactivado, con un maximo de 50 pasos por episodio y `history_length=2`.

## Capacidades

- Generacion de acciones de agente en texto para tareas interactivas de ALFWorld (navegacion, manipulacion de objetos, tareas de cocina y limpieza).
- Razonamiento multi-paso dentro de episodios de hasta 50 pasos con historial de observaciones.
- Prediccion implicita de cambios de estado derivada del entrenamiento OSCP, sin consulta auxiliar en inferencia.
- Seguimiento de instrucciones de tarea en formato de prompt especifico de ALFWorld.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-7B-Instruct.
- No soporta vision, audio ni tool calling especifico; es una politica de agente de un solo entorno.

## Casos de uso

- Investigacion en RL para agentes de lenguaje: sirve como referencia reproducible para comparar GRPO con y sin la senal auxiliar OSCP en entornos con estados estructurados, usando el script de evaluacion publicado.
- Benchmarking de generalizacion OOD: el checkpoint permite medir la tasa de exito en las 134 tareas no vistas de ALFWorld con un protocolo fijo y comparable entre metodos.
- Desarrollo de politicas para entornos tipo ALFWorld: util como inicializacion o linea base al entrenar agentes en tareas domesticas simuladas con observaciones textuales.
- Estudio de senales auxiliares en RL: permite analizar como la prediccion de cambios de estado influye en la estabilidad y el rendimiento del entrenamiento con GRPO.
- Evaluacion de decodificacion en agentes: al requerir configuracion especifica de muestreo (temperatura 0,4, top-p 1,0), es util para estudiar la sensibilidad del rendimiento a los parametros de generacion.
- Reproduccion de resultados academicos: con el codigo del repositorio OSCP se puede replicar el entrenamiento en 8 GPUs y verificar las cifras publicadas.
- No es adecuado como asistente conversacional general ni para tareas fuera de ALFWorld, segun advierte el propio autor.

## Benchmarks y rendimiento

| Benchmark | Checkpoint publicado (seed=0, paso 155) | Media del paper (3 semillas, GRPO + OSCP) | Protocolo |
|---|---|---|---|
| ALFWorld Unseen (OOD) | 89,55 % (120/134) | 84,6 % (desviacion 4,4 pp) | 134 tareas no vistas (`eval_out_of_distribution`), maximo 50 pasos por episodio |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15 GB en bfloat16, segun verifica el autor.
- GPU recomendadas: cualquier GPU con capacidad bfloat16 y al menos 16 GB de VRAM; el autor cita compatibilidad con `torch>=2.8`, `transformers==4.57.3` y `accelerate`.
- Cabe en GPU de consumo: si, en modelos como RTX 4090 (24 GB) o RTX 4080 (16 GB) en bfloat16; con cuantizacion a 8 o 4 bits cabria en GPUs de menor VRAM, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: transformers con `device_map="auto"`; vLLM para la evaluacion formal del paper; text-generation-inference aparece como tag del repositorio; el autor no menciona llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento se ejecuta en 8 GPUs durante 155 actualizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld Unseen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSCP-Qwen2.5-7B-Instruct-ALFWorld | 7,6 B | 32.768 | 89,55 % (checkpoint) / 84,6 % (media 3 semillas) | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| OSCP-Qwen2.5-7B-Instruct-WebShop | 7,6 B | 32.768 | No disponible (entorno WebShop, no ALFWorld) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en ALFWorld: es una politica de agente de texto para tareas domesticas interactivas, no un asistente conversacional general ni multimodal.
- Entrenado solo en ingles; no se reporta soporte multilingue.
- El `generation_config.json` incluido conserva los valores por defecto del modelo base (temperatura 0,7, top-p 0,8, top-k 20), distintos de los usados en la evaluacion formal (temperatura 0,4, top-p 1,0, top-k desactivado); usarlo tal cual no reproduce las cifras publicadas.
- El checkpoint corresponde a una sola semilla seleccionada por rendimiento; la media del paper con tres semillas es inferior (84,6 %) y presenta una desviacion de 4,4 puntos porcentuales, lo que indica variabilidad entre ejecuciones.
- Riesgo de alucinacion y de acciones invalidas fuera del espacio de acciones de ALFWorld; no se documentan sesgos especificos.
- Licencia Apache 2.0 permite uso comercial, pero el alcance practico del modelo esta limitado al entorno para el que fue entrenado.
- No se publican pesos cuantizados ni datos de latencia o throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yaoyinZhang/OSCP-Qwen2.5-7B-Instruct-ALFWorld
- Paper (arXiv:2612.13675): https://arxiv.org/abs/2612.13675
- Pagina del proyecto: https://zyy182.github.io/OSCP/
- Codigo en GitHub: https://github.com/zyy182/OSCP
- Checkpoint complementario WebShop: https://huggingface.co/yaoyinZhang/OSCP-Qwen2.5-7B-Instruct-WebShop
- Script de entrenamiento: https://github.com/zyy182/OSCP/blob/main/examples/oscp/run_alfworld_oscp.sh
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
