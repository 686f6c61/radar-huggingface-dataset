# yakeru/Qwen-Image-2.1-Uncensored-GGUF

## Resumen

Qwen-Image-2.1-Uncensored-GGUF es una redistribución en formato GGUF del modelo de generación de imágenes Qwen/Qwen-Image-2.1, publicada por el usuario yakeru (con los archivos alojados en el repositorio de abenzerps). Se trata de una cuantización del modelo base original de Alibaba Qwen, orientada a la inferencia local en ComfyUI mediante el nodo ComfyUI-GGUF. El modelo conserva la arquitectura del original y añade una variante "uncensored" que relaja los filtros de contenido del modelo base.

El modelo base Qwen-Image-2.1 es un generador texto-a-imagen de tipo diffusion transformer, con aproximadamente 7.115 millones de parámetros (7.115.124.736), que emplea un text encoder Qwen3-VL de 8B y un VAE propio. Esta versión GGUF empaqueta el transformer de difusión, el text encoder y el VAE en un único repositorio para facilitar su uso en ComfyUI.

La relevancia de esta ficha radica en que permite ejecutar un generador de imágenes de última generación en hardware de consumo, con cuantizaciones que van desde BF16 (14,23 GB) hasta Q4_0 (4,15 GB), y con soporte para flujos de trabajo de texto-a-imagen y edición de imágenes. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicación reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (modelo de difusión para generación de imágenes) |
| Parametros totales | 7.115.124.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8, INT8 ConvRot, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license: other) |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1 es un generador texto-a-imagen basado en difusión, con un transformer de difusión de aproximadamente 7.115 millones de parámetros. La arquitectura concreta (tipo DiT, número de bloques, dimensión de atención) no está detallada en la información proporcionada. El pipeline incluye un text encoder Qwen3-VL de 8B en precisión BF16 (17,53 GB) o INT8 (9,35 GB), y un VAE propio de 676 MB en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona una imagen de benchmark (`assets/Qwen-Image-2.1-Benchmark.png`) pero no incluye los datos numéricos en el texto. La variante "uncensored" sugiere que se ha realizado algún tipo de ajuste fino o modificación para relajar los filtros de contenido, pero no se detalla el proceso.

## Capacidades

- Generación de imágenes texto-a-imagen: el modelo produce imágenes a partir de descripciones textuales, con soporte para flujos de trabajo de ComfyUI.
- Edición de imágenes: la model card referencia un workflow oficial de "Image Edit" (`image_qwen_image_2_1_image_edit.json`), lo que indica capacidad de edición guiada por texto.
- Integración con ComfyUI: soporte nativo mediante el nodo `Unet Loader (GGUF)` y el fork `leejet/ComfyUI-GGUF`.
- Cuantización flexible: permite elegir entre múltiples niveles de precisión según la VRAM disponible.
- Variante "uncensored": orientada a generar contenido sin los filtros del modelo base, aunque no se especifican los límites exactos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step ni multilingüismo, ya que es un modelo de imagen y no de texto.

## Casos de uso

- Generación de imágenes en local con ComfyUI: el modelo se carga en el nodo `Unet Loader (GGUF)` y permite crear imágenes a partir de prompts sin depender de servicios en la nube, usando la cuantización Q4_K_M (4,60 GB) para un equilibrio entre calidad y tamaño.
- Edición de imágenes guiada por texto: mediante el workflow oficial de edición, se puede modificar una imagen existente con instrucciones textuales, útil para retoques o variaciones creativas.
- Prototipado rápido de conceptos visuales: con la cuantización Q4_0 (4,15 GB) se puede iterar rápidamente en GPUs de consumo para explorar ideas de diseño.
- Creación de contenido para proyectos personales: la variante "uncensored" permite generar imágenes sin las restricciones del modelo base, orientada a artistas que necesitan libertad creativa.
- Integración en pipelines de automatización: al ser GGUF, se puede invocar desde scripts o flujos de ComfyUI para generar lotes de imágenes de forma programática.
- Investigación en modelos de difusión: permite estudiar el comportamiento de Qwen-Image-2.1 en diferentes niveles de cuantización y comparar la calidad frente al modelo original en BF16.
- Despliegue en entornos con VRAM limitada: el text encoder INT8 (9,35 GB) y el transformer Q4_K_M (4,60 GB) permiten ejecutar el pipeline completo en GPUs de 16-24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card incluye una imagen de benchmark (`assets/Qwen-Image-2.1-Benchmark.png`) pero no se proporcionan los valores en texto.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización del transformer y del text encoder. Con Q4_K_M (4,60 GB) y text encoder INT8 (9,35 GB) se necesita aproximadamente 14 GB de VRAM para el pipeline completo, más el VAE (676 MB).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB) para configuraciones BF16.
- ¿Cabe en GPU de consumo? Sí: con Q4_K_M y text encoder INT8 cabe en GPUs de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB) y en 24 GB con margen. La configuración BF16 (14,23 GB + 17,53 GB) requiere más de 32 GB.
- Opciones de despliegue: ComfyUI con ComfyUI-GGUF (fork leejet), nodo `Unet Loader (GGUF)`, `CLIPLoader` con type `qwen_image`, y `VAELoader`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-GGUF | 7.115.124.736 | no disponible | qwen-research | GGUF, safetensors | Hugging Face (yakeru) |
| Qwen/Qwen-Image-2.1 (base) | 7.115.124.736 | no disponible | qwen-research | safetensors | Hugging Face (Qwen) |
| Otros modelos de difusión texto-a-imagen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo de imagen, puede reproducir sesgos presentes en los datos de entrenamiento del modelo base.
- Riesgo de alucinación: en generación de imágenes, puede producir resultados incoherentes o no fieles al prompt, especialmente en cuantizaciones agresivas (Q4_0).
- Limitaciones de contexto o idioma: no se especifican los idiomas soportados; el text encoder Qwen3-VL sugiere capacidad multilingüe, pero no está confirmado.
- Restricciones de licencia: la licencia es `qwen-research` (license: other), lo que implica restricciones para uso comercial; es necesario revisar los términos de la licencia de Qwen para uso en producción.
- Caveat importante: la variante "uncensored" puede generar contenido no apto para todos los públicos; el usuario es responsable de su uso.
- La publicación tiene 0 descargas y 1 like, lo que indica que no ha sido validada por la comunidad; se recomienda probar exhaustivamente antes de usarla en producción.
- Los archivos del repositorio hacen referencia a rutas de `abenzerps` en lugar de `yakeru`, lo que puede indicar una redistribución o un error en la model card; verificar la integridad de los archivos antes de usarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yakeru/Qwen-Image-2.1-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- ComfyUI-GGUF (fork leejet): https://github.com/leejet/ComfyUI-GGUF
- Workflow texto-a-imagen: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_qwen_image_2_1_t2i.json
- Workflow edición de imagen: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_qwen_image_2_1_image_edit.json
- Archivos de cuantización (referenciados en la model card): https://huggingface.co/abenzerps/Qwen-Image-2.1-Uncensored-GGUF
