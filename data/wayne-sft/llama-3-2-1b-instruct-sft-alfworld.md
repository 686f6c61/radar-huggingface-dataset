# wayne-SFT/Llama-3.2-1B-Instruct-SFT-ALFWorld

## Resumen

Llama-3.2-1B-Instruct-SFT-ALFWorld es un checkpoint de ajuste fino supervisado (SFT) sobre el modelo base meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario wayne-SFT. No es un modelo final orientado a produccion, sino un punto de partida deliberadamente temprano para experimentos de aprendizaje por refuerzo (RL) en el entorno ALFWorld, un banco de pruebas de agentes embodied que requiere navegar por habitaciones y manipular objetos mediante comandos de texto.

El modelo se entrena mediante clonacion de conducta sobre pares (prompt, respuesta) del dataset `alf_sft_hc_n200` (3254 filas), durante 40 pasos de optimizador de un calendario de 50 (0,80 epocas). La decision de detenerlo antes de tiempo es intencionada: el objetivo es arrancar el RL desde una politica con una tasa de exito moderada, fijada de antemano en la banda del 20-30%, en lugar de desde una politica saturada. Su tasa de exito en validacion es del 21,93% (media de tres semillas de muestreo), dentro de esa banda.

Con 1.235.814.400 parametros y licencia llama3.2, es relevante para investigadores que replican estudios de RL sobre agentes con modelos pequenos y desplegables en una sola GPU, y como referencia de calibracion de checkpoints intermedios de SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (longitud maxima de secuencia en entrenamiento: 1280 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en F32; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (147 tensores en F32, tal como los guardo el entrenador) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, heredado del checkpoint meta-llama/Llama-3.2-1B-Instruct (revision `9213176726f574b556790deb65791e0c5aa438b6`). El ajuste fino es de parametros completos (full-parameter SFT), es decir, comportamiento de clonacion sobre pares (prompt, respuesta), realizado con el `fsdp_sft_trainer` de verl (commit `20bd331`, fsdp2). El dataset de entrenamiento es `alf_sft_hc_n200`, con 3254 filas de ALFWorld.

El calendario de entrenamiento comprende 1 epoca de 50 pasos de optimizador con batch global de 64 filas (1 GPU, micro-batch de 4), longitud maxima de secuencia de 1280 tokens, optimizador AdamW con learning rate pico de 1e-05, betas [0,9; 0,95], weight decay de 0,01, gradient clipping de 1 y calendario coseno con warm-up lineal del 10% (5 pasos). La semilla de entrenamiento es la 1. Este checkpoint corresponde al paso 40 de 50; el run guardaba cada 5 pasos y se detuvo tras el paso 50 con la salida temprana del propio entrenador, sin acortar el calendario de learning rate, de modo que todas las actualizaciones hasta el paso 40 son las del run completo. La plantilla de chat fija la fecha "Today Date" al 26 de julio de 2024 (en lugar de `strftime_now`).

## Capacidades

- Generacion de texto conversacional y razonamiento de tipo instruct, heredado del modelo base Llama-3.2-1B-Instruct.
- Ejecucion de episodios de agente multi-turno en ALFWorld: interpretacion de observaciones textuales del entorno y emision de comandos de accion (ir a, coger, examinar, usar, etc.).
- Razonamiento paso a paso dentro de episodios de hasta 50 acciones.
- Formato de chat instruct compatible con el tokenizador y la plantilla de Llama 3.2.
- Capacidad de actuar como politica inicial para RL (por ejemplo, PPO o GRPO) en entornos textuales.
- Soporte de tool calling / function calling: no documentado especificamente en la informacion proporcionada (el modelo base lo soporta de forma generica, pero este checkpoint no lo declara).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking explicito, vision o audio: no disponibles.

## Casos de uso

- Investigacion en RL para agentes: este checkpoint sirve como politica inicial de un pipeline de RL en ALFWorld, con una tasa de exito base del 21,93% que permite observar curvas de mejora sin partir de una politica saturada ni de una aleatoria.
- Replicacion de estudios de SFT temprano: util para comparar el efecto de detener el ajuste fino en distintos pasos (el estudio documenta la tasa de exito de los pasos 5, 10, 15, 20, 25, 30, 31, 32, 33, 34, 35 y 40) y validar la seleccion de checkpoints por banda de rendimiento.
- Calibracion de evaluaciones de agentes: permite probar arneses de evaluacion multi-turno (hasta 50 acciones, muestreo con temperatura 0,4 y top-p 1) sobre un modelo de 1B en una sola GPU.
- Educacion y demostraciones: ejemplo didactico de clonacion de conducta sobre un entorno textual con un modelo pequeno y pesos en F32 listos para inspeccion.
- Baseline en comparativas de agentes: referencia de 1B frente a los checkpoints de 3B, 8B y Phi-4-mini del mismo estudio sobre ALFWorld.
- Pruebas de infraestructura de inferencia: al ser un modelo de 1,2B en safetensors, es adecuado para validar despliegues con transformers, vLLM o TGI antes de escalar a modelos mayores.
- Analisis de robustez de politicas: estudio de la varianza entre semillas de muestreo (24,04%, 19,25% y 22,49% para las semillas 0, 1 y 2) en entornos con recompensa dispersa.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a la tasa de exito en validacion de ALFWorld (`valid_seen`, 140 juegos, y `valid_unseen`, 134 juegos; 274 items por semilla; episodios de hasta 50 acciones; muestreo con temperatura 0,4, top-p 1 y sin top-k).

| Semilla de muestreo | Exitos | Tasa de exito |
|---|---:|---:|
| 0 | 37/140 + 29/134 | 24,04% |
| 1 | 33/140 + 20/134 | 19,25% |
| 2 | 40/140 + 22/134 | 22,49% |
| Media | | 21,93% |

Evolucion por pasos de optimizador (semilla 0):

| Paso | Tasa de exito (semilla 0) | Media de semillas 0, 1, 2 |
|---:|---:|---:|
| 5 | 1,10% | |
| 10 | 2,14% | |
| 15 | 1,79% | |
| 20 | 0,00% | |
| 25 | 21,72% | |
| 30 | 8,33% | |
| 31 | 8,29% | |
| 32 | 10,16% | |
| 33 | 17,84% | |
| 34 | 30,62% | |
| 35 | 33,54% | |
| 40 (este checkpoint) | 24,04% | 21,93% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en F32 ocupan aproximadamente 4,9 GB (1,235 mil millones de parametros x 4 bytes); en BF16 unos 2,5 GB; en cuantizacion de 8 bits unos 1,3 GB y en 4 bits unos 0,7 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 con contexto moderado; una RTX 4090, A100 o H100 permiten ademas servir el modelo con vLLM y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, incluso en F32 con contexto limitado.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`); vLLM se uso en la evaluacion del autor. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa con los otros puntos de partida SFT del mismo estudio sobre ALFWorld:

| Modelo | Parametros | Pasos SFT | Epocas | Exito en validacion (media de 3 semillas) | Licencia |
|---|---|---:|---:|---:|---|
| Llama-3.2-1B-Instruct (este checkpoint) | 1,2B | 40 | 0,80 | 21,93% | llama3.2 |
| Llama-3.2-3B-Instruct-SFT-ALFWorld | 3B (aprox.) | 18 | 0,36 | 13,71% | llama3.2 |
| Phi-4-mini-instruct-SFT-ALFWorld | no disponible | 20 | 0,40 | 18,51% | no disponible |
| Llama-3.1-8B-Instruct-SFT-ALFWorld | 8B (aprox.) | 15 | 0,30 | 21,19% | llama3.2 |

En el entorno WebShop del mismo estudio se publican tambien Llama-3.2-3B-Instruct-SFT-WebShop (25 pasos, 0,17 epocas, 27,17%) y Phi-4-mini-instruct-SFT-WebShop (30 pasos, 0,20 epocas, 28,87%), aunque no son directamente comparables por corresponder a otra tarea.

## Limitaciones y advertencias

- No es un modelo final: es un checkpoint intermedio de SFT pensado como punto de partida para RL; su tasa de exito del 21,93% es baja en terminos absolutos y no debe usarse como asistente general.
- Entrenado exclusivamente sobre ALFWorld (`alf_sft_hc_n200`): su comportamiento fuera de ese entorno textual no esta caracterizado y probablemente degrade el rendimiento instruct del modelo base.
- Alta varianza entre semillas de muestreo (19,25%-24,04%), lo que implica resultados poco estables en evaluaciones con una sola semilla.
- Riesgo de alucinacion y de comandos invalidos en el entorno, propio de un modelo de 1B con ajuste fino breve.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue fiable.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Llama 3.2 de Meta, que incluyen restricciones y obligaciones de atribucion; conviene revisarla antes de cualquier despliegue en produccion.
- Pesos en F32 sin conversion: mayor huella de disco (repo de 6,0 GB) y de memoria que una version BF16.
- Fecha del sistema fijada al 26 de julio de 2024 en la plantilla de chat, lo que puede afectar a respuestas sensibles a la fecha.
- No se publican datos de sesgos, evaluaciones de seguridad ni resultados en benchmarks estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wayne-SFT/Llama-3.2-1B-Instruct-SFT-ALFWorld
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Checkpoint hermano Llama-3.2-3B-Instruct-SFT-ALFWorld: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-ALFWorld
- Checkpoint hermano Phi-4-mini-instruct-SFT-ALFWorld: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-ALFWorld
- Checkpoint hermano Llama-3.1-8B-Instruct-SFT-ALFWorld: https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-ALFWorld
- Checkpoint hermano Llama-3.2-3B-Instruct-SFT-WebShop: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-WebShop
- Checkpoint hermano Phi-4-mini-instruct-SFT-WebShop: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-WebShop
- Repositorio verl (entrenador fsdp_sft_trainer): no disponible en la informacion proporcionada
- Paper o blog del estudio: no disponible en la informacion proporcionada
