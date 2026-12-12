# pottokao/Qwen-Image-2.1-Text-Encoder-Heretic-W4A8

## Resumen

Qwen-Image-2.1 Text Encoder Heretic W4A8 es una compilación cuantizada del codificador de texto del modelo de generación de imágenes Qwen-Image-2.1 de Alibaba/Qwen, derivada por el usuario pottokao a partir de una versión "abliterada" (con las respuestas de rechazo suprimidas) del modelo Qwen3-VL-8B-Instruct. El modelo original actúa como codificador de texto dentro del pipeline de difusión de Qwen-Image-2.1, y esta versión mantiene esa función mientras reduce el peso del fichero de 16,33 GB en bf16 a 5,88 GB mediante cuantización asimétrica W4A8 (pesos de 4 bits, activaciones de 8 bits) con rotación convolucional y codebook de Lloyd-Max.

La relevancia de esta ficha es doble: por un lado, es una pieza práctica para usuarios de ComfyUI que quieren ejecutar Qwen-Image-2.1 en GPUs con VRAM limitada; por otro, es un caso interesante de ingeniería de cuantización, ya que el autor documenta con detalle el esquema de protección de capas (torre de visión en bf16, embeddings y lm_head en INT8) y verifica byte a byte contra la build oficial de Comfy-Org. El modelo base es Qwen3-VL-8B-Instruct, un transformer multimodal de 8 mil millones de parámetros con capacidades de visión y lenguaje.

No se dispone de información sobre el pipeline de Hugging Face ni sobre los idiomas soportados en la model card proporcionada. La licencia es Apache-2.0, heredada del modelo original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-8B-Instruct), adaptado como codificador de texto |
| Parametros totales | 8 mil millones (modelo base Qwen3-VL-8B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8: pesos de 4 bits empaquetados, activaciones INT8, escalas per-grupo (float8_e4m3fn) y per-canal (float32), codebook Lloyd-Max, rotación convolucional |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`qwen3vl_8b_w4a8_heretic.safetensors`, 5,88 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del codificador de texto de Qwen-Image-2.1, que a su vez es Qwen3-VL-8B-Instruct sin modificaciones. Se trata de un transformer multimodal con torre de visión y capacidades de lenguaje, utilizado en el pipeline de generación de imágenes para codificar las instrucciones textuales. La versión "Heretic" aplica una ablación direccional sobre las proyecciones `o_proj` y `down_proj` mediante la herramienta Heretic, con 200 ensayos y 60 ensayos de arranque, seleccionando el punto de rodilla de la frontera de Pareto. El resultado reduce los rechazos de 100/100 a 5/100 en el conjunto `mlabonne/harmful_behaviors`, con una divergencia KL de 0,0220 medida en `mlabonne/harmless_alpaca`.

La cuantización W4A8 se decodifica a partir del fichero oficial `qwen3vl_8b_w4a8.safetensors` de Comfy-Org y se reproduce exactamente: 252 proyecciones de FFN y atención en 4 bits, `embed_tokens` y `lm_head` en INT8 con rotación convolucional, y la torre de visión (351 tensores) intacta en bf16. El 79,2 % de los parámetros van a 4 bits, el 14,2 % a 8 bits y el 6,6 % permanecen en bf16. El autor verifica que el error de ida y vuelta de NVFP4 es del 9,52 % en capas abliteradas frente al 9,51 % en capas intactas y el 9,44 % en el codificador original, lo que demuestra que la ablación no introduce valores atípicos que interfieran con la cuantización.

## Capacidades

- Codificación de texto para el pipeline de generación de imágenes Qwen-Image-2.1 en ComfyUI.
- Procesamiento multimodal: conserva la torre de visión en bf16, aunque su uso principal es como codificador de texto.
- Generación de representaciones textuales para difusión, con soporte de instrucciones en lenguaje natural.
- Integración con el nodo `CLIPLoader` de ComfyUI con tipo `qwen_image` y el nodo `TextEncodeQwenImage21`.
- Compatibilidad con el formato de cuantización oficial de Comfy-Org, lo que permite sustituir el fichero sin cambiar el flujo de trabajo.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Generación de imágenes en ComfyUI con VRAM limitada: al reducir el codificador de texto de 16,33 GB a 5,88 GB, permite cargar Qwen-Image-2.1 en GPUs con menos memoria, manteniendo el resto del pipeline en el mismo flujo de trabajo.
- Sustitución directa del codificador oficial: al usar el mismo esquema de cuantización que Comfy-Org, se puede reemplazar el fichero en `ComfyUI/models/text_encoders/` sin modificar los nodos ni los parámetros del grafo.
- Pruebas de pipelines de difusión en entornos de investigación: el formato safetensors y la compatibilidad con `CLIPLoader` facilitan la experimentación con distintas configuraciones de cuantización.
- Despliegue en estaciones de trabajo con una sola GPU consumer: el tamaño de 5,88 GB permite cargar el codificador junto con el modelo de difusión en GPUs de 24 GB o menos, dependiendo del resto del pipeline.
- Evaluación de los efectos de la ablación en la calidad de generación: al estar disponible la versión bf16 y la cuantizada, se puede comparar el impacto de la supresión de rechazos en las imágenes generadas.
- Flujos de trabajo con GGUF en Apple Silicon: aunque esta build W4A8 no está acelerada en Mac, el autor ofrece una build GGUF equivalente para entornos sin CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de generación de texto o imagen en la información disponible. Los únicos datos cuantitativos son las métricas de ablación y de error de cuantización:

| Metrica | Valor |
|---|---|
| Rechazos (codificador original) | 100/100 |
| Rechazos (esta familia) | 5/100 |
| Divergencia KL (esta familia) | 0,0220 |
| Error relativo NVFP4 en capas abliteradas | 9,52 % |
| Error relativo NVFP4 en capas intactas | 9,51 % |
| Error relativo NVFP4 en codificador original | 9,44 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB para el fichero de pesos en W4A8, más la memoria adicional para activaciones y el resto del pipeline de difusión.
- GPU recomendadas: cualquier GPU CUDA compatible con los kernels de ComfyUI; no se especifican modelos concretos.
- Cabe en GPU consumer: sí, el fichero de 5,88 GB permite cargarlo en GPUs de 8 GB o más, aunque el pipeline completo de Qwen-Image-2.1 requiere más memoria.
- Opciones de despliegue: ComfyUI con `CLIPLoader` (tipo `qwen_image`) y el nodo `TextEncodeQwenImage21`; requiere una build de ComfyUI con soporte para `QwenImage21` (fusionado después del 14 de septiembre de 2026).
- Latencia y throughput: no disponibles.
- Nota: no está acelerado en Apple Silicon debido a los kernels CUDA; para Mac se recomienda la build GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1 Text Encoder Heretic W4A8 (este) | 8B | no disponible | safetensors W4A8, 5,88 GB | Apache-2.0 | Hugging Face |
| Qwen-Image-2.1 Text Encoder Heretic int8-convrot | 8B | no disponible | safetensors INT8 | Apache-2.0 | Hugging Face |
| Qwen-Image-2.1 Text Encoder Heretic GGUF | 8B | no disponible | GGUF (Q8_0, Q6_K, Q4_K_M) | Apache-2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct (original) | 8B | no disponible | safetensors bf16, 16,33 GB | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La ablación elimina la mayoría de los rechazos (de 100/100 a 5/100), lo que puede producir respuestas no filtradas en contextos sensibles; el uso en producción debe considerar salvaguardas adicionales.
- El modelo no está afiliado ni respaldado por Alibaba/Qwen; es una derivación comunitaria.
- La cuantización W4A8 puede introducir pérdida de calidad frente al bf16 original, aunque el autor mide un error de ida y vuelta similar al del codificador sin ablación.
- No está acelerado en Apple Silicon; en Mac es necesario usar la build GGUF.
- Requiere una versión de ComfyUI con soporte para `QwenImage21` (posterior al 14 de septiembre de 2026); versiones anteriores no cargarán el modelo correctamente.
- Al ser un modelo completo (no destilado), requiere entre 20 y 30 pasos para obtener buena calidad; configuraciones de pocos pasos producen resultados borrosos.
- No se dispone de información sobre sesgos, idiomas soportados ni limitaciones de contexto en la documentación proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del modelo original.

## Enlaces

- [Hugging Face: pottokao/Qwen-Image-2.1-Text-Encoder-Heretic-W4A8](https://huggingface.co/pottokao/Qwen-Image-2.1-Text-Encoder-Heretic-W4A8)
- [Modelo base: pottokao/Qwen-Image-2.1-Text-Encoder-Heretic](https://huggingface.co/pottokao/Qwen-Image-2.1-Text-Encoder-Heretic)
- [Modelo original: Qwen/Qwen3-VL-8B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct)
- [Modelo de imagen: Qwen/Qwen-Image-2.1](https://huggingface.co/Qwen/Qwen-Image-2.1)
- [Build GGUF del codificador de texto](https://huggingface.co/pottokao/Qwen-Image-2.1-Text-Encoder-Heretic-GGUF)
- [Build GGUF del DiT](https://huggingface.co/pottokao/Qwen-Image-2.1-DiT-GGUF)
- [Build GGUF PE-T2I](https://huggingface.co/pottokao/Qwen-Image-2.1-PE-T2I-Heretic-GGUF)
- [Build int8-convrot](https://huggingface.co/pottokao/Qwen-Image-2.1-Text-Encoder-Heretic-int8-convrot)
- [Heretic (herramienta de ablación)](https://github.com/p-e-w/heretic)
