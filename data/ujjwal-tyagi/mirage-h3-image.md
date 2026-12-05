# Ujjwal-Tyagi/Mirage-H3-Image

## Resumen

Mirage-H3-Image es un ajuste fino (fine-tune) del modelo de difusión de imagen MiniMax-H3-Image, desarrollado por el usuario Ujjwal-Tyagi. Se trata de un transformer de difusión (DiT) de 33.100 millones de parámetros especializado en generación de texto a imagen, reentrenado sobre el conjunto de datos Mirage, compuesto por 24.370 imágenes con sus correspondientes descripciones textuales. El objetivo es adaptar el modelo base a un dominio visual concreto sin necesidad de reentrenar la totalidad de la red.

La relevancia de esta ficha reside en su enfoque de entrenamiento selectivo: solo se actualizan las superficies de control global del modelo (proyecciones de modulación AdaLN, normas, embedders de texto y tiempo, proyección de entrada de parches y las cabezas de salida PDD), lo que supone 13.087 millones de parámetros entrenables, un 39,5 % del total. Las proyecciones de atención y las capas FFN permanecen congeladas. Esto permite un ajuste eficiente en hardware de gama alta (una única NVIDIA B200) manteniendo la arquitectura y los componentes congelados del modelo original.

El modelo se distribuye en formato diffusers con pesos en bf16 y un tamaño de repositorio de 137,7 GB, e incluye los componentes originales congelados (VAE, text encoder, tokenizer, scheduler y processor) junto con el transformer entrenado. La licencia es "other", heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con modulacion AdaLN y cabezas de salida PDD |
| Parametros totales | 33.100 millones (33,1 B) |
| Parametros activos | No aplica (no es MoE); 13.087 millones entrenables durante el fine-tune (39,5 %) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Other (heredada de MiniMaxAI/MiniMax-H3-Image) |
| Formato de pesos | Safetensors en formato diffusers (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión (DiT) de 33,1 B de parámetros que sigue la convención nativa de MiniMax-H3 para flow matching. El ajuste fino emplea un método de entrenamiento selectivo de pesos completos: únicamente se actualizan las proyecciones de modulación AdaLN (13,01 B), todas las capas de normalización, los embedders de texto y de tiempo, la proyección de entrada de parches y las seis cabezas de salida PDD. Las proyecciones de atención y las capas FFN se mantienen congeladas, lo que reduce el coste computacional y preserva gran parte del conocimiento del modelo base.

El entrenamiento se realizó sobre el conjunto de datos Mirage (24.370 imágenes con descripciones), durante aproximadamente 1,4 épocas, con un lienzo de 512×512 píxeles. Se utilizó el objetivo de flow matching con 6 niveles sigma destilados, optimizador AdamW con estado de optimizador en 8 bits (torchao FP8), learning rate de 5e-5 y un schedule coseno. Todo el proceso se ejecutó en una única NVIDIA B200 de 192 GB, alcanzando aproximadamente 2,5 pasos de optimizador por segundo. Las imágenes se sirvieron desde un espejo en Cloudflare R2 del dataset.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image) mediante difusión.
- Ajuste especializado al dominio visual del conjunto Mirage, orientado a un estilo o temática concreta no detallada en la model card.
- Integración con la pipeline de MiniMax-H3-Image, incluyendo VAE, text encoder, tokenizer, scheduler y processor originales.
- Compatibilidad con la librería diffusers a través de `MiniMaxH3ImageTransformer2DModel` y la pipeline `MiniMaxH3ImagePipeline`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Generación de imágenes de producto en un estilo visual concreto: el fine-tune adapta el modelo base al dominio Mirage, por lo que resulta adecuado para producir imágenes coherentes con esa estética a partir de descripciones textuales.
- Creación de ilustraciones para contenido editorial o blogs: permite generar imágenes a 512×512 píxeles con el estilo aprendido, integrándose en flujos de publicación mediante la pipeline de diffusers.
- Prototipado rápido de conceptos visuales: al estar en formato diffusers, se puede cargar el transformer entrenado y combinarlo con los componentes congelados para iterar sobre prompts sin reentrenar.
- Generación de assets para videojuegos o aplicaciones: útil para producir variaciones de imágenes dentro del dominio del dataset Mirage de forma automatizada.
- Investigación en fine-tuning eficiente de modelos de difusión: el enfoque de entrenamiento selectivo (solo superficies de control global) sirve como referencia para estudiar qué parámetros de un DiT de gran tamaño son suficientes para adaptar el estilo.
- Reproducción de experimentos académicos: el repositorio incluye todos los componentes originales congelados, lo que facilita comparar el modelo ajustado frente al base en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 33,1 B de parámetros en bf16, los pesos del transformer ocupan aproximadamente 66 GB, a lo que hay que sumar VAE, text encoder y activaciones.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200 (192 GB); para inferencia se requiere hardware de gama alta con al menos 80 GB de VRAM (A100 80 GB, H100 80 GB) para cargar el transformer en bf16.
- Cabe en GPU de consumo: no de forma directa en bf16; requeriría cuantización (no documentada) o descarga por capas para caber en GPUs de 24 GB como la RTX 4090.
- Opciones de despliegue: diffusers (biblioteca nativa del modelo); no se documentan soportes específicos de vLLM, llama.cpp, Ollama o TGI para este modelo de difusión.
- Latencia y throughput: no disponibles; el único dato de rendimiento es el del entrenamiento (aproximadamente 2,5 pasos de optimizador por segundo en una B200).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mirage-H3-Image | 33,1 B (13,087 B entrenables) | No disponible | Text-to-image (DiT) | Other | Hugging Face (diffusers) |
| MiniMax-H3-Image (base) | 33,1 B | No disponible | Text-to-image (DiT) | Other | Hugging Face |
| Otros modelos text-to-image de gran escala | No disponible | No disponible | Difusion | No disponible | No disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Mirage-H3-Image con alternativas de la misma categoría. La comparación más directa es con su modelo base, MiniMax-H3-Image, del que hereda arquitectura, componentes congelados y licencia, diferenciándose únicamente por el ajuste fino sobre el dataset Mirage.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de MiniMax-H3-Image, puede heredar los sesgos del dataset original de entrenamiento del modelo base.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir contenido incoherente o no fiel al prompt, especialmente fuera del dominio Mirage.
- Limitaciones de contexto e idioma: no se especifican idiomas soportados ni longitud de contexto; el entrenamiento se realizó con descripciones en el dataset Mirage, cuyo idioma no se detalla.
- Restricciones de licencia: la licencia es "other", heredada del modelo base; es imprescindible revisar el archivo LICENSE copiado de MiniMaxAI/MiniMax-H3-Image antes de cualquier uso comercial.
- Resolución limitada: el fine-tune se entrenó a 512×512 píxeles, por lo que la calidad a resoluciones superiores no está garantizada.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni benchmarks publicados.
- Producción: no hay datos de latencia ni de throughput de inferencia, lo que dificulta dimensionar despliegues; además, el tamaño de 137,7 GB del repositorio complica su distribución.

## Enlaces

- Hugging Face: https://huggingface.co/Ujjwal-Tyagi/Mirage-H3-Image
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image (archivo LICENSE)
