# Spike30000/QWEN_IMAGE_nf4_w_AbliteratedTE_Diffusers

## Resumen

QWEN_IMAGE_nf4_w_AbliteratedTE_Diffusers es una variante cuantizada a 4 bits (formato NF4 de bitsandbytes) del modelo generativo Qwen-Image de Alibaba (Qwen team), un modelo de difusion basado en Diffusion Transformer (DiT) para generacion de imagen a partir de texto e instrucciones. El autor de la variante, Spike30000 (con cuantizacion atribuida a AlekseyCalvin), ha sustituido el codificador de texto/condicionamiento original por un fine-tune "abliterated" (sin censura) de Qwen2.5-VL-7B-Instruct, conocido como Qwen2.5-VL-7B-Abliterated-Caption-it, de prithivMLmods.

El objetivo es doble: reducir los requisitos de hardware del modelo base mediante la cuantizacion NF4 del componente DiT, y eliminar las restricciones de contenido del codificador de condicionamiento para habilitar generacion y edicion de imagen sin filtros. El modelo base Qwen-Image se publico bajo licencia Apache 2.0, lo que permite uso comercial y modificaciones.

Es relevante porque combina un modelo frontera de generacion de imagen con una cuantizacion accesible para GPUs de consumo, y porque demuestra el patron de sustituir el codificador VLM por variantes abliterated para eliminar filtros de contenido. El repositorio ocupa 44,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con codificador de condicionamiento VLM (Qwen2.5-VL-7B-Abliterated) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (4 bits, bitsandbytes) en el componente DiT; codificador en BF16/FP16 segun pipeline |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Diffusers) |

## Arquitectura y entrenamiento

El modelo base Qwen-Image es un modelo generativo de imagen basado en Diffusion Transformer (DiT), disenado para text-to-image e image-to-image con capacidades de edicion por instrucciones y control. En esta variante, el componente DiT se ha cuantizado a 4 bits en formato NF4 mediante el toolkit Bits&Bytes, derivado directamente de los pesos BF16 del modelo base publicados el 8 de abril de 2025, sin otras modificaciones al DiT.

El codificador de condicionamiento (que procesa prompts, instrucciones, imagenes de entrada y controles) se ha sustituido por Qwen2.5-VL-7B-Abliterated-Caption-it, un fine-tune abliterated de Qwen2.5-VL-7B-Instruct. La abliteration es una tecnica de edicion de pesos que elimina la direccion de rechazo del modelo para reducir la censura. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) en ingles y chino.
- Edicion de imagen por instrucciones (image-to-image / instruction-based editing).
- Control de composicion y aspectos mediante prompts detallados, con soporte de proporciones variables (1:1, 16:9, 9:16, 4:3, 3:4).
- Renderizado de texto dentro de la imagen, incluyendo texto en chino, numeros y simbolos matematicos (segun los ejemplos de la model card).
- Condicionamiento mediante un VLM (Qwen2.5-VL-7B) que interpreta prompts e imagenes de entrada.
- Generacion sin filtros de contenido gracias al codificador abliterated.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje general).

## Casos de uso

- Generacion de ilustraciones y arte digital: el modelo produce imagenes de alta resolucion (hasta 1664x928 en 16:9) a partir de prompts detallados, adecuado para diseno conceptual y prototipado visual.
- Edicion de imagen por instrucciones: permite modificar imagenes existentes mediante prompts en lenguaje natural, util para retoque y variaciones de diseno.
- Creacion de material grafico con texto integrado: su capacidad para renderizar texto en chino e ingles lo hace util para carteles, rotulos y mockups publicitarios.
- Prototipado de interfaces y escenas: genera composiciones cinematograficas y escenas complejas para previsualizacion en produccion audiovisual.
- Investigacion en modelos generativos sin censura: sirve como base para estudiar el efecto de la abliteration en codificadores VLM y en la generacion de imagen.
- Despliegue en hardware de consumo: la cuantizacion NF4 del DiT reduce la huella de memoria, permitiendo inferencia en GPUs de gama media-alta para experimentacion local.
- Generacion de datasets sinteticos de imagen: util para aumentar datos de entrenamiento en tareas de vision por computador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 44,9 GB, pero la cuantizacion NF4 del DiT reduce la huella respecto al modelo BF16. El codificador Qwen2.5-VL-7B en BF16 requiere aproximadamente 14-16 GB adicionales.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del codificador VLM y el DiT cuantizado, se requiere una GPU con al menos 16-24 GB de VRAM para inferencia comoda.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) y GPUs equivalentes; no confirmado en la documentacion.
- Opciones de despliegue: Diffusers (0.35.0.dev0+) y Transformers, con bitsandbytes instalado obligatoriamente para la cuantizacion NF4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QWEN_IMAGE_nf4_w_AbliteratedTE_Diffusers | no disponible | no disponible | NF4 (DiT) | Apache 2.0 | Hugging Face |
| Qwen/Qwen-Image (base) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face, ModelScope |
| Qwen2.5-VL-7B-Abliterated-Caption-it | 7B (codificador) | no disponible | BF16 | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte de que la pipeline de ejemplo presenta problemas ("We've confronted some issues with using the below pipeline"), por lo que la inferencia puede no funcionar de forma fiable sin ajustes.
- La abliteration elimina filtros de contenido; el modelo puede generar contenido sensible o inapropiado, lo que exige controles adicionales en produccion.
- El modelo solo soporta ingles y chino; no hay soporte documentado para otros idiomas.
- La cuantizacion NF4 puede degradar la calidad de generacion respecto al modelo base BF16.
- El autor indica que una alerta de ClamAV sobre los safetensors es un falso positivo; no obstante, conviene verificar la integridad de los pesos antes de desplegar.
- El repositorio no registra descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.
- No hay datos de benchmarks que permitan evaluar la calidad frente al modelo base.
- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Spike30000/QWEN_IMAGE_nf4_w_AbliteratedTE_Diffusers
- Modelo base Qwen-Image: https://huggingface.co/Qwen/Qwen-Image
- Modelo base en ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image
- Codificador Qwen2.5-VL-7B-Abliterated-Caption-it: https://huggingface.co/prithivMLmods/Qwen2.5-VL-7B-Abliterated-Caption-it/tree/main
- Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Technical Report: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen-Image/Qwen_Image.pdf
- Blog de Qwen: https://qwenlm.github.io/blog/qwen-image/
- Demo en Spaces: https://huggingface.co/spaces/Qwen/qwen-image
- Qwen Chat: https://chat.qwen.ai/
