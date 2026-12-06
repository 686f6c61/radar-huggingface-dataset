# ShadeEngine/bytegpt-bpe32k-110M

## Resumen

ByteGPT BPE32K 110M es un modelo de lenguaje de tipo transformer decoder-only desarrollado por ShadeEngine, un autor independiente, como parte de un experimento comparativo sobre tokenización. El modelo lee texto mediante un tokenizador BPE de 32.768 entradas y constituye la línea base "token-based" en una comparación a tres bandas entre modelos byte-level, BPE y H-Net entrenados con el mismo presupuesto de cómputo. Su relevancia no reside en sus capacidades de producto, sino en su valor metodológico: permite aislar el efecto del tokenizador sobre el rendimiento a igualdad de FLOPs.

Arquitectura transformer estándar de 12 capas, 12 cabezas y anchura 768, con 110.119.680 parámetros y una ventana de contexto de 2.048 tokens (aproximadamente 9.400 bytes). Incorpora RMSNorm, embeddings posicionales rotatorios (RoPE), SwiGLU y embeddings de entrada y salida atados. Fue entrenado sobre FineWeb-Edu `sample-10BT` durante 25.000 pasos, un total de 13,1B tokens y unos 1,0e19 FLOPs.

Se trata de un modelo de investigación pequeño, entrenado en dos RTX 3090 en aproximadamente un día, pensado para estudiar el comportamiento de modelos a pequeña escala y no para uso en producción. La model card advierte explícitamente de que escribe inglés fluido pero a menudo factualmente incorrecto y que no debe emplearse más allá del estudio académico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (12 capas, 12 cabezas, anchura 768) |
| Parametros totales | 110.119.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (unos 9.400 bytes) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; el repo no publica variantes GGUF ni cuantizadas) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), más `tokenizer_32k.json` y `model.py` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only convencional con normalización RMSNorm, embeddings posicionales rotatorios, activación SwiGLU y embeddings de entrada y salida atados (los pesos atados se almacenan una sola vez y se reconstruyen mediante el campo `tied_weights` de `config.json`). La clase Python se llama `ByteGPT` por razones históricas, aunque el modelo opera sobre tokens BPE. El tokenizador es un BPE a nivel de byte con vocabulario de 32.768 entradas, entrenado sobre 2 GB del mismo corpus, con una media de 4,60 bytes por token y un token 0 que marca el inicio de cada documento.

El entrenamiento usó FineWeb-Edu `sample-10BT` tokenizado: 25.000 pasos de 524.288 tokens, es decir, 13,1B tokens (unos 60 GB de texto y 1,3 pasadas sobre el corpus), con un coste aproximado de 1,0e19 FLOPs. Se empleó AdamW con learning rate pico de 6e-4, 500 pasos de warmup, decaimiento coseno hasta 6e-5, weight decay 0,1, clipping de gradiente 1,0 y precisión bfloat16, sobre dos RTX 3090 durante aproximadamente un día. No se menciona RLHF, DPO ni ajuste por instrucciones; es un modelo base de modelado de lenguaje.

## Capacidades

- Generación de texto autoregresiva en inglés a partir de un prompt, con decodificación por temperatura y top-k.
- Modelado de lenguaje y cálculo de perplejidad o bits por byte sobre corpus de texto.
- Generación de código Python a nivel básico (evaluado en el benchmark de bits por byte sobre código).
- Capacidad multilingüe muy limitada: aunque se evaluó en Wikipedia en francés, el entrenamiento es exclusivamente en inglés.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- No es un modelo ajustado por instrucciones: no sigue instrucciones de forma fiable.

## Casos de uso

- Investigación sobre tokenización: comparar el rendimiento de un modelo BPE frente a modelos byte-level y H-Net con el mismo presupuesto de cómputo, usando la métrica de bits por byte como escala común.
- Reproducción de experimentos académicos: el repositorio incluye `model.py`, `config.json` y el tokenizador, lo que permite reproducir la inferencia y el cálculo de métricas del artículo.
- Evaluación de técnicas de compresión de contexto: sirve como referencia para estudiar cómo afecta el ratio bytes/token (4,60 en este modelo) a la longitud efectiva de contexto.
- Estudio de robustez ante ruido: la model card reporta una penalización por erratas (typo penalty) de 1,280, útil para analizar la sensibilidad de modelos BPE frente a texto con errores.
- Docencia y formación: modelo pequeño (0,4 GB de repo) que cabe en una GPU de consumo y permite ilustrar el funcionamiento interno de un transformer y de un tokenizador BPE en cursos prácticos.
- Generación de texto de relleno o sintético para pruebas de pipelines: dado su bajo coste de inferencia, puede usarse para generar texto de prueba en inglés, siempre sin asumir corrección factual.

## Benchmarks y rendimiento

Los resultados publicados comparan los tres modelos entrenados con el mismo presupuesto de cómputo (unos 1,0e19 FLOPs) sobre los mismos documentos. En todas las filas, menor es mejor excepto en HellaSwag.

| Métrica | Byte Transformer (85M) | BPE Transformer (110M, este modelo) | H-Net (100M) |
|---|---:|---:|---:|
| FineWeb-Edu validation, bits per byte | 1,036 | 0,922 | 0,913 |
| English Wikipedia, bits per byte | 1,118 | 0,988 | 1,034 |
| French Wikipedia, bits per byte | 1,944 | 1,836 | 1,865 |
| Python code, bits per byte | 1,329 | 1,382 | 1,521 |
| HellaSwag accuracy (1.000 preguntas, azar 25%) | 35,7% | 38,7% | 38,8% |
| Typo penalty (loss con 1% erratas / loss limpia) | 1,240 | 1,280 | 1,241 |

Cada conjunto de test son 5 MB de texto no visto durante el entrenamiento. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 110M parámetros ocupan aproximadamente 0,22 GB; con overhead de activaciones y contexto, cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte bfloat16; el autor entrenó en dos RTX 3090, y para inferencia basta una RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: el repositorio proporciona `model.py` con dependencias de `torch`, `tokenizers`, `safetensors` y `huggingface_hub`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos en GGUF.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FineWeb-Edu (bits/byte) | HellaSwag | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| ByteGPT BPE32K 110M (este) | 110M | 2.048 tokens | 0,922 | 38,7% | no disponible | Hugging Face |
| ByteGPT Byte 85M | 85M | no disponible | 1,036 | 35,7% | no disponible | Hugging Face |
| ByteGPT H-Net 100M | 100M | no disponible | 0,913 | 38,8% | no disponible | Hugging Face |

Los tres modelos pertenecen al mismo experimento del autor y comparten presupuesto de cómputo y datos, por lo que la comparación es directa. No se dispone de comparación con modelos de terceros de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Un solo entrenamiento por modelo: diferencias de uno o dos puntos porcentuales podrían ser ruido estadístico.
- Modelo de investigación pequeño entrenado sobre texto web educativo: escribe inglés fluido pero a menudo factualmente incorrecto; no debe usarse en producción.
- No es un modelo ajustado por instrucciones; no sigue instrucciones de forma fiable.
- Contexto limitado a 2.048 tokens (unos 9.400 bytes), insuficiente para tareas de contexto largo.
- Entrenado únicamente en inglés; el rendimiento en otros idiomas es marginal.
- Mayor penalización por erratas que los modelos byte-level y H-Net (1,280 frente a 1,240 y 1,241), lo que indica menor robustez ante ruido en la entrada.
- Licencia no especificada: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Riesgo de alucinación elevado por el tamaño reducido del modelo y la naturaleza del corpus.
- No se publican pesos cuantizados ni integraciones con frameworks de despliegue estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShadeEngine/bytegpt-bpe32k-110M
- Modelo byte-level comparado: https://huggingface.co/ShadeEngine/bytegpt-byte-85M
- Modelo H-Net comparado: https://huggingface.co/ShadeEngine/bytegpt-hnet-100M
- Artículo: https://claude.ai/artifact/AamTLQSJGp6uYueALTKjtm
- Código de entrenamiento y evaluación: https://github.com/Ganryuu/bytegpt
- Dataset de entrenamiento (bytes): https://huggingface.co/datasets/ShadeEngine/fineweb-edu-bytes-10BT
- Dataset de entrenamiento (BPE 32k): https://huggingface.co/datasets/ShadeEngine/fineweb-edu-bpe32k-10BT
- Blog de Cartesia "From Tokens to Bytes": https://www.cartesia.ai/blog/from-tokens-to-bytes-part-1
- Paper H-Net: https://arxiv.org/abs/2507.07955
