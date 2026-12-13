# pitcany/Mage-Flow

## Resumen

Mage-Flow es un modelo de difusion para generacion y edicion de imagenes desarrollado originalmente por Microsoft. La version aqui descrita, `pitcany/Mage-Flow`, es un reempaquetado de los pesos originales en formato de fichero unico (single-file) para su uso directo en ComfyUI, no un modelo nuevo ni un fine-tune con cambios en los pesos. El repositorio incluye tanto la variante base como la turbo (destilada para menos pasos de muestreo) y la variante de edicion (image edit), cada una en bf16 e int8 con rotacion de convoluciones.

El modelo emplea un transformer de difusion (arquitectura flow matching, segun la denominacion "Flow") con un text encoder basado en Qwen3-VL de 4B parametros en bf16, lo que le permite procesar instrucciones multimodales texto-imagen. La relevancia de este reempaquetado es practica: agrupa en un solo repositorio todos los componentes necesarios (modelo de difusion, text encoder y VAE) con nombres y rutas listos para arrastrar a la estructura de carpetas de ComfyUI, ademas de enlazar workflows oficiales de Comfy-Org para text-to-image y edicion de imagen.

El repositorio ocupa 75,2 GB y esta publicado bajo licencia MIT. No se dispone de informacion sobre el numero de parametros del difusor, la longitud de contexto del text encoder ni los datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion con flow matching (modelo de imagen); text encoder Qwen3-VL 4B |
| Parametros totales | no disponible (el text encoder Qwen3-VL tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 e int8 (con rotacion de convoluciones, "convrot") |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (fichero unico, single-file) |

## Arquitectura y entrenamiento

La informacion disponible indica que Mage-Flow es un modelo de difusion basado en flow matching (de ahi el sufijo "Flow"), con variantes para generacion texto-a-imagen y para edicion de imagen condicionada por instrucciones. El pipeline completo consta de tres piezas: el modelo de difusion propiamente dicho (en variantes base, turbo y edit), un text encoder Qwen3-VL de 4B parametros en bf16 y un VAE dedicado (`mage_flow_vae_bf16.safetensors`). La presencia de un text encoder de tipo vision-language sugiere que el modelo acepta tanto texto como imagenes de referencia como condicionamiento, algo coherente con las capacidades de edicion.

Las variantes turbo estan disenadas para muestreo con pocos pasos (destilacion), mientras que las variantes int8 aplican cuantizacion de 8 bits con rotacion de convoluciones para reducir el uso de VRAM manteniendo la fidelidad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si el modelo usa atencion lineal, decodificacion especulativa u otras innovaciones de inferencia.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image), en variantes base y turbo.
- Edicion de imagenes guiada por instrucciones (image edit), con variantes base, turbo e int8.
- Condicionamiento multimodal mediante text encoder Qwen3-VL 4B, que aporta comprension de texto e imagen.
- Muestreo acelerado con las variantes turbo (menos pasos de inferencia).
- Ejecucion en ComfyUI mediante ficheros single-file con workflows oficiales de Comfy-Org.
- Cuantizacion int8 con rotacion de convoluciones para despliegue con menor huella de memoria.
- No se dispone de informacion sobre tool calling, agentes, modo thinking, audio u otras capacidades de texto.

## Casos de uso

- Generacion de ilustraciones para prototipado: usar la variante turbo en ComfyUI para producir bocetos rapidos a partir de prompts, gracias a su muestreo con pocos pasos.
- Edicion fotografica asistida por instrucciones: la variante edit permite modificar una imagen existente describiendo el cambio en lenguaje natural, util para retoque y variaciones de producto.
- Creacion de contenido para marketing: generar variantes de una imagen base manteniendo coherencia mediante el condicionamiento multimodal del text encoder Qwen3-VL.
- Iteracion de diseno en local: con las variantes int8 el modelo puede ejecutarse en equipos con VRAM limitada dentro de ComfyUI, sin depender de servicios en la nube.
- Integracion en pipelines de ComfyUI existentes: al ser ficheros single-file con nombres estandarizados, se pueden sustituir o combinar con otros nodos de difusion en flujos ya montados.
- Experimentacion en investigacion de difusion: las variantes base y turbo permiten comparar calidad frente a velocidad y estudiar el efecto de la cuantizacion int8 con rotacion de convoluciones.
- Generacion de assets para videojuegos o interfaces: producir iconos, texturas o mockups a partir de descripciones textuales en un entorno local reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio completo ocupa 75,2 GB, pero cada fichero individual es menor. Las variantes int8 estan pensadas para reducir el consumo frente a bf16.
- El text encoder Qwen3-VL 4B en bf16 requiere aproximadamente 8 GB de VRAM por si solo (estimacion a partir del numero de parametros, no confirmada por el autor).
- GPU recomendadas: no disponible. Por el tamano del text encoder y del difusor, se preve que las variantes int8 puedan caber en GPUs de consumo con 12-24 GB (RTX 3090, RTX 4090), aunque no hay confirmacion oficial.
- Despliegue: ComfyUI es el entorno soportado explicitamente, con workflows oficiales de Comfy-Org. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de Mage-Flow en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas como Flux, SDXL o Qwen-Image. Los datos de parametros, contexto y benchmarks de este modelo figuran como "no disponible".

## Limitaciones y advertencias

- Este repositorio es un reempaquetado para ComfyUI de `microsoft/Mage-Flow`; no incorpora cambios en los pesos ni mejoras respecto al modelo original.
- No se dispone de informacion sobre sesgos, tasas de alucinacion visual o limitaciones de idioma.
- La licencia MIT del reempaquetado no necesariamente cubre las condiciones del modelo original de Microsoft; conviene verificar la licencia de `microsoft/Mage-Flow` antes de uso comercial.
- El repositorio no incluye pipeline declarado ni idiomas soportados, lo que limita la integracion fuera de ComfyUI.
- El tamano total del repositorio (75,2 GB) exige espacio en disco considerable; conviene descargar solo los ficheros necesarios.
- Las variantes int8 pueden introducir perdidas de calidad frente a bf16; no hay datos publicados sobre la magnitud de esa perdida.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria documentada.

## Enlaces

- Repositorio del reempaquetado: https://huggingface.co/pitcany/Mage-Flow
- Modelo original: https://huggingface.co/microsoft/Mage-Flow
- Workflow edicion turbo int8: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_mage_flow_edit_turbo_int8.json
- Workflow edicion int8: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_mage_flow_edit_int8.json
- Workflow text-to-image turbo int8: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_mage_flow_turbo_t2i_int8.json
- Workflow text-to-image int8: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_mage_flow_t2i_int8.json
