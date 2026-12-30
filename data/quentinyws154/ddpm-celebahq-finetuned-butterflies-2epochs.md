# QuentinYws154/ddpm-celebahq-finetuned-butterflies-2epochs

## Resumen
Modelo de generación incondicional de imágenes basado en un pipeline DDPM (Diffusion Probabilistic Model) y publicado por el usuario QuentinYws154 en Hugging Face. Se trata de un ejemplo educativo: un DDPM preentrenado en CelebA-HQ y afinado durante 2 épocas sobre un conjunto de mariposas, como parte de la Unidad 2 del curso Diffusion Models Class de Hugging Face. La tarea es la generación incondicional de imágenes: no acepta prompts, etiquetas ni condicionamiento textual; produce muestras aleatorias a partir de ruido gaussiano. El modelo tiene aproximadamente 113,7 millones de parámetros y un tamaño de repositorio de 0,5 GB, con licencia MIT. Su relevancia es práctica solo a nivel didáctico o experimental: no ofrece capacidades comparables a modelos de difusión condicionados por texto (como Stable Diffusion o los modelos actuales de generación de imagen), y sus metadatos muestran 0 descargas y 0 likes en el momento de la consulta. Cuenta con la biblioteca `diffusers` y formato `safetensors`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DDPM (UNet de difusión, generación incondicional) |
| Parámetros totales | 113.673.219 |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (modelo de imagen; sin contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (Pytorch, pipeline `DDPMPipeline` de diffusers) |

## Arquitectura y entrenamiento
Arquitectura de difusión denoising probabilístico (DDPM) con red UNet y proceso de difusión fija (forward) y aprendida (reverse), propia de los modelos de generación incondicional de imágenes implementados en `diffusers` bajo la clase `DDPMPipeline`. El modelo base procede de un checkpoint preentrenado en CelebA-HQ (`ddpm-celebahq`), afinado posteriormente durante 2 épocas sobre un dataset de mariposas (la nomenclatura `finetuned-butterflies-2epochs` así lo indica). El autor no publica detalles sobre hiperparámetros, tamaño del dataset, número de pasos de difusión o programación de ruido. No hay evidencia de RLHF, DPO ni otros mecanismos de alineación; el entrenamiento es puramente de difusión no condicionada.

El tamaño de 113,7 millones de parámetros corresponde a la configuración típica de UNet de DDPM para imágenes a baja resolución (habitualmente 64×64 o 256×256, aunque la resolución exacta no se especifica en la información disponible).

## Capacidades
- Generación incondicional de imágenes a partir de ruido y sin texto ni etiquetas.
- Ejecución simple mediante `DDPMPipeline` de `diffusers`.
- Muestreo estocástico repetible si se fija la semilla.
- No soporta prompts, condicionamiento textual, control por guía (CFG) ni inpainting.
- No dispone de tool calling, function calling, agentes ni capacidades de razonamiento.
- No es multilingüe ni tiene capacidades de lenguaje.
- No incorpora visión, audio ni modo de pensamiento (thinking).

## Casos de uso
- Aprendizaje y práctica de pipelines de difusión: ejemplo directo para que estudiantes del Diffusion Models Class reproduzcan el flujo de fin-tuning de un DDPM y comparen resultados tras 2 épocas.
- Experimentación en generación de texturas sintéticas de mariposas o patrones decorativos en entornos de prototipado educativo, sin expectativas de calidad de producción.
- Validación de infraestructura de despliegue de pipelines `diffusers` en local o en la nube (carga de `safetensors`, memoria requerida, rendimiento del sampler).
- Generación de datasets sintéticos pequeños para pruebas de pipelines de clasificación de imágenes, sabiendo que las muestras serán de baja fidelidad.
- Benchmarking comparativo de samplers DDPM (por ejemplo, número de pasos, aprendizaje de varianza) sobre un modelo genérico no condicionado.
- Investigación metodológica sobre olvido catastrófico y plasticidad durante fine-tuning de corta duración (2 épocas) de un modelo preentrenado en caras a un dominio nuevo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: en torno a 1,5-2,5 GB considerando 113,7 millones de parámetros y memoria de activaciones del UNet; en fp16 puede situarse aproximadamente entre 0,8 y 1,5 GB (estimación, no dato publicado por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con ≥4 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); funciona también en A100/H100 aunque no es necesario para este tamaño.
- Cabe en GPU consumer: sí, prácticamente cualquier GPU con ≥4 GB de VRAM.
- Opciones de despliegue: `diffusers` (frameworks Python), con soporte de `torch` en CUDA o CPU. No consta integración verificada con vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de difusión de imagen en su versión estándar).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| QuentinYws154/ddpm-celebahq-finetuned-butterflies-2epochs | 113,7 M | No (incondicional) | MIT | Hugging Face |
| google/ddpm-celebahq-256 | ~112 M (estimado) | No (incondicional) | Comunidad / uso abierto desde diffusers | Hugging Face |
| google/ddpm-cifar10-32 | ~35 M (estimado) | No (incondicional) | Uso abierto | Hugging Face |
| stabilityai/stable-diffusion-2-1 | ~865 M (UNet) + encoders | Sí (texto) | CreativeML Open RAIL++ | Hugging Face |

Alternativas condicionadas por texto (Stable Diffusion 2.1, SDXL) son mucho más grandes y potentes y deberían preferirse en cualquier aplicación real. Los DDPM oficiales de Google son los predecesores directos de este checkpoint.

## Limitaciones y advertencias
- Modelo experimental y educativo sin evaluación de calidad publicada.
- Al ser incondicional, no permite seleccionar el contenido ni temas concretos por prompt.
- Fine-tuning de solo 2 épocas sobre mariposas: las muestras pueden mezclar rasgos de caras (residuales de CelebA-HQ) con patrones de mariposas.
- No hay documentación sobre sesgos ni evaluación; pueden aparecer artefactos y ruido.
- Riesgo de alucinación no aplica en el sentido LLM; sí aplicación el riesgo de generar imágenes degeneradas o sin sentido.
- Restricción de uso comercial: la licencia MIT permite uso comercial, pero la calidad del modelo no lo hace apto para producción.
- No hay datos sobre idiomas, contexto ni cuantización; hoy no consta soporte de cuantización precomputada.
- Los campos languages y pipeline del Hub están ausentes; la interoperabilidad se limita a `diffusers`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/QuentinYws154/ddpm-celebahq-finetuned-butterflies-2epochs
- Repositorio del curso Diffusion Models Class: https://github.com/huggingface/diffusion-models-class
- Documentación de `DDPMPipeline` en diffusers: no disponible en la información proporcionada (referencia general: https://huggingface.co/docs/diffusers)
