# sky2274/MOSS-Image-SFT

## Resumen

MOSS-Image-SFT es un modelo de generación de imágenes a partir de texto (text-to-image) desarrollado por OpenMOSS, obtenido mediante ajuste fino supervisado (SFT) sobre MOSS-Image-Base. Pertenece a la familia MOSS-Image y emplea la misma arquitectura y pipeline de inferencia que su modelo base, por lo que es un sustituto directo que mejora la calidad del resultado sin cambiar la integración técnica.

El modelo está orientado a la generación controlable: acepta prompts en lenguaje natural, secuencias de etiquetas y layouts en formato JSON para controlar la colocación del texto y la disposición de objetos en la imagen. Según la model card, el ajuste fino produce una agrupación de texto más clara y layouts más organizados en comparación con el modelo base, lo que resulta relevante para aplicaciones donde el texto renderizado dentro de la imagen debe ser legible y coherente.

Con 5.082.308.624 parámetros (aproximadamente 5,08 mil millones) y un repositorio de 27,2 GB, es un modelo de difusión de tamaño medio que se distribuye en formato safetensors y se integra con la librería diffusers mediante un pipeline personalizado. Soporta inglés y chino, y se publica bajo licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión text-to-image (pipeline MOSSImagePipeline de diffusers); no se detalla la arquitectura interna en la información disponible |
| Parametros totales | 5.082.308.624 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 para transformer y text encoder, float32 para VAE y ruido inicial) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MOSS-Image-SFT es un modelo de difusión para generación de imágenes condicionada por texto, derivado de MOSS-Image-Base mediante ajuste fino supervisado (SFT). La model card no detalla la arquitectura interna del transformer de difusión ni el número de tokens o la composición del dataset de entrenamiento. El pipeline de inferencia utiliza un transformer y un text encoder en bfloat16, mientras que el VAE y el ruido inicial operan en float32. El VAE incluido emplea el decodificador pequeño de FLUX.2.

El modelo hereda del base la capacidad de aceptar prompts en lenguaje natural, secuencias de etiquetas y layouts JSON para el control de la disposición espacial y la colocación de texto. La innovación principal del SFT es la mejora en la agrupación de texto y la organización de layouts, según la comparación visual incluida en la model card. No se especifica en la información disponible si se emplearon técnicas de RLHF, DPO u otras etapas de alineación adicionales.

## Capacidades

- Generación de imágenes a partir de prompts en lenguaje natural (inglés y chino).
- Control mediante secuencias de etiquetas (tag sequences) para describir la escena.
- Control mediante layouts en formato JSON para posicionar texto y organizar objetos en la imagen.
- Renderizado de texto dentro de la imagen, con mejoras en agrupación y legibilidad respecto al modelo base.
- Generación de texto manuscrito y rotulado en chino e inglés dentro de la imagen (según el ejemplo de la model card con una nota manuscrita en chino).
- Integración con diffusers mediante el pipeline personalizado MOSSImagePipeline.
- Soporte de integración con ComfyUI a través de un plugin nativo disponible en ComfyUI Manager.
- No se documentan capacidades de tool calling, agentes, visión de entrada ni audio en la información disponible.

## Casos de uso

- Generación de carteles y material promocional con texto integrado: el modelo puede renderizar titulares y rótulos legibles dentro de la imagen, lo que lo hace adecuado para pósters, banners y flyers donde el texto debe ser claro.
- Maquetación de infografías y pizarras: gracias al control por layouts JSON, se puede especificar la disposición de objetos y bloques de texto, útil para diagramas, pizarras blancas y esquemas visuales.
- Prototipado de interfaces y mockups: la capacidad de colocar texto y elementos en posiciones concretas permite generar mockups de pantallas, etiquetas de producto y envases con rotulación coherente.
- Ilustración editorial con texto en chino e inglés: útil para publicaciones bilingües, cómics, viñetas y material educativo donde aparecen rótulos en ambos idiomas.
- Generación de imágenes para catálogos de producto: el control de disposición permite crear escenas con productos y etiquetas descriptivas, adecuado para comercio electrónico.
- Creación de contenido para redes sociales: generación rápida de imágenes con texto promocional en inglés o chino, integrable en flujos de producción mediante diffusers o ComfyUI.
- Automatización de assets gráficos en pipelines: al integrarse con diffusers y ComfyUI, puede incorporarse en procesos automatizados de generación de imágenes con parámetros controlados (seed, pasos, guidance).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,08 mil millones de parámetros en bfloat16, los pesos del transformer ocupan aproximadamente 10 GB, a lo que hay que sumar el text encoder y el VAE en float32, por lo que se recomienda un mínimo orientativo de 16-24 GB de VRAM (estimación, no dato oficial).
- GPU recomendadas: no se especifican en la model card; por tamaño, una NVIDIA A100 o H100 ofrece margen holgado, y una RTX 4090 (24 GB) debería ser suficiente para inferencia en bfloat16.
- Cabe en GPU de consumo: probablemente en RTX 4090 y GPUs con 24 GB o más; en GPUs con menos VRAM puede requerirse offload a CPU (la model card menciona opciones de CPU offload en la guía del proyecto).
- Opciones de despliegue: diffusers (DiffusionPipeline con custom_pipeline), ComfyUI (plugin nativo) y la plataforma API MOSI; la model card no menciona vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de este tipo).
- Latencia y throughput: no disponibles. La configuración de ejemplo usa 50 pasos de inferencia, guidance_scale 3.0 y resolución 1024x1024.
- Requisitos de software: Python 3.10 o superior, PyTorch 2.9 o superior con CUDA, diffusers >= 0.38, transformers >= 5.3, accelerate >= 1.10, safetensors >= 0.6 y Pillow >= 10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-SFT | 5,08 mil millones | 1024x1024 en el ejemplo; contexto no disponible | en, zh | Apache 2.0 | Hugging Face, ModelScope, ComfyUI, API MOSI |
| MOSS-Image-Base | No disponible | Misma arquitectura y pipeline | en, zh | Apache 2.0 (segun modelo base) | Hugging Face, ModelScope |
| Otros modelos text-to-image de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible solo permite comparar con MOSS-Image-Base, del que el SFT es una versión ajustada con mejor agrupación de texto y layouts más organizados. No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; como modelo entrenado con datos web, es previsible que herede sesgos de representación, pero no se aportan datos concretos.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir texto ilegible o mal formado y disposiciones incoherentes, especialmente con prompts complejos o layouts densos.
- Limitaciones de idioma: solo se declaran inglés y chino; el rendimiento en otros idiomas, incluido el castellano, no está garantizado.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial; conviene revisar igualmente las condiciones del modelo base y de los componentes (VAE basado en FLUX.2) por si tuvieran términos adicionales.
- Dependencia de código remoto: el pipeline requiere trust_remote_code=True y un custom_pipeline, lo que implica ejecutar código del autor; debe auditarse en entornos de producción.
- Requisitos de software estrictos: versiones mínimas de diffusers, transformers y PyTorch que pueden no estar disponibles en todos los entornos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una publicación reciente y poco validada por la comunidad, lo que aconseja pruebas propias antes de adoptarla en producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sky2274/MOSS-Image-SFT
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo SFT oficial: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- ModelScope (base): https://modelscope.cn/models/openmoss/MOSS-Image-Base
- ModelScope (SFT): https://modelscope.cn/models/openmoss/MOSS-Image-SFT
- Repositorio GitHub: https://github.com/OpenMOSS/MOSS-Image
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/OpenMOSS-Team/MOSS-Image
- Página del proyecto: https://openmoss.github.io/MOSS-Image/
- Informe técnico (PDF): https://github.com/OpenMOSS/MOSS-Image/blob/main/paper/MOSS_Image_Technical_Report.pdf
- arXiv: https://arxiv.org/abs/2610.23374
- Guía de usuario: https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE.md
- Guía de usuario en chino: https://github.com/OpenMOSS/MOSS-Image/blob/main/USERGUIDE_ZH.md
- Integración ComfyUI: https://github.com/OpenMOSS/MOSS-Image/blob/main/comfyui/README.md
- Plataforma API MOSI: https://platform.mosi.cn/?utm_source=huggingface&utm_medium=readme&utm_campaign=imageapi
- X (Twitter) de OpenMOSS: https://x.com/Open_MOSS
- Discord: https://discord.gg/nXFWEyvbb
