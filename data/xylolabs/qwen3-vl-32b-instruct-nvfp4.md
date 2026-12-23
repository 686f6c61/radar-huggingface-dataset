# Xylolabs/Qwen3-VL-32B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-VL-32B-Instruct-NVFP4 es una cuantizacion NVFP4 (W4A16, `compressed-tensors` `nvfp4-pack-quantized`) del modelo multimodal Qwen/Qwen3-VL-32B-Instruct, publicada por Xylolabs. El objetivo es reducir el peso del checkpoint a 21,857 GB para facilitar el despliegue en vLLM y CUDA, manteniendo el codificador visual, los embeddings, las normas y el `lm_head` en BF16.

La cuantizacion afecta a las 448 proyecciones del decodificador de lenguaje, con grupo de cuantizacion de tamano 16, mientras que los 351 tensores del codificador visual y del proyector permanecen en BF16. El modelo base es un modelo de vision-lenguaje de 32B parametros de la familia Qwen3-VL, con licencia Apache 2.0.

Es importante senalar que la propia model card advierte de que esta build puede perder bastante precision en vLLM y SGLang debido a que algunas capas se guardaron con escalas separadas que vLLM fusiona, y recomienda usar el modelo original Qwen/Qwen3-VL-32B-Instruct hasta que se publique una build corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-lenguaje, `qwen3_vl`) |
| Parametros totales | 32B (segun nombre del modelo base; no verificado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, `nvfp4-pack-quantized`, grupo 16) en las 448 proyecciones del decodificador; BF16 en vision encoder, proyector, embeddings, normas y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `compressed-tensors`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen/Qwen3-VL-32B-Instruct (revision `0cfaf48183f5`), un modelo multimodal de la familia Qwen3-VL que procesa imagen y texto (`image-text-to-text`). La cuantizacion se aplica exclusivamente al decodificador de lenguaje: las 448 proyecciones lineales se almacenan en NVFP4 con grupo de 16, mientras que el codificador visual, el proyector, los token embeddings, las normas y el `lm_head` se mantienen en BF16.

No se dispone de informacion sobre los datos de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas del modelo base en la informacion proporcionada. La innovacion tecnica de esta ficha es la propia cuantizacion NVFP4 orientada a vLLM y CUDA, con escalas por grupo de 16.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, etiqueta `conversational`).
- Comprension de imagen y texto combinados (modelo de vision-lenguaje).
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Asistente multimodal conversacional: el modelo puede gestionar dialogos con imagenes y texto en entornos de investigacion, siempre que se use la build corregida o el modelo original, dado el aviso de perdida de precision en esta build.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o documentos escaneados combinando entrada visual y textual.
- Prototipado de pipelines de vision-lenguaje en vLLM: la cuantizacion NVFP4 reduce el peso a 21,857 GB, lo que facilita pruebas en infraestructura con memoria limitada.
- Evaluacion de cuantizacion: comparar la divergencia KL frente a la referencia BF16 en tareas de texto y chat (WikiText-2, chat, held-out).
- Despliegue en CUDA con `compressed-tensors`: integracion en servidores que ya usan vLLM con soporte NVFP4.
- Investigacion sobre cuantizacion de modelos multimodales: analizar el impacto de cuantizar solo el decodificador y mantener el codificador visual en BF16.

## Benchmarks y rendimiento

La model card publica metricas de precision de la cuantizacion medidas en NVIDIA H200 frente a la referencia BF16 de PyTorch:

| Quant | Size | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Ans33 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 21.857 GB | 0.013255 | 0.010141 | 0.011924 | 0.011773 | 96.02% | 32/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card advierte ademas de que esta build puede perder bastante precision en vLLM y SGLang por la fusion de escalas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 21,857 GB en NVFP4, por lo que se necesita al menos esa cantidad de memoria mas overhead de activaciones y KV cache.
- GPU recomendadas: la model card menciona NVIDIA H200 para las mediciones de precision; no se detallan otras GPU recomendadas.
- Cabe en consumer GPU: no disponible (no se especifica).
- Opciones de despliegue: vLLM (soporte NVFP4 y CUDA) y `compressed-tensors`; la model card menciona tambien SGLang, aunque advierte de perdida de precision en ambos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-32B-Instruct-NVFP4 | 32B | no disponible | NVFP4 W4A16 (21,857 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4 | 30B (A3B) | no disponible | NVFP4 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-8B-Instruct-NVFP4 | 8B | no disponible | NVFP4 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte explicitamente de que esta build puede perder bastante precision en vLLM y SGLang porque algunas capas se guardaron con escalas separadas que vLLM fusiona; recomienda usar el modelo original Qwen/Qwen3-VL-32B-Instruct hasta que se publique una build corregida.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible (idiomas no especificados).
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales adicionales conocidas.
- Caveat para produccion: el aviso de perdida de precision en vLLM/SGLang hace que esta build no sea recomendable para produccion en su estado actual.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Checkpoints relacionados:
  - https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4
  - https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4
  - https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4
  - https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
