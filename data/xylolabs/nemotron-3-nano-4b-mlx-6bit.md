# Xylolabs/Nemotron-3-Nano-4B-MLX-6bit

## Resumen

Nemotron-3-Nano-4B-MLX-6bit es una version cuantizada a 6 bits del modelo NVIDIA-Nemotron-3-Nano-4B-BF16 de NVIDIA, convertida y publicada por Xylolabs para el runtime MLX de Apple. Resuelve el problema de ejecutar un modelo conversacional de 4.000 millones de parametros en hardware Apple Silicon (M1/M2/M3/M4) con un equilibrio entre huella de memoria y fidelidad numerica respecto al original en BF16.

La relevancia de esta ficha radica en que corresponde a un checkpoint cuantizado de tercera parte, no al modelo oficial de NVIDIA: el autor documenta metricas de divergencia KL y acuerdo top-1 frente al BF16 de referencia, lo que permite evaluar el coste real de la cuantizacion a 6 bits antes de desplegarlo. El repositorio ocupa 3,2 GB en disco y se distribuye en formato safetensors compatible con `mlx_lm`.

La nomenclatura del tag de arquitectura (`nemotron_h`) indica una arquitectura hibrida, si bien la informacion disponible no detalla su composicion interna, el numero exacto de tokens de entrenamiento ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (hibrida, segun tag del repositorio; detalle interno no disponible) |
| Parametros totales | no disponible con verificacion (el ID del modelo base indica 4B, sin confirmar en el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX; el autor publica tambien variantes 4-bit y 8-bit) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (codigo `configuration_nemotron_h.py` y `modeling_nemotron_h.py` bajo Apache-2.0) |
| Formato de pesos | safetensors cuantizado (libreria MLX), 3,2 GB en repositorio, 3,23 GB de pesos segun tabla del autor |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada a 6 bits del checkpoint `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16` (revision `dfaf35de`). El proceso consistio en convertir y cuantizar los pesos BF16 originales mediante un metodo que el autor describe como OBS/GPTQ aplicado sobre MLX, generando archivos safetensors de 3,23 GB. El tag de arquitectura `nemotron_h` apunta a un diseno hibrido, pero la informacion disponible no especifica la mezcla de capas (atencion, SSM u otras), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base como decodificacion especulativa o atencion lineal.

La unica informacion cuantitativa de entrenamiento y calibracion es la evaluacion de fidelidad frente al BF16 de referencia: el autor reporta divergencia KL de 0,001836 en WikiText-2 (acuerdo top-1 del 97,63 %), 0,001770 en un conjunto de chat (98,28 % de acuerdo top-1) y 0,001746 en un conjunto held-out (97,82 %), junto a una comprobacion de respuestas de 7 sobre 7. Estos datos miden degradacion por cuantizacion, no capacidad absoluta del modelo.

## Capacidades

- Generacion de texto y conversacion multi-turno: el pipeline declarado es `text-generation` y los tags incluyen `conversational`.
- Razonamiento, generacion de codigo, matematicas y capacidades multilingues: no disponibles en la informacion proporcionada, mas alla de la herencia del modelo base OEM de NVIDIA.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.
- Ejecucion nativa en Apple Silicon mediante la libreria MLX (`mlx_lm`).
- Cuantizacion configurable: el mismo autor publica variantes 4-bit (2,24 GB) y 8-bit (4,22 GB) del mismo base para ajustar el compromiso memoria/fidelidad.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo se ejecuta con `mlx_lm.generate` sobre los frameworks MLX, con 3,23 GB de pesos en disco. Es adecuado para entornos de desarrollo en macOS donde no se quiere depender de servicios en la nube ni de GPUs CUDA.
- Seleccion de cuantizacion segun presupuesto de memoria: el autor ofrece 4-bit, 6-bit y 8-bit con metricas KL publicadas, lo que permite elegir el punto de la curva (2,24 GB / 3,23 GB / 4,22 GB) segun RAM unificada disponible.
- Prototipado de asistentes conversacionales: el modelo base es conversacional y el checkpoint incluye evaluacion sobre un conjunto de chat (KL 0,001770, acuerdo top-1 98,28 %), por lo que es util para validar flujos de dialogo antes de pasar a un modelo mayor.
- Evaluacion de la degradacion por cuantizacion en pipelines propios: las metricas WikiText-2, chat y held-out documentadas permiten comparar el comportamiento del 6-bit frente al BF16 y a las variantes 4-bit y 8-bit en el mismo runtime.
- Integracion en aplicaciones de escritorio en macOS: al estar en formato MLX safetensors y requerir 3,23 GB, encaja en apps locales de generacion de texto y asistencia de escritura sin GPU dedicada.
- Benchmarking de runtimes: permite comparar el runtime MLX con alternativas CUDA sobre el mismo modelo base, usando la divergencia KL contra BF16 como metrica controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente al BF16 de referencia:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,23 GB | 0,001836 | 97,63 % | 0,001770 | 98,28 % | 0,001746 | 97,82 % | 7/7 |
| Xylolabs MLX 4-bit | 2,24 GB | 0,019778 | 92,65 % | 0,020367 | 93,30 % | 0,018886 | 92,78 % | 7/7 |
| Xylolabs MLX 8-bit | 4,22 GB | 0,000684 | 98,51 % | 0,000598 | 99,02 % | 0,000621 | 98,77 % | 7/7 |

Estos valores miden divergencia respecto al modelo original, no calidad absoluta: un KL bajo indica que la version cuantizada reproduce fielmente al BF16, pero no dice nada sobre el rendimiento de este en tareas concretas.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 3,23 GB de pesos para la variante 6-bit, mas el overhead del runtime MLX y de la cache KV (no cuantificado en la informacion disponible).
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4) con memoria unificada; no es compatible con CUDA al estar en formato MLX.
- GPU recomendadas: no disponibles para esta conversion; en el modelo base de NVIDIA no se especifican requisitos en la informacion proporcionada.
- Cabe en equipos consumer: si, en Mac con al menos 8 GB de memoria unificada, siempre que el presupuesto lo permita segun la longitud de contexto.
- Opciones de despliegue: `mlx_lm` (comando documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan soportados por el formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamano de pesos | Contexto | Licencia | Runtime |
|---|---|---:|---|---|---|
| Xylolabs MLX 6-bit (esta ficha) | MLX safetensors 6-bit | 3,23 GB | no disponible | NVIDIA Nemotron Open Model License | MLX |
| Xylolabs MLX 4-bit | MLX safetensors 4-bit | 2,24 GB | no disponible | NVIDIA Nemotron Open Model License | MLX |
| Xylolabs MLX 8-bit | MLX safetensors 8-bit | 4,22 GB | no disponible | NVIDIA Nemotron Open Model License | MLX |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | safetensors BF16 | no disponible | no disponible | NVIDIA Nemotron Open Model License | CUDA / Transformers |

La unica comparativa disponible son las variantes de cuantizacion del mismo modelo base: el 6-bit reduce un 21 % el tamano frente al 8-bit (3,23 GB frente a 4,22 GB) con un aumento de KL de 0,001836 frente a 0,000684 en WikiText-2, mientras que el 4-bit reduce un 31 % el tamano frente al 6-bit con un KL casi 11 veces mayor. No hay datos de modelos de terceros con los que comparar en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado en la model card; el modelo base es de tipo conversacional y no se publican evaluaciones de factualidad.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en el repositorio.
- Cuantizacion: el 6-bit introduce una divergencia medible (KL 0,001836 en WikiText-2, acuerdo top-1 97,63 %); para tareas sensibles a precision conviene evaluar la variante 8-bit o el BF16.
- Licencia: NVIDIA Nemotron Open Model License es una licencia propia con terminos especificos; hay que revisar el archivo `LICENSE` antes de uso comercial o de redistribucion. El codigo de modelado se distribuye bajo Apache-2.0.
- Compatibilidad: el checkpoint es exclusivo de MLX; no se puede cargar en vLLM, llama.cpp ni servidores basados en CUDA.
- Checkpoint de terceros: no es el modelo oficial de NVIDIA y sus metricas han sido medidas por el autor; no hay validacion independiente en la informacion disponible.
- Benchmarking incompleto: no se publican resultados en tareas estandar (MMLU, HumanEval, GSM8K), por lo que no se puede comparar su capacidad absoluta con otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 4-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Guia de ejecucion del autor: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-mlx-6bit/
- Libreria MLX LM: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
