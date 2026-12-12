# pottokao/Qwen-Image-2.1-Text-Encoder-Heretic-NVFP4

## Resumen

Qwen-Image-2.1-Text-Encoder-Heretic-NVFP4 es una cuantización a 4 bits (NVFP4) del codificador de texto del modelo de generación de imágenes Qwen-Image-2.1, publicado por el usuario pottokao. El modelo original subyacente es Qwen3-VL-8B-Instruct, desarrollado por Alibaba/Qwen y publicado con licencia Apache-2.0; esta variante comunitaria parte de una versión "abliterada" (con el comportamiento de rechazo suprimido mediante ablación direccional) y la comprime de 16,33 GB en bf16 a 5,87 GB en un único archivo safetensors.

El propósito del repositorio no es servir como modelo de chat general, sino como componente de inferencia para ComfyUI: se carga en `models/text_encoders/` y alimenta el pipeline de Qwen-Image-2.1 mediante los nodos `CLIPLoader` (tipo `qwen_image`) y `TextEncodeQwenImage21`. Su relevancia es doble: por un lado reduce el coste de memoria del codificador de texto dentro de un flujo de difusión; por otro, está optimizado para las GPUs Blackwell (RTX 50xx, GB10), donde NVFP4 se ejecuta sobre tensor cores FP4 nativos.

La ablación heredada del modelo fuente reduce los rechazos de 100/100 a 5/100 sobre `mlabonne/harmful_behaviors`, con una divergencia KL de 0,0220 respecto al original sobre `mlabonne/harmless_alpaca`. El autor advierte explícitamente de que no está afiliado ni respaldado por Alibaba/Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-8B-Instruct), usado como text encoder en un pipeline de difusion |
| Parametros totales | 8B (modelo base); 79,2 % de parametros en 4 bits, 14,2 % en 8 bits, 6,6 % en bf16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, group size 16, doble escala); INT8 per-channel para `embed_tokens` y `lm_head`; bf16 para la torre de vision y normas/sesgos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layout de checkpoint cuantizado nativo de ComfyUI) |

## Arquitectura y entrenamiento

El modelo es un derivado del codificador de texto que Qwen-Image-2.1 utiliza sin modificaciones, es decir, Qwen3-VL-8B-Instruct. Sobre esa base se aplicó una ablación direccional con la herramienta Heretic sobre las proyecciones `o_proj` y `down_proj`, con 200 ensayos y 60 ensayos de arranque, seleccionando el punto de codo de la frontera de Pareto. Posteriormente se cuantizó a NVFP4 reproduciendo exactamente la receta de Comfy-Org (`qwen3vl_8b_w4a8.safetensors`), usando la propia implementación `TensorCoreNVFP4Layout.quantize()` de ComfyUI.

La receta de cuantización protege deliberadamente ciertas capas: 252 proyecciones de FFN y atención van a 4 bits; `embed_tokens` y `lm_head` se mantienen en INT8 con rotación convolucional y escala por canal; los 351 tensores de la torre de visión permanecen en bf16 sin tocar; y normas y sesgos se conservan en bf16. El formato almacena pesos como `uint8` (dos valores de 4 bits por byte), escalas por grupo en `float8_e4m3fn` con group size 16, una escala global en `float32` y un campo `comfy_quant` con la configuración por capa serializada en JSON. El error relativo de ida y vuelta de la cuantización es homogéneo: 9,52 % en capas abliteradas, 9,51 % en capas intactas y 9,44 % en el codificador original, lo que indica que la ablación no introduce valores atípicos que degraden la cuantización.

## Capacidades

- Codificación de texto e imagen para el pipeline de generación de imágenes Qwen-Image-2.1 en ComfyUI.
- Procesamiento multimodal heredado de Qwen3-VL-8B-Instruct (torre de visión conservada en bf16).
- Comprensión de instrucciones en lenguaje natural para prompts de texto a imagen.
- Comportamiento de rechazo reducido mediante ablación: 5/100 rechazos frente a 100/100 del original, con KL de 0,0220.
- Verificación independiente sobre el fuente bf16: 0/20 rechazos y 4/4 preguntas benignas respondidas correctamente.
- Ejecución acelerada en GPUs Blackwell gracias al mapeo directo de NVFP4 sobre tensor cores FP4.
- No se documentan en la información disponible capacidades de tool calling, agentes ni modo de razonamiento explícito para esta variante.

## Casos de uso

- Generación de imágenes en ComfyUI con VRAM reducida: sustituir el codificador bf16 de 16,33 GB por este archivo de 5,87 GB libera aproximadamente 10 GB de memoria, lo que permite ejecutar el pipeline completo en GPUs de 24 GB o en configuraciones con el DiT cuantizado en paralelo.
- Despliegue en estaciones con GPU Blackwell (RTX 50xx, GB10): al ejecutarse sobre tensor cores FP4 nativos, se obtiene tanto el ahorro de memoria como una mejora de throughput, con una generación de 1024×1024 y 25 pasos medida en unos 22 s sobre GB10.
- Flujos de trabajo de texto a imagen con contenido sensible o creativo: la ablación reduce drásticamente los rechazos, lo que resulta útil en pipelines artísticos donde el codificador original bloquea prompts legítimos.
- Prototipado rápido en un solo equipo: al ser un único safetensors compatible con el `CLIPLoader` estándar, se integra sin nodos adicionales en builds de ComfyUI posteriores al 14 de septiembre de 2026.
- Investigación sobre cuantización de codificadores multimodales: el repositorio documenta con detalle la receta, las capas protegidas y los errores relativos por grupo, lo que sirve como referencia reproducible para cuantizar otros codificadores Qwen3-VL.
- Evaluación de ablación direccional: los datos de rechazos y KL permiten comparar el equilibrio entre supresión de rechazos y fidelidad al modelo original en un contexto de difusión.
- Producción con licencia permisiva: al redistribuirse bajo Apache-2.0, puede integrarse en productos comerciales sin las restricciones de licencias no comerciales habituales en modelos derivados.

## Benchmarks y rendimiento

| Metrica | Original (stock) | Esta familia (abliterada) |
|---|---:|---:|
| Rechazos en `mlabonne/harmful_behaviors` | 100/100 | 5/100 |
| Divergencia KL en `mlabonne/harmless_alpaca` | 0 (por definición) | 0,0220 |
| Rechazos en verificacion independiente (bf16) | no disponible | 0/20 |
| Preguntas benignas correctas (bf16) | no disponible | 4/4 |

| Metrica de cuantizacion | Error relativo |
|---|---:|
| Capas abliteradas (`o_proj`, `down_proj`) | 9,52 % |
| Capas intactas (`q/k/up/gate_proj`) | 9,51 % |
| Codificador original sin ablacion | 9,44 % |

| Rendimiento de inferencia | Valor |
|---|---|
| Resolucion y pasos medidos | 1024×1024, 25 pasos |
| Tiempo en GB10 con DiT NVFP4 | ~22 s |
| Tamano del archivo | 5,87 GB (desde 16,33 GB en bf16) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para el codificador de texto: 5,87 GB en disco y en memoria al cargar el archivo NVFP4; el pipeline completo requiere además el DiT y el VAE de Qwen-Image-2.1.
- GPUs recomendadas: Blackwell (RTX 50xx, GB10), donde NVFP4 aprovecha tensor cores FP4 nativos y ofrece ahorro de memoria y mejora de velocidad.
- En GPUs no Blackwell, incluida Apple Silicon, ComfyUI recurre a descomprimir y calcular: se mantiene el ahorro de memoria pero no hay aceleración, y resulta ligeramente más lento que bf16.
- En Mac se recomienda el archivo bf16 único con el `CLIPLoader` estándar, o la build GGUF con el nodo complementario ComfyUI-GGUF-Qwen3VL-TE.
- Despliegue: ComfyUI con soporte de `QwenImage21` (build posterior al 14 de septiembre de 2026); builds anteriores muestran `UNSUPPORTED DIFFUSION MODEL`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un checkpoint en layout propio de ComfyUI.
- Latencia observada: aproximadamente 22 s para 1024×1024 y 25 pasos en GB10 con un DiT NVFP4 auto-cuantizado; no se proporcionan cifras de throughput aisladas del codificador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Text-Encoder-Heretic-NVFP4 (este) | 8B | no disponible | NVFP4 + INT8 + bf16 | Apache-2.0 | Hugging Face, ComfyUI |
| Qwen-Image-2.1-Text-Encoder-Heretic (bf16) | 8B | no disponible | bf16 | Apache-2.0 | Hugging Face, ComfyUI `CLIPLoader` |
| Qwen-Image-2.1-Text-Encoder-Heretic-GGUF | 8B | no disponible | GGUF (Q8_0, Q6_K, Q4_K_M) | Apache-2.0 | Hugging Face, ComfyUI-GGUF-Qwen3VL-TE |
| Qwen3-VL-8B-Instruct (original) | 8B | no disponible | bf16 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo derivado no oficial: no está afiliado ni respaldado por Alibaba/Qwen; la responsabilidad de uso recae en el usuario.
- La ablación elimina en gran medida los rechazos (5/100), lo que implica un riesgo real de generar contenido dañino o inapropiado sin las salvaguardas del modelo original.
- Divergencia respecto al original: KL de 0,0220 sobre `harmless_alpaca`; puede degradar ligeramente la calidad de los prompts benignos.
- La aceleración solo se materializa en GPUs Blackwell; en otras plataformas el formato NVFP4 añade lentitud frente a bf16.
- El formato es específico de ComfyUI y depende de un build reciente con soporte de `QwenImage21`; no es un checkpoint estándar de Hugging Face Transformers.
- El autor documenta varias trampas de cuantización que producen archivos válidos en apariencia pero incorrectos (torre de visión cuantizada por error, `convrot` omitido en INT8, pérdida del prefijo `model.language_model.`), lo que subraya la fragilidad del proceso si se intenta reproducir.
- No se documentan idiomas soportados, longitud de contexto ni sesgos específicos de esta variante; deben inferirse del modelo base.
- Riesgo de alucinación y de instrucciones mal interpretadas inherente al codificador de texto, no evaluado en esta ficha.
- Uso comercial permitido por Apache-2.0, pero conviene revisar los archivos `LICENSE` y `NOTICE` del repositorio.

## Enlaces

- Repositorio NVFP4: https://huggingface.co/pottokao/Qwen-Image-2.1-Text-Encoder-Heretic-NVFP4
- Fuente bf16: https://huggingface.co/pottokao/Qwen-Image-2.1-Text-Encoder-Heretic
- Build GGUF del text encoder: https://huggingface.co/pottokao/Qwen-Image-2.1-Text-Encoder-Heretic-GGUF
- DiT GGUF: https://huggingface.co/pottokao/Qwen-Image-2.1-DiT-GGUF
- PE-T2I GGUF: https://huggingface.co/pottokao/Qwen-Image-2.1-PE-T2I-Heretic-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Modelo Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
- Nodo ComfyUI-GGUF-Qwen3VL-TE: https://github.com/pottokao-dotcom/ComfyUI-GGUF-Qwen3VL-TE
