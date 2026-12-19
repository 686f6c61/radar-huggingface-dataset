# quantum-suite/Wan-2.2-T2V-A14B-Quantum-MLX

## Resumen

Wan-2.2-T2V-A14B-Quantum-MLX es una conversión cuantizada del modelo de generación de vídeo texto-a-vídeo Wan 2.2 T2V A14B, publicada por el usuario quantum-suite. El modelo original, desarrollado por Wan-AI (equipo vinculado a Alibaba), genera clips cortos de vídeo a partir de una descripción textual; esta versión lo adapta al framework MLX de Apple para ejecutarse sobre Apple Silicon, con cuantización affine de 8, 6 y 4 bits y un tamaño total de 40,3 GB (q8), 32,1 GB (q6) y 23,8 GB (q4), frente a los 126 GB del modelo original en precisión completa.

La arquitectura es un modelo de difusión con mezcla de dos denoisers de 14B parámetros cada uno (un experto de alto ruido para los primeros pasos de denoising y un experto de bajo ruido para los restantes), un codificador de texto umT5-XXL y un VAE de Wan 2.1 con 16 canales latentes. Incorpora los LoRA Lightning de lightx2v, que reducen la generación a 4 pasos de denoising en lugar de 40. La relevancia de esta versión radica en que permite ejecutar un modelo de generación de vídeo de gran tamaño en Macs con memoria unificada, sin GPU dedicada, mediante el stack MLX.

Es importante señalar que no es un lanzamiento oficial de Wan-AI: se trata de una conversión de terceros, verificada por tamaño y SHA-256, con una comprobación de renderizado completa solo para la variante q8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión con mezcla de expertos (MoE) de dos denoisers de 14B (alto y bajo ruido), codificador umT5-XXL, VAE Wan 2.1 |
| Parametros totales | No disponible (dos expertos de 14B cada uno según la model card; total exacto no indicado) |
| Parametros activos | No disponible (solo un experto en memoria a la vez) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine 8, 6 y 4 bits, group size 64 (variantes q8, q6, q4) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), más ficheros JSON de verificación y tokenizer |
| Tamano del repo | 93,2 GB (incluye las tres variantes q8, q6 y q4) |
| Pipeline | text-to-video (la model card menciona también image-to-video en las etiquetas) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base Wan 2.2 T2V A14B emplea una arquitectura de difusión con dos denoisers de 14B parámetros organizados como mezcla de expertos: el experto de alto ruido actúa en los primeros pasos del proceso de denoising y el de bajo ruido en los restantes. El texto se codifica con umT5-XXL y el vídeo se decodifica con el VAE de Wan 2.1 (16 canales latentes). Solo un experto reside en memoria en cada momento, lo que reduce el pico de memoria necesario.

Esta versión concreta no ha sido entrenada ni ajustada: es una conversión de pesos a MLX con cuantización affine de 8, 6 y 4 bits (group size 64) aplicada a las capas lineales grandes de los denoisers y del codificador de texto, dejando sin cuantizar embeddings, normas, sesgos y el VAE. El VAE se convirtió de `.pth` a safetensors sin cambios de valor y el tokenizer es una copia byte a byte. Se añadieron los LoRA Lightning de lightx2v (rank 64, 4 pasos) para los expertos de alto y bajo ruido, copiados sin modificar. La conversión se verificó contra el código PyTorch oficial en formas pequeñas para cada módulo y de extremo a extremo; el informe completo está en el repositorio Quantum Image Studio (`src/engine/WAN-PORT-NOTES.md`).

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con prompts en inglés y chino.
- Generación de vídeo a partir de imagen (image-to-video), según las etiquetas del repositorio.
- Resoluciones de salida de 832 × 480 y 1280 × 720, a 16 fotogramas por segundo.
- Modo rápido con Lightning LoRA: 4 pasos de denoising en lugar de 40; la ruta original de 40 pasos con guidance también está disponible.
- Sin audio: la model card indica explícitamente que el modelo no genera sonido.
- Ejecución en Apple Silicon mediante MLX, con carga por rutas lógicas desde las aplicaciones de Quantum Suite.
- No es un modelo de lenguaje conversacional: no hay soporte documentado de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Prototipado de vídeo generativo en Mac: desarrolladores que quieran experimentar con generación texto-a-vídeo sin GPU dedicada pueden ejecutar la variante q8 en un Mac con 64-96 GB de memoria unificada, obteniendo clips de 832 × 480 en unos minutos.
- Generación de clips para redes sociales: con el modo Lightning de 4 pasos se pueden producir clips cortos de 16 fps a 832 × 480 a partir de prompts descriptivos, adecuados para borradores o contenido de baja resolución.
- Creación de storyboards y previsualizaciones: la variante q4 (23,8 GB) permite generar borradores rápidos de escenas a partir de texto antes de producir el vídeo final con un pipeline de mayor calidad.
- Integración en aplicaciones de escritorio para macOS: el modelo se carga desde el almacén compartido de Quantum Suite mediante rutas lógicas, lo que facilita empaquetarlo en herramientas de creación visual para usuarios de Mac.
- Investigación sobre cuantización de modelos de difusión: las tres variantes (q8, q6, q4) con los mismos tensores cuantizados a distintas anchuras permiten estudiar el impacto de la cuantización en la calidad del vídeo generado.
- Generación de material audiovisual en entornos con restricciones de hardware: al no requerir GPU NVIDIA, encaja en flujos de trabajo de equipos que trabajan exclusivamente sobre Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye una única medida de rendimiento: en un Mac con 96 GB, la variante q8 generó un clip de 832 × 480 de 33 fotogramas con Lightning (4 pasos) en 176 segundos, con un pico de memoria MLX de 19,8 GB. Las variantes q6 y q4 tienen la comprobación de renderizado pendiente.

## Requisitos de hardware

- VRAM/memoria unificada: la model card indica que 832 × 480 es el tamaño práctico en un Mac con 64 GB o menos; los clips de 720p de 81 fotogramas tardan decenas de minutos. El pico medido en q8 para 832 × 480 con 33 fotogramas y 4 pasos fue de 19,8 GB de memoria MLX.
- Tamaño en disco: 40,3 GB (q8), 32,1 GB (q6) y 23,8 GB (q4); el repositorio completo ocupa 93,2 GB.
- GPU recomendadas: Apple Silicon con memoria unificada (la model card cita un Mac de 96 GB para la medición de q8 y 64 GB como umbral práctico para 832 × 480). No hay soporte documentado para GPU NVIDIA.
- No cabe en GPU de consumo convencionales con 8-24 GB de VRAM en las variantes publicadas; la variante q4 (23,8 GB) es la más ligera.
- Opciones de despliegue: framework MLX y las aplicaciones de Quantum Suite (Quantum Image Studio). La model card advierte explícitamente de que estos pesos no son un reemplazo directo para PyTorch o diffusers; para esos entornos debe usarse el modelo original Wan-AI/Wan2.2-T2V-A14B.
- Latencia y throughput: 176 s por clip de 832 × 480 y 33 fotogramas en q8 con Lightning (4 pasos) sobre un Mac de 96 GB; no hay más datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Wan-2.2-T2V-A14B-Quantum-MLX (este) | Dos denoisers de 14B (MoE) | No disponible | Apache-2.0 | MLX safetensors cuantizado (q8/q6/q4) | Hugging Face, 93,2 GB |
| Wan-AI/Wan2.2-T2V-A14B (original) | Dos denoisers de 14B (MoE) | No disponible | Apache-2.0 | PyTorch/safetensors sin cuantizar (126 GB) | Hugging Face, oficial |
| Wan 2.1 VAE (componente) | No disponible | No disponible | Apache-2.0 | safetensors | Incluido en el repositorio |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a otros modelos de generación texto-a-vídeo.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Wan-AI; es una conversión de terceros (quantum-suite) del modelo base.
- Solo se ha verificado visualmente el renderizado de la variante q8; las variantes q6 y q4 tienen la comprobación de renderizado pendiente y su calidad frente a q8 no está medida.
- No genera audio.
- Los pesos están en formato MLX y no son compatibles directamente con PyTorch o diffusers; requieren las aplicaciones de Quantum Suite o el stack MLX.
- Los idiomas soportados son únicamente inglés y chino.
- El repositorio ocupa 93,2 GB porque incluye las tres variantes de cuantización; hay que descargar solo la variante deseada si se usa fuera de la aplicación.
- Los clips de 720p de 81 fotogramas tardan decenas de minutos en un Mac; el uso práctico se limita a resoluciones de 832 × 480 en equipos de 64 GB o menos.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el NOTICE de atribución y los términos del modelo base.
- No hay datos publicados sobre sesgos, tasas de alucinación visual ni evaluación cualitativa sistemática.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quantum-suite/Wan-2.2-T2V-A14B-Quantum-MLX
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Repositorio de código de Wan 2.2: https://github.com/Wan-Video/Wan2.2
- LoRA Lightning de lightx2v: https://huggingface.co/lightx2v/Wan2.2-Distill-Loras
- Aplicación Quantum Image Studio: https://github.com/exalandru/Quantum-Image-Studio
