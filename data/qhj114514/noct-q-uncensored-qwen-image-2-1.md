# qhj114514/Noct-Q-Uncensored-Qwen-Image-2.1

## Resumen

Noct-Q-Uncensored-Qwen-Image-2.1 es un modelo de difusion de texto a imagen derivado de Qwen/Qwen-Image-2.1 mediante fusion de pesos (relacion de merge), publicado por el usuario qhj114514. Se distribuye como un unico fichero safetensors en cuantizacion int8 con rotacion de convolucion (convrot), pensado para cargarse directamente en ComfyUI con nodos nativos a partir de la version 0.37. El objetivo declarado es eliminar la censura del modelo base para generar desnudos y escenas explicitas sin necesidad de aplicar un LoRA adicional.

La relevancia tecnica del modelo no esta en su arquitectura (heredada integramente de Qwen-Image-2.1, un modelo de difusion condicionado por un codificador de texto multimodal Qwen3-VL de 8B) sino en el formato de empaquetado: un unico fichero de 7,3 GB en int8 convrot que cabe en tarjetas de 8 a 12 GB de VRAM, con un workflow de ComfyUI incluido y una configuracion de inferencia fijada en 25 pasos, sampler euler, scheduler simple y CFG 3.

El modelo esta etiquetado como no apto para todos los publicos (nsfw, not-for-all-audiences) y su licencia es la Qwen Research License Agreement, que restringe el uso a fines no comerciales. El repositorio tiene 2 descargas y 0 likes en el momento de la consulta, y ocupa 14,5 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto a imagen condicionado por un codificador de texto multimodal Qwen3-VL de 8B (arquitectura base Qwen-Image-2.1) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 con rotacion de convolucion (convrot) en el fichero publicado; el autor menciona variantes int4, fp8, bf16 y fp16 alojadas en Civitai, no en el repositorio de Hugging Face |
| Idiomas soportados | No disponible (el prompt se redacta en prosa; la model card no declara lista de idiomas) |
| Licencia | Qwen Research License Agreement (uso no comercial unicamente) |
| Formato de pesos | safetensors (fichero unico, diffusion-single-file) |

## Arquitectura y entrenamiento

El modelo es un merge de Qwen/Qwen-Image-2.1 con pesos del transformador modificados, segun indica el propio autor en el aviso de licencia. No se documenta en la informacion disponible el metodo exacto de fusion, los datos utilizados para el ajuste ni si hubo entrenamiento adicional, fine-tuning o simplemente interpolacion de pesos. Tampoco se especifica el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica destacable es el empaquetado en un unico fichero int8 convrot de 7,3 GB que integra el transformador de difusion en una sola carga para ComfyUI, reduciendo el requisito de VRAM a un rango de 8 a 12 GB. El modelo requiere dos componentes externos que no se incluyen en el repositorio: el codificador de texto qwen3vl_8b_int8_convrot.safetensors (de Comfy-Org/Qwen-Image-2.1) y el VAE qwen_image_2.1_vae_bf16.safetensors. El autor indica que los mismos ficheros sirven tanto para generacion texto a imagen como para edicion de imagen mediante la plantilla de edicion de Qwen Image 2.1 en ComfyUI.

## Capacidades

- Generacion de texto a imagen fotorrealista con prompts en prosa (frases completas, no listas de etiquetas), sin palabra de activacion (trigger word).
- Generacion de desnudos de cuerpo completo en escenas de luz diurna, flash y nocturna sin necesidad de LoRA.
- Generacion de escenas explicitas con pareja; el autor afirma que la version V4 las reproduce segun lo pedido tres veces mas a menudo que la V3.
- Renderizado de texto legible en carteles y etiquetas.
- Ilustracion de estilo anime y pintura.
- Edicion de imagen con los mismos ficheros usando la plantilla de edicion de Qwen Image 2.1 en ComfyUI.
- Prompts de tipo "quien, que hace, donde, luz" con descripcion de edad adulta explicita.
- No hay informacion disponible sobre tool calling, soporte de agentes, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Generacion de fotografia fotorrealista de cuerpo completo en produccion editorial: el modelo acepta prompts en prosa con descripcion de plano, sujeto, accion y luz, y con 25 pasos y CFG 3 produce imagenes en 1024x1536 en tarjetas de 8 a 12 GB, lo que permite iterar rapidamente en un flujo de trabajo de ComfyUI.
- Edicion de imagen sobre una fotografia existente: reutilizando los mismos ficheros con la plantilla de edicion de Qwen Image 2.1 en ComfyUI se pueden aplicar cambios locales sin cambiar de modelo ni de cuantizacion.
- Generacion de ilustracion anime y pintura digital: el modelo cubre estilos de ilustracion y pintura descritos en la model card, util para prototipado de conceptos artisticos.
- Renderizado de texto en imagen (carteles y etiquetas): la capacidad de generar texto legible permite crear mockups de carteles o rotulacion con menos iteraciones que en modelos sin esta habilidad.
- Generacion de contenido para adultos en entornos no comerciales: el proposito declarado del modelo es producir desnudos y escenas explicitas sin LoRA, lo que simplifica el pipeline al eliminar la carga de adaptadores adicionales.
- Prototipado rapido en hardware de consumo: con un fichero int8 de 7,3 GB y un rango de VRAM de 8 a 12 GB, es viable ejecutar el modelo en GPU de gama media para pruebas de concepto.
- Investigacion sobre eliminacion de censura en modelos de difusion: el modelo sirve como caso de estudio de merge de pesos para modificar el comportamiento de rechazo de un modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8 a 12 GB con el fichero int8 convrot de 7,3 GB, segun el autor.
- GPU recomendadas: el autor indica el rango de 8 a 12 GB sin nombrar modelos concretos; por capacidad de VRAM encajan tarjetas de gama media como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070, aunque no se confirma compatibilidad explicita.
- Cabe en GPU de consumo: si, en el rango de 8 a 12 GB indicado por el autor.
- Opciones de despliegue: ComfyUI 0.37 o superior con nodos nativos (unico entorno documentado); el workflow NoctQ_V4_workflow.json se arrastra directamente en ComfyUI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM y no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles. El autor indica que con CFG 1 la generacion es aproximadamente el doble de rapida que con CFG 3, pero no publica tiempos absolutos.
- Componentes adicionales necesarios: codificador de texto qwen3vl_8b_int8_convrot.safetensors (en models/text_encoders) y VAE qwen_image_2.1_vae_bf16.safetensors (en models/vae), ambos de Comfy-Org/Qwen-Image-2.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noct-Q-Uncensored-Qwen-Image-2.1 | No disponible | No disponible | Sin benchmarks publicados | Qwen Research (no comercial) | Hugging Face (2 descargas) y Civitai |
| Qwen/Qwen-Image-2.1 (base) | No disponible | No disponible | No disponible en la informacion proporcionada | Qwen Research (no comercial) | Hugging Face |
| Noct-Q V3 (version anterior del mismo autor) | No disponible | No disponible | El autor afirma que V4 reproduce escenas explicitas tres veces mas a menudo que V3 | Qwen Research (no comercial) | Civitai y Hugging Face (fichero NoctQ_V3_base_int8_convrot.safetensors) |

No se dispone de datos de benchmarks ni de especificaciones de parametros para establecer una comparativa cuantitativa con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Contenido explicito: el modelo esta disenado para generar desnudos y escenas sexuales explicitas; esta etiquetado como nsfw y not-for-all-audiences, por lo que no es apto para entornos sin control de edad ni para productos de consumo general.
- Restriccion de licencia: la Qwen Research License Agreement limita el uso a fines no comerciales; cualquier uso comercial requiere autorizacion expresa del titular de la licencia.
- Riesgo de alucinacion y artefactos: no hay benchmarks publicados que cuantifiquen la fidelidad al prompt ni la tasa de artefactos; el autor solo aporta impresiones cualitativas.
- Dependencia de componentes externos: el modelo no es autocontenido; necesita el codificador de texto Qwen3-VL 8B int8 y el VAE bf16 de Comfy-Org, lo que anade descargas y requisitos de VRAM no incluidos en los 7,3 GB del fichero principal.
- Requisito de version de ComfyUI: el autor exige ComfyUI 0.37 o superior y el uso de nodos nativos; versiones anteriores pueden no cargar el fichero correctamente.
- Idiomas: no se declara lista de idiomas soportados; la model card solo describe el estilo de prompt en ingles y anade una nota en chino.
- Advertencia sobre edad: el autor recomienda describir explicitamente edad adulta en el prompt ("a woman in her twenties"), lo que traslada al usuario la responsabilidad de evitar contenido con menores.
- Repositorio con muy poca traccion: 2 descargas y 0 likes en el momento de la consulta, sin revisiones de terceros ni validacion independiente.
- Formato de prompt: el modelo espera prosa, no listas de etiquetas; los prompts estilo Danbooru o tag lists pueden degradar el resultado.

## Enlaces

- Hugging Face: https://huggingface.co/qhj114514/Noct-Q-Uncensored-Qwen-Image-2.1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Galeria, prompts y variantes int4/fp8/bf16/fp16 en Civitai: https://civitai.com/models/2958896
- Codificador de texto: https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/text_encoders/qwen3vl_8b_int8_convrot.safetensors
- VAE: https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/vae/qwen_image_2.1_vae_bf16.safetensors
- Licencia (enlace citado en la model card): https://huggingface.co/Noctaluna/Noct-Q-Uncensored-Qwen-Image-2.1/blob/main/LICENSE
