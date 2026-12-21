# Xylolabs/Hy-MT3-1.8B-NVFP4

## Resumen

Hy-MT3-1.8B-NVFP4 es una version cuantizada en FP4 del modelo tencent/Hy-MT3-1.8B, publicada por Xylolabs. Se trata de un checkpoint de generacion de texto de arquitectura `hunyuan_v1_dense` (transformer denso de la familia Hunyuan de Tencent) con 1.800 millones de parametros nominales, convertido a pesos ModelOpt NVFP4 mediante cuantizacion OBS/GPTQ en grupos de 16 pesos. El repositorio ocupa 1,4 GB en formato safetensors.

La relevancia de esta ficha radica en que demuestra la viabilidad de la cuantizacion FP4 de pesos para modelos de ~1,8B con degradacion medida y acotada: el autor publica metricas de divergencia KL y acuerdo top-1 frente al modelo BF16 de referencia en WikiText-2, conversacion y texto reservado. La variante W4A16 obtiene un KL medio de 0,057245 y 18/33 respuestas greedy correctas, frente a 19/33 y KL medio 0,066252 de un Q4_K_M estandar de llama.cpp.

El modelo esta pensado para despliegue en vLLM con el backend `modelopt_fp4`. La aceleracion nativa W4A4 requiere NVIDIA Blackwell; en Hopper se ejecuta como weight-only FP4 con activaciones BF16. La licencia es Apache 2.0, heredada de la revision upstream fijada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso) |
| Parametros totales | 1.8B (nominal, segun el ID; recuento sin verificar) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 (ModelOpt), W4A16 y W4A4; grupos de 16 pesos; escalas globales FP4 compartidas en proyecciones fusionadas por vLLM |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); tamano de repo 1,4 GB; checkpoint cuantizado 1,363 GB |

## Arquitectura y entrenamiento

El modelo base es `tencent/Hy-MT3-1.8B`, un transformer denso de la arquitectura `hunyuan_v1_dense` con 1,8B de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo upstream dentro de la informacion proporcionada.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: pesos NVFP4 generados con ModelOpt mediante OBS/GPTQ en grupos de 16 pesos, con escalas globales FP4 compartidas entre proyecciones que vLLM fusiona. El autor reporta dos configuraciones: W4A16 (pesos FP4, activaciones BF16) y W4A4 (pesos y activaciones FP4 simuladas con escalas de entrada calibradas). En vLLM 0.34.0 sobre NVIDIA Hopper se emplea `HummingNvFp4LinearKernel` para GEMM weight-only FP4 con activaciones BF16; la aceleracion nativa W4A4 solo esta disponible en Blackwell.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el repositorio).
- Razonamiento y generacion de codigo: no documentado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante la API compatible de vLLM.

## Casos de uso

- Despliegue en vLLM con cuantizacion FP4: el checkpoint se sirve con `vllm serve Xylolabs/Hy-MT3-1.8B-NVFP4 --quantization modelopt_fp4 --max-model-len 1024`, lo que permite reducir la huella de memoria frente al BF16 en entornos con GPUs Hopper o Blackwell.
- Generacion de texto conversacional de baja latencia: con 1,8B de parametros y pesos de 1,363 GB, el modelo cabe en una unica GPU consumer de gama alta y es adecuado para chatbots ligeros o asistentes embebidos donde el coste por token importa.
- Evaluacion de cuantizacion FP4 en pipelines de investigacion: las metricas publicadas (KL y top-1 en tres dominios) permiten usar este checkpoint como referencia para comparar esquemas de cuantizacion (NVFP4 frente a GGUF Q4_K_M) en tareas de generacion.
- Prototipado de aplicaciones de texto en entornos con restricciones de VRAM: al ocupar 1,363 GB en disco, el modelo se puede cargar en GPUs de 8-16 GB junto con el resto del stack de inferencia.
- Servicio de inferencia en Blackwell con aceleracion W4A4: en GPUs Blackwell se puede activar la ruta nativa W4A4 con escalas de entrada calibradas, reduciendo el coste computacional del GEMM frente a W4A16.
- Integracion en endpoints compatibles con la API de vLLM: el tag `endpoints_compatible` facilita exponer el modelo detras de una API OpenAI-compatible para pruebas A/B de calidad frente a la version BF16.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al modelo BF16 de referencia (WikiText-2, chat y texto reservado, con peso igual para los tres dominios). Las puntuaciones W4A4 usan activaciones FP4 simuladas con escalas de entrada calibradas.

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 1,363 GB | 0,046486 | 88,48% | 0,046118 | 89,36% | 0,079130 | 86,68% | 0,057245 | 18/33 |
| Xylolabs NVFP4-W4A4 | 1,363 GB | 0,139770 | 80,06% | 0,139092 | 82,09% | 0,217663 | 78,52% | 0,165509 | 19/33 |

Comparacion adicional reportada: W4A16 obtiene 18/33 con KL medio 0,057245, frente a llama.cpp Q4_K_M estandar con 19/33 y KL medio 0,066252. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 1,363 GB en FP4; con activaciones BF16 y overhead de vLLM, el consumo real sera mayor, pero no se proporciona una cifra de VRAM medida.
- GPU recomendadas: NVIDIA Hopper (verificado con vLLM 0.34.0 y el kernel `HummingNvFp4LinearKernel`) y NVIDIA Blackwell para aceleracion nativa W4A4.
- GPU consumer: por tamano de pesos (1,363 GB) cabe en GPUs consumer con 8 GB o mas de VRAM, aunque la informacion no confirma compatibilidad con kernels FP4 en esas GPUs.
- Opciones de despliegue: vLLM (`--quantization modelopt_fp4`), con el run guide del Model Zoo de Xylolabs. No se documenta soporte de llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles. El autor solo reporta que el modelo genero texto coherente en dos prompts greedy, con 3 y 7 tokens coincidentes antes de divergir del BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-1.8B-NVFP4 | 1,8B | no disponible | NVFP4 (W4A16/W4A4) | Apache 2.0 | Hugging Face |
| tencent/Hy-MT3-1.8B (upstream) | 1,8B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| llama.cpp Q4_K_M del mismo base | 1,8B | no disponible | Q4_K_M | Apache 2.0 | GGUF |

Frente al modelo upstream en BF16, la version NVFP4 reduce el tamano a 1,363 GB con un KL medio de 0,057245 en W4A16. Frente al Q4_K_M de llama.cpp, el W4A16 de Xylolabs obtiene mejor KL medio (0,057245 frente a 0,066252) aunque una respuesta greedy correcta menos (18/33 frente a 19/33). No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al BF16: en dos prompts greedy, solo 3 y 7 tokens coincidieron antes de divergir. Esto puede afectar a tareas sensibles a la precision.
- La variante W4A4 degrada notablemente mas que W4A16 (KL medio 0,165509 frente a 0,057245); solo debe usarse cuando la aceleracion en Blackwell compense la perdida de calidad.
- La aceleracion nativa W4A4 requiere NVIDIA Blackwell; en Hopper el modelo funciona como weight-only FP4 con activaciones BF16, sin el beneficio completo de FP4.
- El contexto no esta documentado y el ejemplo de despliegue limita `--max-model-len` a 1024 tokens; no se debe asumir una ventana mayor sin verificacion.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo upstream.
- La licencia Apache 2.0 proviene de la revision upstream fijada; las notas incluidas en el repositorio atribuyen el modelo upstream y a Xylolabs. Verificar las obligaciones de atribucion antes de uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del mismo.
- El modelo tiene 348 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente con validacion limitada por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-NVFP4
- Modelo base upstream: https://huggingface.co/tencent/Hy-MT3-1.8B
- Revision fijada del upstream: https://huggingface.co/tencent/Hy-MT3-1.8B/tree/3e6f986e50bc409f31168973183bf653b236174d
- Model card upstream: https://huggingface.co/tencent/Hy-MT3-1.8B/blob/3e6f986e50bc409f31168973183bf653b236174d/README.md
- Run guide del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/hy-mt3-1.8b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
