# wrspatii/rupastra-3M

## Resumen

RUPASTRA Text-to-Image 3M es un modelo generativo de texto a imagen de tipo autorregresivo, desarrollado por el usuario wrspatii y publicado bajo licencia Apache 2.0. Con tan solo 3.273.488 parámetros, está entrenado desde cero sobre el dataset `m1guelpf/nouns` (49.859 muestras) para generar imágenes de pixel art de 64×64 píxeles a partir de descripciones textuales en inglés. Su relevancia radica en su extrema ligereza: es un ejercicio de arquitectura compacta que demuestra que un transformer autorregresivo puede producir imágenes coherentes en un dominio acotado con recursos mínimos.

El modelo introduce varias innovaciones técnicas poco habituales en modelos de este tamaño: Grouped Query Dual-Attention (GQDA), RoPE-2D multimodal, embeddings factorizados de bajo rango con weight tying, KV-cache estático y muestreo Gumbel-Max fusionado. La generación se realiza token a token sobre un vocabulario latente de 256 tokens de imagen, que un VQ-VAE externo decodifica a píxeles RGB.

Se trata de un modelo de nicho, orientado a investigación y experimentación con arquitecturas autorregresivas para generación visual, no a producción generalista. Su contexto textual es de solo 32 tokens y su dominio de entrenamiento está limitado al estilo visual del dataset Nouns.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RupastraFastForConditionalGeneration (transformer autorregresivo custom con GQDA) |
| Parametros totales | 3.273.488 (~3,27M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 tokens de texto + 96 tokens de imagen (32 texto + 64 patch latentes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Backbone | 6 capas, d_model = 192, 6 cabezas Q / 2 cabezas KV, ffn_dim = 512 (SwiGLU) |
| Rank de embedding factorizado | r = 64 (weight-tied a la cabeza de salida) |
| Patching | grid_size = 16 (256 tokens latentes → 64 patches de 2×2), total 96 tokens |
| Decoder de imagen | VQ-VAE de `CompVis/ldm-super-resolution-4x-openimages` (subfolder vqvae) |
| Tokenizer de texto | BPE custom (max_len = 32) |
| Resolucion de salida | 64×64 RGB (upscale NEAREST a 512×512 opcional) |
| Dataset de entrenamiento | `m1guelpf/nouns` (49.859 muestras) |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo personalizado denominado RupastraFastForConditionalGeneration. Consta de 6 capas con dimensión de modelo 192, atención con 6 cabezas de query y 2 de key/value (Grouped Query Attention), y feed-forward de 512 con activación SwiGLU. Incorpora RoPE-2D multimodal para codificar posiciones tanto del texto como de la rejilla de imagen, y embeddings factorizados de bajo rango (r = 64) con weight tying entre la entrada y la cabeza de salida, lo que reduce drásticamente el número de parámetros únicos.

La generación de imagen se plantea como una secuencia de 96 tokens: 32 tokens de texto más 64 patches latentes de 2×2 derivados de una rejilla de 16×16. Estos tokens latentes se decodifican a píxeles RGB mediante un VQ-VAE externo (el de `CompVis/ldm-super-resolution-4x-openimages`). El entrenamiento se realizó desde cero sobre el dataset `m1guelpf/nouns`, sin que la model card especifique el número exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Las innovaciones destacadas son el KV-cache estático y el muestreo Gumbel-Max fusionado, orientados a acelerar tanto entrenamiento como inferencia.

## Capacidades

- Generación de imágenes de pixel art de 64×64 píxeles a partir de prompts de texto en inglés.
- Generación autorregresiva token a token sobre un vocabulario latente de 256 tokens de imagen.
- Inferencia rápida gracias al KV-cache estático y al muestreo Gumbel-Max fusionado (~0,18–0,31 s/imagen en GPU T4).
- Upscaling opcional de la salida a 512×512 mediante interpolación NEAREST.
- Dominio visual especializado en el estilo del dataset Nouns (personajes tipo avatar: animales, objetos, coronas, robots, etc.).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés (tokenizer BPE custom con max_len = 32).

## Casos de uso

- Generación de avatares pixel art para prototipos de videojuegos: el modelo produce sprites de 64×64 coherentes con descripciones como "cat red body" o "robot blue body", adecuados para pruebas rápidas de dirección de arte.
- Investigación en arquitecturas autorregresivas ligeras: sirve como banco de pruebas para estudiar GQDA, RoPE-2D y embeddings factorizados con un coste computacional mínimo.
- Docencia y divulgación: su tamaño de 3,27M parámetros permite ejecutar y analizar el modelo completo en entornos educativos con recursos limitados.
- Generación de assets para NFT o colecciones de estilo Nouns: el entrenamiento sobre `m1guelpf/nouns` lo hace idóneo para producir variaciones dentro de esa estética concreta.
- Pruebas de pipelines de texto a imagen en CI: su latencia de ~0,2 s por imagen en T4 permite integrarlo en tests automatizados de generación visual sin coste elevado.
- Experimentación con decodificación latente y VQ-VAE: útil para estudiar la interacción entre tokens latentes y decodificadores externos en un entorno controlado y pequeño.
- Generación de iconos o sprites retro para demos y maquetas: la salida de 64×64 con upscale NEAREST encaja en interfaces de estilo 8/16 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta tiempos de inferencia aproximados de 0,18–0,31 segundos por imagen en una GPU T4, sin métricas de calidad (FID, IS, CLIP score) ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB para el modelo (3,27M parámetros en fp32 ≈ 13 MB); el VQ-VAE externo añade unos cientos de MB adicionales.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor reporta tiempos en T4. Funciona también en CPU para pruebas.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en entornos integrados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, llamando a `model.tie_weights()` y `model.rebuild_buffers()` tras la carga. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~0,18–0,31 s/imagen en GPU T4 según el autor; no se proporcionan cifras de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RUPASTRA 3M | 3,27M | 32 tokens texto + 96 imagen | 64×64 | Apache 2.0 | Hugging Face |
| Stable Diffusion 1.5 | ~860M (UNet) | 77 tokens texto | 512×512 | CreativeML OpenRAIL-M | Hugging Face |
| DALL·E mini (Craiyon) | ~1,3B | 128 tokens texto | 256×256 | Apache 2.0 / MIT | Hugging Face |

No se dispone de benchmarks comparativos publicados para RUPASTRA 3M, por lo que la comparación se limita a parámetros, contexto, resolución y licencia. Frente a Stable Diffusion o DALL·E mini, RUPASTRA es tres órdenes de magnitud más pequeño y genera imágenes mucho menores y de un único dominio estilístico, pero su coste de inferencia y requisitos de hardware son incomparablemente inferiores.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con `m1guelpf/nouns`, no generaliza a otros estilos, objetos o composiciones fuera de esa estética.
- Resolución de salida baja (64×64); el upscale a 512×512 es una interpolación NEAREST y no añade detalle real.
- Contexto textual de solo 32 tokens, lo que limita la complejidad de los prompts.
- Solo inglés; el tokenizer BPE custom no cubre otros idiomas.
- Riesgo de alucinación visual y de artefactos propios de un modelo autorregresivo de 3M parámetros.
- No se documentan sesgos específicos, pero el dataset Nouns puede arrastrar sesgos de representación propios de su origen.
- Sin benchmarks de calidad publicados; no hay evidencia cuantitativa de fidelidad prompt-imagen.
- Licencia Apache 2.0 permite uso comercial, pero el VQ-VAE externo (`CompVis/ldm-super-resolution-4x-openimages`) tiene su propia licencia que debe verificarse por separado.
- Requiere `trust_remote_code=True` y pasos manuales de inicialización (`tie_weights`, `rebuild_buffers`), lo que añade fricción en producción.
- Descargas muy bajas (67) y sin likes, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrspatii/rupastra-3M
- Dataset de entrenamiento: https://huggingface.co/datasets/m1guelpf/nouns
- VQ-VAE utilizado: https://huggingface.co/CompVis/ldm-super-resolution-4x-openimages
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
