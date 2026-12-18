# Sizzling-Brownie/MOSS-Image-SFT-Quantized

## Resumen

MOSS-Image-SFT-Quantized es una versión cuantizada a 8 bits del modelo de generación de imágenes MOSS-Image-SFT, un modelo text-to-image de la familia MOSS-Image desarrollada por OpenMOSS, ajustado mediante supervisión fina (SFT) a partir de MOSS-Image-Base. El modelo resuelve el problema de generar imágenes realistas con texto renderizado de forma legible y con control explícito de la disposición espacial de objetos, algo que la mayoría de modelos text-to-image abordan con menor precisión. La versión publicada por Sizzling-Brownie reduce el peso del repositorio a 11,2 GB mediante cuantización de 8 bits, lo que facilita su despliegue en entornos con VRAM limitada.

La relevancia actual radica en que MOSS-Image-SFT permite combinar prompts en lenguaje natural, secuencias de etiquetas y layouts en formato JSON para controlar la colocación de texto y la organización de objetos dentro de la imagen. El modelo soporta inglés y chino, lo que lo hace útil para aplicaciones bilingües como cartelería, pizarras, notas manuscritas y composiciones con texto incrustado. La arquitectura y el pipeline de inferencia son idénticos a los de MOSS-Image-Base y MOSS-Image-SFT, y se integra con la librería diffusers mediante el pipeline personalizado `pipeline_moss_image`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión text-to-image; pipeline `MOSSImagePipeline` en diffusers) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | 8 bits (según etiqueta del repositorio) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

MOSS-Image-SFT es un modelo de difusión para generación de imágenes a partir de texto, derivado mediante fine-tuning supervisado (SFT) de MOSS-Image-Base. La model card indica que mantiene la misma arquitectura y pipeline de inferencia que el modelo base, y que el ajuste SFT mejora la agrupación de texto y la organización de layouts, como se ilustra en el ejemplo comparativo de una pizarra blanca. El modelo utiliza un transformer y un codificador de texto en bfloat16, mientras que el VAE y el ruido inicial operan en float32; el VAE incluido emplea el decodificador pequeño de FLUX.2. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable es la capacidad de controlar la disposición espacial mediante prompts en lenguaje natural, secuencias de etiquetas y layouts en JSON, lo que permite especificar la posición del texto y la organización de objetos. El pipeline personalizado `pipeline_moss_image` se carga con `trust_remote_code=True` y requiere diffusers 0.38 o superior, transformers 5.3 o superior y accelerate 1.10 o superior. La cuantización a 8 bits de esta variante reduce el tamaño del repositorio a 11,2 GB, aunque no se especifica el método exacto de cuantización empleado.

## Capacidades

- Generación de imágenes text-to-image a partir de prompts en lenguaje natural en inglés y chino.
- Renderizado de texto legible dentro de la imagen, incluyendo texto manuscrito y notas en chino, como se muestra en el ejemplo de la nota en la nevera.
- Control de la disposición espacial mediante secuencias de etiquetas y layouts en formato JSON para colocar texto y organizar objetos.
- Soporte de prompts bilingües (inglés y chino) en un mismo modelo.
- Integración con diffusers mediante el pipeline personalizado `pipeline_moss_image`.
- Compatibilidad con ComfyUI a través del plugin nativo disponible en ComfyUI Manager.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento, ya que se trata de un modelo de generación de imágenes.

## Casos de uso

- Cartelería y señalética con texto incrustado: el modelo puede generar carteles con texto legible en inglés o chino gracias a su capacidad de renderizado de texto y al control de layouts en JSON, adecuado para prototipos de diseño publicitario.
- Pizarras y notas manuscritas: la mejora SFT en agrupación de texto y organización de layouts permite generar pizarras blancas con notas organizadas, útil para materiales educativos y presentaciones.
- Generación de imágenes para comercio electrónico: creación de escenas de producto con texto promocional o etiquetas, usando prompts en lenguaje natural y control de disposición de objetos.
- Prototipado rápido de interfaces y mockups: generación de imágenes con texto de interfaz en posiciones controladas mediante layouts JSON, útil para equipos de diseño que necesitan iterar conceptos visuales.
- Contenido bilingüe para mercados hispanohablantes y chinos: el soporte simultáneo de inglés y chino permite generar material gráfico para campañas dirigidas a ambos mercados sin cambiar de modelo.
- Integración en pipelines de difusión con diffusers: el modelo se puede cargar con `DiffusionPipeline.from_pretrained` y el pipeline personalizado, lo que facilita su incorporación en flujos de trabajo de generación de imágenes por lotes.
- Despliegue en ComfyUI: gracias al plugin nativo, se puede usar en flujos nodales de ComfyUI para composición de imágenes con control de texto y layout, adecuado para artistas y diseñadores técnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 11,2 GB en cuantización de 8 bits, por lo que se requiere al menos esa cantidad de VRAM para cargar los pesos, más el overhead de inferencia.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; la model card indica que se necesita una GPU NVIDIA con soporte CUDA.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio (11,2 GB) sugiere que puede caber en GPU de consumo de gama alta con 16 GB o más de VRAM, pero no se dispone de datos oficiales.
- Opciones de despliegue: diffusers (pipeline personalizado `pipeline_moss_image`), ComfyUI (plugin nativo vía ComfyUI Manager), y soporte de CPU offload y compilación según la guía del proyecto.
- Latencia y throughput estimados: no disponibles. El ejemplo de la model card usa 50 pasos de inferencia con guidance_scale de 3.0 y resolución 1024x1024, pero no se reportan tiempos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Se puede mencionar que el modelo base MOSS-Image-Base y la versión MOSS-Image-SFT de OpenMOSS son las alternativas directas dentro de la misma familia, pero no se han publicado datos comparativos de rendimiento en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-SFT-Quantized | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (Sizzling-Brownie) |
| MOSS-Image-SFT | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (OpenMOSS-Team) |
| MOSS-Image-Base | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (OpenMOSS-Team) |

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información sobre sesgos específicos del modelo.
- Riesgo de alucinación: como modelo generativo de imágenes, puede producir texto ilegible o incoherente en escenarios complejos, aunque la versión SFT mejora la agrupación de texto.
- Limitaciones de contexto o idioma: solo soporta inglés y chino; no se ha confirmado el rendimiento en otros idiomas.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribución y sin restricciones copyleft, pero se recomienda revisar los términos completos.
- Caveats para producción: el modelo requiere `trust_remote_code=True` para cargar el pipeline personalizado, lo que implica ejecutar código remoto; la cuantización a 8 bits puede degradar la calidad de imagen respecto a la versión original en bfloat16; el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción; no se han publicado benchmarks que permitan evaluar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Sizzling-Brownie/MOSS-Image-SFT-Quantized
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo SFT original: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- GitHub del proyecto: https://github.com/OpenMOSS/MOSS-Image
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/OpenMOSS-Team/MOSS-Image
- Informe técnico (PDF): https://github.com/OpenMOSS/MOSS-Image/blob/main/paper/MOSS_Image_Technical_Report.pdf
- arXiv: https://arxiv.org/abs/2610.23374
- Página del proyecto: https://openmoss.github.io/MOSS-Image/
- Guía de usuario: https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE.md
- Guía de usuario en chino: https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE_ZH.md
- ComfyUI: https://github.com/OpenMOSS/MOSS-Image/blob/main/comfyui/README.md
- ModelScope Base: https://modelscope.cn/models/openmoss/MOSS-Image-Base
- ModelScope SFT: https://modelscope.cn/models/openmoss/MOSS-Image-SFT
- Plataforma API MOSI: https://platform.mosi.cn/?utm_source=huggingface&utm_medium=readme&utm_campaign=imageapi
- X (Twitter) de OpenMOSS: https://x.com/Open_MOSS
- Discord: https://discord.gg/nXFWEyvbb
