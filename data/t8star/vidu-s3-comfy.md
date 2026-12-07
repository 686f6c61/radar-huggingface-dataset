# t8star/Vidu-S3-Comfy

## Resumen

Vidu-S3-Comfy es un paquete de pesos cuantizados del modelo Vidu S3, empaquetados por el usuario t8star para su uso directo con los nodos nativos de ComfyUI. El modelo subyacente, Vidu S3, es un sistema de generacion y edicion de video desarrollado por GensPI, orientado a dos tareas principales: edicion de video (video editing) y generacion de avatares parlantes (talking-head) a partir de imagen y audio. Este repositorio no introduce pesos nuevos: reorganiza el modelo base en cuatro variantes cuantizadas (editing-mini, avatar-mini, editing-pro y avatar-pro) junto con los codificadores, decodificadores y modelos de refinado necesarios para ejecutarlo.

La relevancia de este paquete radica en que reduce la barrera de entrada para ejecutar un modelo de video de gran tamano en entornos locales con ComfyUI. Mientras que el backbone en BF16 debe obtenerse del repositorio upstream, estas variantes cuantizadas (W8A8 para Mini, W4A8 para Pro) permiten desplegar el modelo en GPUs de gama alta de consumo o en estaciones de trabajo con VRAM limitada, a costa de un mayor consumo de disco (hasta 140 GiB por variante Pro instalada de forma independiente).

El modelo base es multimodal: procesa imagen, video y audio, y genera video. Soporta idiomas chino e ingles. La licencia es especifica (vidu-s3-community) y presenta restricciones geograficas notables, incluyendo la necesidad de autorizacion escrita separada para la UE, Reino Unido, EE. UU. y Corea del Sur.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de difusion para video; el paquete incluye text encoder T5Gemma, VAE de video Wan y VAE de audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 (variantes Mini), W4A8 (variantes Pro) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | vidu-s3-community (license: other); requiere autorizacion escrita para UE, Reino Unido, EE. UU. y Corea del Sur |
| Formato de pesos | safetensors |
| Tamano del repositorio | 284,9 GB (descarga completa de las cuatro variantes: ~265,3 GiB) |
| Variantes incluidas | editing-mini (65,5 GiB), avatar-mini (81,7 GiB), editing-pro (124,8 GiB), avatar-pro (140,0 GiB) |
| Modelo base | GensPI/Vidu-S3 |
| Pipeline | image-to-video |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Vidu S3. Por los componentes que acompanan al paquete se puede inferir que se trata de un sistema generativo de video con multiple codificadores: un text encoder T5Gemma-9B-9B-prefixlm-it (de Google, sujeto a los terminos de Gemma), un VAE de video basado en Wan2.2-TI2V-5B y un VAE de audio, ademas de un modelo wav2vec2-base-960h para el procesamiento de audio en las variantes de avatar. El paquete incluye tambien un modelo de refinado (refiner) especifico para cada tarea (editing y avatar).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de este repositorio concreto es el empaquetado cuantizado: las variantes Mini usan cuantizacion W8A8 (8 bits en pesos y activaciones) y las Pro usan W4A8 (4 bits en pesos, 8 bits en activaciones), lo que reduce el espacio en disco y la VRAM necesaria respecto al backbone BF16, aunque el autor indica que los pesos no han sido modificados en su contenido, solo reorganizados por directorio de nodo.

## Capacidades

- Edicion de video: modificacion de videos existentes guiada por instrucciones o referencias, con variantes Mini y Pro segun el equilibrio entre calidad y requisitos de hardware.
- Generacion de avatares parlantes (talking-head): generacion de video de una persona a partir de una imagen y una pista de audio, usando el VAE de audio y wav2vec2.
- Image-to-video: el pipeline declarado es image-to-video, por lo que acepta imagenes como entrada para generar video.
- Edicion con doble imagen de referencia: el flujo de trabajo de ejemplo (workflow 04) demuestra edicion con dos imagenes de referencia.
- Soporte multilingue limitado a chino e ingles, tanto en las instrucciones como en el text encoder.
- Integracion nativa con ComfyUI mediante nodos dedicados (Comfyui-Vidu-S3-T8), con descarga automatica de archivos desde una fuente upstream fijada por version.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; es un modelo generativo de video, no un LLM de proposito general.

## Casos de uso

- Edicion de video en produccion audiovisual: el modelo permite modificar planos existentes (cambiar elementos, estilos o referencias) usando la variante editing-pro en una estacion de trabajo con GPU de 80 GB, integrándose en un pipeline de postproduccion con ComfyUI como interfaz.
- Generacion de avatares para formacion corporativa: a partir de una imagen del ponente y una locucion en chino o ingles, la variante avatar-mini (81,7 GiB) genera video de talking-head para cursos y materiales internos sin necesidad de rodaje.
- Localizacion de contenido: con soporte de chino e ingles, el modelo puede generar versiones de un mismo video para ambos mercados, manteniendo el avatar y adaptando el audio.
- Prototipado rapido de ideas creativas: la variante editing-mini (65,5 GiB) permite iterar sobre conceptos de video en local antes de pasar a la variante Pro para la version final.
- Creacion de contenido para redes sociales: generacion de videos cortos con avatares parlantes a partir de guiones y retratos, usando ComfyUI como entorno de automatizacion por lotes.
- Investigacion en generacion de video: el paquete facilita experimentar con un modelo de video de gran escala cuantizado, comparando el efecto de W8A8 frente a W4A8 en la calidad de salida.
- Integracion en flujos de automatizacion con API: el autor ofrece un endpoint API (seedance.nz) para quienes no quieran desplegar el modelo localmente, util para integraciones en aplicaciones web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el espacio en disco por variante instalada de forma independiente es de 65,5 GiB (editing-mini), 81,7 GiB (avatar-mini), 124,8 GiB (editing-pro) y 140,0 GiB (avatar-pro). La VRAM necesaria sera del orden de la variante elegida, aunque puede diferir por la carga de codificadores y del refiner.
- GPU recomendadas: no especificadas en la informacion disponible. Por el volumen de pesos, las variantes Pro requieren GPUs de centro de datos (A100 80 GB, H100) o configuraciones multi-GPU; las variantes Mini podrian caber en GPUs de gama alta de consumo con suficiente VRAM, aunque no se confirma.
- Cabe en GPU de consumo: no confirmado. La variante editing-mini (65,5 GiB) excede la VRAM de cualquier GPU de consumo actual de 24 GB, por lo que en principio no cabe en una sola GPU consumer.
- Opciones de despliegue: ComfyUI con los nodos Comfyui-Vidu-S3-T8 (metodo oficial de este paquete). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Almacenamiento: se requieren al menos 265,3 GiB libres para la descarga completa de las cuatro variantes.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria (generacion y edicion de video con avatares parlantes).

## Limitaciones y advertencias

- Licencia restrictiva: la licencia vidu-s3-community exige autorizacion escrita separada para uso en la UE, Reino Unido, EE. UU. y Corea del Sur. Es imprescindible revisar LICENSE, USE_CONDITIONS.md, NOTICE y THIRD_PARTY_NOTICES.md antes de cualquier uso comercial.
- Obligacion de marcado: debe conservarse la identificacion de contenido generado por IA.
- Componentes con licencias propias: el text encoder T5Gemma esta sujeto a los terminos de Gemma (incluida su politica de uso prohibido); Wan VAE y wav2vec2 conservan licencia Apache 2.0. El cumplimiento debe verificar cada componente por separado.
- Idiomas limitados: solo chino e ingles; no se documenta soporte de castellano ni de otras lenguas.
- Requisitos de hardware muy elevados: incluso la variante mas ligera ocupa 65,5 GiB, lo que descarta el despliegue en la mayoria de equipos de consumo.
- Este repositorio es un empaquetado de terceros (t8star), no el modelo oficial; la calidad y el comportamiento dependen del modelo base GensPI/Vidu-S3. El autor indica que los pesos no se han modificado, pero conviene verificar los checksums SHA-256 incluidos.
- Riesgo de alucinacion visual y artefactos: no se documentan metricas de fidelidad; en modelos generativos de video es habitual la aparicion de artefactos en caras, manos y movimiento, especialmente en las variantes cuantizadas a 4 bits.
- Sin datos de benchmarks: no es posible evaluar objetivamente la perdida de calidad de las variantes W4A8 frente a W8A8 o al backbone BF16 con la informacion disponible.
- Fecha de creacion futura (2026-12-07) y cero descargas: el repositorio es muy reciente y no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/t8star/Vidu-S3-Comfy
- Modelo base upstream: https://huggingface.co/GensPI/Vidu-S3
- Nodos ComfyUI (GitHub): https://github.com/T8mars/Comfyui-Vidu-S3-T8
- Guia en ingles de los nodos: https://github.com/T8mars/Comfyui-Vidu-S3-T8/blob/main/README_EN.md
- Fuente fijada de descargas: https://github.com/T8mars/Comfyui-Vidu-S3-T8/blob/main/vidus3/models.lock.json
- Checksums SHA-256: https://huggingface.co/t8star/Vidu-S3-Comfy/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/t8star/Vidu-S3-Comfy/blob/main/LICENSE
- Text encoder T5Gemma: https://huggingface.co/google/t5gemma-9b-9b-prefixlm-it
- VAE de video Wan: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- wav2vec2: https://huggingface.co/facebook/wav2vec2-base-960h
- Bilibili del autor: https://space.bilibili.com/385085361
- YouTube del autor: https://www.youtube.com/@T8star-Aix/
- Perfil Hugging Face del autor: https://huggingface.co/t8star
- Galeria gratuita: https://www.openzhenzhen.com
- API del autor: https://api.seedance.nz/sign-up?aff=5f4w
