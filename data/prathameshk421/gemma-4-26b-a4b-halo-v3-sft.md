# prathameshk421/gemma-4-26b-a4b-halo-v3-sft

## Resumen

Gemma 4 26B-A4B Halo v3 SFT es un adaptador LoRA de tipo SFT (supervised fine-tuning) construido sobre el modelo base google/gemma-4-26B-A4B-it, un transformer MoE (mezcla de expertos) de Google. Lo desarrolla el usuario prathameshk421 en el contexto de la White Circle Halo Competition, en la pista ft-gemma, y su proposito es especializar al modelo en la generacion de kernels CUDA C++ para modulos de PyTorch. El adaptador toma como entrada un modulo de referencia en PyTorch y produce una clase `ModelNew` con un kernel CUDA inline.

La relevancia del adaptador es acotada pero concreta: sobre las 197 tareas de KernelBench-Verified L1/L2, los kernels generados compilan en 93 tareas frente a 45 del modelo base, y son correctos en 22 frente a 11. Esos resultados provienen de una sola semilla (42), y el propio autor reconoce que la mejora en correccion tiene p = 0.052 y que en otros conjuntos (ComputeEval, dev set de 48 tareas, items generales) no se observa ganancia o incluso hay ligeras perdidas.

El adaptador no es un modelo autonomo: requiere cargar el base (26B totales, 4B activos segun la nomenclatura A4B) y aplicar los pesos LoRA. El repositorio ocupa 0.1 GB y contiene unicamente los pesos del adaptador, el tokenizer y la plantilla de chat de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE google/gemma-4-26B-A4B-it |
| Parametros totales | 26B en el modelo base; adaptador LoRA de rango 32 (tamano del repo: 0.1 GB) |
| Parametros activos | 4B en el modelo base (nomenclatura A4B) |
| Longitud de contexto | no disponible (longitud de secuencia de entrenamiento: 20480 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); incluye tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-26B-A4B-it (revision 4d7ae4984b7db7de8f8457170b3f1a419ee76d52), un transformer con arquitectura MoE de 26B parametros totales y 4B activos. El ajuste es un LoRA SFT de rango 32, alpha 64 y dropout 0.05, aplicado a las proyecciones de atencion y MLP, en bf16, con longitud de secuencia 20480, learning rate 2e-5 con decaimiento coseno, 25 pasos de warmup y semilla 42. El entrenamiento completo consta de 2 epocas (254 pasos); el repositorio publica el checkpoint-127, correspondiente al final de la primera epoca, que es el evaluado. Se ejecuto en 2x H200 con 839.5 s de tiempo de entrenador.

El dataset de entrenamiento tiene 254 filas: 196 son respuestas correctas verificadas del propio modelo base (107 muestreadas con vLLM y 89 via OpenRouter), 45 provienen de un profesor gemma-4-31b-it y 13 son reparaciones de DeepSeek-V4.1-Flash sobre intentos fallidos. El pipeline muestrea kernels, los evalua por compilacion, correccion y velocidad, y conserva solo los que pasan. El dataset esta publicado como prathameshk421/halo-v3-gemma-cuda-sft. El codigo de generacion, evaluacion, seleccion y configuracion de entrenamiento esta en la carpeta `competition/` del repositorio de la submission.

## Capacidades

- Generacion de kernels CUDA C++ para modulos de PyTorch: recibe un modulo de referencia y produce una clase `ModelNew` con kernel CUDA inline.
- Razonamiento con thinking mode activado (el autor recomienda usarlo con thinking on).
- Generacion de codigo en C++/CUDA y comprension de codigo PyTorch de referencia.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades de vision o audio: no disponible en la informacion.

## Casos de uso

- Generacion de kernels CUDA para operaciones de PyTorch: dado un modulo de referencia (por ejemplo, una capa de atencion o una activacion), el adaptador escribe una implementacion CUDA C++ completa con clase `ModelNew`. Es adecuado porque fue entrenado especificamente sobre pares modulo-referencia / kernel correcto.
- Aceleracion de prototipos de investigacion: un investigador puede obtener un kernel candidato a partir de su implementacion de referencia en PyTorch y evaluar compilacion y correccion antes de invertir tiempo en optimizacion manual.
- Generacion de candidatos para pipelines de autotuning: el adaptador puede producir varios kernels por tarea y un sistema externo seleccionar el mas rapido, ya que el entrenamiento se baso en seleccion por compilacion, correccion y velocidad.
- Educacion y formacion en CUDA: el modelo genera kernels comentados y estructurados que sirven como punto de partida para estudiar patrones de programacion en GPU.
- Integracion en flujos de CI para validacion de kernels: los kernels generados se pueden compilar y ejecutar en un entorno de integracion continua para verificar correccion frente a la referencia de PyTorch.
- Reparacion de kernels fallidos: aunque el adaptador se entreno con reparaciones de DeepSeek-V4.1-Flash, el modelo puede usarse para proponer correcciones sobre intentos que no compilan, dentro del mismo dominio de KernelBench.
- Experimentacion en competiciones de generacion de codigo GPU: el adaptador esta pensado para la pista ft-gemma de la White Circle Halo Competition y puede reutilizarse como baseline en retos similares.

## Benchmarks y rendimiento

| Benchmark | Semillas | Base | Adaptador |
|---|---|---|---|
| KernelBench-Verified L1/L2, 197 tareas, compilados | 42 | 45 | 93 |
| KernelBench-Verified L1/L2, 197 tareas, correctos | 42 | 11 | 22 |
| NVIDIA ComputeEval, 24 problemas, superados, por semilla | 42, 43, 44 | 11, 11, 12 | 14, 11, 7 |
| NVIDIA ComputeEval, 24 problemas, superados, media | 42, 43, 44 | 11.33 | 10.67 |

KernelBench-Verified usa los ajustes de muestreo de la generation config del modelo y un limite de 16384 tokens. ComputeEval usa temperatura 0.2 y top_p 0.95. Los recuentos de KernelBench usan la primera muestra por tarea, no el protocolo de 5 muestras del benchmark. El adaptador se sirvio con vLLM 0.32.0 con los pesos LoRA fusionados en el checkpoint, thinking activado y una muestra por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene 26B parametros totales y 4B activos, por lo que en bf16 requiere del orden de 52 GB solo para pesos, mas cache KV; en cuantizacion de 4 bits cabria en GPUs de 24 GB, pero no se confirma en la informacion.
- GPU recomendadas: el autor entreno en 2x H200; para inferencia con el modelo base en bf16 se necesitan GPUs de clase H100/H200/A100 80 GB o multiples GPUs.
- Cabe en consumer GPU: no disponible de forma confirmada; con cuantizacion agresiva podria caber en RTX 4090 (24 GB), pero no hay datos publicados.
- Opciones de despliegue: vLLM 0.32.0 con pesos LoRA fusionados (metodo usado en la evaluacion); transformers + peft segun el ejemplo de la model card.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KernelBench-Verified L1/L2 (compilados / correctos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B Halo v3 SFT (este adaptador) | 26B totales / 4B activos + LoRA r32 | no disponible | 93 / 22 (semilla 42) | gemma | Hugging Face |
| google/gemma-4-26B-A4B-it (base, sin adaptador) | 26B totales / 4B activos | no disponible | 45 / 11 (semilla 42) | gemma | Hugging Face |
| gemma-4-31b-it (profesor usado en el dataset) | 31B | no disponible | no disponible | gemma | Hugging Face |
| DeepSeek-V4.1-Flash (usado para reparaciones) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El resultado principal de KernelBench (197 tareas) proviene de una sola semilla (42); la mejora en correccion tiene p = 0.052, es decir, no alcanza significacion estadistica convencional.
- En el dev set de 48 tareas con el prompt oficial de KernelBench, el base obtiene 30 y el adaptador 27: el adaptador rinde peor en ese conjunto.
- En 120 items generales, la media baja de 0.875 a 0.858, lo que sugiere una ligera perdida de capacidades generales.
- En NVIDIA ComputeEval no se observa ganancia en tres semillas; la media del adaptador (10.67) es inferior a la del base (11.33).
- El adaptador termina su razonamiento sin codigo con mas frecuencia (11 de 24 problemas en la semilla 44, frente a 7 del base), lo que puede requerir reintentos o prompts mas estrictos.
- Solo se ha probado con Gemma 4 26B-A4B; no hay evidencia de que funcione con otros modelos base.
- Sesgos conocidos: no disponible en la informacion.
- Riesgo de alucinacion: no disponible en la informacion, aunque el dominio (codigo CUDA) es propenso a kernels que compilan pero no son correctos.
- Restricciones de licencia: el adaptador sigue los Gemma Terms of Use, la licencia de su modelo base; hay que revisar esas condiciones para uso comercial.
- El adaptador no es un modelo autonomo: requiere descargar el modelo base completo (26B) ademas de los pesos LoRA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prathameshk421/gemma-4-26b-a4b-halo-v3-sft
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/prathameshk421/halo-v3-gemma-cuda-sft
- Writeup de la submission: https://huggingface.co/spaces/prathameshk421/halo-gemma-cuda-kernels
- White Circle Halo Competition: https://whitecircle.com/halo/competition
- Repositorio de Halo: https://github.com/whitecircle/halo
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
