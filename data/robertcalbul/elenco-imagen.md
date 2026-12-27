# RobertCalbul/elenco-imagen

## Resumen

`RobertCalbul/elenco-imagen` es un repositorio agregador publicado en Hugging Face que reúne, sin modificaciones, ocho archivos de pesos de distintos orígenes con el objetivo de poder cargar un flujo completo de generación y edición de imágenes en ComfyUI desde un único punto. No es un modelo entrenado por el autor: se trata de un empaquetado con carpetas nombradas según la convención de ComfyUI (`diffusion_models`, `text_encoders`, `vae`, `loras`) que incluye los modelos base Qwen-Image 2512 y Qwen-Image-Edit 2511 en versiones cuantizadas en FP8, el codificador de texto Qwen2.5-VL-7B en FP8 escalado, el VAE de Qwen-Image y cuatro LoRA (dos LoRA Lightning de 4 pasos de lightx2v y dos LoRA de estilo/identidad).

El repositorio ocupa 53,7 GB y declara licencia Apache 2.0, heredada de los proyectos originales de Qwen y Comfy-Org. Su relevancia práctica es logística: simplifica la descarga, la verificación por SHA-256 y la colocación de archivos en las rutas correctas de ComfyUI para quien quiera ejecutar Qwen-Image 2512 (texto a imagen) y Qwen-Image-Edit 2511 (edición de imagen) en cuantización FP8, con aceleración Lightning de 4 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente con codificador de texto Qwen2.5-VL-7B y VAE Qwen-Image (detalles internos del UNet/DiT no disponibles en la información proporcionada) |
| Parametros totales | No disponible (el repositorio contiene 8 archivos; el tamaño agregado es de 53,7 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 E4M3FN (Qwen-Image 2512), FP8 mixta (Qwen-Image-Edit 2511), FP8 escalada (text encoder Qwen2.5-VL-7B); LoRA en FP32 y BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (safetensors) |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio. Agrupa ocho archivos copiados de terceros con revisión exacta y SHA-256 documentados en la model card: `qwen_image_2512_fp8_e4m3fn.safetensors` y `qwen_image_edit_2511_fp8mixed.safetensors` (modelos de difusión), `qwen_2.5_vl_7b_fp8_scaled.safetensors` (codificador de texto multimodal), `qwen_image_vae.safetensors` (VAE) y cuatro LoRA (`Qwen-Image-2512-Lightning-4steps-V1.0-fp32`, `Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16`, `samsung_qwen2512` y `raena_qwen_image_lora_v0.1`).

Los modelos base son Qwen-Image 2512 y Qwen-Image-Edit 2511, de la familia Qwen-Image de Alibaba, que emplean difusión de flujo en espacio latente con condicionamiento textual a través de Qwen2.5-VL-7B y un VAE propio para codificar y decodificar imágenes. Los LoRA Lightning permiten reducir la inferencia a 4 pasos de denoising. No se dispone de datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de imagen a partir de texto (text-to-image) mediante Qwen-Image 2512.
- Edición de imagen mediante Qwen-Image-Edit 2511 (imagen a imagen con instrucciones textuales).
- Aceleración a 4 pasos de muestreo mediante los LoRA Lightning, con soporte para 2512 y Edit 2511.
- Personalización opcional de estilo o identidad mediante LoRA adicionales (`samsung_qwen2512`, `raena_qwen_image_lora_v0.1`).
- Integración lista para ComfyUI con rutas y nombres de carpeta ya preparados.
- Verificación de integridad mediante SHA-256 por archivo y revisión exacta del upstream.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modos de razonamiento.

## Casos de uso

- Generación de ilustraciones y conceptos visuales en ComfyUI: cargar `qwen_image_2512_fp8_e4m3fn.safetensors`, el text encoder Qwen2.5-VL-7B FP8, el VAE y, opcionalmente, el LoRA Lightning de 4 pasos para obtener imágenes en pocas iteraciones.
- Edición de imagen por instrucciones: usar `qwen_image_edit_2511_fp8mixed.safetensors` con el LoRA Lightning correspondiente para modificar fotografías manteniendo contenido y composición.
- Aplicación de estilos o identidades consistentes: activar los LoRA de terceros (`samsung_qwen2512`, `raena_qwen_image_lora_v0.1`) en las ramas de ComfyUI para introducir estilos o personajes concretos.
- Despliegue reproducible de un flujo de generación en un solo repositorio: descargar 53,7 GB y verificar cada archivo por SHA-256 antes de colocarlo en las carpetas de ComfyUI y levantar el servidor.
- Prototipado con cuantización FP8 en GPUs de gama alta: ejecutar los modelos cuantizados en FP8 para reducir huella de memoria frente a las versiones originales no cuantizadas.
- Evaluación comparativa de modelos de difusión de Qwen: cambiar entre el modelo 2512 y el 2511 de edición usando el mismo codificador de texto y VAE.
- Pipeline de generación en producción interna: fijar las revisiones correctas y los hashes documentados para garantizar reproducibilidad en despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio completo ocupa 53,7 GB, pero no todos los archivos se cargan simultáneamente; los modelos de difusión en FP8 y el codificador textual FP8 requieren combinar sus pesos en memoria de GPU.
- GPU recomendadas: no disponibles en la información proporcionada. Los modelos en FP8 son adecuados para GPUs con soporte FP8 (familia Hopper, H100) y, con los LoRA Lightning de 4 pasos, alivian la carga computacional.
- Cabe en consumer GPU: no disponible. El tamaño de los archivos sugiere que no es viable en GPUs de gama baja, pero no hay datos confirmados.
- Opciones de despliegue: ComfyUI es el objetivo principal, dado el nombrado de carpetas. La model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card sí documenta los LoRA Lightning de 4 pasos, que reducen el número de pasos de muestreo desde los valores habituales, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantización | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `RobertCalbul/elenco-imagen` | Paquete ComfyUI (Qwen-Image 2512 + Edit 2511 + LoRA) | FP8 y LoRA FP32/BF16 | Apache 2.0 | Repositorio HF | 53,7 GB, 0 descargas, 0 likes |
| `Qwen/Qwen-Image-2512` | Modelo base de texto a imagen | No especificado | Apache 2.0 | Repositorio HF | Original, en el que se basa este paquete |
| `Qwen/Qwen-Image-Edit-2511` | Modelo base de edición | No especificado | Apache 2.0 | Repositorio HF | Original de edición |
| `lightx2v/Qwen-Image-2512-Lightning` | LoRA de 4 pasos | FP32/BF16 | Apache 2.0 | Repositorio HF | Aceleración del muestreo |

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: cualquier error, artefacto o limitación proviene de los modelos y LoRA originales, no del empaquetado.
- Sesgos conocidos: los modelos base Qwen-Image y los LoRA de estilo pueden reflejar sesgos de sus datasets de entrenamiento; no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir contenido incorrecto o inesperado; no hay métricas publicadas para cuantificarlo.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles en la model card.
- Restricciones de licencia: todos los archivos declaran Apache 2.0, lo que permite uso comercial, pero conviene verificar la licencia y condiciones de cada proyecto original enlazado.
- Producción: el repositorio tiene 0 descargas y 0 likes y se creó el 24 de diciembre de 2026; no hay evidencia pública de mantenimiento, trazabilidad más allá de los SHA-256 o soporte.
- Compatibilidad de rutas: el paquete está pensado para ComfyUI y sigue sus convenciones; usarlo fuera de ese entorno requiere renombrar o reorganizar los archivos.
- Tamaño: 53,7 GB de descarga; conviene verificar los hashes antes de cargar los pesos en GPUs.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RobertCalbul/elenco-imagen
- Modelo base Qwen/Qwen-Image-2512: https://huggingface.co/Qwen/Qwen-Image-2512
- Modelo base Qwen/Qwen-Image-Edit-2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Codificador Qwen/Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Archivos Comfy-Org/Qwen-Image_ComfyUI: https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI
- Archivos Comfy-Org/Qwen-Image-Edit_ComfyUI: https://huggingface.co/Comfy-Org/Qwen-Image-Edit_ComfyUI
- LoRA lightx2v/Qwen-Image-2512-Lightning: https://huggingface.co/lightx2v/Qwen-Image-2512-Lightning
- LoRA lightx2v/Qwen-Image-Edit-2511-Lightning: https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning
- LoRA danrisi/samsung_qwen2512: https://huggingface.co/danrisi/samsung_qwen2512
- LoRA Raelina/Raena-Qwen-Image: https://huggingface.co/Raelina/Raena-Qwen-Image
