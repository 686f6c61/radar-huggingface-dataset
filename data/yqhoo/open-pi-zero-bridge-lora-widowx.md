# yqhoo/open-pi-zero-bridge-lora-widowx

## Resumen

open-pi-zero-bridge-lora-widowx es un checkpoint de ajuste fino ligero (delta LoRA mas un experto de accion completo) sobre el modelo base allenzren/open-pi-zero, una reimplementacion comunitaria de π0, no los pesos oficiales de Physical Intelligence. Lo publica el usuario yqhoo como entrega final de un proyecto de curso de machine learning, orientado a evaluar en bucle cerrado un modelo de vision-lenguaje-accion (VLA) en SimplerEnv sobre el robot WidowX.

El modelo resuelve tareas de manipulacion robotica de dos brazos concretas: colocar una cuchara sobre una toalla y meter una berenjena en una cesta. No es un modelo independiente ni un modelo de lenguaje general: es un delta de 0,37B parametros entrenados sobre un VLM SigLIP + Gemma con un experto de accion de tipo flow matching.

Su relevancia es metodologica mas que de rendimiento: documenta de forma reproducible un pipeline de fine-tuning de un VLA con datos autogenerados por el propio modelo base, y publica honestamente un resultado negativo (el checkpoint ajustado rinde peor que el base en los estados de test retenidos). Es util como referencia para quien quiera replicar el flujo, no como politica mejorada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en VLM (SigLIP vision tower + Gemma) con experto de accion flow matching; LoRA r=32 sobre el VLM y experto de accion completo |
| Parametros totales | no disponible (el delta entrenado suma 0,370B: 0,055B LoRA + 0,315B experto de accion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use; el codigo open-pi-zero es MIT) |
| Formato de pesos | `.pt` (dict `torch.save` con delta en bf16, paso 2000 y argumentos de entrenamiento) |

## Arquitectura y entrenamiento

El modelo base open-pi-zero es una reimplementacion comunitaria de π0 que combina un VLM (torre de vision SigLIP, proyector y capas Gemma) con un experto de accion que modela la distribucion de acciones mediante flow matching. El delta publicado aplica LoRA de rango 32 (scaling 1.0, sin dropout) sobre la torre de vision, el proyector y las capas Gemma (excepto las partes no usadas de la ultima capa), y entrena completamente el experto de accion (mezcla accion/proprio, encoder/decoder de accion y encoder de proprio). Los tensores de accion y proprio comparten pesos.

El entrenamiento uso 300 trayectorias exitosas generadas por el propio modelo base en SimplerEnv sobre 10 estados iniciales de entrenamiento por tarea (`widowx_spoon_on_towel`, `widowx_put_eggplant_in_basket`), con 15 trayectorias por estado, truncadas en "primera apertura del gripper tras el primer exito + 5 pasos" y etiqueta de gripper binarizada. El split resulto en 280 trayectorias / 10.579 muestras para entrenamiento y 20 / 749 para validacion (por trayectoria). Se entrenaron 2000 pasos con batch 32 (8 x 4 de acumulacion), AdamW8bit, lr 1e-5 con 100 pasos de warmup, bf16, semilla 42, en una RTX 4090 durante unos 65 minutos. La perdida de validacion de flow matching bajo de 0,152 a 0,118. La regla de checkpoint se fijo antes del entrenamiento: ultimo paso (2000).

## Capacidades

- Manipulacion robotica de dos tareas concretas en SimplerEnv con el robot WidowX: colocar cuchara sobre toalla y meter berenjena en cesta.
- Control de brazo y gripper mediante prediccion de chunks de accion (chunk 4 ejecutado completo).
- Percepcion visual y condicionamiento por instruccion de tarea a traves del VLM base.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de proposito general.
- No tiene capacidades multilingues declaradas ni modo thinking.
- No es un modelo de vision, audio o generacion de texto para uso general: es una politica VLA especializada.

## Casos de uso

- Reproducibilidad de un proyecto de curso: cargar el delta con `ft_ckpt.load_with_delta` y ejecutar `evaluate.py --split test --formal --model_name final --model_seeds 0 --delta_path E1B_step2000.pt` para verificar los resultados publicados.
- Estudio de fine-tuning de VLA con datos autogenerados: sirve como ejemplo completo de recoleccion de trayectorias por el propio modelo base y ajuste posterior con LoRA mas experto de accion.
- Analisis de sobreajuste en politica robotica: comparar el rendimiento en estados de test retenidos (14/20 frente a 19/20 del base) para estudiar como el ajuste con pocos estados iniciales degrada la generalizacion.
- Referencia de configuracion de evaluacion: usar los parametros `time_max_period=10000`, `action_expert_rope_theta=10000`, bf16 y chunk 4 como plantilla para evaluar otros deltas en SimplerEnv.
- Docencia en robotica de manipulacion: montar un laboratorio practico donde el alumnado entrene su propio delta sobre open-pi-zero y lo compare con este checkpoint.
- Investigacion sobre error de merge de LoRA en bf16: el repositorio documenta un error de merge por capa de 1,6e-3 a 4,3e-3, del mismo tamano que la actualizacion, lo que justifica mantener LoRA sin fusionar.

## Benchmarks y rendimiento

Resultados en SimplerEnv WidowX Visual Matching (exito = `info["success"]` en el ultimo paso), estados iniciales de test retenidos (10 por tarea, semilla de entorno 0, semilla de modelo 0), procesos separados:

| Modelo | spoon on towel | eggplant in basket | Total |
|---|---|---|---|
| Base (open-pi-zero) | 10/10 | 9/10 | 19/20 |
| Este checkpoint | 7/10 | 7/10 | 14/20 |

El checkpoint ajustado es peor que el base en los estados retenidos (14/20 frente a 19/20; prueba exacta de Fisher bilateral p = 0,091). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el delta ocupa 1,4 GB y los pesos base se cargan en bf16 junto con el delta sin fusionar.
- GPU recomendadas: el autor entreno en una RTX 4090; no se detallan requisitos minimos de inferencia.
- Cabe en GPU de consumo: si, segun el entrenamiento documentado en una RTX 4090.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el flujo documentado es Python con el codigo de open-pi-zero, SimplerEnv (fork de allenzren) y ManiSkill2_real2sim.
- Latencia y throughput: no disponibles. El entrenamiento de 2000 pasos en una RTX 4090 tardo unos 65 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| open-pi-zero (base) | no disponible | no disponible | 19/20 en SimplerEnv test | MIT (codigo); pesos sujetos a Gemma | Hugging Face (allenzren/open-pi-zero) |
| open-pi-zero-bridge-lora-widowx (este) | delta de 0,370B | no disponible | 14/20 en SimplerEnv test | gemma | Hugging Face (yqhoo) |
| π0 oficial (Physical Intelligence) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint es peor que el modelo base en los estados de test retenidos (14/20 frente a 19/20); se publica por reproducibilidad, no como politica mejorada.
- No es un modelo independiente: requiere el checkpoint base `bridge_beta_step19296_2024-12-26_22-30_42.pt` de allenzren/open-pi-zero y el codigo en commits concretos (open-pi-zero `c3df7fb`, SimplerEnv `59ad9e1`, ManiSkill2_real2sim `91d154b`).
- El delta debe cargarse sin fusionar el LoRA: fusionar `W + B@A` en bf16 elimina la mayor parte de la actualizacion (error de merge por capa de 1,6e-3 a 4,3e-3).
- Entrenado solo con 10 estados iniciales por tarea y 300 trayectorias autogeneradas; riesgo alto de sobreajuste a esos estados y baja generalizacion.
- Solo cubre dos tareas de manipulacion con WidowX en SimplerEnv; no se ha validado en robot real ni en otras tareas.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al ser una politica de accion, el fallo se manifiesta como acciones incorrectas, no como texto.
- Restricciones de licencia: los pesos derivan de PaliGemma y estan sujetos a los Gemma Terms of Use; revisar condiciones para uso comercial.
- Idiomas soportados: no disponibles; el condicionamiento por lenguaje depende del VLM base y no se ha evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/yqhoo/open-pi-zero-bridge-lora-widowx
- Modelo base en Hugging Face: https://huggingface.co/allenzren/open-pi-zero
- Codigo open-pi-zero: https://github.com/allenzren/open-pi-zero
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
