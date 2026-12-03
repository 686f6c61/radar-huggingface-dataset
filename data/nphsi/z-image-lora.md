# nphSi/Z-Image-Lora

## Resumen

Z-Image-Lora es un adaptador LoRA de tipo text-to-image publicado por el usuario nphSi en Hugging Face, diseñado para funcionar sobre el modelo base Tongyi-MAI/Z-Image (y su variante Turbo). No se trata de un modelo fundacional, sino de un conjunto de pesos de ajuste fino ligero que modifica el comportamiento del modelo base para generar retratos fotorrealistas de personas concretas (principalmente celebridades y figuras públicas) mediante palabras de activación del tipo "vrtlxxx".

El repositorio acumula más de 419.000 descargas y 178 likes, lo que lo sitúa entre los LoRA de retratos de identidad más utilizados del ecosistema Z-Image. El tamaño del repositorio (128,9 GB) indica que contiene múltiples adaptadores individuales empaquetados, cada uno entrenado para una identidad distinta, más las previsualizaciones asociadas.

Su relevancia actual radica en que demuestra un flujo de trabajo reproducible para generar retratos de identidad consistente sobre un modelo de difusión reciente (Z-Image, de Tongyi-MAI), con licencia Apache 2.0 y compatibilidad con la librería diffusers. La model card documenta explícitamente las convenciones de prompt necesarias para activar correctamente cada LoRA, lo que resulta poco habitual y facilita su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión Tongyi-MAI/Z-Image |
| Parametros totales | no disponible (depende del rango y del número de adaptadores; no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; la longitud relevante es la del prompt de texto, no especificada) |
| Tipos de cuantizacion | no disponible (la model card menciona "ZI Turbo Q8" en los ajustes de previsualización, lo que sugiere cuantización de 8 bits del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango inyectadas en las capas del modelo base de difusión Z-Image. No se dispone de información sobre el rango utilizado, las capas objetivo ni la configuración exacta del entrenamiento. La model card indica que el autor emplea un esquema de captioning propio en el que las identidades se activan mediante tokens "vrtlxxxx" (por ejemplo, "vrtlalbabaptista"), y advierte de que términos genéricos como "woman" o "1girl" no funcionan con su método de entrenamiento. Esto sugiere un entrenamiento centrado en la asociación token-identidad más que en la descripción genérica de la escena.

Los ajustes de inferencia documentados para las previsualizaciones son: modelo ZI Turbo en cuantización Q8, sampler Euler, schedule beta, 9 pasos, CFG 1 y "auraflow 6". No se detalla el número de imágenes de entrenamiento por identidad, la composición del dataset ni si hubo regularización. El repositorio incluye adaptadores para un gran número de identidades (centenares, según la lista de actualizaciones de 2026), lo que implica un proceso de entrenamiento por lotes o semi-automatizado.

## Capacidades

- Generación de retratos fotorrealistas de identidades concretas mediante tokens de activación dedicados.
- Composición de retratos de cuerpo medio y superior con control de encuadre, iluminación y vestuario a través del prompt.
- Combinación de múltiples tokens de activación en un mismo LoRA cuando este soporta varios triggers (con "vrtlMain" como combinador).
- Integración con el pipeline text-to-image de diffusers sobre el modelo base Z-Image y Z-Image-Turbo.
- Compatibilidad con el ecosistema de herramientas de difusión que consumen safetensors (ComfyUI, A1111 y similares, según el formato estándar LoRA).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de entrada; es exclusivamente generación de imagen a partir de texto.

## Casos de uso

- Generación de retratos de referencia para previsualización de personajes: el LoRA permite obtener una cara consistente de una identidad concreta en pocos pasos (9 pasos, CFG 1), útil para fichas de personaje o moodboards.
- Producción de material gráfico para prototipos de ficción: guionistas y diseñadores pueden generar retratos de "casting" de personajes basados en caras conocidas para presentaciones internas.
- Pruebas de concepto de identidad consistente en pipelines de difusión: desarrolladores que investigan técnicas de personalización pueden usar el repositorio como referencia de convenciones de trigger y captioning.
- Generación de avatares y retratos de perfil estilizados en entornos controlados, con encuadre frontal y fondo neutro tal como se describe en el prompt de ejemplo.
- Benchmarking de LoRA sobre Z-Image: comparar calidad y fidelidad de identidad entre distintos adaptadores y configuraciones de sampler/pasos.
- Experimentación artística y educativa sobre modelos de difusión de código abierto, siempre que se respeten las consideraciones legales sobre imagen de personas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Al ser un LoRA sobre Z-Image, los requisitos vienen determinados por el modelo base; la model card menciona ejecución en cuantización Q8 del modelo Turbo, lo que sugiere que el autor lo ejecuta en hardware de consumo de gama alta.
- GPU recomendadas: no disponible. Por el tamaño típico de los modelos de difusión de imagen y la mención a Q8, es razonable esperar GPUs con 16-24 GB de VRAM o más, pero no se confirma en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado; la referencia a "ZI Turbo Q8" apunta a que el autor lo ejecuta en hardware de consumo, pero no se especifica el modelo de GPU.
- Opciones de despliegue: diffusers (librería declarada), y por extensión las herramientas compatibles con LoRA en safetensors. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión de imagen).
- Latencia y throughput: no disponibles. Los ajustes de previsualización (9 pasos, CFG 1) indican una inferencia deliberadamente rápida, pero no se aportan tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Licencia | Contexto/uso | Disponibilidad |
|---|---|---|---|---|---|
| nphSi/Z-Image-Lora | LoRA de identidad | Tongyi-MAI/Z-Image, Z-Image-Turbo | apache-2.0 | Text-to-image, retratos de identidad | Hugging Face, diffusers |
| LoRA de estilo/identidad sobre Flux | LoRA | FLUX.1 | según adaptador | Text-to-image | Hugging Face |
| LoRA de identidad sobre SDXL | LoRA | Stable Diffusion XL | según adaptador | Text-to-image | Hugging Face |
| Modelo base Tongyi-MAI/Z-Image | Modelo de difusión completo | — | según model card del base | Text-to-image | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos adaptadores en la información proporcionada; la comparación se limita a tipo de artefacto, modelo base y licencia.

## Limitaciones y advertencias

- El modelo genera imágenes de personas reales identificables; su uso comercial o público puede vulnerar derechos de imagen y publicity rights en muchas jurisdicciones, independientemente de la licencia Apache 2.0 del artefacto.
- Riesgo elevado de uso para suplantación, deepfakes o contenido no consentido; la licencia permisiva no exime de responsabilidad legal ni ética.
- La model card advierte de que los prompts genéricos ("woman", "1girl") no funcionan; es necesario usar el token de activación exacto, lo que limita la usabilidad sin documentación previa.
- Nombres ambiguos requieren especificar el género en el prompt; nombres con conocimiento interno deficiente o censurado en el modelo base deben eliminarse del prompt.
- No se documentan sesgos demográficos del conjunto de identidades, pero la lista de la model card está dominada por actrices y figuras del entretenimiento occidentales, lo que sugiere un sesgo de selección.
- Riesgo de alucinación visual: el modelo puede generar rasgos inconsistentes con la identidad real, especialmente en ángulos no vistos o con iluminación extrema.
- El tamaño del repositorio (128,9 GB) implica costes de almacenamiento y descarga considerables si se quiere el conjunto completo.
- No se especifican limitaciones de idioma en los prompts ni garantías de calidad fuera de los ajustes de previsualización documentados.

## Enlaces

- Hugging Face: https://huggingface.co/nphSi/Z-Image-Lora
- Discusiones y soporte: https://huggingface.co/nphSi/Z-Image-Lora/discussions
- Índice de LoRA con descarga directa y previsualizaciones: https://huggingface.co/spaces/nphSi/Lookalike-LoRA-Index
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image
- Modelo base Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
