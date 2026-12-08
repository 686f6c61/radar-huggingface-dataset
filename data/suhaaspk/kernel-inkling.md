# suhaaspk/kernel-inkling

## Resumen

kernel-inkling es un adaptador LoRA de rango 32 publicado por el usuario suhaaspk sobre el modelo base thinkingmachines/Inkling-2-Mini. Su proposito es muy concreto: reescribir un modulo de PyTorch (la fuente de una clase con forward) como un kernel de Triton mas rapido, ejecutando todo el computo dentro de kernels Triton. No es un modelo generalista, sino un especialista entrenado para una tarea de optimizacion de codigo GPU.

El adaptador se entreno con 30 rondas de aprendizaje por refuerzo contra un grader estricto, sobre tareas sinteticas con el formato de KernelBench Level 2. KernelBench se uso unicamente para evaluacion, no para entrenamiento. El resultado reportado por el autor es un salto notable en la tasa de exito: del 26,5 % al 59,8 % en el primer intento, y hasta el 79,0 % tras dos revisiones, medido sobre 100 tareas en una NVIDIA L4.

Es relevante ahora porque ejemplifica una tendencia practica: adaptadores pequenos y baratos que especializan modelos abiertos en tareas de ingenieria muy verticales (en este caso, generacion de kernels Triton) con ganancias medibles frente al modelo base. El repo ocupa 1,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base Inkling-2-Mini) |
| Parametros totales | no disponible (rango LoRA 32; el numero exacto de parametros del adaptador no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no se especifica) |
| Tipos de cuantizacion | no disponible (pesos safetensors del adaptador; el base admite las de su ecosistema) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 acoplado al modelo base thinkingmachines/Inkling-2-Mini mediante la libreria PEFT. No se modifica la arquitectura del transformer subyacente; se anaden matrices de baja dimensionalidad entrenables. El adaptador se exporto desde Tinker (plataforma de entrenamiento), con la ruta `tinker://0739488f-.../sampler_weights/rl1-after-r29`, lo que indica que corresponde a la ronda 29 de un ciclo de RL.

El entrenamiento consistio en 30 rondas de aprendizaje por refuerzo contra un grader estricto, sobre tareas sinteticas con el formato de KernelBench Level 2 (entrada: fuente de un modulo PyTorch; salida: clase `ModelNew` fusionada con computo en Triton). El prompt de entrenamiento esta en `kopt/prompt.py` del repositorio de codigo. La inferencia se muestreo a temperatura 0,7, con esfuerzo de razonamiento 0,3 y hasta 24.576 tokens de salida. El autor no detalla el volumen de datos sinteticos ni la composicion exacta del dataset.

## Capacidades

- Generacion de kernels Triton: reescribe modulos PyTorch como clases `ModelNew` con todo el computo en kernels Triton.
- Razonamiento sobre codigo GPU: interpreta la semantica de un `forward` de PyTorch y produce una implementacion equivalente y mas rapida.
- Iteracion con feedback: acepta revisiones; el autor reporta mejoras al mostrarle el codigo previo y el veredicto del grader.
- Modo de razonamiento configurable: el muestreo usa "esfuerzo de razonamiento" (thinking effort) de 0,3, lo que sugiere soporte de etiquetas think en el modelo base.
- Especializacion de formato: rinde solo con el formato entrada-modulo/salida-clase; no generaliza a tareas descritas en lenguaje natural (ver limitaciones).
- Capacidades generales del base (texto, codigo, matematicas): no documentadas para este adaptador; se heredan del modelo base pero no se evaluan aqui.

## Casos de uso

- Optimizacion de capas en produccion: dado un modulo PyTorch costoso (por ejemplo, una atencion o una normalizacion), el adaptador propone una version Triton fusionada que se puede medir y desplegar en la GPU objetivo.
- Aceleracion de pipelines de inferencia: reescribir operadores personalizados de un modelo para reducir el tiempo por paso, con validacion contra el grader antes de integrar.
- Generacion asistida de kernels en CI: integrar el adaptador en un pipeline que, ante un modulo nuevo, genere el kernel, lo valide con tests de correccion y lo compare con PyTorch con TF32.
- Formacion de ingenieros de rendimiento: usar el adaptador como generador de propuestas de kernel que el ingeniero revisa y refina, reduciendo el tiempo de prototipado.
- Investigacion en RL para codigo: el adaptador y su grader sirven de referencia para reproducir experimentos de RL sobre tareas de optimizacion de kernels.
- Benchmarking interno de generacion de kernels: comparar el adaptador frente al modelo base sobre el propio conjunto de tareas KernelBench Level 2 para decidir si merece la pena especializar.

## Benchmarks y rendimiento

KernelBench Level 2 (100 tareas, Triton), una muestra por tarea. Una respuesta cuenta solo si es correcta en todos los intentos, ejecuta todo el computo en Triton y es mas rapida que PyTorch con TF32. Medido en una NVIDIA L4.

| Modelo | Primer intento | Una revision | Dos revisiones |
|---|---|---|---|
| Inkling 2 Mini sin entrenar | 26,5 % | 44,0 % | 57,8 % |
| kernel-inkling | 59,8 % | 73,3 % | 79,0 % |

En KernelBenchX (tareas descritas en palabras): 34,6 % frente a 34,1 % del modelo sin entrenar. El autor advierte que estas cifras provienen de su propio grader y no son comparables con resultados publicados de KernelBench.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador de forma aislada; depende del modelo base Inkling-2-Mini y de su cuantizacion.
- GPU recomendadas: el autor evalua en NVIDIA L4; el modelo base requiere una GPU compatible con su tamano (no especificado).
- GPU de consumo: no confirmado; depende del tamano del base y de si se cuantiza.
- Despliegue: carga via `transformers` con `AutoModelForCausalLM.from_pretrained` y `device_map="auto"`; el autor indica que esta ruta de carga no ha sido probada por ellos (el adaptador se exporto desde Tinker). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo reporta tasas de exito, no tiempos de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento KernelBench L2 (2 revisiones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kernel-inkling | LoRA r32 sobre Inkling-2-Mini | no disponible | 79,0 % (grader propio) | Apache 2.0 | Hugging Face |
| Inkling 2 Mini sin entrenar | no disponible | no disponible | 57,8 % (grader propio) | segun modelo base | Hugging Face |
| Alternativas especializadas en generacion de kernels | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora esta atada al formato de entrenamiento (fuente de modulo PyTorch de entrada, clase `ModelNew` fusionada de salida); en KernelBenchX, con tareas en lenguaje natural, no supera al modelo base (34,6 % frente a 34,1 %).
- Los resultados provienen del grader propio del autor y no son comparables con cifras publicadas de KernelBench.
- Riesgo de alucinacion en codigo: kernels que parecen correctos pero fallan en casos limite o en precision; la validacion con tests es imprescindible.
- La carga mediante `transformers` no ha sido probada por el autor; puede requerir ajustes.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingue.
- El adaptador hereda las limitaciones y la licencia del modelo base Inkling-2-Mini; verificar los terminos del base para uso comercial.
- El muestreo recomendado usa temperatura 0,7 y hasta 24.576 tokens de salida, lo que implica coste de computo por tarea.

## Enlaces

- Hugging Face: https://huggingface.co/suhaaspk/kernel-inkling
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Codigo, grader y resultados: https://github.com/Cerebellum-Labs-AI/kernel-optimization
- Blog del autor: https://www.cerebellumlabs.ai/blog/
