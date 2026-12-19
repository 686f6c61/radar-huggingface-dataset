# quantum-suite/Wan-2.2-TI2V-5B-Quantum-MLX

## Resumen

Wan-2.2-TI2V-5B-Quantum-MLX es una conversión cuantizada del modelo de generación de vídeo Wan 2.2 TI2V 5B de Wan-AI, publicada por el usuario quantum-suite en formato MLX para ejecutarse en Apple Silicon. El modelo original es un modelo unificado de texto-a-vídeo e imagen-a-vídeo que genera clips cortos a partir de una descripción textual o de una primera imagen más un prompt, y esta variante lo empaqueta en tres niveles de cuantización (8, 6 y 4 bits) con un almacén de modelos propio orientado a las aplicaciones de Quantum Suite.

La relevancia de esta versión radica en que reduce el peso del modelo original (una descarga de 34 GB) a 15,4 GB en `q8`, 13,0 GB en `q6` y 10,6 GB en `q4`, lo que permite ejecutar generación de vídeo en equipos Mac con memoria unificada. No se trata de un lanzamiento oficial de Wan-AI: es una conversión de terceros que conserva la licencia Apache 2.0 del modelo base y no incluye entrenamiento, fusión ni ajuste fino.

El modelo combina un denoiser de 5B parámetros, un codificador de texto umT5-XXL y un VAE de 48 canales latentes. Genera clips de 704p a 24 fotogramas por segundo sin audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denoiser Wan 2.2 5B (texto e imagen a vídeo en un solo modelo) + codificador umT5-XXL + VAE Wan 2.2 de 48 canales latentes |
| Parametros totales | 5B en el denoiser (el codificador de texto umT5-XXL y el VAE se suman aparte; no se indica el total conjunto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine de 8, 6 y 4 bits, group size 64 (variantes `q8`, `q6`, `q4`) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en estructura MLX (carpetas `text_encoder/`, `tokenizer/`, `transformer/`, `vae/`); no es compatible directamente con PyTorch ni diffusers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wan 2.2 TI2V 5B: un denoiser de 5B parámetros que unifica generación de vídeo desde texto y desde imagen, un codificador de texto umT5-XXL para procesar los prompts y un VAE de 48 canales latentes para la parte visual. Esta variante no ha sido entrenada ni ajustada: la conversión consistió en transformar el denoiser y el codificador de texto a MLX affine de 8, 6 y 4 bits (group size 64), cuantizando todas las capas lineales grandes con los mismos tensores en cada anchura, mientras que embeddings, normalizaciones, sesgos y el VAE no se cuantizan. El VAE se convirtió de `.pth` a safetensors sin cambios de valores y los ficheros del tokenizer son copias byte a byte.

La conversión se realizó con la herramienta Quantum Image Studio (`qis-bench convert wan`, commit `2a4307b`) y los pesos provienen de `Wan-AI/Wan2.2-TI2V-5B` (revisión `921dbaf`) y del tokenizer de `Wan-AI/Wan2.2-T2V-A14B` (revisión `c8c270b`). El autor verificó la conversión contra el código oficial de PyTorch en formas pequeñas, módulo a módulo y de extremo a extremo; el informe completo está en `src/engine/WAN-PORT-NOTES.md` del repositorio de Quantum Image Studio.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con prompts descriptivos; el ejemplo de la model card produce un clip de 704p a 24 fps.
- Generación de vídeo a partir de una primera imagen más texto (image-to-video), manteniendo el clip próximo a la imagen de partida.
- Modelo único para ambas tareas (TI2V), sin necesidad de cambiar de checkpoint.
- Configuración recomendada de 30 pasos de denoising.
- Ejecución en Apple Silicon mediante MLX y el almacén de modelos de las aplicaciones de Quantum Suite.
- No genera audio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros modos especiales.

## Casos de uso

- Creación rápida de clips para redes sociales: con un prompt de una línea se obtiene un vídeo de 704p a 24 fps, adecuado para prototipos de contenido vertical u horizontal sin pipeline de renderizado externo.
- Animación de imágenes fijas: usar la modalidad imagen-a-vídeo para dar movimiento a una fotografía o ilustración manteniendo el encuadre original, útil en presentaciones y material de marketing.
- Prototipado de ideas visuales en equipos de diseño: generar variaciones de una escena a partir de prompts en inglés o chino antes de pasar a producción con herramientas más pesadas.
- Integración en aplicaciones de escritorio para Mac: el formato MLX y el almacén de modelos de Quantum Suite permiten cargar el modelo desde la propia app sin depender de PyTorch ni diffusers.
- Generación de material de previsualización en estudios pequeños: con 14,8 GB de pico de memoria MLX en `q8` y unos 173 s por clip de 832 × 480 y 33 fotogramas, es viable en un Mac de 96 GB para iteraciones de baja frecuencia.
- Evaluación de cuantizaciones en investigación: las variantes `q8`, `q6` y `q4` permiten comparar calidad frente a memoria en un mismo modelo base con los mismos tensores cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta una medición de rendimiento en `q8` sobre un Mac de 96 GB: un clip de 832 × 480 con 33 fotogramas y 30 pasos en 173 s, con un pico de memoria MLX de 14,8 GB. Para `q6` y `q4` la comprobación de renderizado está pendiente y no se han comparado clips contra `q8` con la misma semilla y prompt.

## Requisitos de hardware

- VRAM/memoria unificada estimada: en `q8` el modelo completo ocupa 15,4 GB y el pico medido en inferencia es de 14,8 GB; en `q6` son 13,0 GB de pesos y en `q4` 10,6 GB (picos de inferencia no medidos).
- GPU recomendadas: Apple Silicon con memoria unificada; la medición de referencia se hizo en un Mac de 96 GB. No se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no se indica el mínimo exacto.
- Opciones de despliegue: aplicaciones de Quantum Suite mediante su almacén de modelos; no es un reemplazo directo para PyTorch ni diffusers (para eso debe usarse el modelo base `Wan-AI/Wan2.2-TI2V-5B`).
- Latencia y throughput: 173 s por clip de 832 × 480, 33 fotogramas y 30 pasos en `q8` sobre un Mac de 96 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan-2.2-TI2V-5B-Quantum-MLX (`q8`) | 5B denoiser | No disponible | MLX safetensors, 15,4 GB | Apache 2.0 | Hugging Face, 0 descargas |
| Wan-AI/Wan2.2-TI2V-5B (original) | 5B denoiser | No disponible | PyTorch/diffusers, 34 GB | Apache 2.0 | Hugging Face |
| Wan-AI/Wan2.2-T2V-A14B | No disponible en la información | No disponible | PyTorch | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes de la familia Wan 2.2 citadas en la información disponible; no se dispone de datos de otros modelos de texto-a-vídeo para comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Wan-AI; es una conversión de terceros y la responsabilidad de la cuantización recae en quantum-suite.
- La calidad de `q6` y `q4` frente a `q8` no está medida: la comprobación de renderizado está pendiente y no se han comparado clips con la misma semilla y prompt.
- Los pesos no son compatibles directamente con PyTorch ni diffusers; requieren las aplicaciones de Quantum Suite o el cargador MLX correspondiente.
- El modelo no genera audio.
- Idiomas soportados limitados a inglés y chino en el codificador de texto.
- Sin datos de benchmarks publicados; las únicas métricas son la medición de tiempo y memoria en `q8`.
- Riesgo de sesgos y alucinaciones visuales no evaluado en la información disponible; el propio autor advierte de que sin imagen inicial el modelo inventa el primer fotograma.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución y la declaración de cambios del fichero NOTICE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantum-suite/Wan-2.2-TI2V-5B-Quantum-MLX
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Repositorio Wan 2.2: https://github.com/Wan-Video/Wan2.2
- Quantum Image Studio: https://github.com/exalandru/Quantum-Image-Studio
- Tokenizer de referencia: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Informe de portabilidad: `src/engine/WAN-PORT-NOTES.md` en el repositorio de Quantum Image Studio
