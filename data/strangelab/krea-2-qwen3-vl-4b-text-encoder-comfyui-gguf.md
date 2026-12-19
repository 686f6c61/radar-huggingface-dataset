# strangelab/Krea-2-Qwen3-VL-4B-Text-Encoder-ComfyUI-GGUF

## Resumen

Krea 2 Qwen3-VL-4B Text Encoder ComfyUI GGUF es una cuantización en formato GGUF del codificador de texto Qwen3-VL-4B-Instruct, empaquetada por el usuario strangelab para su uso como encoder de prompts en los flujos de trabajo de Krea 2 dentro de ComfyUI. El modelo base, Qwen3-VL-4B-Instruct, es un transformer multimodal de aproximadamente 4.400 millones de parámetros desarrollado por Qwen (Alibaba), que combina un backbone de lenguaje con una torre de visión.

El propósito de esta ficha no es la generación de texto conversacional, sino servir como encoder de condición para modelos de difusión Krea 2: transforma prompts textuales e imágenes de referencia en embeddings que alimentan al modelo de difusión. La aportación concreta de esta versión es reducir el peso del encoder de 5,24 GB (FP8) a 3,75 GB en un único fichero GGUF, manteniendo la torre de visión integrada y sin necesidad de un fichero mmproj separado, con una similitud coseno media de 0,9953 frente a BF16 en prompts de texto.

El modelo se publica bajo licencia Apache 2.0, soporta inglés y chino, y está orientado específicamente al plugin ComfyUI-GGUF. Su relevancia actual radica en que permite ejecutar el pipeline completo de Krea 2 en equipos con VRAM limitada, incluido hardware Apple Silicon en CPU, con una pérdida de fidelidad de embeddings muy contenida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-4B-Instruct): backbone de lenguaje más torre de visión |
| Parametros totales | 4.437.815.808 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M en bloques de lenguaje 0-16 con matrices Q8_0 (119 matrices), torre de visión en Q8_0 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único de 3.752.356.224 bytes) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen3-VL-4B-Instruct original. La arquitectura subyacente es un transformer multimodal con un backbone de lenguaje de 4.400 millones de parámetros y una torre de visión que procesa imágenes de referencia. En esta versión GGUF, el autor ha aplicado una cuantización mixta: los bloques de lenguaje 0-16 usan Q4_K_M, mientras que 119 matrices se mantienen en Q8_0, y la torre de visión completa se empaqueta en Q8_0 bajo los nombres de tensor que espera ComfyUI, con los pesos de patch reensamblados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La innovación técnica destacable de esta ficha es el empaquetado en un único fichero GGUF que incluye la torre de visión, lo que evita el fichero mmproj separado y corrige un problema de detección: si el loader interpreta el fichero como un modelo de texto plano, Krea 2 reporta 2.560 características en lugar de 30.720. El autor verificó que su fichero suministra las doce capas necesarias, mientras que los ficheros separados de Qwen con el loader de city96 reproducían el fallo.

## Capacidades

- Codificación de prompts textuales para modelos de difusión Krea 2, generando embeddings de 30.720 características por posición.
- Codificación de imágenes de referencia (torre de visión integrada) para tareas de estilo y edición, mediante el nodo TextEncodeQwenImageEditPlus.
- Generación de texto auxiliar mediante TextGenerateV2, con muestreo y modo thinking desactivables.
- Soporte de conversación multi-turno heredado del modelo base (etiqueta conversational).
- Capacidades multilingües limitadas a inglés y chino.
- Integración con el plugin ComfyUI-GGUF mediante el nodo CLIPLoader (GGUF) con tipo krea2.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Generación de imágenes texto-a-imagen en ComfyUI: sustituir el encoder FP8 de 5,24 GB por este GGUF de 3,75 GB en la plantilla Krea 2 Turbo, conectando el CLIPLoader (GGUF) a CLIPTextEncode y TextGenerateV2 para reducir el consumo de VRAM sin cambiar el modelo de difusión ni el VAE.
- Edición guiada por imagen de referencia: usar la torre de visión integrada con TextEncodeQwenImageEditPlus para transferir colores o estilo de una foto a una generación, sin fichero mmproj adicional, con una similitud coseno media de 0,9909 frente a BF16 en ocho fotos Kodak.
- Despliegue en equipos con VRAM limitada: ejecutar el encoder en CPU (mediana de 3,07 segundos por imagen en Apple M4) o en GPU consumer, liberando memoria para el modelo de difusión y el VAE.
- Pipelines de generación por lotes en servidores sin GPU dedicada: codificar prompts y referencias en CPU con latencias de unos 3 segundos por imagen, adecuado para procesos offline de producción de imágenes.
- Prototipado de flujos Krea 2 en estaciones de trabajo con tarjetas de 8-12 GB: el ahorro de 1,49 GB respecto al encoder FP8 permite cargar el pipeline completo en configuraciones ajustadas.
- Evaluación y comparación de encoders: usar las métricas de similitud coseno publicadas (0,9953 en texto, 0,9909 en imagen) como referencia para validar sustituciones de encoder en flujos existentes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en ComfyUI 0.49.0 sobre CPU Apple M4, con cinco prompts de texto y ocho fotos Kodak reservadas (03, 05, 08, 10, 12, 13, 16 y 20). Solo encoder, sin muestreo de difusión.

| Metrica | Valor |
|---|---|
| Tamano del fichero GGUF único (bytes) | 3.752.356.224 |
| Tamano del fichero FP8 de ComfyUI (bytes) | 5.242.467.968 |
| Tamano del fichero INT8 de ComfyUI (bytes) | 4.858.559.240 |
| Coseno medio vs BF16, cinco prompts de texto | 0,995341 |
| Coseno medio de tensor completo vs BF16, ocho fotos | 0,99088 |
| Coseno mínimo de tensor completo vs BF16, ocho fotos | 0,945327 |
| Mediana de segundos por foto en CPU, ocho llamadas | 3,0658 |
| Coseno medio INT8 vs BF16, mismas ocho entradas | 0,999876 |

Comparativa de encoders publicada por el autor en el mismo test de fotos:

| Encoder | Descarga | Coseno medio | Coseno mínimo | Mediana (s) |
|---|---:|---:|---:|---:|
| Q4_K_M con visión Q8 | 2,95 GB | 0,9203 | 0,4001 | 3,52 |
| Este fichero mixto | 3,75 GB | 0,9909 | 0,9453 | 3,07 |
| INT8 rotado de serie | 4,86 GB | 0,9999 | 0,9998 | 3,70 |
| Referencia BF16 | 8,88 GB | 1,0000 | 1,0000 | 2,31 |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 3,75 GB; en GPU se recomienda al menos 5-6 GB de VRAM libres para el encoder, dejando espacio para el modelo de difusión y el VAE del pipeline Krea 2.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100). El autor no publica requisitos específicos de GPU.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más, siempre que el resto del pipeline se ajuste a la VRAM restante.
- Ejecución en CPU: verificada en Apple M4 con una mediana de 3,07 segundos por imagen de referencia.
- Opciones de despliegue: ComfyUI con el plugin ComfyUI-GGUF (nodo CLIPLoader GGUF, tipo krea2) y ComfyUI v0.49.0 como versión probada. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este uso como encoder.
- Latencia y throughput: 3,07 segundos medianos por imagen en CPU M4; no hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Coseno medio (fotos) | Licencia |
|---|---|---|---|---|---|
| Este fichero (strangelab) | 4,44 B | GGUF mixto Q4_K_M/Q8_0 | 3,75 GB | 0,9909 | Apache 2.0 |
| Encoder FP8 de ComfyUI | 4,44 B | safetensors FP8 | 5,24 GB | no disponible | Apache 2.0 |
| Encoder INT8 de ComfyUI | 4,44 B | safetensors INT8 | 4,86 GB | 0,9999 | Apache 2.0 |
| Qwen3-VL-4B-Instruct GGUF (oficial) | 4,44 B | GGUF | no disponible | no disponible | Apache 2.0 |
| Referencia BF16 | 4,44 B | safetensors BF16 | 8,88 GB | 1,0000 | Apache 2.0 |

## Limitaciones y advertencias

- El fichero está diseñado específicamente para el plugin ComfyUI-GGUF y el pipeline Krea 2; para aplicaciones de chat se recomienda usar los ficheros originales de Qwen.
- Si el loader detecta el modelo como texto plano, Krea 2 reporta 2.560 características en lugar de 30.720; es necesario seleccionar el tipo krea2 en CLIPLoader (GGUF).
- En el test de fotos, el coseno mínimo baja a 0,9453 (foto 12), por debajo del 0,9998 del INT8 de serie; si la fidelidad es crítica y hay espacio para 4,86 GB, el autor recomienda el INT8.
- Los benchmarks son declarados por el autor y no están verificados; se ejecutaron solo en CPU Apple M4 y con ocho imágenes de referencia.
- El modelo base está entrenado principalmente en inglés y chino; el rendimiento en otros idiomas no está documentado.
- No hay información sobre sesgos, tasa de alucinación ni comportamiento en contextos largos para esta cuantización.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero debe conservarse el aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Krea-2-Qwen3-VL-4B-Text-Encoder-ComfyUI-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- Plugin ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF/tree/6ea2651e7df66d7585f6ffee804b20e92fb38b8a
- Loader alternativo ChrisColeTech: https://github.com/ChrisColeTech/ComfyUI-GGUF-Loader/tree/109a281b1a49570cb708f8543efea6383baba40a
- ComfyUI v0.49.0: https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.49.0
- Encoders INT8 de Comfy-Org: https://huggingface.co/Comfy-Org/Krea-2/tree/main/text_encoders
- Dataset Kodak: https://huggingface.co/datasets/msdkhairi/kodak
- Plantilla texto Krea 2 Turbo: https://raw.githubusercontent.com/Comfy-Org/workflow_templates/b6cb76fd3a58c9ef8d7e8884cb8b32e3507623b9/templates/image_krea2_turbo_t2i.json
- Plantilla Image Style Reference: https://raw.githubusercontent.com/Comfy-Org/workflow_templates/b6cb76fd3a58c9ef8d7e8884cb8b32e3507623b9/templates/image_krea2_turbo_int8_image_style_reference.json
- Documentación de subgrafos en ComfyUI: https://docs.comfy.org/interface/features/subgraph
