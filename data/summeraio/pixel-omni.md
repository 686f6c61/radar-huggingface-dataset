# summerAIO/pixel-omni

## Resumen

PixelOmni 1M v2 es un modelo multimodal "omni" de muy bajo parametraje (994.720 parámetros, 3,81 MB en `safetensors`) desarrollado por el usuario summerAIO y publicado en Hugging Face bajo licencia Apache 2.0. Su rasgo diferencial es que es *tokenizer-free*: en lugar de tokenizar texto, opera sobre bytes RGB (decodificador condicional R -> G -> B con un DFA UTF-8 de 257 clases), lo que le permite procesar texto, imágenes de hasta 1024×1024, audio PCM16 a 16 kHz y vídeo dentro de un único marco de Pure PyTorch compatible con `transformers` mediante `trust_remote_code=True`.

La arquitectura combina un encoder GQA de 2 capas con un decodificador condicional de 6 capas que genera bytes RGB secuencialmente, incorporando RoPE, SwiGLU y KV-Cache. A pesar de su tamaño mínimo, el autor reporta resultados en tareas de QA factual en japonés (83,33%) y en una prueba de cuatro modalidades (100%), aunque el rendimiento en OCR multi-escala y en datasets de visión clásicos (MNIST, SVHN, CIFAR-10) es bajo.

Es relevante ahora como experimento de investigación sobre modelos sin tokenizer y de escala extrema: demuestra que es viable un pipeline multimodal completo en menos de 4 MB de pesos y ejecutable en GPU consumer, aunque sus capacidades reales están lejos de los modelos frontera y su uso en producción debe considerarse experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder GQA de 2 capas + decoder condicional RGB de 6 capas (R -> G -> B, DFA UTF-8 de 257 clases, RoPE, SwiGLU, KV-Cache) |
| Parametros totales | 994.720 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors de 3,81 MB; cuantizacion trivial por tamano) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 3,81 MB) |

## Arquitectura y entrenamiento

El modelo sigue un diseno *tokenizer-free*: el texto se representa como bytes y se decodifica de forma condicional por canales de color (primero R, luego G, luego B) mediante un decodificador de 6 capas con un DFA UTF-8 de 257 clases que garantiza secuencias de bytes válidas. El encoder es un transformer con GQA (Grouped Query Attention) de 2 capas, y el decodificador usa RoPE, SwiGLU y KV-Cache. El pipeline soporta imágenes hasta 1024×1024 en dos modos: `anyres` (407 parches) y `native` (16.385 parches). El mejor BPB (bits per byte) de validación reportado es 0,3557.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El modelo se distribuye con `custom_code` y requiere `trust_remote_code=True` para cargarse en `transformers`.

## Capacidades

- Generación de texto y respuesta a preguntas (QA factual en japonés e inglés).
- Procesamiento de imágenes hasta 1024×1024 en modo `anyres` y `native`.
- OCR y comprensión de imagen (rendimiento limitado según los benchmarks del autor).
- Procesamiento de audio PCM16 a 16 kHz.
- Procesamiento de vídeo dentro del pipeline multimodal.
- Modo de cuatro modalidades simultáneas (imagen + audio + vídeo + texto).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de razonamiento explícito (etiquetas think) ni visión de alta fidelidad más allá de 1024×1024.

## Casos de uso

- Investigación sobre modelos *tokenizer-free*: el modelo sirve como banco de pruebas para estudiar la decodificación por bytes RGB y el DFA UTF-8 en un pipeline real de `transformers` con `trust_remote_code=True`.
- Prototipado de pipelines multimodales en entornos con recursos muy limitados: con 3,81 MB de pesos puede cargarse en cualquier GPU consumer o incluso en CPU para validar arquitecturas antes de escalar.
- Experimentos de OCR de bajo coste: aunque el EM reportado es 0,0% y el CharAcc 12,86%, puede usarse para estudiar el comportamiento de modelos de 1M parámetros en lectura de texto en imágenes.
- QA factual en japonés en entornos educativos o de demostración: el 83,33% en el benchmark de QA factual japonés lo hace apto para demos controladas, no para producción.
- Pruebas de integración de modalidades (imagen + audio + vídeo + texto) en un único modelo: útil para validar APIs de entrada multimodal en frameworks propios.
- Evaluación comparativa de eficiencia: como referencia de línea base extrema (1M parámetros) frente a modelos multimodales de mayor escala en estudios de escalado.

## Benchmarks y rendimiento

Resultados reportados por el autor (dispositivo NVIDIA L4):

| Benchmark | Muestras | Puntuación | Latencia media |
|---|---:|---:|---:|
| OCR multi-escala (64px–1024px) | 30 | EM 0,0% / CharAcc 12,86% | 54,1 ms |
| QA factual en japonés | 6 | 83,33% | 232,5 ms |
| Omni de 4 modalidades (Img+Aud+Vid+Txt) | 12 | 100,0% | 306,0 ms |
| MNIST (test) | 50 | 32,0% | 18,9 ms |
| SVHN Street Digits (test) | 50 | 26,0% | 20,5 ms |
| CIFAR-10 JA (test) | 50 | 20,0% | 119,2 ms |
| Fashion-MNIST JA (test) | 50 | 54,0% | 118,7 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (pesos de 3,81 MB más activaciones y KV-Cache); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso CPU; el autor reporta mediciones en NVIDIA L4.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (única vía documentada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: según los benchmarks del autor, entre 18,9 ms (MNIST) y 306,0 ms (omni de 4 modalidades) por muestra en NVIDIA L4.

## Comparativa con modelos similares

No se dispone de modelos comparables directamente en la información proporcionada (modelos multimodales *tokenizer-free* de ~1M parámetros). Como referencia cualitativa de la categoría:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PixelOmni 1M v2 | 994.720 | no disponible | Apache 2.0 | Hugging Face (`summerAIO/pixel-omni`) |
| Alternativas multimodales de ~1M parámetros tokenizer-free | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en OCR (EM 0,0%, CharAcc 12,86%) y en visión clásica (MNIST 32%, SVHN 26%, CIFAR-10 20%), insuficiente para uso en producción.
- Riesgo elevado de alucinación y de respuestas incorrectas dado el tamaño extremo del modelo.
- Idiomas soportados limitados a japonés e inglés; no se documenta castellano.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; revisar el código antes de desplegar.
- No se documenta longitud de contexto ni soporte de tool calling, agentes o razonamiento multi-paso.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental del modelo desaconseja su uso en producción sin validación exhaustiva.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; se trata de un modelo muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/summerAIO/pixel-omni
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
