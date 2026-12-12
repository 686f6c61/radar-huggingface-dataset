# Santhoshsathish94/Wan2.2-TI2V-5B-HG

## Resumen

Wan2.2-TI2V-5B-HG es un empaquetado optimizado del modelo de difusion Wan-AI/Wan2.2-TI2V-5B-Diffusers, publicado por el usuario Santhoshsathish94 bajo el framework Clover. El modelo base es un generador de video de 5.000 millones de parametros que acepta tanto texto como imagen como entrada (text-to-video e image-to-video) y produce video a 720p y 24 fps. Esta version no modifica los pesos del modelo original, sino que los reempaqueta en un formato nativo de Tensor Cores denominado HG, con variantes HG4-16R y HG8-16R.

La aportacion principal es la reduccion de tamano: se pasa de 31,85 GiB en BF16 a aproximadamente 7,65 GiB en formato HG, lo que permite que el modelo completo resida en una unica GPU de 24 GB de consumo (por ejemplo, una RTX 4090) sin necesidad de descarga a CPU por PCIe. El repositorio ocupa 12,5 GB e incluye los ficheros empaquetados `umt5_xxl.hg4.hgpack` (codificador de texto T5) y `wan_dit_5b.hg8.hgpack` (transformador de difusion).

Es relevante porque aborda uno de los cuellos de botella practicos de los modelos de video generativo: el coste de memoria y el offloading. Al mantener el modelo integramente en VRAM en hardware de consumo, reduce la latencia asociada a los trasvases PCIe, aunque requiere el runtime propietario Clover (`clover-framework/clover-ai-system`) y la libreria `libhg_cuda_accel.so` para su ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (DiT, Diffusion Transformer) sobre Wan2.2; codificador de texto umT5-XXL |
| Parametros totales | 5.000 millones (modelo DiT); codificador T5 aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato propietario HG: HG4-16R y HG8-16R (empaquetado nativo Tensor Core) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ficheros `.hgpack` (HG4-16R, HG8-16R); libreria diffusers |
| Resolucion de salida | 720p a 24 fps |
| Tamano del repositorio | 12,5 GB |
| Tamano empaquetado | 31,85 GiB BF16 a ~7,65 GiB HG |
| Uso de VRAM | ~8,2 GiB de 24 GiB, sin offload a CPU |

## Arquitectura y entrenamiento

El modelo base Wan2.2-TI2V-5B es un modelo de difusion con arquitectura transformer (DiT) para generacion de video, acoplado a un codificador de texto umT5-XXL para la rama text-to-video. La variante TI2V admite tanto prompts de texto como imagenes de referencia, produciendo video a 720p y 24 fps. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Esta publicacion concreta no reentrena el modelo: aplica un reempaquetado de los pesos en el formato Clover HG. La variante HG4-16R se aplica al codificador de texto (`umt5_xxl.hg4.hgpack`) y la HG8-16R al transformer de difusion (`wan_dit_5b.hg8.hgpack`). El resultado son ficheros `.hgpack` que se ejecutan mediante el script `hg_media_pack_and_run.py` del framework Clover y la libreria de aceleracion CUDA `libhg_cuda_accel.so`, disenados para aprovechar los Tensor Cores y mantener el modelo residente en una sola GPU.

## Capacidades

- Generacion de video a partir de texto (text-to-video) a 720p y 24 fps.
- Generacion de video a partir de una imagen de referencia (image-to-video).
- Combinacion de prompt textual e imagen de entrada en el mismo pipeline.
- Ejecucion integra en una sola GPU de 24 GB sin offload a CPU.
- Compatibilidad declarada con la libreria diffusers (`WanPipeline`).
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Prototipado de video generativo en estaciones de trabajo con una RTX 4090: al caber en 24 GB de VRAM sin offload, permite iterar sobre prompts y semillas sin la latencia de los trasvases PCIe.
- Animacion de imagenes fijas para previsualizacion de storyboards: la rama image-to-video permite dar movimiento a un fotograma clave y evaluar la escena antes de producirla.
- Generacion de clips de marketing a 720p: util para crear borradores de anuncios o contenido para redes con resolucion suficiente para revision interna.
- Creacion de material de fondo para videojuegos o entornos virtuales: clips cortos a 24 fps que se pueden usar como texturas animadas o cinemáticas preliminares.
- Investigacion en difusion de video: el empaquetado HG facilita ejecutar el modelo en hardware de consumo para experimentos academicos con recursos limitados.
- Demos interactivas y aplicaciones locales: al no requerir multiples GPU ni servidores con offload, se puede integrar en aplicaciones de escritorio con aceleracion CUDA.
- Evaluacion comparativa de tecnicas de compresion: sirve como referencia para medir el impacto del formato HG frente al BF16 original en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~8,2 GiB en formato HG (frente a los 31,85 GiB en BF16), sobre una GPU de 24 GiB.
- GPU recomendadas: RTX 4090 (24 GB) como caso objetivo declarado; cabe en cualquier GPU con 24 GB o mas (RTX 3090, A10G de 24 GB, L4 no por VRAM, A100/H100 por exceso de capacidad).
- Cabe en GPU de consumo: si, en modelos con 24 GB de VRAM; no se documenta funcionamiento en GPU de 16 GB o menos.
- Opciones de despliegue: runtime Clover (`clover-framework/clover-ai-system`, script `hg_media_pack_and_run.py` y `libhg_cuda_accel.so`); compatible con diffusers a nivel de pipeline. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM, no aplicables a difusion de video).
- Latencia y throughput: no disponibles en la informacion proporcionada. La reduccion de offload PCIe sugiere menor latencia que la ejecucion BF16 con descarga a CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / fps | Formato | VRAM objetivo | Licencia |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B-HG (esta ficha) | 5.000 M | 720p / 24 fps | HG4-16R, HG8-16R | ~8,2 GiB (24 GB GPU) | Apache 2.0 |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers (base) | 5.000 M | 720p / 24 fps | BF16 safetensors | 31,85 GiB | Apache 2.0 |
| Otros modelos de video open source | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos verificables de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un runtime propietario: la ejecucion optimizada requiere el framework Clover y la libreria `libhg_cuda_accel.so`, lo que reduce la portabilidad frente a un despliegue estandar con diffusers.
- Formato de pesos no estandar: los ficheros `.hgpack` no son safetensors convencionales; las herramientas habituales de difusion pueden no cargarlos directamente.
- Sin datos de calidad: no se han publicado benchmarks que confirmen que el reempaquetado HG preserve la calidad visual del modelo BF16 original.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir artefactos, incoherencias temporales o contenido no solicitado.
- Idiomas: no se documenta que idiomas admite el codificador de texto; el comportamiento multilingue es desconocido.
- Sesgos: no se documentan evaluaciones de sesgo; el modelo hereda los sesgos del dataset de entrenamiento del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Wan-AI y del runtime Clover por separado.
- Madurez: el repositorio tiene 2 descargas y 0 likes, y fue creado y actualizado el mismo dia; se trata de una publicacion reciente y poco validada por la comunidad.
- Fecha de creacion anomala (2026-12-12) en los metadatos de Hugging Face; conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Santhoshsathish94/Wan2.2-TI2V-5B-HG
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Framework Clover: https://github.com/clover-framework/clover-ai-system (referenciado en la model card)
