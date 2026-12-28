# YaFiPre/Noct-Q-Uncensored-Qwen-Image-2.1

## Resumen
Noct-Q-Uncensored-Qwen-Image-2.1 es un modelo de difusion texto-a-imagen derivado de Qwen/Qwen-Image-2.1 mediante una fusion de pesos modificados del transformer, publicado por el usuario YaFiPre bajo la licencia Qwen Research. Resuelve la generacion de imagenes fotorrealistas sin filtros de contenido, incluyendo desnudos y escenas explicitas, sin necesidad de aplicar LoRA adicionales sobre el modelo base. Se distribuye como archivo unico en formato safetensors cuantizado a int8 con rotacion de convolucion (convrot), pensado para cargarse directamente en ComfyUI.

El modelo se presenta en version V4 (con V3 como version previa) y esta orientado a tarjetas graficas de 8 a 12 GB de VRAM, con un peso de 7,3 GB por archivo. Requiere el text encoder qwen3vl_8b_int8_convrot y el VAE qwen_image_2.1_vae_bf16 del repositorio oficial de Comfy-Org para Qwen-Image-2.1. Su relevancia actual radica en que ofrece generacion sin censura con calidad fotorrealista en un unico archivo de difusion, evitando la cadena habitual de modelo base mas LoRA de desbloqueo.

La informacion disponible no incluye numero de parametros, longitud de contexto ni datos de entrenamiento; la ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (derivado de Qwen-Image-2.1, fusion de pesos del transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 con convrot (archivos publicados); int4, fp8, bf16 y fp16 disponibles en Civitai segun la model card |
| Idiomas soportados | no disponible (prompts en prosa; la model card incluye texto en chino e ingles) |
| Licencia | qwen-research (Qwen Research License Agreement), solo uso no comercial |
| Formato de pesos | safetensors (archivo unico de difusion, libreria diffusion-single-file) |

## Arquitectura y entrenamiento
El modelo es una fusion de pesos (base_model_relation: merge) sobre Qwen/Qwen-Image-2.1, con pesos del transformer modificados segun el archivo NOTICE del repositorio. La model card no detalla la arquitectura interna del transformer de difusion, el numero de parametros ni el esquema de entrenamiento (tokens, dataset, RLHF/DPO). Se distribuye como archivo unico de difusion en safetensors cuantizado a int8 con convrot, compatible con ComfyUI 0.37 o superior usando unicamente nodos core.

La innovacion destacable es la eliminacion de la necesidad de LoRA para contenido explicito: segun el autor, V4 renderiza escenas con pareja tal como se piden tres veces mas a menudo que V3. El flujo de inferencia usa 25 pasos, sampler euler, scheduler simple y cfg 3 con prompt negativo; con cfg 1 la generacion es aproximadamente el doble de rapida pero ignora el prompt negativo. La resolucion recomendada es 1024x1536 en vertical.

## Capacidades
- Generacion texto-a-imagen fotorrealista, incluyendo desnudos de cuerpo completo en luz diurna, flash y escenas nocturnas.
- Escenas explicitas con pareja sin LoRA adicional (mejora declarada de V4 frente a V3).
- Texto legible en carteles y etiquetas dentro de la imagen.
- Estilo anime e ilustracion pintada.
- Prompts en prosa tipo caption (quien, que hace, donde, luz y encuadre), sin trigger word ni listas de tags.
- Edicion de imagen con los mismos archivos mediante la plantilla de edicion de Qwen Image 2.1 en ComfyUI.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o video.

## Casos de uso
- Generacion de fotografia fotorrealista para proyectos creativos personales: el modelo produce retratos y cuerpo completo con prompts en prosa y resolucion 1024x1536, adecuado para tarjetas de 8 a 12 GB.
- Ilustracion editorial y carteleria con texto integrado: su capacidad de renderizar texto legible en carteles y etiquetas permite generar piezas con rotulos sin postproceso tipografico.
- Edicion de imagenes existentes: reutilizando los mismos archivos con la plantilla de edicion de Qwen Image 2.1 en ComfyUI se pueden modificar imagenes sin cambiar de modelo.
- Prototipado artistico en estilo anime o pintura: util para explorar variaciones de estilo con prompts descriptivos en lugar de cadenas de tags.
- Flujos de trabajo en ComfyUI con nodos core: al requerir solo ComfyUI 0.37 o superior y nodos nativos, encaja en pipelines locales sin dependencias personalizadas.
- Investigacion sobre modelos sin censura y sesgos: permite estudiar el comportamiento de un modelo de difusion sin filtros de contenido en entornos controlados y no comerciales.
- Generacion rapida con cfg 1: para iteraciones de concepto donde el prompt negativo no es critico, el modo cfg 1 reduce aproximadamente a la mitad el tiempo de inferencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 8 a 12 GB para el archivo int8 convrot de 7,3 GB, segun la model card.
- GPU recomendadas: no se especifican modelos concretos; el requisito declarado es una tarjeta de 8 a 12 GB.
- Cabe en GPU de consumo: si, en tarjetas de 8 a 12 GB (la model card no nombra modelos como RTX 4090 o similares).
- Opciones de despliegue: ComfyUI 0.37 o superior con nodos core, colocando el modelo en models/diffusion_models, el text encoder qwen3vl_8b_int8_convrot en models/text_encoders y el VAE qwen_image_2.1_vae_bf16 en models/vae. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de archivo unico).
- Latencia y throughput: no disponibles; la model card indica que cfg 1 es aproximadamente el doble de rapido que cfg 3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noct-Q-Uncensored-Qwen-Image-2.1 | no disponible | no disponible | sin benchmarks publicados | qwen-research (no comercial) | Hugging Face y Civitai |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | no disponible en la informacion | Qwen Research License | Hugging Face |
| Noct Q V3 (version previa del mismo autor) | no disponible | no disponible | V4 declara 3x mas exito en escenas con pareja que V3 | qwen-research (no comercial) | Hugging Face y Civitai |

No se dispone de datos de benchmarks ni de especificaciones de parametros para establecer comparaciones cuantitativas con otras alternativas de la misma categoria.

## Limitaciones y advertencias
- Contenido NSFW y no apto para todas las audiencias: el modelo esta disenado para generar desnudos y escenas explicitas, lo que exige controles de acceso y politicas de uso en cualquier despliegue.
- Licencia restrictiva: derivado de Qwen/Qwen-Image-2.1 bajo Qwen Research License Agreement, solo para uso no comercial; cualquier uso comercial requiere autorizacion expresa.
- Riesgo de alucinacion visual: como modelo de difusion, puede producir anatomia incorrecta, texto ilegible o artefactos, especialmente en prompts complejos o resoluciones fuera de 1024x1536.
- Dependencia de componentes externos: requiere el text encoder y el VAE especificos de Comfy-Org/Qwen-Image-2.1 y ComfyUI 0.37 o superior; versiones anteriores pueden no cargar el archivo.
- Sin datos de entrenamiento ni de sesgos: la model card no documenta composicion del dataset, sesgos conocidos ni evaluaciones de seguridad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por la comunidad en Hugging Face.
- Configuracion sensible: con cfg 1 se ignora el prompt negativo, lo que puede degradar el control sobre el resultado.

## Enlaces
- Hugging Face: https://huggingface.co/YaFiPre/Noct-Q-Uncensored-Qwen-Image-2.1
- Civitai (galeria, prompts, archivos int4/fp8/bf16/fp16 y reviews): https://civitai.com/models/2958896
- Text encoder: https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/text_encoders/qwen3vl_8b_int8_convrot.safetensors
- VAE: https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/main/vae/qwen_image_2.1_vae_bf16.safetensors
- Licencia: https://huggingface.co/Noctaluna/Noct-Q-Uncensored-Qwen-Image-2.1/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
