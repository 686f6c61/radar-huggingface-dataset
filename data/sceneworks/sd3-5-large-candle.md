# SceneWorks/sd3.5-large-candle

## Resumen

sd3.5-large-candle es una conversión al ecosistema Candle (framework de tensores en Rust desarrollado por Hugging Face) del modelo de difusión texto-a-imagen Stable Diffusion 3.5 Large de Stability AI, realizada por el usuario SceneWorks. El repositorio no contiene un modelo nuevo entrenado desde cero, sino una redistribución de los pesos del transformer de SD 3.5 Large en formato GGML/GGUF por bloques, pensada para su ejecución nativa con la librería Candle en Windows y Linux. El modelo base parte de una conversión previa a MLX (SceneWorks/sd3.5-large-mlx) y se ofrece en dos niveles de cuantización: q4 (Q4_1) y q8 (Q8_0).

La relevancia de esta ficha es fundamentalmente práctica: permite ejecutar un modelo de difusión de gran tamaño (aproximadamente 8.000 millones de parámetros en el transformer MMDiT de SD 3.5 Large) fuera del stack habitual de PyTorch/diffusers, usando el runtime en Rust de Candle y pesos cuantizados que reducen el espacio en disco y la memoria necesaria. El repositorio ocupa 25,3 GB e incluye los codificadores de texto CLIP-L, CLIP-G y T5, además del VAE, todos ellos en precisión densa (sin cuantizar).

Se trata de un artefacto de infraestructura más que de un modelo con benchmarks propios: no se han publicado resultados de evaluación en la información disponible y su valor reside en la compatibilidad con Candle y en el formato de pesos GGML por bloques. La licencia es la Stability AI Community License, heredada del modelo base, con restricciones para uso comercial según facturación anual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (MMDiT) con codificadores de texto CLIP-L, CLIP-G y T5; VAE para decodificación latente |
| Parámetros totales | no disponible (el modelo base SD 3.5 Large se sitúa en torno a 8.000 millones en el transformer; el repositorio no lo declara) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; la longitud de prompt efectiva depende de los codificadores T5/CLIP) |
| Tipos de cuantización | q4 (Q4_1, convertido sin pérdida desde el tier MLX q4) y q8 (Q8_0, cuantizado desde pesos bf16); CLIP-L, CLIP-G, T5 y VAE en denso |
| Idiomas soportados | no disponible |
| Licencia | stabilityai-ai-community (Stability AI Community License) |
| Formato de pesos | safetensors y GGUF por bloques (gguf-blocks); cada capa lineal cuantizada es un tensor U8 `{base}.weight` con forma [out, in/32, block_bytes] y configuración `quantization: {bits, storage: ggml}` en config.json |

## Arquitectura y entrenamiento

El modelo subyacente es Stable Diffusion 3.5 Large, un modelo de difusión latente con arquitectura MMDiT (Multimodal Diffusion Transformer) que procesa de forma conjunta tokens de texto e imagen. La generación de texto se apoya en tres codificadores: CLIP-L y CLIP-G (OpenCLIP) y T5-XXL, lo que permite prompts más largos y con mayor fidelidad semántica que versiones anteriores. La decodificación al espacio de píxeles la realiza un VAE convolucional. En esta conversión concreta, el transformer se ofrece cuantizado en GGML por bloques, mientras que los tres codificadores de texto y el VAE permanecen en precisión densa.

No se ha realizado ningún entrenamiento nuevo ni ajuste fino: el repositorio es una conversión de pesos. El tier q4 se obtiene de forma sin pérdida desde la cuantización Q4_1 del modelo MLX previo (SceneWorks/sd3.5-large-mlx, commit 0cf819d0), y el tier q8 se cuantiza a Q8_0 directamente desde los pesos bf16 del transformer. La herramienta de conversión es candle_gen::ggml_tier del repositorio SceneWorks/inference. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni sobre fases de RLHF o DPO, ya que esos datos pertenecen a la model card de Stability AI y no se incluyen en la información proporcionada.

## Capacidades

- Generación de imágenes a partir de prompts de texto (texto-a-imagen) mediante el pipeline de difusión de SD 3.5 Large.
- Soporte de prompts largos y detallados gracias a la combinación de T5-XXL con CLIP-L y CLIP-G.
- Ejecución nativa en Candle (Rust) en Windows y Linux, sin dependencia de PyTorch.
- Dos niveles de cuantización (q4 y q8) que permiten ajustar el equilibrio entre calidad y requisitos de memoria.
- Formato GGUF por bloques compatible con el cargador de Candle para capas lineales cuantizadas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking; es un modelo exclusivamente generativo de imagen.

## Casos de uso

- Despliegue en producción sobre Rust: integrar la generación de imágenes en servicios backend escritos en Rust usando Candle, evitando el stack Python/PyTorch y reduciendo la superficie de dependencias en contenedores.
- Aplicaciones de escritorio en Windows y Linux: el autor indica que estos tiers se usan en dichas plataformas (macOS emplea los tiers MLX), lo que encaja con herramientas de escritorio que generan imágenes localmente sin conexión.
- Prototipado con memoria limitada: el tier q4 permite cargar el transformer en GPUs con menos VRAM que la versión bf16 completa, útil para equipos de desarrollo con hardware modesto.
- Generación de ilustraciones y material gráfico: SD 3.5 Large es adecuado para crear imágenes de alta fidelidad con prompts descriptivos largos, por ejemplo para marketing o contenido editorial.
- Pipelines de CI/CD de artefactos de imagen: al ser pesos estáticos en GGUF, se pueden versionar y distribuir como artefactos reproducibles en flujos de integración.
- Investigación en runtime y cuantización: sirve como banco de pruebas para comparar la calidad de salida entre Q4_1 y Q8_0 en un transformer de difusión de gran tamaño.
- Inferencia en entornos sin CUDA propietaria: Candle soporta varios backends, lo que facilita ejecutar el modelo en hardware alternativo, aunque el rendimiento concreto no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de calidad de imagen (FID, CLIP score), latencia ni throughput para los tiers q4 y q8.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, el transformer de SD 3.5 Large en bf16 ronda los 16 GB; el tier q8 (Q8_0) se aproxima a la mitad del tamaño bf16 y el tier q4 (Q4_1) a una cuarta parte, a lo que hay que sumar los codificadores CLIP-L, CLIP-G, T5 y el VAE en denso, que no están cuantizados.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño del modelo base, son razonables GPUs con 16-24 GB o más (A100, H100, RTX 4090, RTX A6000), pero el autor no lo especifica.
- ¿Cabe en GPU de consumo? Probablemente el tier q4 con los codificadores en denso puede ajustarse en GPUs de 24 GB, pero no hay confirmación oficial; verificar empíricamente.
- Opciones de despliegue: Candle (librería `candle` y el crate `candle_gen::ggml_tier` de SceneWorks/inference). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no están orientados a difusión o no soportan este formato por bloques.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / prompt | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sd3.5-large-candle (este) | no declarado (base ~8B en transformer) | no disponible | safetensors + GGUF por bloques | Stability AI Community | Hugging Face, Candle |
| stabilityai/stable-diffusion-3.5-large | ~8B en transformer | prompts largos vía T5-XXL | safetensors (diffusers) | Stability AI Community | Hugging Face, diffusers |
| SceneWorks/sd3.5-large-mlx | mismo base | no disponible | MLX | Stability AI Community | Hugging Face, MLX (macOS) |
| stable-diffusion-3.5-medium | ~2.5B | prompts largos vía T5-XXL | safetensors (diffusers) | Stability AI Community | Hugging Face, diffusers |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de rendimiento para comparar con alternativas de otros fabricantes (Flux, SDXL, etc.) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: hereda todos los sesgos y limitaciones de Stable Diffusion 3.5 Large, incluidos sesgos demográficos y culturales en la generación de personas y escenas.
- Riesgo de alucinación visual: puede generar detalles incoherentes, anatomía incorrecta o texto ilegible en las imágenes.
- La cuantización q4 (Q4_1) puede degradar la calidad de imagen frente a bf16; no se han publicado evaluaciones comparativas entre tiers.
- Los codificadores de texto y el VAE no están cuantizados, por lo que el ahorro de memoria es parcial.
- Licencia Stability AI Community: el uso comercial está sujeto a condiciones (por ejemplo, umbrales de facturación anual y obligaciones de atribución); revisar LICENSE.md antes de desplegar en producción.
- Solo se documenta compatibilidad con Candle en Windows y Linux; en macOS el autor recomienda los tiers MLX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.
- No se especifican idiomas soportados ni calidad multilingüe de los prompts.

## Enlaces

- Hugging Face: https://huggingface.co/SceneWorks/sd3.5-large-candle
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-large
- Conversión MLX de origen: https://huggingface.co/SceneWorks/sd3.5-large-mlx
- Repositorio de inferencia del autor: https://github.com/SceneWorks/inference
- Candle (framework): https://github.com/huggingface/candle
- Licencia: LICENSE.md en el repositorio de Hugging Face
