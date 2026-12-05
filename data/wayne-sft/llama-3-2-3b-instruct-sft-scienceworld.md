# wayne-SFT/Llama-3.2-3B-Instruct-SFT-ScienceWorld

## Resumen

Llama-3.2-3B-Instruct-SFT-ScienceWorld es un checkpoint de ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el autor wayne-SFT como punto de partida para experimentos de aprendizaje por refuerzo (RL) en el entorno ScienceWorld. No se trata de un modelo SFT completamente entrenado, sino de una parada temprana deliberada: el entrenamiento se detuvo en el paso 105 de un total de 489 pasos previstos, con el objetivo de obtener una politica con una tasa de exito de validacion moderada (20-30%) en lugar de una saturada.

El modelo resuelve una necesidad concreta de investigacion: proporcionar un punto de inicio controlado para RL, donde la politica inicial no sea ni demasiado debil ni demasiado fuerte, de modo que las mejoras atribuibles al RL sean medibles. La tasa de exito de validacion reportada es del 25,06% (semilla de muestreo 0) sobre el split dev de ScienceWorld, dentro de la banda objetivo fijada de antemano.

Arquitectonicamente es un transformer decoder-only de 3.212.749.824 parametros (3,2B), heredado del modelo base de Meta, con contexto nativo de 128K tokens (segun la ficha de Llama 3.2), aunque el entrenamiento SFT se realizo con una longitud maxima de secuencia de 1792 tokens. Su relevancia es acotada: es una pieza de infraestructura de investigacion en agentes, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens en el modelo base; entrenamiento SFT con maximo de 1792 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en F32) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (255 tensores, F32, tal como los guardo el entrenador) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct (revision 0cb88a4f764b7a12671c53f0838cd831a0843b95), un transformer decoder-only con atencion causal estandar y GQA (Grouped-Query Attention), sin innovaciones arquitectonicas propias. El ajuste fino fue de parametros completos (full-parameter SFT, comportamiento clonado) sobre pares (prompt, respuesta) del dataset sw_sft_v3_hash2, compuesto por 10.457 filas de entrenamiento de ScienceWorld. Se uso el entrenador fsdp_sft_trainer de verl (commit 20bd331, fsdp2) sobre 1 GPU con micro-batch de 4 y batch global de 64 filas por paso.

El schedule previsto era de 3 epocas (489 pasos de optimizador), con AdamW (lr pico 1e-05, betas [0,9, 0,95], weight decay 0,01, gradient clipping 1) y schedule cosine con warm-up lineal del 10% (48 pasos). El checkpoint publicado corresponde al paso 105 (0,64 epocas), seleccionado mediante una regla fijada antes de ver resultados: tomar el primer checkpoint cuya tasa de exito alcanzase el 25% o el anterior, siempre que quedase en la banda 20-30% y cerca del 25%. No hubo RLHF ni DPO; es exclusivamente behavior cloning sobre trayectorias del entorno. La plantilla de chat fija la fecha "Today Date" a 26 de julio de 2024.

## Capacidades

- Generacion de texto conversacional multi-turno en el dominio de agentes sobre ScienceWorld (manipulacion de objetos, experimentos cientificos, razonamiento secuencial).
- Ejecucion de episodios de agente de hasta 200 acciones por episodio, con observaciones y comandos en formato textual.
- Razonamiento de sentido comun y planificacion a corto plazo dentro de entornos simulados.
- Capacidad base de instrucciones y chat heredada de Llama-3.2-3B-Instruct (no evaluada especificamente en esta ficha).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible.
- Capacidades de vision o audio: no disponibles (modelo solo texto).
- Capacidades multilingues: no disponibles; el entrenamiento SFT se realizo sobre datos de ScienceWorld en ingles.

## Casos de uso

- Punto de partida para experimentos de RL en agentes: el modelo sirve como politica inicial con tasa de exito del 25,06% en ScienceWorld, lo que permite medir la mejora atribuible al algoritmo de RL sin partir de una politica saturada ni degenerada.
- Reproduccion de estudios de behavior cloning: al estar documentados el dataset, el schedule, el optimizador y la semilla, se puede replicar el entrenamiento SFT y comparar checkpoints intermedios.
- Investigacion en seleccion de checkpoints: el modelo ilustra una metodologia de parada temprana basada en bandas de rendimiento fijadas a priori, util para disenar protocolos de evaluacion.
- Benchmark de agentes en entornos simulados: sirve como linea base SFT frente a la que comparar variantes con RL, otros modelos base (Phi-4-mini, Llama-3.1-8B) o tecnicas de prompting.
- Estudio de estabilidad del entrenamiento: la tabla de tasas de exito por paso (de 4,01% en el paso 55 a 36,30% en el 180) permite analizar la varianza del rendimiento durante el SFT.
- Docencia y formacion en RL para agentes: por su tamano (3,2B) y su entrenamiento documentado, es adecuado para laboratorios donde se ensenen tecnicas de SFT y RL sin requerir grandes recursos de computo.

## Benchmarks y rendimiento

Los unicos datos publicados son las tasas de exito de validacion sobre el split dev de ScienceWorld (1796 variaciones, episodios de hasta 200 acciones, muestreo vLLM con temperatura 0,4, top-p 1, sin top-k).

| Checkpoint (paso) | Tasa de exito (semilla 0) |
|---|---:|
| 50 | 10,24% |
| 55 | 4,01% |
| 100 | 18,93% |
| 105 (este checkpoint) | 25,06% |
| 110 | 18,71% |
| 115 | 13,36% |
| 120 | 19,93% |
| 125 | 33,57% |
| 130 | 31,96% |
| 135 | 30,01% |
| 140 | 23,44% |
| 160 | 25,50% |
| 163 | 17,26% |
| 165 | 18,15% |
| 170 | 29,57% |
| 175 | 29,45% |
| 180 | 36,30% |
| 185 | 35,91% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F32: aproximadamente 12,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere una GPU de 24 GB o superior para secuencias largas.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB; en 4 bits: aproximadamente 2-2,5 GB (estimaciones teoricas, no verificadas en la informacion proporcionada).
- GPU recomendadas: A100, H100 o L40S para entrenamiento e inferencia a escala; RTX 4090 (24 GB) suficiente para inferencia en F32 con secuencias moderadas.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 o GPUs con 16-24 GB, especialmente con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM (usado en la evaluacion del autor), llama.cpp y Ollama si se generan pesos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ScienceWorld (validacion) | Licencia |
|---|---|---:|---|---|
| Llama-3.2-3B-Instruct-SFT-ScienceWorld (este) | 3,2B | 128K (entrenado a 1792) | 25,06% (seed 0) | llama3.2 |
| Llama-3.2-3B-Instruct-SFT-ALFWorld | 3,2B | 128K | 13,71% (media 3 semillas, en ALFWorld) | llama3.2 |
| Phi-4-mini-instruct-SFT-ALFWorld | no disponible | no disponible | 18,51% (media 3 semillas, en ALFWorld) | no disponible |
| Llama-3.1-8B-Instruct-SFT-ALFWorld | 8B | 128K | 21,19% (media 3 semillas, en ALFWorld) | llama3.1 |

La comparacion directa en ScienceWorld solo es posible con el modelo base sin SFT, cuyo rendimiento no se reporta en la informacion disponible. Los demas checkpoints de la tabla pertenecen a otros entornos (ALFWorld, WebShop) y no son directamente comparables.

## Limitaciones y advertencias

- Checkpoint deliberadamente incompleto: es el paso 105 de 489, con 0,64 epocas de entrenamiento; no debe usarse como modelo SFT final ni como modelo de proposito general.
- Tasa de exito de validacion confirmada solo con la semilla 0 (25,06%); las semillas de confirmacion 1 y 2 estan pendientes, por lo que la cifra es provisional.
- Alta varianza entre checkpoints: la tasa de exito oscila entre 4,01% y 36,30% en pasos cercanos, lo que indica inestabilidad del entrenamiento y riesgo de seleccion optimista del checkpoint.
- Dominio muy restringido: entrenado exclusivamente sobre ScienceWorld en ingles; el rendimiento fuera de ese entorno no esta caracterizado.
- Riesgo de alucinacion en comandos y acciones del agente: al ser behavior cloning sobre trayectorias, puede generar acciones invalidas o no fundamentadas en la observacion.
- Sesgos: no documentados en la informacion proporcionada; hereda los del modelo base Llama-3.2-3B-Instruct, no evaluados aqui.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); revisar los terminos de la Llama 3.2 Community License antes de cualquier despliegue en produccion.
- Pesos en F32 sin conversion: el repositorio ocupa 14,4 GB, lo que encarece el almacenamiento y la carga; para produccion conviene cuantizar o convertir.
- Sin datos de benchmarks estandar ni evaluacion multilingue; no apto para tareas de codigo, matematicas o vision sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-ScienceWorld
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint hermano ALFWorld (Llama-3.2-3B): https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-ALFWorld
- Checkpoint hermano WebShop (Llama-3.2-3B): https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-WebShop
- Checkpoint Phi-4-mini ALFWorld: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-ALFWorld
- Checkpoint Phi-4-mini WebShop: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-WebShop
- Checkpoint Llama-3.1-8B ALFWorld: https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-ALFWorld
- Checkpoint Llama-3.1-8B WebShop: https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-WebShop
