# zhihzz/sobel-1

## Resumen

sobel-1 es un adaptador LoRA de generación texto-a-imagen entrenado sobre Stable Diffusion XL (SDXL) base 1.0. Lo publica el usuario zhihzz en Hugging Face y está pensado para ajustar el comportamiento del modelo base hacia el dominio visual representado en el dataset de entrenamiento `zhihzz/nanowires12`. El repositorio ocupa 4,6 GB y se distribuye con la librería `diffusers`, lo que permite cargarlo directamente sobre el pipeline de SDXL.

Se trata de un ajuste fino ligero: no es un modelo completo, sino un conjunto de pesos LoRA que se acoplan al UNet de SDXL (el codificador de texto no fue entrenado, según la model card). El entrenamiento empleó el VAE `madebyollin/sdxl-vae-fp16-fix` para evitar problemas de precisión en fp16. La licencia es CreativeML OpenRAIL-M, la misma que el modelo base.

Su relevancia es limitada fuera de su dominio específico: al ser un LoRA de nicho con cero descargas y sin benchmarks publicados, debe evaluarse como un experimento de ajuste fino reproducible más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre UNet de Stable Diffusion XL (difusión latente, transformer) |
| Parametros totales | No disponible (depende del rank y módulos objetivo del LoRA; no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen; ventana de prompt limitada por el tokenizador CLIP de SDXL, 77 tokens por chunk) |
| Tipos de cuantizacion | No disponible (pesos LoRA en precisión de entrenamiento; compatible con fp16/bf16 del base) |
| Idiomas soportados | No disponible (los prompts de SDXL funcionan principalmente en inglés) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | Safetensors (repositorio `diffusers`, 4,6 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre `stabilityai/stable-diffusion-xl-base-1.0`. SDXL combina un UNet de difusión latente con dos codificadores de texto (CLIP ViT-L y OpenCLIP ViT-bigG) y un VAE. En este caso, la model card indica que el LoRA del codificador de texto está desactivado (`LoRA for the text encoder was enabled: False`), por lo que el ajuste afecta únicamente al UNet.

El entrenamiento se realizó sobre el dataset `zhihzz/nanowires12` mediante un script de ajuste fino de `diffusers` (la model card se generó automáticamente a partir de la información del script). Se usó el VAE `madebyollin/sdxl-vae-fp16-fix` durante el entrenamiento para estabilizar la precisión en fp16. No se documentan el número de pasos, el rank del LoRA, la tasa de aprendizaje, el tamaño del dataset ni la composición de las imágenes. Tampoco se indica si hubo regularización, aumento de datos o etapas de refinamiento. La model card contiene secciones de "Training details" y "Limitations and bias" sin completar (marcadas como TODO).

## Capacidades

- Generación de imágenes a partir de prompts de texto mediante el pipeline de SDXL con el adaptador LoRA cargado.
- Especialización en el dominio visual del dataset `nanowires12` (presumiblemente imágenes de nanohilos), aunque la model card no describe explícitamente el contenido del dataset.
- Compatible con el ecosistema `diffusers`: carga mediante `pipe.load_lora_weights(...)` sobre un pipeline SDXL.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de difusión, no un LLM).
- No tiene modo de pensamiento, visión de entrada ni audio.
- Capacidad multilingüe no garantizada: los prompts de SDXL están optimizados para inglés.

## Casos de uso

- Generación de imágenes de nanohilos para ilustración científica: el LoRA puede producir renders de estructuras tipo nanohilo para figuras de artículos o divulgación, aprovechando el ajuste sobre el dataset específico.
- Prototipado visual en investigación de materiales: generar variaciones de morfología de nanohilos para explorar hipótesis visuales antes de sintetizar imágenes reales.
- Creación de datasets sintéticos de aumento de datos: usar el LoRA para generar imágenes etiquetadas del dominio y ampliar un conjunto de entrenamiento pequeño.
- Diseño de portadas y material gráfico divulgativo: ilustraciones estilizadas de nanohilos para blogs, presentaciones o vídeos de divulgación científica.
- Exploración artística de motivos microscópicos: integración del LoRA en pipelines de SDXL para producir imágenes decorativas con estética de nanomateriales.
- Evaluación comparativa de adaptadores LoRA: servir como caso de estudio reproducible de ajuste fino de SDXL con `diffusers` para comparar hiperparámetros y datasets.
- Integración en flujos de trabajo con ComfyUI o Automatic1111: el LoRA puede cargarse en interfaces basadas en SDXL para experimentación interactiva con prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: SDXL base en fp16 requiere aproximadamente 8-10 GB de VRAM; el LoRA añade una sobrecarga mínima (decenas o cientos de MB según el rank). Con optimizaciones (attention slicing, VAE tiling) puede bajar a 6-8 GB.
- GPU recomendadas: NVIDIA RTX 3090/4090 (24 GB) para inferencia cómoda a resolución 1024x1024; A100/H100 para lotes grandes o entrenamiento; RTX 3060 12 GB o RTX 4070 12 GB como mínimo práctico.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB o más usando fp16 y optimizaciones de memoria.
- Opciones de despliegue: `diffusers` (Python), ComfyUI, Automatic1111/Forge, InvokeAI, SD.Next. No aplica vLLM, llama.cpp, Ollama ni TGI (son para LLM).
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen de la GPU y de los pasos de muestreo (típicamente 20-50 pasos para SDXL).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhihzz/sobel-1 | LoRA sobre SDXL | No disponible (adaptador) | No aplica | CreativeML OpenRAIL-M | Hugging Face, 0 descargas |
| stabilityai/stable-diffusion-xl-base-1.0 | Modelo base SDXL | ~3,5 B (UNet + text encoders) | No aplica | CreativeML OpenRAIL-M | Hugging Face, ampliamente usado |
| madebyollin/sdxl-vae-fp16-fix | VAE auxiliar | No disponible | No aplica | MIT (según repo) | Hugging Face |
| Adaptadores LoRA de SDXL en HF (p. ej. estilo o personaje) | LoRA sobre SDXL | Variable | No aplica | Variable (a menudo OpenRAIL-M) | Hugging Face |

No se dispone de benchmarks comparativos publicados para sobel-1. Frente al modelo base, el LoRA solo aporta especialización de dominio; frente a otros LoRA de SDXL, la comparación depende del dataset y del rank, datos no disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; hereda los sesgos del modelo base SDXL y los del dataset `nanowires12`.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar estructuras plausibles pero físicamente incorrectas; no debe usarse como referencia científica sin verificación.
- Limitaciones de contexto o idioma: prompts en inglés recomendados; la ventana de 77 tokens por chunk de CLIP limita la longitud efectiva del prompt.
- Restricciones de licencia: CreativeML OpenRAIL-M permite uso comercial con restricciones de uso (prohibiciones de uso dañino); es necesario revisar los términos completos antes de producción.
- Caveats para producción: la model card está incompleta (secciones TODO sin rellenar), no hay ejemplos de código funcionales ni documentación de hiperparámetros de entrenamiento; el repositorio tiene 0 descargas y 0 likes, sin validación comunitaria.
- El tamaño del repositorio (4,6 GB) sugiere que puede incluir pesos del modelo base o del VAE además del LoRA; conviene inspeccionar los archivos antes de desplegar.
- No se especifica el rank del LoRA ni los módulos objetivo, lo que dificulta reproducir el entrenamiento o estimar el impacto del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/zhihzz/sobel-1
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- VAE utilizado en entrenamiento: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
- Dataset de entrenamiento (referenciado en la model card): https://huggingface.co/datasets/zhihzz/nanowires12
- Librería diffusers: https://github.com/huggingface/diffusers
