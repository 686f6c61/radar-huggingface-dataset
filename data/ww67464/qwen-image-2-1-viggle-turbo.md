# ww67464/Qwen-Image-2.1-viggle-turbo

## Resumen

Qwen-Image-2.1-viggle-turbo es una adaptación destilada (LoRA) del modelo de difusión texto-a-imagen Qwen/Qwen-Image-2.1, publicada por Viggle. Su objetivo es reducir el coste de inferencia del modelo base de 40 pasos con classifier-free guidance a solo 6 pasos sin CFG, manteniendo una calidad visual muy cercana a la del original. La adaptación se distribuye como LoRA de rango 256 (o 128) que se carga sobre el transformer del modelo base en tiempo de ejecución, además de versiones fusionadas y cuantizadas para ComfyUI.

El modelo conserva las capacidades del base: generación texto-a-imagen y edición guiada por instrucciones con hasta tres imágenes de referencia. La versión v0.3 introduce además un modo de 9 pasos que apaga la LoRA en las dos últimas etapas y deja que el modelo base remate el detalle fino. Según el autor, el resultado es aproximadamente 5 veces más rápido de extremo a extremo que el modelo base de 40 pasos, con una calidad muy competitiva en la mayoría de prompts.

La relevancia actual radica en que permite desplegar un generador de imágenes de 7.115 millones de parámetros en hardware más modesto y con menor latencia, manteniendo el acceso a edición por instrucciones. La ficha se basa únicamente en la información de la model card y los metadatos del repositorio; muchos datos técnicos no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (transformer) sobre el pipeline QwenImage21Pipeline; adaptación LoRA sobre el transformer del base |
| Parametros totales | 7.115.124.736 (pesos del transformer del base; la LoRA r256 ocupa 1,3 GB en bf16 y la r128 0,7 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | bf16 (LoRA), int8_convrot, fp8_e4m3fn, GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license: other, license_name: qwen-research) |
| Formato de pesos | safetensors, GGUF, peft |

## Arquitectura y entrenamiento

La adaptación se construye como una LoRA de rango 256 (también disponible en rango 128) que se inyecta en el transformer del modelo base Qwen/Qwen-Image-2.1 mediante PEFT. El pipeline subyacente es QwenImage21Pipeline, que no está todavía en una versión estable de diffusers, por lo que la model card fija una instalación desde un commit concreto del repositorio git. El scheduler utilizado es FlowMatchEulerDiscreteScheduler con una configuración específica (`shift_terminal: null`) y una lista de sigmas reducida a seis valores: [1.0, 0.9375, 0.875, 0.75, 0.5, 0.25].

El entrenamiento es una destilación few-step (turbo) que elimina la necesidad de classifier-free guidance (`true_cfg_scale=1.0`). La v0.3 se describe como un reequilibrio respecto a v0.2.1: menos grano y superficies más limpias, textura fina algo más suave, diversidad y precisión en texto pequeño similares. El autor indica que el modo de 6 pasos está cerca de su capacidad y que mejoras adicionales requieren más pasos, de ahí el modo de 9 pasos (7 pasos turbo, luego se desactiva la LoRA y el base completa los dos últimos, reextraendo las K/V de texto y referencia). No se detallan número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de imágenes texto-a-imagen con resolución configurable (ejemplo de 1024x1024).
- Edición de imágenes guiada por instrucciones con 1 a 3 imágenes de referencia, ordenadas como image1, image2, etc.
- Generación en 6 pasos sin CFG, con opción de 9 pasos para mayor detalle y mejor texto pequeño.
- Soporte de cuantización int8, fp8 y GGUF para despliegue en ComfyUI.
- Integración con diffusers mediante carga de LoRA y scheduler personalizado.
- Compatibilidad con ComfyUI a través de nodos personalizados y flujos de trabajo incluidos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes y razonamiento multi-paso: no aplica (modelo de imagen).

## Casos de uso

- Generación rápida de imágenes en producción: con 6 pasos y sin CFG, el coste por imagen se reduce aproximadamente 5 veces frente al base de 40 pasos, lo que permite servir peticiones de texto-a-imagen con menor latencia y mayor throughput.
- Edición de imágenes por instrucciones: el modelo acepta hasta tres imágenes de referencia y aplica cambios como sustituir fondos o modificar elementos manteniendo el sujeto, útil en herramientas de retoque asistido.
- Iteración creativa en estudio: la generación en pocos pasos facilita probar muchas variaciones de prompt en poco tiempo antes de fijar una dirección visual.
- Integración en ComfyUI: los flujos incluidos y las versiones fusionadas en int8, fp8 y GGUF permiten montar nodos de generación y edición en instalaciones locales de ComfyUI.
- Prototipado de assets para videojuegos o publicidad: la velocidad permite generar borradores de conceptos visuales y refinarlos con el modo de 9 pasos cuando se necesita texto pequeño legible.
- Despliegue en hardware con VRAM limitada: las cuantizaciones GGUF Q4_K_M y Q5_K_M reducen el peso del transformer y hacen viable la inferencia en GPUs de consumo, siempre que se validen los requisitos reales.
- Automatización de pipelines de contenido: al cargarse como LoRA sobre el base, puede integrarse en servicios existentes de diffusers sin cambiar el modelo subyacente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta comparaciones cualitativas: aproximadamente 5 veces más rápido que el base de 40 pasos de extremo a extremo, y el modo de 9 pasos tarda alrededor de 1,4-1,5 veces más que el de 6 pasos (unas 3,5 veces más rápido que el base). No se proporcionan FID, CLIP score ni métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El transformer del base tiene 7.115 millones de parámetros; en bf16 rondaría los 14 GB solo en pesos, a lo que hay que sumar el codificador de texto y el VAE del pipeline completo.
- GPU recomendadas: no especificadas en la información. Por tamaño, se intuye necesidad de GPUs de gama alta (A100, H100) para el pipeline completo en bf16, y opciones cuantizadas para GPUs de consumo.
- ¿Cabe en GPU de consumo? Las versiones GGUF Q4_K_M y Q5_K_M y las cuantizaciones int8/fp8 están pensadas para reducir requisitos, pero no se confirma compatibilidad ni VRAM mínima.
- Opciones de despliegue: diffusers (con instalación fijada desde git), ComfyUI mediante nodos personalizados, y formatos GGUF para runners compatibles.
- Latencia y throughput: solo se indica la relación aproximada de 5 veces más rápido que el base de 40 pasos; no hay cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos | CFG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-viggle-turbo (v0.3) | 7.115 M (transformer base) + LoRA | 6 (o 9) | No | qwen-research | Hugging Face, ComfyUI |
| Qwen/Qwen-Image-2.1 (base) | 7.115 M (transformer) | 40 | Sí | qwen-research | Hugging Face |
| Otras destilaciones turbo de Qwen-Image | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base Qwen/Qwen-Image-2.1: mismo transformer y licencia, pero el turbo reduce pasos y elimina CFG a cambio de pequeñas pérdidas en texto denso y ediciones complejas. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Peor rendimiento que el base en texto pequeño y denso y en ediciones complicadas, según la propia model card.
- La v0.3 no es una mejora estricta sobre v0.2.1: reduce grano pero suaviza la textura fina; el autor mantiene v0.2.1 en el repositorio para quien prefiera el aspecto más nítido.
- El modo de 9 pasos solo funciona en diffusers y en el Space de demostración, no en ComfyUI.
- Requiere una instalación de diffusers desde un commit concreto y la versión de transformers fijada (>=5.17,<6); QwenImage21Pipeline no está en una versión estable.
- Licencia qwen-research: puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE antes de desplegar en producción.
- No hay información sobre sesgos, idiomas soportados ni evaluación de alucinación visual.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.
- El tamaño del repositorio es de 104,9 GB, lo que exige planificación de almacenamiento y ancho de banda.
- Riesgo de que las cuantizaciones GGUF e int8/fp8 degraden la calidad respecto a bf16; no hay métricas publicadas al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ww67464/Qwen-Image-2.1-viggle-turbo
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Space de demostración: https://huggingface.co/spaces/Viggle/Qwen-Image-2.1-viggle-turbo
- Repositorio diffusers (commit fijado): https://github.com/huggingface/diffusers/commit/80c7ed262aeffbeb43ef13ae04baeb9b84515a69
- Repositorio del autor en Hugging Face: https://huggingface.co/Viggle/Qwen-Image-2.1-viggle-turbo
