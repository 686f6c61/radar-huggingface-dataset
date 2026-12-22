# Xylolabs/Qwen3-32B-NVFP4

## Resumen

Qwen3-32B-NVFP4 es una version cuantizada en formato NVFP4 del modelo Qwen/Qwen3-32B, publicada por Xylolabs. Se trata de un checkpoint de generacion de texto de 32.000 millones de parametros, derivado del modelo base mediante la herramienta ModelOpt de NVIDIA con el esquema W4A16_NVFP4 (pesos en 4 bits, activaciones en 16 bits), manteniendo en BF16 las capas `embed_tokens`, `lm_head` y las normalizaciones de capa. El repositorio ocupa 20,666 GB repartidos en 5 shards.

La relevancia de esta build radica en que reduce el peso del modelo respecto al BF16 original para facilitar el despliegue en GPUs con soporte NVFP4 (arquitecturas Blackwell de NVIDIA). Sin embargo, la propia model card advierte de un problema conocido: algunas capas se guardaron con escalas separadas que vLLM fusiona, lo que provoca perdida de precision en vLLM y SGLang. El autor recomienda usar el modelo original hasta publicar una build corregida.

El modelo hereda las capacidades de Qwen3-32B (razonamiento, generacion de codigo, matematicas, tool calling y modo thinking), pero al ser una cuantizacion de terceros no dispone de documentacion propia sobre idiomas, contexto o entrenamiento; esos datos deben consultarse en la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-32B; detalles no disponibles en esta ficha) |
| Parametros totales | 32.000 millones (modelo base Qwen3-32B; recuento no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en esta ficha (consultar Qwen/Qwen3-32B) |
| Tipos de cuantizacion | NVFP4 (W4A16_NVFP4, ModelOpt); pesos en 4 bits, activaciones en 16 bits; `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 20,666 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo Qwen/Qwen3-32B (revision `9216db5781bf21249d130ec9da846c4624c16137`). La cuantizacion se realizo con ModelOpt de NVIDIA en el esquema W4A16_NVFP4: los pesos de las capas lineales se almacenan en NVFP4 (4 bits con escalas de bloque), mientras que las activaciones permanecen en 16 bits. Las capas `embed_tokens`, `lm_head` y las normalizaciones de capa se conservan en BF16 para preservar la precision en los extremos de la red.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base en la documentacion proporcionada (numero de tokens, composicion del dataset, RLHF/DPO, innovaciones como decodificacion especulativa o atencion lineal). Esos datos deben consultarse en la model card de Qwen/Qwen3-32B. La model card de esta build solo documenta el proceso de cuantizacion y las mediciones de fidelidad frente al BF16 original.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`).
- Razonamiento y modo thinking heredados de Qwen3-32B (etiquetas think presentes en el modelo base).
- Generacion de codigo y resolucion de problemas matematicos, segun las capacidades del modelo base.
- Soporte de tool calling / function calling, heredado de Qwen3-32B.
- Capacidades multilingues: no documentadas en esta ficha; consultar el modelo base.
- Compatible con endpoints y text-generation-inference segun los tags del repositorio.
- Capacidades de vision o audio: no disponibles (modelo de texto).

## Casos de uso

- Despliegue en infraestructura NVIDIA Blackwell con soporte nativo NVFP4: el checkpoint reduce el peso a 20,666 GB, lo que permite servir el modelo en GPUs con menos memoria que el BF16 original, siempre que se resuelva la advertencia sobre vLLM y SGLang.
- Evaluacion de fidelidad de cuantizacion: util como referencia para medir la degradacion de KL y top-1 frente al BF16 en tareas de WikiText-2, chat y texto reservado, con los datos publicados por el autor.
- Prototipado de asistentes conversacionales en entornos de investigacion donde se quiera comparar el comportamiento de Qwen3-32B en 4 bits frente a 16 bits.
- Generacion de codigo en pipelines internos: al heredar las capacidades de Qwen3-32B, puede integrarse en flujos de autocompletado o revision de codigo, aunque con la cautela de la perdida de precision en vLLM/SGLang.
- Experimentos de tool calling y agentes multi-paso en laboratorio, aprovechando las capacidades del modelo base, con la advertencia de validar la salida frente al BF16.
- Benchmarking de kernels NVFP4 y comparativas de rendimiento entre motores de inferencia (PyTorch/transformers frente a vLLM o SGLang) para estudiar el impacto de la fusion de escalas.
- Fine-tuning o adaptacion ligera sobre una base cuantizada en 4 bits en entornos con restricciones de memoria, siempre que la herramienta de entrenamiento soporte NVFP4.

## Benchmarks y rendimiento

El autor publica mediciones de fidelidad frente al BF16 en NVIDIA H200 (PyTorch, `transformers 5.27.0`, W4A16):

| Metrica | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (20,666 GB) | 0.048747 | 90.72% | 0.036234 | 94.07% | 0.030479 | 92.92% | 38/40 (BF16: 39/40) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,7 GB solo para los pesos en NVFP4; hay que sumar la memoria de activaciones, KV cache y overhead del runtime, por lo que se recomienda al menos 24-32 GB de VRAM para contexto moderado.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones) y GPUs Blackwell con soporte NVFP4; en arquitecturas anteriores el soporte NVFP4 puede no estar disponible o requerir emulacion.
- Cabe en GPU consumer: no hay datos confirmados; el peso de 20,7 GB supera la VRAM de la mayoria de GPUs consumer actuales (RTX 4090 con 24 GB queda muy justa y depende del soporte NVFP4).
- Opciones de despliegue: transformers (verificado por el autor), vLLM y SGLang (ambos con advertencia de perdida de precision por fusion de escalas), text-generation-inference segun los tags del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-32B-NVFP4 | 32B (base) | No disponible | NVFP4 W4A16 | Apache 2.0 | Build de terceros con advertencia de precision en vLLM/SGLang |
| Qwen/Qwen3-32B | 32B | No disponible en esta ficha | BF16 | Apache 2.0 | Modelo original recomendado por el propio autor |
| Otras cuantizaciones de Qwen3-32B (GPTQ, AWQ, GGUF) | 32B (base) | No disponible | 4-8 bits | Apache 2.0 | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Advertencia critica del autor: esta build puede perder mucha precision en vLLM y SGLang porque algunas capas se guardaron con escalas separadas que vLLM fusiona. Hasta que se publique una build corregida, el autor recomienda usar Qwen/Qwen3-32B.
- La cuantizacion NVFP4 requiere hardware con soporte nativo (Blackwell); en otras GPUs el rendimiento o la precision pueden degradarse.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen3-32B; no documentados en esta ficha.
- Idiomas soportados no documentados; consultar la model card del modelo base.
- Longitud de contexto no documentada en esta ficha; consultar el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la fidelidad de la build en produccion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Repositorio con pocas descargas (357) y sin likes, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-32B-NVFP4/blob/main/NOTICE
