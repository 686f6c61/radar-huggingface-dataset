# stabilityai/stable-diffusion-3-medium

## Resumen

Stable Diffusion 3 Medium (SD3 Medium) es un modelo de generacion de imagenes texto-a-imagen desarrollado por Stability AI. Se presenta como la version de tamano medio de la familia Stable Diffusion 3, con 2.000 millones de parametros, e incorpora la arquitectura Multimodal Diffusion Transformer (MMDiT), que combina atencion multimodal con un transformer de difusion. El modelo se publico en mayo de 2024 junto con un paper tecnico (arXiv:2403.03206) y supone un salto respecto a SDXL en calidad de renderizado de texto, composicion y adherencia al prompt.

El modelo resuelve la generacion de imagenes fotorrealistas y artisticas a partir de descripciones en lenguaje natural, con especial enfasis en la representacion de texto dentro de la imagen y en la coherencia anatomica y compositiva. Es relevante porque introduce el backbone MMDiT en el rango de 2B de parametros, lo que permite ejecutarlo en hardware de consumo razonablemente potente, a diferencia de las variantes mayores de la familia (SD3 Large y SD3 Large Turbo).

La distribucion se realiza bajo la licencia Stability AI Community License, con acceso restringido (gated) en Hugging Face: es necesario aceptar las condiciones del repositorio antes de descargar los pesos. El repositorio ocupa 67,4 GB e incluye pesos en formato single-file (diffusers), con variantes de precision fp16 y fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (Multimodal Diffusion Transformer) con text encoders triple (CLIP-L, CLIP-G, T5-XXL) |
| Parametros totales | 2.000 millones (modelo de difusion); los text encoders suman aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompt maximo tipico de 77 tokens por encoder CLIP; T5-XXL admite hasta 512 tokens) |
| Tipos de cuantizacion | fp16, fp32; variantes GGUF y quantizadas de la comunidad (no oficiales) |
| Idiomas soportados | en (ingles) |
| Licencia | Stability AI Community License (stabilityai-ai-community) |
| Formato de pesos | diffusion-single-file (safetensors), compatible con diffusers |

## Arquitectura y entrenamiento

SD3 Medium se basa en la arquitectura MMDiT, un transformer de difusion que procesa conjuntamente tokens de texto e imagenes mediante atencion multimodal, en lugar de la atencion cruzada clasica de los UNet de generaciones anteriores. El modelo emplea tres text encoders en paralelo: CLIP-L, CLIP-G y T5-XXL, cuyas representaciones se concatenan para condicionar la generacion. Esta combinacion mejora la comprension de prompts largos y complejos, especialmente en lo relativo a tipografia y relaciones espaciales.

El entrenamiento utiliza rectified flow (flow matching), una formulacion que sustituye el ruido gaussiano clasico por trayectorias rectas entre distribucion de ruido y datos, lo que en la practica reduce el numero de pasos de muestreo necesarios y mejora la estabilidad. Stability AI no ha publicado el numero exacto de tokens de imagen ni la composicion completa del dataset en la informacion disponible; el paper tecnico describe el uso de datos filtrados y curados a gran escala, pero los detalles cuantitativos no se detallan en la ficha del repositorio. No se especifica si hubo RLHF o DPO, aunque en modelos de difusion el ajuste suele realizarse mediante fine-tuning supervisado y, en su caso, preference optimization.

## Capacidades

- Generacion de imagenes texto-a-imagen de alta resolucion (hasta 1024x1024 de forma nativa).
- Renderizado de texto dentro de la imagen con calidad notablemente superior a SDXL, gracias al encoder T5-XXL.
- Comprension de prompts largos y complejos con multiples sujetos, atributos y relaciones espaciales.
- Generacion fotorrealista, ilustracion, arte conceptual y estilos artisticos diversos.
- Control de composicion mediante prompts detallados (no incluye ControlNet nativo en esta version).
- Soporte de image-to-image y inpainting a traves del pipeline diffusers (no como tarea principal del checkpoint base).
- Capacidad multilingue limitada: el modelo esta entrenado y etiquetado principalmente en ingles.
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo puramente generativo de imagen.

## Casos de uso

- Generacion de ilustraciones para articulos y blogs: el modelo produce imagenes coherentes a partir de descripciones detalladas, util para medios digitales que necesitan material visual rapido sin depender de bancos de imagenes.
- Diseno de carteles y material promocional con texto integrado: la mejora en renderizado tipografico permite generar carteles con titulos legibles, reduciendo el retoque posterior en editores graficos.
- Prototipado de conceptos en diseno de producto: los equipos de diseno pueden iterar sobre variaciones visuales de un concepto a partir de prompts descriptivos antes de pasar a modelado 3D o render final.
- Creacion de assets para videojuegos indie: generacion de fondos, iconos y concept art en lotes, con la ventaja de ejecutarse en GPUs de consumo para estudios pequenos.
- Marketing y redes sociales: produccion de imagenes de campana en multiples estilos y formatos, con control fino mediante prompts largos que describen marca, paleta y composicion.
- Educacion y divulgacion: generacion de diagramas ilustrativos y escenas explicativas para materiales didacticos, aprovechando la capacidad de representar texto y relaciones espaciales.
- Investigacion en generacion de imagen: SD3 Medium sirve como baseline de 2B parametros para experimentos de flow matching, MMDiT y evaluacion de adherencia al prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper tecnico (arXiv:2403.03206) incluye evaluaciones comparativas con SDXL y otros modelos, pero los valores numericos no se recogen en la ficha del repositorio proporcionada; se recomienda consultar el paper para datos cuantitativos de FID, CLIP score y evaluaciones humanas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 10-12 GB para generar a 1024x1024, incluyendo los text encoders (T5-XXL es el componente mas pesado).
- VRAM estimada en fp32: en torno a 20-24 GB.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) para fp16 comodo; A100 40/80 GB y H100 para despliegue en produccion o lotes grandes.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) y, con cuantizacion o descarga de encoders, en GPUs de 12-16 GB como RTX 4070 Ti o 4080.
- Opciones de despliegue: diffusers (oficial), ComfyUI, Automatic1111 (mediante extensiones), InvokeAI; tambien existen variantes GGUF de la comunidad para llama.cpp-like runners de difusion, aunque no son oficiales.
- Latencia y throughput estimados: no disponibles de forma oficial; en RTX 4090 se suele obtener una imagen 1024x1024 en pocos segundos con 28-30 pasos, pero no se confirma en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/prompt | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stable Diffusion 3 Medium | 2B (difusion) | 77 tokens CLIP / 512 T5 | Stability AI Community | Gated en HF |
| SDXL | 2.6B (UNet) + encoders | 77 tokens CLIP | CreativeML OpenRAIL++-M | Abierto en HF |
| Stable Diffusion 3 Large | 8B (difusion) | 77 tokens CLIP / 512 T5 | Stability AI Community | Gated en HF |
| FLUX.1 [dev] | 12B | 512 tokens T5 | FLUX.1 dev non-commercial | Gated en HF |

SD3 Medium se situa entre SDXL (calidad inferior en texto y composicion, pero licencia mas permisiva) y SD3 Large (mayor calidad pero mucho mas costoso en VRAM). Frente a FLUX.1 [dev], SD3 Medium es mas ligero y con licencia community, mientras que FLUX ofrece mayor calidad pero con licencia no comercial en su variante dev.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo puede reproducir estereotipos de genero, raza y profesion presentes en los datos de entrenamiento; se recomienda auditar prompts y salidas en produccion.
- Riesgo de alucinacion visual: puede generar anatomias incorrectas (manos, dedos), texto mal formado en prompts complejos y composiciones fisicamente imposibles.
- Limitacion de idioma: solo soporta ingles de forma nativa; prompts en castellano pueden degradar la adherencia.
- Restricciones de licencia: la Stability AI Community License permite uso comercial solo por debajo de un umbral de ingresos anuales (1 millon de USD) y con condiciones; por encima se requiere licencia empresarial. Verificar terminos antes de uso comercial.
- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es descarga anonima.
- Contexto de prompt limitado en CLIP (77 tokens); aunque T5-XXL amplia a 512, prompts muy largos pueden perder detalle.
- No incluye ControlNet ni herramientas de control estructural de forma nativa en este checkpoint; requieren integraciones externas.
- Calidad variable segun el sampler y el numero de pasos; no hay valores oficiales de latencia publicados.

## Enlaces

- Hugging Face: https://huggingface.co/stabilityai/stable-diffusion-3-medium
- Paper tecnico: https://arxiv.org/abs/2403.03206
- Blog de Stability AI sobre SD3: https://stability.ai/news/stable-diffusion-3
- Licencia Stability AI Community: https://stability.ai/license
- Repositorio diffusers: https://github.com/huggingface/diffusers
