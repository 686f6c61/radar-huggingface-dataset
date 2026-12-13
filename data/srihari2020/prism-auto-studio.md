# Srihari2020/prism-auto-studio

## Resumen

Prism Auto Studio es un paquete de generación de imágenes local que combina dos modelos SDXL (Stable Diffusion XL) bajo una interfaz Streamlit y una capa de enrutado automático. Lo desarrolla el usuario Srihari2020 y se distribuye en Hugging Face como repositorio de la librería diffusers con pesos en safetensors. No es un modelo único entrenado desde cero, sino una aplicación autocontenida que empaqueta dos checkpoints base: RealVisXL V5.0 Lightning (orientado a fotorrealismo) y Animagine XL 3.1 (orientado a anime 2D).

El problema que resuelve es la fricción de configurar un estudio de imagen local: el sistema detecta si el prompt pide fotorrealismo o anime, carga el motor correspondiente, limpia el prompt de muletillas conversacionales, mapea personajes de anime a sus etiquetas Danbooru y aplica un paso de detalle Hires 1.5x siempre activo. Todo ello optimizado para GPUs de 8 GB de VRAM mediante bfloat16, offload de CPU, VAE tiling y liberación de caché CUDA al cambiar de motor.

Es relevante ahora por dos motivos: por un lado, demuestra un patrón de empaquetado de modelos (aplicación + pesos + enrutado) que reduce el tiempo de puesta en marcha; por otro, el repositorio ocupa 20,8 GB y no tiene descargas registradas en el momento de la consulta, por lo que debe evaluarse como proyecto incipiente y no como un checkpoint de referencia. La licencia del código es MIT, mientras que los pesos heredan las licencias de sus modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (SDXL, Stable Diffusion XL); dos checkpoints empaquetados: RealVisXL V5.0 Lightning y Animagine XL 3.1 |
| Parametros totales | no disponible (no se declara el recuento; los checkpoints SDXL son de aproximadamente 2,6 mil millones de parámetros cada uno según la arquitectura SDXL estándar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; no hay ventana de contexto de tokens de texto) |
| Tipos de cuantizacion | Pesos en bfloat16; no se documentan variantes GGUF, FP8 ni INT8 |
| Idiomas soportados | no disponible (los prompts se procesan con el text encoder de SDXL; la model card no declara idiomas) |
| Licencia | MIT para el código de la aplicación; los pesos siguen las licencias de RealVisXL V5.0 Lightning y Animagine XL 3.1 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es SDXL, un modelo de difusión latente con un UNet y un par de text encoders (CLIP ViT-L y OpenCLIP ViT-bigG), que genera imágenes a partir de ruido latente condicionado por el prompt. Prism Auto Studio no entrena pesos nuevos: actúa como orquestador sobre dos checkpoints ya existentes. El motor de fotorrealismo usa RealVisXL V5.0 Lightning con 10 pasos, CFG 2.2 y sampler SDE DPM-Solver++ Karras; el motor de anime usa Animagine XL 3.1 con 22 pasos, CFG 6.5 y Euler Ancestral.

La innovación técnica está en la capa de aplicación, no en el modelo: enrutado automático por detección de intención del prompt, normalización de prompts (eliminación de frases conversacionales), mapeo de personajes a etiquetas Danbooru, selección automática de relación de aspecto y un pase Hires fix de 1.5x mediante img2img con strength 0.28. La optimización de memoria combina bfloat16, enable_model_cpu_offload(), VAE tiling y vaciado de caché CUDA al alternar motores. No se documentan datos de entrenamiento propios, número de tokens, composición del dataset ni fases de RLHF o DPO, porque el proyecto no entrena.

## Capacidades

- Generación de imágenes text-to-image con dos estilos: fotorrealismo y anime 2D.
- Enrutado automático entre motores según el prompt, sin selección manual por parte del usuario.
- Limpieza y normalización de prompts: elimina muletillas conversacionales y reformula la petición.
- Mapeo de personajes de anime a etiquetas Danbooru para mejorar el parecido.
- Selección automática de relación de aspecto según el contenido del prompt.
- Pase de detalle Hires fix 1.5x siempre activo (segunda etapa img2img con strength 0.28) para afinar caras, manos y texturas.
- Interfaz Streamlit de configuración mínima: escribir prompt, generar y descargar el resultado.
- Ejecución local con offload de CPU y VAE tiling para GPUs de 8 GB de VRAM.
- No se documenta soporte de tool calling, agentes, visión de entrada, audio ni modo de razonamiento.

## Casos de uso

- Estudio de imagen local para desarrolladores: clonar el repositorio, instalar dependencias y lanzar `streamlit run app.py` permite disponer de generación de imágenes sin servicios en la nube ni configuración de pipelines, útil para prototipos rápidos.
- Generación de ilustraciones anime con personajes concretos: el mapeo a etiquetas Danbooru y el motor Animagine XL 3.1 permiten obtener retratos de personajes conocidos con mayor fidelidad que un prompt genérico.
- Render fotorrealista de producto o retrato: el motor RealVisXL V5.0 Lightning con 10 pasos y CFG 2.2 ofrece generación rápida en pocos pasos, adecuada para iterar variaciones de una misma escena.
- Pruebas de concepto en hardware de consumo: al estar optimizado para 8 GB de VRAM, sirve para validar flujos de generación de imagen en equipos con RTX 5060 o similares sin necesidad de GPU de datacenter.
- Automatización de assets para prototipos de videojuegos o aplicaciones: el enrutado automático y la selección de aspecto reducen la intervención manual al generar lotes de imágenes de distinto estilo.
- Docencia y demostración de pipelines de difusión: el código MIT y la estructura de dos motores conmutables facilitan explicar el enrutado, el Hires fix y la gestión de memoria en un entorno reproducible.
- Base para experimentación con samplers y pasos: al exponer dos configuraciones distintas (SDE DPM-Solver++ Karras frente a Euler Ancestral) se puede comparar el efecto de cada sampler sobre el mismo prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB o más para inferencia con bfloat16 y offload de CPU; el autor indica que está probado en una RTX 5060 de 8 GB.
- RAM del sistema: 16 GB o más recomendados para el offload de CPU.
- Almacenamiento: aproximadamente 15 GB libres para los dos modelos SDXL empaquetados; el repositorio completo ocupa 20,8 GB.
- GPU recomendadas: NVIDIA con 8 GB o más de VRAM; no se documentan pruebas en A100, H100 ni RTX 4090, aunque por capacidad de memoria deberían funcionar.
- ¿Cabe en GPU de consumo? Sí, según el autor, en tarjetas de 8 GB como la RTX 5060.
- Opciones de despliegue: la aplicación Streamlit incluida; la librería diffusers permite cargar los checkpoints por separado en otros entornos, pero no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a difusión).
- Latencia y throughput: no disponibles; el autor solo indica el número de pasos por motor (10 y 22) y el pase Hires adicional.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Prism Auto Studio | Aplicación + 2 checkpoints SDXL | no disponible (SDXL estándar) | no aplica | Sin benchmarks publicados | MIT (código); pesos según upstream | Hugging Face, 0 descargas |
| RealVisXL V5.0 Lightning | Checkpoint SDXL fotorrealista | no disponible (SDXL estándar) | no aplica | Sin datos en esta ficha | Según su model card | Hugging Face (modelo base) |
| Animagine XL 3.1 | Checkpoint SDXL anime | no disponible (SDXL estándar) | no aplica | Sin datos en esta ficha | Según su model card | Hugging Face (modelo base) |
| SDXL base 1.0 | Checkpoint SDXL generalista | no disponible (SDXL estándar) | no aplica | Sin datos en esta ficha | CreativeML Open RAIL++-M | Hugging Face |

La comparativa relevante no es de rendimiento, sino de empaquetado: Prism Auto Studio añade enrutado, normalización de prompts y Hires fix sobre dos checkpoints que por separado requerirían configuración manual de pipelines.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier mejora de calidad depende de los checkpoints base, no del proyecto.
- Sin benchmarks ni evaluaciones publicadas; no hay evidencia cuantitativa de calidad frente a alternativas.
- Cero descargas registradas en el momento de la consulta y dos likes: proyecto incipiente, sin validación comunitaria.
- El repositorio pesa 20,8 GB y requiere clonar con Git LFS, lo que complica su uso en entornos con almacenamiento limitado.
- La licencia MIT cubre el código de la aplicación, pero los pesos heredan las condiciones de RealVisXL V5.0 Lightning y Animagine XL 3.1; es necesario revisar ambas antes de uso comercial.
- Riesgo de sesgos y alucinación visual inherente a los modelos de difusión: anatomía incorrecta, texto ilegible en la imagen y estereotipos en la representación de personas.
- El enrutado automático puede clasificar mal un prompt ambiguo y cargar el motor equivocado, con el consiguiente cambio de estilo.
- El mapeo a etiquetas Danbooru está limitado a personajes populares; personajes poco conocidos no se beneficiarán de él.
- No se declaran idiomas soportados; los prompts en castellano pueden funcionar peor que en inglés, dado el text encoder de SDXL.
- El pase Hires fix siempre activo incrementa el tiempo de generación y el consumo de memoria; en GPUs justas de 8 GB puede provocar intercambio a CPU.
- No hay información sobre latencia, throughput ni estabilidad en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Srihari2020/prism-auto-studio
- Modelo base fotorrealista: https://huggingface.co/SG161222/RealVisXL_V5.0_Lightning
- Modelo base anime: https://huggingface.co/cagliostrolab/animagine-xl-3.1
