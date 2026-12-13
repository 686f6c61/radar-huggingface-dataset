# Xylolabs/Qwen3-VL-32B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-VL-32B-Instruct-NVFP4 es una cuantizacion NVFP4 del modelo multimodal Qwen/Qwen3-VL-32B-Instruct, publicada por Xylolabs. Se trata de un checkpoint de pesos comprimidos (formato `compressed-tensors`, esquema `nvfp4-pack-quantized`, W4A16) pensado para servir el modelo con vLLM sobre GPUs CUDA con soporte de FP4, principalmente la generacion Hopper y Blackwell. El modelo base es un transformer vision-language de Qwen, con un decodificador de lenguaje de 32B parametros y un codificador visual separado, y esta disenado para tareas image-text-to-text conversacionales.

La relevancia de esta ficha es practica: reduce el peso del checkpoint a 21,857 GB (frente a los aproximadamente 64 GB en BF16 de un modelo de 32B), manteniendo el codificador visual, los embeddings, las normas y la cabeza de salida en BF16. Esto permite desplegar un modelo multimodal de 32B en menos GPUs o en GPUs con menos memoria, con una degradacion de calidad medida por divergencia KL frente a la referencia BF16.

No se dispone de informacion publicada sobre el numero exacto de parametros, la longitud de contexto nativa ni la composicion del dataset de entrenamiento en la informacion proporcionada; esos datos deben consultarse en la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3-VL): decodificador de lenguaje + codificador visual y proyector multimodal |
| Parametros totales | no disponible (el recuento del Hub figura sin verificar; no se infiere del tamano de pesos) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (group size 16) en las 448 proyecciones del decodificador; BF16 en 351 tensores de vision y proyector, embeddings, normas y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo Qwen3-VL-32B-Instruct. La arquitectura subyacente es la de Qwen3-VL: un codificador visual que procesa imagenes y las proyecta al espacio del decodificador de lenguaje, que genera la respuesta de forma autoregresiva. En esta version cuantizada, todas las proyecciones lineales del decodificador de lenguaje (448 tensores) se almacenan en NVFP4 con tamano de grupo 16 y se descomprimen a BF16 para el computo de activaciones (esquema W4A16). Los 351 tensores del codificador visual y del proyector, los embeddings de tokens, las capas de normalizacion y la cabeza `lm_head` permanecen en BF16, lo que preserva la calidad de la representacion visual y de la salida.

No se documenta en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO). La model card de esta cuantizacion solo describe el procedimiento de compresion y su evaluacion; para detalles de entrenamiento hay que remitirse a la model card de Qwen/Qwen3-VL-32B-Instruct.

## Capacidades

- Generacion de texto conversacional en formato image-text-to-text (pipeline `image-text-to-text`).
- Comprension de imagenes combinada con razonamiento textual, al conservar el codificador visual completo en BF16.
- Conversacion multi-turno (tag `conversational`).
- Capacidades de codigo, matematicas y razonamiento heredadas del modelo base Qwen3-VL-32B-Instruct (no se detallan en la informacion proporcionada).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para este checkpoint.
- Capacidades multilingues: no disponibles (el campo de idiomas figura como no disponible).
- Modo thinking u otras capacidades especiales: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia multimodal en produccion con vLLM: el checkpoint esta pensado para `vllm serve` con `--dtype bfloat16`, de modo que se puede desplegar como endpoint OpenAI-compatible para preguntas sobre imagenes y texto.
- Analisis de documentos y capturas: al mantener el codificador visual en BF16, es adecuado para extraer informacion de imagenes de documentos, formularios o pantallas en flujos de back office.
- Asistentes conversacionales con entrada visual: conversaciones multi-turno donde el usuario adjunta imagenes (soporte, diagnostico visual, descripcion de productos).
- Reduccion de coste de despliegue en clusters Hopper/Blackwell: al ocupar 21,857 GB en disco y requerir menos memoria que el checkpoint BF16, permite servir un modelo de 32B en menos GPUs o liberar memoria para cache KV y concurrencia.
- Evaluacion y prototipado de pipelines VLM: util para equipos que quieren probar un VLM de 32B en infraestructura con FP4 antes de comprometerse con el modelo completo en BF16.
- Generacion de codigo asistida por capturas de pantalla: el modelo puede recibir imagenes de interfaces o errores y producir explicaciones o parches de codigo, siempre que el modelo base soporte esa tarea.
- Despliegue en entornos con presupuesto de memoria ajustado: al cuantizar solo el decodificador, se conserva la fidelidad visual mientras se reduce el peso dominante del modelo.

## Benchmarks y rendimiento

La model card publica una evaluacion de fidelidad de la cuantizacion frente a la referencia BF16 en PyTorch sobre NVIDIA H200, medida como divergencia KL en WikiText-2, chat y texto reservado, ademas de Top-1 y aciertos en 33 preguntas.

| Modo | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Ans33 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 21,857 GB | 0,013255 | 0,010141 | 0,011924 | 0,011773 | 96,02% | 32/33 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, MMMU, etc.) para este checkpoint ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 21,857 GB; a ello hay que sumar la cache KV y el overhead de ejecucion de vLLM. No se dispone de una cifra oficial de VRAM total.
- GPU recomendadas: NVIDIA H200 (usada para la evaluacion) y GPUs con soporte de FP4 (familia Blackwell). La model card indica compatibilidad con vLLM y CUDA, sin detallar que generaciones concretas soportan el kernel NVFP4.
- GPU de consumo: no confirmado; el esquema NVFP4 requiere soporte de hardware/kernels especifico, por lo que no se garantiza su funcionamiento en RTX de consumo.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Qwen3-VL-32B-Instruct-NVFP4 --dtype bfloat16`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-32B-Instruct-NVFP4 | no disponible (base 32B) | no disponible | NVFP4 W4A16, 21,857 GB | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-VL-32B-Instruct (base) | 32B (segun nombre) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4 | no disponible (MoE 30B-A3B) | no disponible | NVFP4 | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-8B-Instruct-NVFP4 | no disponible (8B) | no disponible | NVFP4 | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y a otras cuantizaciones NVFP4 del mismo autor, ya que no se dispone de datos de rendimiento de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una degradacion medible: divergencia KL media de 0,011773 y Top-1 del 96,02% frente a la referencia BF16, lo que implica un 3,98% de perdida de coincidencia en la metrica Top-1.
- Solo se cuantiza el decodificador; el codificador visual, el proyector, los embeddings, las normas y `lm_head` quedan en BF16, por lo que el ahorro de memoria es menor que el de una cuantizacion completa.
- Requiere vLLM y hardware CUDA con soporte de NVFP4; no se documenta compatibilidad con llama.cpp, Ollama, TGI ni GPUs de consumo.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto de este checkpoint; deben evaluarse sobre el modelo base.
- El campo de idiomas figura como no disponible, por lo que no se puede confirmar el soporte multilingue.
- Aunque la licencia es Apache 2.0, conviene revisar los ficheros LICENSE y NOTICE del repositorio y la licencia del modelo base antes de uso comercial.
- El recuento de parametros del Hub figura sin verificar; no debe usarse para estimar VRAM ni tamano real del modelo.
- El checkpoint se publico con 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3-VL-32B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- Variante MoE: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4
- Variante 8B: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4
- Variante 4B: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4
- Variante 2B: https://huggingface.co/Xylolabs/Qwen3-VL-2B-Instruct-NVFP4
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
