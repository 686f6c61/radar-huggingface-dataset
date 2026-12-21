# Xylolabs/Nemotron-3-Nano-4B-MLX-4bit

## Resumen

Nemotron-3-Nano-4B-MLX-4bit es una cuantizacion de 4 bits en formato MLX de los pesos BF16 del modelo nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, publicada por Xylolabs el 7 de diciembre de 2026. El modelo base pertenece a la familia Nemotron 3 Nano de NVIDIA y utiliza la arquitectura `nemotron_h`, una topologia hibrida propia del fabricante. Esta version comprimida ocupa 2,24 GB en disco (frente a los 4,22 GB de la variante de 8 bits) y esta pensada para ejecutarse en Apple Silicon mediante la libreria mlx-lm.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 4.000 millones de parametros en portatiles y equipos de sobremesa con chip Apple (serie M) sin depender de GPU dedicadas ni de la nube. Xylolabs documenta metricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1 en WikiText-2, conjunto de chat y conjunto held-out), lo que facilita decidir si la perdida de precision es aceptable para un caso de uso concreto.

El repositorio tiene 157 descargas y 0 likes en el momento de la consulta, y se distribuye bajo la NVIDIA Nemotron Open Model License, mientras que el codigo de modelado asociado (`configuration_nemotron_h.py`, `modeling_nemotron_h.py`) se publica bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (topologia hibrida definida por NVIDIA; el detalle interno no esta disponible en la informacion proporcionada) |
| Parametros totales | ~4B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (OBS/GPTQ) en formato MLX; el autor publica tambien variantes de 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (pesos); Apache-2.0 para el codigo de modelado |
| Formato de pesos | safetensors (MLX), tamano de repo 2,3 GB; pesos cuantizados 2,24 GB |

## Arquitectura y entrenamiento

El modelo base es nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, con arquitectura identificada como `nemotron_h` en los tags del repositorio. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones, mecanismo de atencion, composicion del dataset de entrenamiento, numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas del modelo base.

La contribucion de esta ficha es el proceso de cuantizacion: Xylolabs aplica una cuantizacion de 4 bits con metodo OBS/GPTQ sobre los pesos BF16 (revision `dfaf35de`) y publica los pesos resultantes en formato MLX junto con el codigo de configuracion y modelado necesario para cargarlos. El autor reporta metricas de fidelidad frente a la referencia BF16: divergencia KL de 0,019778 en WikiText-2, 0,020367 en el conjunto de chat y 0,018886 en el conjunto held-out, con acuerdos top-1 del 92,65 %, 93,30 % y 92,78 % respectivamente, y una verificacion de respuestas de 7/7. Para comparar, la variante de 6 bits obtiene KL de 0,001836 en WikiText-2 y top-1 del 97,63 %, y la de 8 bits KL de 0,000684 y top-1 del 98,51 %.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y generacion de codigo: no hay documentacion especifica en la informacion proporcionada; se asume lo propio de un modelo de la familia Nemotron 3 Nano, pero no se confirma.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas figura como no disponible).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion local en Apple Silicon mediante mlx-lm, con cuantizacion de 4 bits que reduce el peso a 2,24 GB.

## Casos de uso

- Asistente conversacional local en portatiles Apple: el modelo puede cargarse con `mlx_lm.generate` o mediante el flujo de mlx-lm y mantener conversaciones multi-turno sin conexion, aprovechando que los pesos de 4 bits caben en la memoria unificada de un Mac con 8 GB o mas.
- Prototipado rapido de aplicaciones de texto en desarrollo: al ocupar 2,24 GB, permite iterar sobre prompts y flujos conversacionales en un equipo de sobremesa sin coste de API ni latencia de red.
- Generacion de texto en entornos con privacidad estricta: al ejecutarse integramente en local, los datos no salen del dispositivo, lo que encaja en escenarios de documentacion interna o analisis de textos sensibles.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas por el autor permiten usar esta variante como referencia para medir el impacto de la cuantizacion en una tarea concreta antes de decidir entre 4, 6 u 8 bits.
- Educacion e investigacion sobre cuantizacion: el repositorio incluye `BENCHMARKS.md`, CSV y graficas que documentan el proceso, utiles para estudiar el compromiso entre tamano y fidelidad en modelos de 4B.
- Integracion en pipelines de generacion de texto por lotes en macOS: mediante mlx-lm se pueden procesar lotes de prompts en un Mac Studio o MacBook Pro, con la ventaja de no requerir GPU NVIDIA ni CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,24 GB | 0,019778 | 92,65 % | 0,020367 | 93,30 % | 0,018886 | 92,78 % | 7/7 |
| Xylolabs MLX 6-bit | 3,23 GB | 0,001836 | 97,63 % | 0,001770 | 98,28 % | 0,001746 | 97,82 % | 7/7 |
| Xylolabs MLX 8-bit | 4,22 GB | 0,000684 | 98,51 % | 0,000598 | 99,02 % | 0,000621 | 98,77 % | 7/7 |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: alrededor de 2,5-3 GB para los pesos de 4 bits (2,24 GB) mas el overhead de activaciones y cache KV; el overhead exacto no esta disponible.
- GPU recomendadas: chips Apple Silicon (serie M) con memoria unificada de 8 GB o superior; el modelo esta disenado para el backend MLX de Apple, no para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple con 8 GB o mas de memoria unificada; no se distribuye en formato GGUF ni para GPUs NVIDIA/AMD en este repositorio.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Nemotron-3-Nano-4B-MLX-4bit --prompt "Hello"`), segun la model card; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para estos pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Nemotron-3-Nano-4B-MLX-4bit | ~4B | no disponible | 4-bit MLX | NVIDIA Nemotron Open Model License | Hugging Face (157 descargas) |
| Xylolabs/Nemotron-3-Nano-4B-MLX-6bit | ~4B | no disponible | 6-bit MLX | NVIDIA Nemotron Open Model License | Hugging Face |
| Xylolabs/Nemotron-3-Nano-4B-MLX-8bit | ~4B | no disponible | 8-bit MLX | NVIDIA Nemotron Open Model License | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B | no disponible | BF16 | NVIDIA Nemotron Open Model License | Hugging Face |

No se dispone en la informacion proporcionada de modelos comparables de otros autores con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce una perdida de fidelidad medible: KL de 0,019778 en WikiText-2 y acuerdo top-1 del 92,65 %, inferior a las variantes de 6 y 8 bits (97,63 % y 98,51 %). Para tareas sensibles a la precision puede ser preferible la variante de 6 u 8 bits.
- No se dispone de datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; conviene evaluar el modelo base antes de usarlo en produccion.
- La licencia NVIDIA Nemotron Open Model License no es una licencia permisiva tipo Apache-2.0: hay que revisar sus terminos antes de uso comercial. El codigo de modelado si es Apache-2.0.
- El modelo esta empaquetado exclusivamente para MLX (Apple Silicon); no es directamente utilizable en entornos CUDA ni con llama.cpp, vLLM u Ollama sin reconversion.
- El recuento de parametros figura como sin verificar en los metadatos de Hugging Face; el tamano de ~4B procede del nombre del modelo base.
- El repositorio tiene muy poca traccion (157 descargas, 0 likes) y fue creado en diciembre de 2026; no hay historial amplio de uso en produccion.
- No se documentan capacidades de tool calling, agentes ni multilingues; no asumirlas sin verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 6-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/nemotron-3-nano-4b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
