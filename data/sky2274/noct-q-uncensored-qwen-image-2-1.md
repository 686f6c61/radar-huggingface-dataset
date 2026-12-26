# sky2274/Noct-Q-Uncensored-Qwen-Image-2.1

## Resumen

Noct Q Uncensored Qwen Image 2.1 es un modelo de generacion de imagenes a partir de texto (text-to-image) desarrollado por sky2274, derivado de Qwen/Qwen-Image-2.1 mediante merge y modificacion de los pesos del transformer. Su propuesta es ofrecer generacion de imagenes realistas sin censura, incluyendo desnudos y escenas explicitas, sin necesidad de aplicar LoRA adicionales sobre el modelo base. Se distribuye como fichero unico de difusion en formato safetensors con cuantizacion int8, disenado para ComfyUI.

Las etiquetas y el proprio autor indican capacidades orientadas a fotorrealismo en retratos y cuerpo completo, texto legible en rotulos y etiquetas, ilustracion pintada y edicion de imagen con la misma plantilla de Qwen Image 2.1. La licencia es qwen-research (Qwen RESEARCH LICENSE AGREEMENT), restringida a uso no comercial.

La relevancia actual del modelo es limitada: tiene 0 descargas y 0 likes en Hugging Face, fue creado el 2026-12-26 y el repositorio ocupa 14,5 GB, con ficheros int8 de 7,3 GB y un workflow JSON de ComfyUI. La ficha cubre lo que se puede documentar sin inventar arquitectura, parametros ni benchmarks que el autor no publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion heredado de Qwen/Qwen-Image-2.1 (no se detalla arquitectura interna) |
| Parametros totales | no disponible (el fichero int8 pesa 7,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (fichero `NoctQ_V4_int8_convrot.safetensors`, 7,3 GB); el autor referencia int4, fp8, bf16 y fp16 en Civitai |
| Idiomas soportados | no disponibles (prompts en prosa en ingles segun la model card) |
| Licencia | qwen-research (Qwen Research License Agreement), uso no comercial |
| Formato de pesos | safetensors (single-file diffusion), mas workflow JSON de ComfyUI |

## Arquitectura y entrenamiento

El modelo es un derivado de Qwen/Qwen-Image-2.1 con pesos del transformer modificados por merge, segun el campo `base_model_relation: merge` y el aviso de la model card. La model card no publica detalles de numero de capas, dimensiones, mecanismo de atencion ni numero de pasos de entrenamiento, ni tampoco el dataset utilizado para la variante uncensored. No se especifica si hubo RLHF, DPO o fine-tuning supervisado.

Tecnicamente, el pipeline usa el codificador de texto Qwen3-VL 8B cuantizado en int8 (`qwen3vl_8b_int8_convrot.safetensors`) y el VAE `qwen_image_2.1_vae_bf16.safetensors`, ambos procedentes de Comfy-Org. La generacion recomendada usa 25 pasos, sampler euler, scheduler simple y cfg 3 con prompt negativo; con cfg 1 la inferencia va aproximadamente el doble de rapida pero ignora el prompt negativo. El autor indica como resolucion de trabajo 1024x1536 en orientacion vertical. La variable "convrot" del nombre de fichero no se documenta en la model card.

## Capacidades

- Generacion de imagenes realistas de cuerpo completo en luz de dia, flash y escenas nocturnas.
- Generacion de escenas explicitas y desnudos sin LoRA adicional, segun el autor.
- Renderizado de texto legible en rotulos y etiquetas integrados en la imagen.
- Ilustracion anime y estilo pintado.
- Interpretacion de prompts en prosa tipo pie de foto (quien, que hace, donde, luz y encuadre); no acepta listas de etiquetas ni trigger word.
- Edicion de imagen con los mismos ficheros en la plantilla "Qwen Image 2.1 edit" de ComfyUI.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni audio; son capacidades propias de modelos de lenguaje y no aplican a este pipeline de difusion.

## Casos de uso

- Prototipado de fotografia realista editorial: generar imagenes de cuerpo completo a 1024x1536 con 25 pasos y cfg 3 para pruebas de composicion y luz antes de rodaje.
- Edicion de retrato en ComfyUI: usar la misma plantilla de edicion de Qwen Image 2.1 para modificar encuadre, iluminacion o elementos de vestuario sin cambiar de modelo.
- Generacion de carteles y packaging con texto visible: la capacidad de escribir texto legible en rotulos permite integrar nombres de producto o titulos dentro de la imagen.
- Ilustracion de estilo painter y anime: cubrir entradas de arte conceptual o storyboard con prompts en prosa en lugar de listas de tags.
- Investigacion sobre alineacion y contenido NSFW: servir como base no filtrada para estudios comparativos de sesgo, censura y calidad de generacion explicita, siempre bajo licencia de investigacion.
- Creacion de imagenes para proyectos personales sin animo de lucro, al estar restringida a uso no comercial.
- Entrenamiento de LoRA o ajustes posteriores a partir de un modelo ya descuerado, en entornos locales aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas FID, CLIP score, evaluaciones humanas ni comparativas numericas; tampoco hay datos de latencia o throughput en la model card.

## Requisitos de hardware

- VRAM estimada: entre 8 y 12 GB para el fichero int8 de 7,3 GB, anchura indicada por el autor, mas el codificador de texto Qwen3-VL 8B en int8 y el VAE en bf16.
- GPU recomendadas: el autor no cita modelos concretos; por el rango de 8 a 12 GB caben tarjetas consumer como RTX 3080 10 GB, RTX 4070 12 GB o RTX 4090 24 GB.
- Cabe en GPU consumer: si, en el rango de 8 a 12 GB con cuantizacion int8.
- Opciones de despliegue: ComfyUI 0.37 o superior con nodos core, colocando el fichero en `models/diffusion_models`, el codificador en `models/text_encoders` y el VAE en `models/vae`. Se incluye `NoctQ_V4_workflow.json` para arrastrar a ComfyUI.
- Latencia y throughput: no disponibles. Solo se indica que cfg 1 es aproximadamente el doble de rapida que cfg 3, a costa de ignorar el prompt negativo.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noct Q Uncensored Qwen Image 2.1 | fichero int8 de 7,3 GB; parametros no disponibles | 1024x1536 recomendado | sin benchmarks publicados; 0 descargas | qwen-research (no comercial) | Hugging Face y Civitai |
| Qwen/Qwen-Image-2.1 | no disponible en la informacion proporcionada | no disponible | no disponible | Qwen Research License | Hugging Face (modelo base) |
| Qwen-Image-2.1 edit (plantilla ComfyUI) | misma familia | no disponible | no disponible | dependiente del modelo base | Comfy-Org en Hugging Face |
| Alternativas uncensored basadas en SDXL u otros difusores | no disponibles en esta informacion | no disponibles | no disponibles | variables | Civitai |

No se dispone de datos comparativos numericos entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: uso libre solo no comercial; las derivadas tambien quedan supeditadas a la Qwen Research License Agreement.
- Contenido NSFW y explicito: el modelo esta marcado como `not-for-all-audiences`; requiere controles de acceso, filtrado en produccion y verificacion de edad de los sujetos generados.
- Riesgo de alucinacion y artefactos propios de la difusion: no hay benchmarks que documenten la fidelidad anatomica ni la tasa de errores.
- Prompt en prosa en ingles: la model card recomienda frases tipo pie de foto y descarta listas de etiquetas; no se documenta soporte multilingue.
- Sin trigger word ni LoRA: se debe describir la escena completa, lo que encarece la curva de uso y reduce la reproducibilidad.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin revisiones de terceros; ficheros int4, fp8, bf16 y fp16 remitidos a Civitai, no alojados en Hugging Face.
- El model card no documenta sesgos conocidos, composicion del dataset ni procedencia de los datos de entrenamiento del ajuste uncensored.
- La etiqueta "convrot" no se explica publicamente; conviene validar la carga y la calidad de la cuantizacion en el nodo de ComfyUI antes de usarla en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sky2274/Noct-Q-Uncensored-Qwen-Image-2.1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Galeria, prompts, int4, fp8, bf16 y fp16 en Civitai: https://civitai.com/models/2958896
- Codificador de texto Qwen3-VL 8B int8: https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/text_encoders/qwen3vl_8b_int8_convrot.safetensors
- VAE Qwen Image 2.1 bf16: https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/vae/qwen_image_2.1_vae_bf16.safetensors
- Licencia Qwen Research: https://huggingface.co/Noctaluna/Noct-Q-Uncensored-Qwen-Image-2.1/blob/main/LICENSE
