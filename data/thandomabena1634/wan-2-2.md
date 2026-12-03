# thandomabena1634/Wan-2.2

## Resumen

Wan 2.2 es una familia de modelos de difusión para generación y edición de vídeo desarrollada originalmente por Wan-AI (Alibaba), empaquetada en este repositorio por el usuario thandomabena1634 como un conjunto de archivos "single-file" listos para su uso en ComfyUI. El repositorio no contiene un modelo nuevo entrenado por el autor, sino una recopilación de pesos derivados de más de una docena de modelos base de la familia Wan 2.2 y de ChronoEdit de NVIDIA, reorganizados en la estructura de carpetas que espera ComfyUI.

La familia cubre múltiples tareas dentro del pipeline image-to-video: texto a vídeo (T2V), imagen a vídeo (I2V), primer y último fotograma a vídeo (FLF2V), vídeo controlado por audio (S2V), control de cámara, inpainting, control por pose o profundidad (Fun Control, VACE) y edición de imagen (ChronoEdit). Los modelos principales son de 14B parámetros, con variantes ligeras de 5B para generación de vídeo y control. La arquitectura es de difusión (no un LLM), con un text encoder UMT5-XXL y VAE específicos de Wan.

La relevancia de este repositorio es práctica: agrupa en un solo lugar todos los pesos, VAEs, text encoders y LoRAs (incluidas las LoRAs de destilación de lightx2v para generación en 4 pasos) necesarios para ejecutar los flujos de trabajo oficiales de Wan 2.2 en ComfyUI, con variantes en bf16, fp16, fp8 escalado e int8. El tamaño total del repositorio es de 734,3 GB, lo que refleja la acumulación de todas las variantes de cuantización de todos los modelos de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusión (familia Wan 2.2) con text encoder UMT5-XXL y VAE Wan 2.1/2.2; variantes 14B y 5B |
| Parametros totales | 14B (modelos principales) y 5B (variantes ligeras TI2V y Fun Control/Inpaint) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no aplica ventana de contexto de tokens de texto) |
| Tipos de cuantizacion | bf16, fp16, fp8 escalado (e4m3fn scaled), int8 (convrot) |
| Idiomas soportados | no disponible (el text encoder UMT5-XXL es multilingüe, pero no se detalla en la información) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El repositorio agrupa pesos de modelos de difusión de la familia Wan 2.2, que siguen el paradigma de difusión latente habitual en generación de vídeo: un VAE comprime el vídeo a un espacio latente, un text encoder (UMT5-XXL) codifica la condición textual y un UNet/DiT de 14B o 5B realiza el proceso de denoising. Varios de los modelos de 14B se distribuyen en dos componentes (high noise y low noise), un esquema de dos etapas que reparte el proceso de difusión entre dos redes especializadas en distintas franjas de ruido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de este repositorio es únicamente un empaquetado y no incluye detalles de entrenamiento. Sí se incluyen LoRAs de destilación de lightx2v (4 pasos) para acelerar la inferencia, y una LoRA de relight para el modelo Animate. También se incluye ChronoEdit-14B de NVIDIA, orientado a edición de imagen, y el audio encoder wav2vec2 para el modelo S2V (vídeo guiado por audio).

## Capacidades

- Generación de vídeo a partir de texto (T2V) con modelos de 14B.
- Generación de vídeo a partir de una imagen (I2V) con modelos de 14B.
- Generación de vídeo a partir de primer y último fotograma (FLF2V).
- Generación de vídeo guiada por audio (S2V) con modelo de 14B y encoder wav2vec2.
- Control de cámara (Fun Camera Control) para movimientos de cámara dirigidos.
- Control por condiciones adicionales (pose, profundidad, etc.) mediante Fun Control y VACE.
- Inpainting de vídeo (Fun Inpaint) en variantes 14B y 5B.
- Edición de imagen con ChronoEdit-14B.
- Generación rápida en 4 pasos mediante LoRAs de destilación de lightx2v.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Generación de vídeo publicitario a partir de una imagen de producto: se usa el modelo I2V 14B para animar una foto fija y producir un clip promocional, aprovechando la coherencia temporal del modelo de difusión.
- Creación de vídeo de stock a partir de descripciones textuales: el modelo T2V 14B permite generar clips cortos desde un prompt, útil para prototipado rápido de ideas audiovisuales.
- Doblaje o avatares parlantes: el modelo S2V con wav2vec2 sincroniza el movimiento de un rostro con una pista de audio, adecuado para vídeos formativos o presentaciones personalizadas.
- Control de cámara en postproducción: Fun Camera Control permite definir trayectorias de cámara sobre una escena generada, útil en previsualización de planos.
- Inpainting de vídeo para eliminar objetos: Fun Inpaint permite borrar elementos no deseados en secuencias existentes sin regenerar todo el clip.
- Edición de imagen con ChronoEdit: corrección o modificación de imágenes fijas dentro de un flujo de trabajo de ComfyUI, útil para retoque previo a la generación de vídeo.
- Prototipado rápido con LoRAs de 4 pasos: la destilación de lightx2v reduce el número de pasos de inferencia, lo que permite iterar sobre prompts con menor coste computacional.
- Animación de personajes (Animate 14B): transferencia de movimiento de un vídeo de referencia a un personaje, útil en animación y contenido para redes sociales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los modelos de 14B en bf16/fp16 requieren del orden de 28 GB solo para los pesos, más el VAE y el text encoder UMT5-XXL; en fp8 escalado se reduce aproximadamente a la mitad, lo que permite ejecutarlos en GPUs de 24 GB con gestión cuidadosa de memoria.
- Las variantes de 5B en bf16 son considerablemente más ligeras y pueden ejecutarse en GPUs consumer de gama alta.
- GPU recomendadas: A100 80 GB o H100 para los modelos de 14B en precisión completa; RTX 4090 (24 GB) para variantes fp8 y modelos de 5B; GPUs con 16 GB o menos solo viables con cuantizaciones agresivas y modelos de 5B.
- Opciones de despliegue: ComfyUI es el entorno de referencia para estos archivos; los pesos son "single-file" pensados para esa interfaz. No se documentan integraciones con vLLM, TGI ni llama.cpp (no aplicables a modelos de difusión).
- Latencia y throughput: no disponibles en la información proporcionada; las LoRAs de destilación de 4 pasos están pensadas para reducir el tiempo de inferencia respecto a la generación estándar de múltiples pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan 2.2 (esta familia) | 14B / 5B | T2V, I2V, S2V, control, inpainting, edición | apache-2.0 | Pesos en HF y ComfyUI |
| ChronoEdit-14B (NVIDIA) | 14B | Edición de imagen | no disponible en la información | Incluido como base en este repo |
| Modelos de difusión de vídeo de otras familias | no disponible | T2V / I2V | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Este repositorio es un reempaquetado de pesos de terceros; el autor no ha entrenado ni validado los modelos, por lo que la calidad y el comportamiento dependen de los modelos base originales.
- El tamaño del repositorio (734,3 GB) implica una descarga muy costosa; conviene descargar solo las variantes necesarias en lugar del repositorio completo.
- Los modelos de difusión de vídeo pueden generar artefactos temporales, incoherencias entre fotogramas y fallos en la anatomía o el texto; no se documentan sesgos específicos.
- Riesgo de alucinación visual: el modelo puede generar contenido no solicitado o inconsistente con el prompt, especialmente en escenas complejas.
- No se especifican los idiomas soportados por el text encoder; el rendimiento multilingüe no está garantizado ni documentado.
- La licencia apache-2.0 se aplica a este empaquetado, pero conviene verificar las licencias de cada modelo base original antes de un uso comercial.
- No hay información sobre requisitos de atribución ni restricciones de uso adicionales de los modelos base.
- La fecha de creación del repositorio (2026-12-01) y la ausencia de likes sugieren un proyecto reciente y sin validación comunitaria extensa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thandomabena1634/Wan-2.2
- ChronoEdit-14B-Diffusers (NVIDIA): https://huggingface.co/nvidia/ChronoEdit-14B-Diffusers
- Wan2.2-Animate-14B: https://huggingface.co/Wan-AI/Wan2.2-Animate-14B
- Wan2.2-Fun-A14B-Control-Camera: https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-Control-Camera
- Wan2.2-Fun-A14B-Control: https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-Control
- Wan2.2-Fun-5B-Control: https://huggingface.co/alibaba-pai/Wan2.2-Fun-5B-Control
- Wan2.2-Fun-5B-InP: https://huggingface.co/alibaba-pai/Wan2.2-Fun-5B-InP
- Wan2.2-Fun-A14B-InP: https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-InP
- Wan2.2-VACE-Fun-A14B: https://huggingface.co/alibaba-pai/Wan2.2-VACE-Fun-A14B
- Wan2.2-I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Wan2.2-S2V-14B: https://huggingface.co/Wan-AI/Wan2.2-S2V-14B
- Wan2.2-T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Wan2.2-Distill-Loras (lightx2v): https://huggingface.co/lightx2v/Wan2.2-Distill-Loras
- Ejemplos de ComfyUI para Wan 2.2: https://comfyanonymous.github.io/ComfyUI_examples/wan22/
- Workflow I2V 14B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_14B_i2v.json
- Workflow FLF2V 14B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_14B_flf2v.json
- Workflow T2V 14B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_14B_t2v.json
- Workflow 5B TI2V: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_5B_ti2v.json
- Workflow Fun Control 14B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_14B_fun_control.json
- Workflow S2V: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_14B_s2v.json
- Workflow ChronoEdit 14B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_chrono_edit_14B.json
- Workflow Fun Camera Control 14B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_14B_fun_camera.json
- Workflow Fun Control 5B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_5B_fun_control.json
- Workflow Fun Inpaint 14B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_14B_fun_inpaint.json
- Workflow Fun Inpaint 5B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_5B_fun_inpaint.json
