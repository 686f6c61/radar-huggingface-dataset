# siraxe/Inkling-2-Mini-comfy

## Resumen

Inkling-2-Mini-comfy es un reempaquetado del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario siraxe, orientado a su uso dentro de ComfyUI. El modelo original es un transformer con arquitectura de mezcla de expertos (MoE) de 24 capas con mecanismo de bucle (looped transformer), 128 expertos con activación top-8, atención híbrida deslizante y completa, sesgo de posición relativa, convoluciones cortas y una torre de visión. El repack adapta los pesos al formato de cuantización `comfy_quant` de ComfyUI.

La relevancia de esta ficha reside en que se trata de un finetune de tipo "openuncensored" sobre el modelo base, con pesos ya convertidos a NVFP4 para las capas 0-19 y MXFP8 para las capas 20-23, lo que reduce el tamaño del repositorio a unos 19,5 GB. El modelo resultante es multimodal (image-text-to-text), de modo que acepta prompts de texto e imagen y genera texto, incluyendo un modo de razonamiento con toggle de "thinking" y control de esfuerzo de razonamiento.

La licencia declarada es Apache 2.0 y el idioma soportado es únicamente inglés. El repositorio no registra descargas ni likes en el momento de la consulta, y el modelo se publicó el 28 de noviembre de 2026. No se dispone de información sobre el número total de parámetros, la longitud de contexto ni los datos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped transformer), 24 capas, 128 expertos, top-8, atención híbrida deslizante/completa, sesgo de posición relativa, convoluciones cortas, torre de visión |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 128 expertos y top-8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos MoE, capas 0-19), MXFP8 (expertos MoE, capas 20-23), bf16 (resto de tensores, incluida la torre de visión) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout `comfy_quant` de ComfyUI) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de transformer con bucle: 24 capas que se reutilizan de forma iterativa, combinadas con una capa MoE de 128 expertos y activación top-8. Incorpora atención híbrida que alterna ventanas deslizantes con atención completa, sesgo de posición relativa y convoluciones cortas, además de una torre de visión que permite el procesamiento de imágenes. El repack convierte los expertos MoE de las capas 0-19 a NVFP4 (con reordenación de nibbles al orden hi-first de comfy-kitchen, desintercalado de filas gate/up de `w13`, escalas de bloque en layout tileado de cuBLAS y plegado de `amax/2688` en `weight_scale_2`) y los de las capas 20-23 a MXFP8 (escalas de bloque e8m0). El resto de tensores se copia bit a bit, y la torre de visión permanece en bf16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base ni en el finetune. El finetune se etiqueta como "openuncensored", lo que sugiere un ajuste orientado a reducir rechazos en las respuestas, pero no se detallan los datos ni el procedimiento. El archivo `mtp.safetensors` del repositorio original no se utiliza en la implementación de ComfyUI.

## Capacidades

- Generación de texto a partir de prompts de texto e imagen (pipeline image-text-to-text).
- Modo de razonamiento con toggle de "thinking" y control de esfuerzo de razonamiento en el nodo Generate Text de ComfyUI.
- Procesamiento de imágenes mediante torre de visión integrada.
- Razonamiento multi-paso habilitado por el modo thinking.
- Generación de código y matemáticas: no confirmado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Generación de imágenes asistida por texto en ComfyUI: el modelo se integra como text encoder en `ComfyUI/models/text_encoders/` y se usa con el nodo Generate Text para producir descripciones o prompts enriquecidos a partir de una imagen de entrada.
- Descripción automática de imágenes (image captioning): gracias a la torre de visión, puede generar descripciones textuales de imágenes cargadas en el flujo de ComfyUI, útil para etiquetado de datasets.
- Razonamiento visual con esfuerzo configurable: el toggle de thinking y el control de esfuerzo permiten ajustar la profundidad de razonamiento según la tarea, adecuado para análisis de imágenes que requieren inferencia encadenada.
- Prototipado de pipelines multimodales en ComfyUI: al estar empaquetado en formato `comfy_quant`, se puede desplegar directamente en flujos de nodos sin conversión adicional, lo que acelera la experimentación.
- Generación de texto libre en inglés: el modelo puede emplearse como generador de texto dentro de ComfyUI para tareas de escritura creativa o respuestas abiertas, con la salvedad de que solo soporta inglés.
- Experimentación con modelos MoE cuantizados: el repack sirve como caso de estudio para evaluar el rendimiento de NVFP4 y MXFP8 en un MoE de 128 expertos dentro de ComfyUI, comparando capas cuantizadas a distintas precisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,5 GB en safetensors; se requiere al menos esa cantidad de VRAM para cargar los pesos en memoria, más overhead de activaciones y contexto.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño, se necesitan GPU con 24 GB o más de VRAM (por ejemplo, RTX 4090, A100, H100), aunque no se confirma compatibilidad explícita.
- ¿Cabe en GPU de consumo? Probablemente en RTX 4090 (24 GB) y modelos con 24 GB o más, pero no se confirma en la información disponible.
- Opciones de despliegue: ComfyUI con el nodo Generate Text y el PR de soporte Inkling-2 (https://github.com/Comfy-Org/ComfyUI/pull/18043); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base thinkingmachines/Inkling-2-Mini sería la referencia natural, pero no se han facilitado sus especificaciones completas (parámetros totales, contexto, benchmarks) para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- Al ser un finetune "openuncensored", puede generar contenido sin los filtros habituales, lo que implica riesgos de seguridad y sesgos no evaluados.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- La cuantización NVFP4 y MXFP8 puede degradar la calidad respecto a los pesos originales en bf16; no se han publicado comparativas de calidad.
- El repack depende de un PR específico de ComfyUI (18043) que puede no estar fusionado o puede cambiar, lo que afecta a la reproducibilidad.
- No se dispone de información sobre la longitud de contexto, lo que limita la planificación de cargas de trabajo con entradas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el finetune no incluyen garantías ni cláusulas de responsabilidad más allá de las estándar.
- El repositorio no tiene descargas ni validación de la comunidad, por lo que su robustez en producción no está contrastada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/siraxe/Inkling-2-Mini-comfy
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- PR de soporte en ComfyUI: https://github.com/Comfy-Org/ComfyUI/pull/18043
