# Xylolabs/Nemotron-3-Nano-4B-MLX-4bit

## Resumen
Nemotron-3-Nano-4B-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo NVIDIA-Nemotron-3-Nano-4B-BF16, desarrollado por NVIDIA y convertida por Xylolabs. El modelo original es un transformer de 4 000 millones de parametros de la familia Nemotron 3 de NVIDIA, disenado para generacion de texto y conversacion en entornos con recursos limitados.

La version publicada por Xylolabs aplica cuantizacion GPTQ y OBS sobre los pesos en BF16 para reducir el tamano del repositorio a 2,3 GB (2,24 GB los pesos cuantizados), manteniendo una fidelidad frente al modelo de referencia BF16 del 92,65 % en top-1 sobre WikiText-2 y una divergencia KL de 0,019778 en el mismo conjunto. Su relevancia actual radica en que permite ejecutar un modelo de 4B en hardware Apple Silicon con mlx-lm, ampliando el acceso a la familia Nemotron 3 en portatiles y estaciones Mac sin GPU dedicada.

Es importante senalar que se trata de una ficha de una conversion cuantizada, no de un entrenamiento nuevo: las capacidades, la licencia y las limitaciones subyacentes provienen del modelo base de NVIDIA, y la model card disponible no documenta de forma detallada la arquitectura interna, el contexto o los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (transformer); detalles internos no disponibles |
| Parametros totales | denominacion 4B (recuento no verificado); no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (GPTQ/OBS); el autor ofrece tambien variantes de 6 y 8 bits |
| Idiomas soportados | no disponibles |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
La model card identifica el modelo como `nemotron_h`, con pesos safetensors y codigo de modelado `modeling_nemotron_h.py` y `configuration_nemotron_h.py` bajo licencia Apache-2.0 (`CODE_LICENSE`). No se documenta en la informacion disponible si la arquitectura es un transformer denso convencional u otro tipo, ni el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion destacable de esta ficha es la metodologia de cuantizacion de Xylolabs: pesos de 4 bits obtenidos mediante GPTQ y OBS a partir del checkpoint BF16 de NVIDIA (`dfaf35de`). El autor publica tablas de fidelidad frente al BF16 de referencia: KL y top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out. Con 4 bits la perdida de fidelidad es apreciable (top-1 del 92,65 %); con 6 bits sube al 97,63 % y con 8 bits al 98,51 %, lo que permite elegir el compromiso entre tamano y precision.

## Capacidades
- Generacion de texto y respuesta conversacional: el pipeline declarado es `text-generation` y el modelo aparece etiquetado como `conversational`.
- Instrucciones y dialogos multi-turno: el nombre y las etiquetas indican un modelo afinado para conversacion, aunque la model card no detalla el formato de prompt ni la existencia de modo de razonamiento.
- Integracion en flujos de agentes de desarrollo: la model card propone ejecutarlo con `mlx-lm` y ofrece una instruccion lista para agentes de codigo.
- Ejecucion local en MLX: soportado por la libreria `mlx-lm` en Apple Silicon.
- Capacidades de herramientas, funcion calling, codigo, matematicas, vision o audio: no disponibles en la informacion provided.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Prototipado local en Mac: ejecutar `mlx_lm.generate` con el modelo 4-bit permite validar prompts y respuestas en un portatil Apple Silicon con 2,24 GB de pesos, ideal para iterar antes de pasar a un despliegue en servidor.
- Generacion de texto en aplicaciones de escritorio: integrar el modelo mediante `mlx-lm` en una aplicacion Mac para asistente de redaccion o resumen sin conexion, aprovechando su reducido tamano.
- Evaluacion de cuantizaciones: usar este checkpoint como referencia para comparar 4, 6 y 8 bits sobre datos propios (WikiText-2, chat, held-out) antes de fijar la variante de produccion.
- Desarrollo asistido por agentes: la model card incluye una instruccion (slowstart) que un agente de codigo puede seguir para levantar el modelo en mlx-lm, util como test rapido en entornos de investigacion.
- Pipelines de generacion de texto con requisitos de memoria estrictos: 2,24 GB de pesos permiten cargar el modelo junto a otros procesos en una maquina con 16 GB de RAM unificada.
- Investigacion sobre fidelidad de cuantizacion: reproducir las metricas KL y top-1 publicadas y verificar el impacto de la cuantizacion 4-bit en tareas downstream propias.
- Asistente conversacional basico en aplicaciones de nicho: dado el etiquetado `conversational` y el pipeline de texto, puede emplearse en chatbots ligeros, siempre que se acepten las limitaciones de precision del 4-bit.

## Benchmarks y rendimiento
La model card publica una tabla de fidelidad frente al checkpoint BF16 de referencia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,24 GB | 0,019778 | 92,65 % | 0,020367 | 93,30 % | 0,018886 | 92,78 % |
| Xylolabs MLX 6-bit | 3,23 GB | 0,001836 | 97,63 % | 0,001770 | 98,28 % | 0,001746 | 97,82 % |
| Xylolabs MLX 8-bit | 4,22 GB | 0,000684 | 98,51 % | 0,000598 | 99,02 % | 0,000621 | 98,77 % |

## Requisitos de hardware
- VRAM/RAM unificada estimada: el checkpoint ocupa 2,24 GB de pesos, por lo que con overhead de activaciones y KV cache se recomienda al menos 4-6 GB de memoria disponible para inferencia en 4 bits.
- Hardware objetivo: Apple Silicon (series M) mediante MLX y la libreria `mlx-lm`, que es el unico runtime documentado en la model card.
- GPU consumer: cabe comodamente en Mac con memoria unificada de 8 GB o superior; no se documenta soporte para CUDA ni llama.cpp en esta conversion.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`); vLLM, Ollama, TGI u otros backends no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No hay datos suficientes para una comparativa con otros modelos de 4B: la ficha solo aporta la comparacion interna entre las cuantizaciones de 4, 6 y 8 bits del mismo modelo base.

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/Nemotron-3-Nano-4B-MLX-4bit | 4B (denominacion) | no disponible | safetensors MLX | NVIDIA Nemotron Open Model License | Disponible |
| Xylolabs/Nemotron-3-Nano-4B-MLX-6bit | 4B (denominacion) | no disponible | safetensors MLX | NVIDIA Nemotron Open Model License | Disponible |
| Xylolabs/Nemotron-3-Nano-4B-MLX-8bit | 4B (denominacion) | no disponible | safetensors MLX | NVIDIA Nemotron Open Model License | Disponible |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | safetensors BF16 | NVIDIA Nemotron Open Model License | Disponible |

## Limitaciones y advertencias
- La cuantizacion a 4 bits pierde precision frente al BF16: top-1 del 92,65 % en WikiText-2 y del 93,30 % en el conjunto de chat, segun el propio autor.
- El checkpoint solo esta pensado para MLX: no se ofrecen pesos GGUF ni safetensors para otros runtimes, lo que limita su uso en Linux o CUDA.
- La licencia NVIDIA Nemotron Open Model License (marcada como `other`) tiene condiciones especificas: es necesario revisar el texto enlazado antes de un uso comercial o redistribucion.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al ser una conversion cuantizada, dependen del modelo base y no hay evaluaciones publicadas en esta ficha.
- No se proporcionan datos de contexto, idiomas soportados ni parametros activos, por lo que no se pueden valorar tareas de contexto largo ni cobertura multilingue.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos o VRAM adicional a partir del nombre.
- La clasificacion `custom_code` exige cargar codigo Python del repositorio (`modeling_nemotron_h.py`), por lo que conviene revisar dicho codigo antes de ejecutarlo en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 6 bits: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del metodo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Tabla de benchmarks del autor: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit/blob/main/BENCHMARKS.md
