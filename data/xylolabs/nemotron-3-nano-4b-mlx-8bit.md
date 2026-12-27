# Xylolabs/Nemotron-3-Nano-4B-MLX-8bit

## Resumen

Nemotron-3-Nano-4B-MLX-8bit es una cuantizacion en 8 bits del modelo NVIDIA-Nemotron-3-Nano-4B-BF16 de NVIDIA, preparada por Xylolabs en formato MLX para su ejecucion en Apple Silicon. El modelo base pertenece a la familia Nemotron 3 Nano, con arquitectura `nemotron_h` (hibrida transformer-Mamba) y 4.000 millones de parametros nominales, orientada a generacion de texto y conversacion con requisitos de inferencia reducidos.

Esta version concreta aplica una cuantizacion GPTQ de 8 bits sobre los pesos BF16 de referencia, generando un repositorio de 4,2 GB en safetensors compatible con `mlx-lm`. Segun las mediciones del propio autor frente al modelo BF16, la cuantizacion mantiene una divergencia KL media de 0,000684 en WikiText-2 con un 98,51 % de acuerdo top-1, y una KL de 0,000598 con 99,02 % de acuerdo top-1 en el conjunto conversacional, lo que la situa como una opcion practicamente sin perdida apreciable de calidad para entornos MLX.

Su relevancia radica en permitir ejecutar un modelo de la familia Nemotron 3 en portatiles y equipos Apple Silicon sin depender de GPUs NVIDIA ni de cuantizaciones GGUF, manteniendo la calidad del BF16 con un tamano reducido a aproximadamente la mitad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (`nemotron_h`), hibrida transformer-Mamba segun el nombre de la arquitectura |
| Parametros totales | 4B (4.000 millones, segun el identificador del modelo base; alcance no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (GPTQ/OBQ sobre pesos BF16); el autor publica tambien variantes de 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (codigo de modelado bajo Apache-2.0) |
| Formato de pesos | safetensors (MLX), repositorio de 4,2 GB |

## Arquitectura y entrenamiento

El modelo base es `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16`, identificado con la arquitectura `nemotron_h` e implementado en `configuration_nemotron_h.py` y `modeling_nemotron_h.py` (bajo Apache-2.0). El sufijo `h` y la pertenencia a la familia Nemotron 3 Nano apuntan a una arquitectura hibrida que combina atencion con capas de tipo Mamba/SSM, aunque la informacion disponible no detalla la proporcion de capas ni el mecanismo exacto.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan recogidos en la informacion proporcionada. Esta version de Xylolabs no reentrena el modelo: convierte los pesos BF16 al formato MLX y los cuantiza a 8 bits mediante una metodologia GPTQ/OBQ propia (repositorio `tensix-bfp-gptq`), verificando la fidelidad frente al BF16 con metricas de divergencia KL y acuerdo top-1.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidad esperable en un modelo de la familia Nemotron 3, si bien no se documentan resultados especificos en la informacion disponible.
- Soporte de codigo personalizado (`custom_code`), necesario para cargar la arquitectura `nemotron_h` en MLX.
- Ejecucion nativa en Apple Silicon mediante la libreria `mlx` y `mlx-lm`.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling, modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac: ejecutar el modelo con `mlx_lm.generate` en equipos Apple Silicon con memoria unificada, aprovechando los 4,22 GB de pesos en 8 bits para mantener el modelo residente en RAM junto al sistema.
- Asistentes conversacionales en portatil: el modelo gestiona dialogos multi-turno con una fidelidad del 99,02 % top-1 frente al BF16 en el conjunto conversacional, adecuado para prototipos de chatbot sin conexion.
- Generacion de texto en aplicaciones de escritorio: integracion via `mlx-lm` en apps macOS que requieran generacion de texto offline sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KL y top-1 frente al BF16 y variantes de 4 y 6 bits, util para decidir el equilibrio tamano/calidad en un despliegue concreto.
- Pipelines de investigacion en NLP: uso como modelo base de 4B para experimentos de ajuste fino o evaluacion en entornos MLX, con el codigo de arquitectura disponible bajo Apache-2.0.
- Desarrollo de agentes de codigo locales: la model card propone un flujo de "quickstart with agents" en el que un agente de programacion configura y ejecuta el modelo en `mlx-lm`, util para entornos de desarrollo automatizados en macOS.

## Benchmarks y rendimiento

Metricas de fidelidad frente al BF16 de referencia, publicadas por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,22 GB | 0,000684 | 98,51 % | 0,000598 | 99,02 % | 0,000621 | 98,77 % | 7/7 |
| Xylolabs MLX 6-bit | 3,23 GB | 0,001836 | 97,63 % | 0,001770 | 98,28 % | 0,001746 | 97,82 % | 7/7 |
| Xylolabs MLX 4-bit | 2,24 GB | 0,019778 | 92,65 % | 0,020367 | 93,30 % | 0,018886 | 92,78 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden fidelidad de la cuantizacion frente al BF16, no capacidad absoluta del modelo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 4,2 GB de pesos en 8 bits; con memoria unificada en Apple Silicon se recomienda al menos 8 GB de RAM libres para el modelo, el KV cache y el runtime.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1, M2, M3, M4); en GPUs NVIDIA no es el formato nativo y requeriria reconversion a GGUF o safetensors estandar.
- Cabe en equipos consumer: si, en practicamente cualquier Mac con 8 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), y en general el ecosistema MLX; vLLM, llama.cpp, Ollama o TGI no soportan MLX de forma nativa y requeririan otra cuantizacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano pesos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs Nemotron-3-Nano-4B MLX 8-bit | 4B | 4,22 GB | no disponible | NVIDIA Nemotron Open Model License | MLX safetensors |
| Xylolabs Nemotron-3-Nano-4B MLX 4-bit | 4B | 2,24 GB | no disponible | NVIDIA Nemotron Open Model License | MLX safetensors |
| Xylolabs Nemotron-3-Nano-4B MLX 6-bit | 4B | 3,23 GB | no disponible | NVIDIA Nemotron Open Model License | MLX safetensors |
| NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | no disponible | NVIDIA Nemotron Open Model License | safetensors BF16 |

La 8-bit ofrece la mayor fidelidad (98,51 % top-1 en WikiText-2 frente al 97,63 % de la 6-bit y el 92,65 % de la 4-bit) a costa de casi duplicar el tamano de la 4-bit. Frente al BF16 de referencia, es el punto mas cercano en calidad dentro de las cuantizaciones publicadas.

## Limitaciones y advertencias

- La licencia NVIDIA Nemotron Open Model License no es permisiva al estilo Apache o MIT; existen clausulas adicionales que deben revisarse antes de un uso comercial o de redistribucion.
- El almacenamiento en el repositorio es de 4,2 GB y no esta verificado el recuento de parametros; el identificador indica 4B, pero no se debe inferir VRAM a partir de ese dato.
- La cuantizacion introduce una perdida minima pero no nula de calidad (KL de 0,000684 en WikiText-2 y 98,51 % de acuerdo top-1); en tareas sensibles conviene contrastar contra el BF16.
- El modelo solo funciona de forma nativa en el ecosistema MLX; su uso fuera de Apple Silicon requiere conversion adicional.
- No hay informacion publicada sobre longitud de contexto, idiomas soportados, sesgos conocidos ni riesgos de alucinacion especificos de esta version.
- Requiere `custom_code` para cargar la arquitectura `nemotron_h`; dependencias o versiones de `mlx-lm` incompatibles pueden impedir la carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 4-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-mlx-8bit/
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
