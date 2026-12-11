# PedroMarinhoDev/NitroFusion2-ComfyUI

## Resumen

NitroFusion2-ComfyUI es un conjunto de conversiones cuantizadas del modelo de difusión NitroFusion2, desarrollado originalmente por Dar-Yen Chen y Yi-Zhe Song. NitroFusion2 es una destilación de 1-2 pasos de Z-Image-Turbo, un modelo de generación de imágenes texto-a-imagen. Este repositorio, publicado por PedroMarinhoDev, ofrece los pesos del modelo en formatos int8, W6A8 y W4A8 optimizados para ejecutarse en ComfyUI estándar, sin necesidad de nodos personalizados.

El problema que resuelve es la barrera de hardware: el modelo original en bf16 ocupa 12,31 GB y requiere más VRAM, mientras que estas conversiones reducen el tamaño hasta 3,49 GB (W4A8) manteniendo la composición, los rostros y el texto de las imágenes generadas. Todas las conversiones se han realizado a partir del archivo `nf2-bf16.safetensors` del editor original.

La relevancia actual radica en que permite ejecutar un modelo de difusión de última generación en GPUs de consumo con una velocidad aproximadamente 1,7 veces superior por paso que bf16 en una RTX 4090, manteniendo una calidad visual cercana al original. El repositorio incluye archivos GPTQ (recomendados por el autor) y conversiones simples, además de archivos específicos para el primer paso de la generación en 2 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (basado en Z-Image-Turbo, con 30 bloques principales y 4 bloques refinadores) |
| Parametros totales | 6.155B (6.142B cuantizados en 202 capas lineales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | int8 (ConvRot), W6A8, W4A8, GPTQ; también disponible bf16 original |
| Idiomas soportados | No disponible (el texto de entrada se procesa mediante el codificador Qwen 3 4B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

NitroFusion2 es una destilación de 1-2 pasos de Z-Image-Turbo, un modelo de difusión para generación de imágenes. La arquitectura consta de 30 bloques principales y 4 bloques refinadores, con un total de 202 capas lineales que representan 6.142B de los 6.155B parámetros totales. Los embedders, las normas y la capa final permanecen en bf16. El modelo utiliza un codificador de texto Qwen 3 4B y un VAE (ae.safetensors) heredados de Z-Image-Turbo.

Las conversiones cuantizadas han sido realizadas con las herramientas propias de ComfyUI (comfy-kitchen). Para int8 se emplea ConvRot (rotación de Hadamard por bloques de 256) con una escala por fila y activaciones de 8 bits. Para W6A8 y W4A8 se usan pesos de 6 y 4 bits en la base rotada, con una escala FP8 por grupo de 16 y activaciones de 8 bits. Los archivos GPTQ incorporan calibración GPTQ y, para el modo de 2 pasos, incluyen archivos específicos para el paso 1 con la LoRA de des-destilación fusionada antes de cuantizar, lo que reduce el error del paso 2 entre un 21% y un 33% adicional.

## Capacidades

- Generación de imágenes texto-a-imagen en 1 o 2 pasos con resoluciones de 1024×1024.
- Ejecución en ComfyUI estándar mediante el nodo Load Diffusion Model, sin nodos personalizados.
- Soporte de cuantización int8, W6A8 y W4A8 con kernels nativos de ComfyUI.
- Modo de 1 paso (shift 3) y modo de 2 pasos (shift 6) con archivos específicos para cada paso.
- Compatibilidad con la LoRA de des-destilación del editor original (nf2-dedistill-lora.safetensors) para el flujo de 2 pasos.
- Generación de retratos, texto en imagen, detalles finos y composiciones complejas (según los ejemplos del autor).
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de difusión, no un LLM).
- Capacidades multilingües no documentadas explícitamente; dependen del codificador Qwen 3 4B.

## Casos de uso

- Generación rápida de imágenes en producción: con 1 paso y 0,29 s por paso en RTX 4090, el modelo permite generar imágenes en menos de medio segundo, adecuado para pipelines de creación de contenido en tiempo real o previsualizaciones.
- Despliegue en GPUs de consumo: la versión W4A8 ocupa 3,49 GB y permite ejecutar el modelo en tarjetas con 8 GB de VRAM o menos, democratizando el acceso a modelos de difusión de alta calidad.
- Integración en flujos de trabajo de ComfyUI: al usar los nodos nativos de ComfyUI, se puede incorporar en grafos existentes sin necesidad de instalar dependencias adicionales, facilitando la automatización de tareas de generación de imágenes.
- Prototipado rápido de conceptos visuales: la velocidad de 1 paso permite iterar rápidamente sobre prompts y semillas para explorar variaciones de diseño, ideal para artistas y diseñadores.
- Generación de imágenes con texto legible: según los ejemplos del autor, las versiones cuantizadas preservan la capacidad de generar texto en las imágenes, útil para carteles, banners o mockups.
- Reducción de costes en inferencia en la nube: al ocupar menos memoria y ser más rápido que bf16, se reduce el coste por imagen en servicios cloud con GPUs como A100 o H100, permitiendo mayor throughput por instancia.
- Investigación en cuantización de modelos de difusión: los archivos y las métricas de error publicadas (error relativo frente a bf16) sirven como referencia para estudiar el impacto de la cuantización en modelos de difusión de 1 paso.

## Benchmarks y rendimiento

| Formato | Tamano | 1 paso en RTX 4090 | Error 1 paso | Error 2 pasos con LoRA | Error 2 pasos con archivo step-1 |
|---|---|---|---|---|---|
| bf16 (original) | 12,31 GB | 0,50 s | 0 | 0 | – |
| int8 GPTQ | 6,18 GB | 0,29 s | 11,3% | 8,7% | 6,9% |
| W6A8 GPTQ | 5,02 GB | 0,30 s | 13,8% | 12,9% | 8,6% |
| W4A8 GPTQ | 3,49 GB | 0,29 s | 25,8% | 24,0% | 18,5% |
| int8 simple | 6,18 GB | 0,29 s | 13,4% | 9,3% | – |
| W6A8 simple | 5,02 GB | 0,30 s | 17,5% | 14,0% | – |
| W4A8 simple | 3,49 GB | 0,29 s | 33,6% | 26,0% | – |

El error se define como el error relativo de la predicción del modelo frente a bf16 para la misma entrada, medido con 12 prompts y 4 muestras de ruido a 1024×1024. El autor indica que casi todo el error corresponde a textura fina y que las imágenes mantienen la composición, los rostros y el texto de bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: W4A8 en 2 pasos alcanza un pico de 7,9 GB de VRAM (según el autor). Para 1 paso, el consumo es menor.
- GPU recomendadas: RTX 4090 para máximo rendimiento (0,29-0,30 s por paso). Funciona en GPUs de consumo con al menos 8 GB de VRAM para W4A8.
- Cabe en GPU de consumo: sí, especialmente las versiones W4A8 (3,49 GB) y W6A8 (5,02 GB). La versión int8 (6,18 GB) también es viable en GPUs de 8 GB o más.
- Opciones de despliegue: ComfyUI estándar (nodo Load Diffusion Model) con kernels nativos int8/W6A8/W4A8. No requiere vLLM, llama.cpp ni Ollama (no es un LLM).
- Latencia y throughput: 0,29-0,30 s por paso en RTX 4090 para las versiones cuantizadas, frente a 0,50 s para bf16. Para 2 pasos, el tiempo total es aproximadamente el doble, más la carga de dos archivos de modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NitroFusion2-ComfyUI (este) | 6.155B (cuantizado) | No disponible | Apache 2.0 | safetensors (int8/W6A8/W4A8/GPTQ) | 1-2 pasos, optimizado para ComfyUI |
| NitroFusion2 (original) | 6.155B | No disponible | Apache 2.0 | safetensors (bf16) | 12,31 GB, requiere más VRAM |
| Z-Image-Turbo | No disponible | No disponible | No disponible | No disponible | Modelo base del que se destila NitroFusion2 |

No se dispone de datos de benchmarks comparativos con otros modelos de difusión en la información proporcionada.

## Limitaciones y advertencias

- El error de cuantización es significativo en W4A8 (hasta 33,6% en 1 paso con archivos simples), aunque el autor indica que se concentra en textura fina y no afecta a la composición, rostros o texto.
- Los archivos GPTQ son recomendados por el autor sobre las conversiones simples, pero incluso estos presentan un error del 6,9% al 25,8% según el formato y el número de pasos.
- El uso de la LoRA de des-destilación en archivos cuantizados puede degradar la calibración del paso 1; se recomienda usar los archivos step-1 específicos para el modo de 2 pasos.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Z-Image-Turbo y del codificador Qwen 3 4B, que pueden tener restricciones adicionales.
- No se documentan sesgos específicos del modelo; al ser un modelo de difusión, puede heredar sesgos de los datos de entrenamiento de Z-Image-Turbo.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir imágenes incoherentes o no fieles al prompt, especialmente en composiciones complejas o con texto largo.
- El modelo está optimizado para ComfyUI; no se proporcionan instrucciones para otros frameworks (Diffusers, etc.).
- No se dispone de información sobre el soporte multilingüe ni sobre el rendimiento en otros idiomas distintos del inglés.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PedroMarinhoDev/NitroFusion2-ComfyUI
- Modelo base NitroFusion2: https://huggingface.co/ChenDY/NitroFusion2
- Paper (arXiv:2611.05648): https://arxiv.org/abs/2611.05648
- Codificador de texto Qwen 3 4B: https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files/text_encoders/qwen_3_4b.safetensors
- VAE: https://huggingface.co/Comfy-Org/z_image_turbo/resolve/main/split_files/vae/ae.safetensors
- LoRA de des-destilación: https://huggingface.co/ChenDY/NitroFusion2/resolve/main/nf2-dedistill-lora.safetensors
- Workflow 1 paso GPTQ: https://huggingface.co/PedroMarinhoDev/NitroFusion2-ComfyUI/blob/main/example_workflows/nitrofusion2_1step_gptq.json
- Workflow 2 pasos con step-1: https://huggingface.co/PedroMarinhoDev/NitroFusion2-ComfyUI/blob/main/example_workflows/nitrofusion2_2step_gptq_step1.json
- Workflow 2 pasos con LoRA: https://huggingface.co/PedroMarinhoDev/NitroFusion2-ComfyUI/blob/main/example_workflows/nitrofusion2_2step_quantized.json
- Workflow 1 paso simple: https://huggingface.co/PedroMarinhoDev/NitroFusion2-ComfyUI/blob/main/example_workflows/nitrofusion2_1step_quantized.json
