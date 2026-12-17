# Xeiron/qwen3-4b-z-image-turbo-textencoder-xeiron

## Resumen

Este repositorio contiene una cuantización del modelo Qwen3-4B de Alibaba (Qwen) realizada por el autor independiente Xeiron, pensada para actuar como text encoder del pipeline de generación de imágenes Z-Image-Turbo. El modelo base es un transformer denso de 4.000 millones de parámetros con soporte multilingüe (inglés y español declarados) y ventana de contexto de 32.768 tokens según la familia Qwen3. La versión publicada emplea una técnica propia denominada XEIRON, basada en cuantización polar sobre el toro de Clifford y almacenada en un formato binario propietario `.xeiron`, con variantes que van de 3,44 a 8,25 bits por peso.

El interés de esta ficha radica en que combina dos usos: por un lado, sustituye al text encoder original de Z-Image-Turbo reduciendo el uso de VRAM hasta 2,37 GB en la variante A3-S; por otro, al conservar la estructura de Qwen3-4B, puede utilizarse como modelo de chat si se dispone del código XEIRON. Es un lanzamiento experimental y de primera versión, con 44 descargas y sin validación de la comunidad, por lo que debe tratarse como una prueba de concepto más que como un artefacto listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) |
| Parámetros totales | 4.000 millones (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen3-4B) |
| Tipos de cuantización | XEIRON polar sobre toro de Clifford: A3-S (3,44 bpw), A3-L (3,81), A4-S (4,35), A4-L (4,69), A6-S (6,25), A6-L (6,74), A8-S (8,25) |
| Idiomas soportados | Inglés y español (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xeiron` (formato binario propietario; no compatible con `transformers` de forma nativa) |

## Arquitectura y entrenamiento

No se ha realizado entrenamiento adicional: el repositorio es una cuantización del Qwen3-4B original de Qwen (Alibaba), que a su vez es un transformer denso con atención completa, RoPE y mecanismos de razonamiento con etiquetas think. La innovación técnica reside en el esquema de cuantización XEIRON, descrito en un preprint del autor (DOI 10.5281/zenodo.24864290) que propone representar los tensores en coordenadas polares sobre el toro de Clifford y codificar los ángulos resultantes con un formato binario propio. Las variantes `A<n>-<S|L>` codifican la parte entera y la mitad inferior o superior de la parte decimal de los bits por peso, de modo que A3-S corresponde a 3,44 bpw y A3-L a 3,81 bpw.

El autor no publica detalles sobre el dataset de calibración ni sobre el proceso de cuantización (número de muestras, método de optimización de ángulos, tratamiento de capas sensibles). La evaluación publicada se centra en la fidelidad del text encoder dentro de Z-Image-Turbo: 10 prompts, imágenes de 1024×1024, y métricas PSNR, SSIM, LPIPS y FID calculadas frente a la variante A8-S tomada como referencia, no frente al modelo sin cuantizar. Esas métricas no miden calidad estética.

## Capacidades

- Generación de texto y razonamiento en inglés y español, heredados de Qwen3-4B.
- Modo de razonamiento con etiquetas think, activable o desactivable según la configuración del modelo base.
- Generación de código y matemáticas a nivel de un modelo de 4.000 millones de parámetros.
- Extracción de características y embeddings de texto, que es el pipeline declarado (`feature-extraction`) y el uso principal como text encoder de Z-Image-Turbo.
- Uso como text encoder en pipelines de difusión: sustituye al encoder original de Z-Image-Turbo manteniendo el transformer, el tokenizer y el VAE originales.
- Chat interactivo mediante el script `chat_qwen3_4b.bat` incluido en el repositorio XEIRON.
- No se declara soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Generación de imágenes con Z-Image-Turbo en GPU de gama media: usar la variante A3-S (2,37 GB de VRAM pico) o A4-S (2,79 GB) permite ejecutar el pipeline completo en tarjetas de 8-12 GB, liberando VRAM para el transformer de difusión.
- Evaluación comparativa de esquemas de cuantización: las siete variantes con métricas PSNR/SSIM/LPIPS/FID frente a A8-S permiten estudiar la curva de degradación bits-por-peso en un encoder de texto real.
- Chat local en español: cargando la variante A4-L o A6-L con el código XEIRON y el `config.json` y tokenizer de Qwen3-4B, se obtiene un asistente conversacional de 4.000 millones de parámetros con 32.768 tokens de contexto.
- Prototipado de pipelines texto-a-imagen en entornos con restricciones de memoria: al reducir el encoder a ~2-4 GB, es viable experimentar con distintos prompts y semillas en una sola GPU consumer.
- Investigación sobre cuantización geométrica: el formato `.xeiron` y el preprint asociado sirven como base para reproducir y extender el método a otros modelos.
- Integración en flujos de generación por lotes: el tiempo de encode medido (0,04-0,08 s por prompt según variante) permite procesar cientos de prompts por minuto en una RTX 5070 Ti, adecuado para generación masiva de imágenes.

## Benchmarks y rendimiento

Métricas publicadas por el autor para cada variante del text encoder dentro de Z-Image-Turbo (10 prompts, 1024×1024, referencia = A8-S):

| Variante | Tamaño (GB) | Bits/peso | VRAM pico (GB) | Encode (s/prompt) | PSNR (dB) | SSIM | LPIPS | FID |
|---|---|---|---|---|---|---|---|---|
| A3-S | 1,75 | 3,44 | 2,37 | 0,05 | 18,57 | 0,669 | 0,295 | 98,1 |
| A3-L | 1,94 | 3,81 | 2,53 | 0,05 | 18,80 | 0,678 | 0,285 | 88,2 |
| A4-S | 2,20 | 4,35 | 2,79 | 0,04 | 21,44 | 0,783 | 0,210 | 67,3 |
| A4-L | 2,38 | 4,69 | 2,95 | 0,04 | 21,59 | 0,789 | 0,207 | 60,6 |
| A6-S | 3,16 | 6,25 | 3,68 | 0,05 | 25,38 | 0,889 | 0,126 | 38,1 |
| A6-L | 3,41 | 6,74 | 3,89 | 0,06 | 28,21 | 0,925 | 0,088 | 22,4 |
| A8-S | 4,17 | 8,25 | 4,46 | 0,08 | referencia | referencia | referencia | referencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización en la información disponible.

## Requisitos de hardware

- VRAM pico del text encoder: entre 2,37 GB (A3-S) y 4,46 GB (A8-S), según medición del autor.
- GPU recomendadas: cualquier NVIDIA con soporte CUDA; el autor midió con una RTX 5070 Ti de 16 GB bajo Windows.
- Cabe en GPU consumer: sí, desde tarjetas de 8 GB para las variantes A3 y A4; para A6 y A8 conviene 12 GB o más si se ejecuta junto al transformer de difusión.
- Requiere GPU NVIDIA: el código XEIRON no ofrece backend CPU ni ROCm en la información disponible.
- Opciones de despliegue: únicamente el código XEIRON de GitHub; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Dependencia de versión: `transformers==5.14.1` fijada; con otras versiones se desactiva la fusión de Qwen3 y la decodificación se ralentiza.
- Latencia de encode: 0,04-0,08 s por prompt según variante, medido en RTX 5070 Ti.
- Throughput de chat: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xeiron/qwen3-4b-z-image-turbo-textencoder-xeiron | 4.000 M (cuantizado 3,4-8,25 bpw) | 32.768 | `.xeiron` | Apache 2.0 | HF, 44 descargas |
| Qwen/Qwen3-4B (original) | 4.000 M (BF16) | 32.768 | safetensors | Apache 2.0 | HF, ampliamente usado |
| Qwen3-4B en GGUF (comunidad) | 4.000 M (Q4-Q8) | 32.768 | GGUF | Apache 2.0 | HF, múltiples repos |
| Tongyi-MAI/Z-Image-Turbo (text encoder original) | No disponible | No disponible | No disponible | No disponible | HF |

La ventaja diferencial de esta variante es el menor consumo de VRAM (2,37 GB en A3-S frente a ~8 GB en BF16) y la existencia de métricas de fidelidad publicadas. La desventaja es la dependencia exclusiva del código XEIRON y de GPU NVIDIA, frente a los GGUF de Qwen3-4B que funcionan en llama.cpp, Ollama y CPU.

## Limitaciones y advertencias

- Formato propietario `.xeiron`: no funciona con `transformers` de forma nativa; requiere el código XEIRON de GitHub y una GPU NVIDIA.
- Primera versión experimental: el propio autor la califica como tal, con 44 descargas y sin validación de la comunidad.
- Métricas de evaluación limitadas: solo 10 prompts y comparadas frente a A8-S, no frente al modelo sin cuantizar; PSNR/SSIM/LPIPS/FID no miden calidad estética.
- Sin datos de calibración: no se documenta el dataset ni el procedimiento de cuantización, lo que dificulta evaluar sesgos introducidos.
- Riesgo de alucinación: heredado de Qwen3-4B, agravado potencialmente por la cuantización agresiva en variantes A3 y A4.
- Idiomas: solo inglés y español declarados; el resto de idiomas de Qwen3 no están verificados en esta cuantización.
- Licencia Apache 2.0 permite uso comercial, pero el formato y el código XEIRON tienen su propia licencia (artículo CC BY 4.0 para el preprint; revisar el repositorio de GitHub para el código).
- Derivado no oficial: no es un producto de Qwen ni de Tongyi-MAI y no está respaldado por ellos.
- Dependencia de versión de `transformers==5.14.1`; otras versiones degradan el rendimiento.
- No hay soporte declarado de tool calling, agentes, visión ni audio en esta cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Xeiron/qwen3-4b-z-image-turbo-textencoder-xeiron
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Transformer Z-Image-Turbo cuantizado: https://huggingface.co/Xeiron/z-image-turbo-xeiron
- Modelo original Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Organización Xeiron en Hugging Face: https://huggingface.co/Xeiron
- Código XEIRON en GitHub: https://github.com/Aishor/xeiron
- Web del autor: https://xeiron.dev
- Evaluación del text encoder: https://llm.xeiron.dev/zimage/
- Preprint (DOI): https://doi.org/10.5281/zenodo.24864290
- Preprint en inglés (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-en.pdf
- Preprint en español (PDF): https://zenodo.org/records/24864290/files/xeiron-paper-v1-es.pdf
