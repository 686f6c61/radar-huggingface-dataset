# ypsilon-lab/shqip-tokenizer-64k

## Resumen

`ypsilon-lab/shqip-tokenizer-64k` es un tokenizador Byte-Level BPE de vocabulario 65.536 entrenado desde cero para albanés (variedad tosk, estándar) con cobertura equilibrada de inglés educativo y matemáticas. Lo desarrolla ypsilon-lab y se distribuye bajo licencia Apache 2.0 a través de Hugging Face con la librería `tokenizers`. No es un modelo generativo: es el componente de tokenización que se acopla a un LLM para mejorar la eficiencia sobre texto albanés.

El problema que resuelve es concreto: los tokenizadores multilingües genéricos fragmentan el albanés en exceso, encareciendo el entrenamiento y la inferencia. Este tokenizador logra 1,36 tokens por palabra (4,66 bytes por token) sobre texto web albanés no visto y 1,53 tokens por palabra (4,41 bytes por token) sobre Wikipedia albanesa, manteniendo 1,37 tokens por palabra en inglés educativo.

Es relevante ahora porque el albanés es un idioma de recursos limitados y las familias de modelos abiertas suelen reservar una fracción mínima de su vocabulario a lenguas balcánicas. Un tokenizador dedicado permite construir LLMs albaneses con menor coste por token y mejor compresión. El vocabulario está alineado a múltiplos de 128/256/1024 para matmuls de embeddings eficientes en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-Level BPE (256 bytes base + 65.264 merges aprendidos + 16 tokens especiales) |
| Parametros totales | no aplica (tokenizador, no modelo neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica (vocabulario y merges discretos) |
| Idiomas soportados | albanés (sq, tosk estándar) e inglés (en); cobertura matemática/LaTeX vía corpus |
| Licencia | Apache 2.0 |
| Formato de pesos | ficheros de la librería `tokenizers` (tokenizer.json, tokenizer_config.json con chat_template) |

## Arquitectura y entrenamiento

Tokenizador Byte-Level BPE entrenado desde cero en Python con kernels Metal personalizados bajo MLX (`mlx.core.fast.metal_kernel`) sobre un Apple M4 Pro con 48 GB de memoria unificada. El corpus efectivo es de 3,0 GB UTF-8 con mezcla 70/10/15/5: FineWeb-2 `als_Latn` (2.100 MB, 781.823 documentos), Wikipedia `20231101.sq` (300 MB efectivos con upsampling 1,51×, 104.754 documentos), FineWeb-Edu `sample-10BT` (450 MB, 93.303 documentos) y OpenWebMath (150 MB, 20.062 documentos).

El pre-tokenizado aplica normalización Unicode NFC y una regex Unicode estilo Llama-3/GPT-4 (`\p{L}`, `\p{N}{1,3}`) con manejo de clíticos albaneses (`t'i`, `s'ka`) y contracciones inglesas. Se extrajeron 4.724.899 chunks únicos y se cargaron los 1.499.875 más frecuentes (13.306.887 tokens de byte iniciales, `min_word_freq >= 2`). El entrenamiento realizó los primeros 512 merges de forma estrictamente secuencial y después batching disjunto sin conflictos (`ratio >= 0.96`, `max_batch <= 64`), con una tabla hash de pares de 16.777.216 slots (128 MB). Tiempo total de GPU: 32,76 s en 1.764 super-steps, con 1.992,4 merges/s efectivos. El normalizador NFC garantiza formas canónicas de `ë`/`Ë`/`ç`/`Ç`, y 11.104 tokens aprendidos (17,01%) codifican directamente morfemas y flexiones albanesas con esas grafías.

## Capacidades

- Tokenización Byte-Level BPE sin token `<unk>` y con round-trip exacto del 100% en los 400 documentos de held-out.
- Compresión albanesa: 1,36 tokens/palabra en web y 1,53 en Wikipedia; 4,66 y 4,41 bytes/token respectivamente.
- Cobertura de inglés educativo (1,37 tokens/palabra) y de matemáticas/LaTeX vía OpenWebMath.
- Plantilla de chat ChatML integrada en `tokenizer_config.json`.
- Tokens especiales incluidos: `<|begin_of_text|>`, `<|end_of_text|>`, `<|pad|>`, `<|im_start|>`, `<|im_end|>`, `<|thought|>` y `<|/thought|>` (etiquetas think).
- Paridad exacta de IDs de token entre el runtime nativo MLX y Hugging Face `tokenizers`.
- Preparado para acoplarse a LLMs: vocabulario alineado a 128/256/1024 para matmuls de embeddings eficientes.

## Casos de uso

- Entrenamiento de LLMs albaneses desde cero: usar este tokenizador como capa de entrada reduce el número de tokens por documento albanés frente a tokenizadores multilingües genéricos, abaratando el coste de cómputo por época y permitiendo secuencias más largas con el mismo presupuesto de contexto.
- Adaptación de modelos base al albanés: sustituir el tokenizador de un modelo existente y reentrenar los embeddings con este vocabulario de 65.536 entradas para mejorar la eficiencia en fine-tuning sobre corpus albaneses.
- Modelos bilingües albanés-inglés: la mezcla 85/15 entre albanés e inglés educativo/matemático lo hace adecuado para asistentes que alternan ambos idiomas en contextos técnicos.
- Procesamiento de corpus y pipelines de datos: tokenizar grandes volúmenes de texto albanés con round-trip exacto y sin `<unk>`, útil para indexación, deduplicación y cálculo de métricas de compresión en datasets.
- Modelos pequeños en Apple Silicon: la implementación nativa MLX y el entrenamiento verificado en M4 Pro facilitan flujos de trabajo locales en Mac para prototipado de modelos compactos.
- Aplicaciones de chat con formato ChatML: la plantilla integrada y los tokens de rol permiten montar conversaciones multi-turno y modos de razonamiento con etiquetas think sin definir formato adicional.
- Investigación en tokenización de lenguas de bajos recursos: sirve como referencia reproducible para comparar estrategias de BPE sobre albanés frente a las variantes 16k, 32k y 48k de la misma familia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 400 documentos de held-out:

| Fuente held-out | Documentos | Bytes/token | Chars/token | Fertilidad (tok/palabra) | Round-trip exacto |
|---|---:|---:|---:|---:|---:|
| FineWeb-2 (`als_Latn`, web albanés) | 100 | 4,66 | 4,35 | 1,36 | 100,0% |
| Wikipedia (`20231101.sq`, albanés) | 100 | 4,41 | 4,17 | 1,53 | 100,0% |
| FineWeb-Edu (`sample-10BT`, inglés) | 100 | 4,50 | 4,48 | 1,37 | 100,0% |
| OpenWebMath (matemáticas/LaTeX) | 10 | no disponible | no disponible | no disponible | no disponible |

Comparativa dentro de la familia Shqip Tokenizer (mismos datos y pipeline):

| Repositorio | Vocabulario | Fertilidad albanés | Bytes/token albanés | Fertilidad inglés | Fertilidad matemáticas | Escala recomendada |
|---|---:|---:|---:|---:|---:|---|
| shqip-tokenizer-16k | 16.384 | 1,70 | 3,85 | 1,65 | 2,04 | Modelos compactos (≤150M) |
| shqip-tokenizer-32k | 32.768 | 1,55 | 4,21 | 1,48 | 1,85 | Pequeños-medios (150M–1B) |
| shqip-tokenizer-48k | 49.152 | 1,49 | 4,40 | 1,41 | 1,77 | Bilingües equilibrados (1B–7B) |
| shqip-tokenizer-64k (este) | 65.536 | 1,44 | 4,53 | 1,37 | 1,73 | Máxima compresión (7B+) |

## Requisitos de hardware

- Inferencia: el tokenizador es CPU-friendly; no requiere VRAM dedicada. El vocabulario de 65.536 entradas ocupa unos pocos MB en memoria.
- Entrenamiento reproducido: Apple M4 Pro con 48 GB de memoria unificada, 32,76 s de GPU para los 65.264 merges.
- GPU recomendadas para entrenamiento: no disponible; el autor solo documenta MLX sobre Apple Silicon. Cualquier GPU con soporte de la librería `tokenizers` o de MLX puede ejecutar la tokenización.
- Cabe en cualquier GPU de consumo (RTX 3060 en adelante) e incluso en CPU para tokenización; el cuello de botella en producción será el modelo LLM que lo use, no el tokenizador.
- Despliegue: Hugging Face `tokenizers`, integrable en vLLM, TGI, llama.cpp y Ollama siempre que el modelo asociado use este vocabulario; runtime nativo MLX para Apple Silicon.
- Latencia y throughput: no disponibles de forma independiente; el autor reporta 1.992,4 merges/s durante el entrenamiento, no cifras de inferencia.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Fertilidad albanés | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| shqip-tokenizer-64k | 65.536 | sq, en | 1,36–1,53 | Apache 2.0 | Hugging Face |
| shqip-tokenizer-48k | 49.152 | sq, en | 1,49 | Apache 2.0 | Hugging Face |
| shqip-tokenizer-32k | 32.768 | sq, en | 1,55 | Apache 2.0 | Hugging Face |
| Tokenizadores multilingües genéricos (p. ej. familias Llama/GPT) | 32k–128k | decenas de idiomas | no disponible | variable | Hugging Face |

No se dispone de datos publicados que comparen este tokenizador con tokenizadores multilingües de referencia sobre albanés en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; conviene reproducirlos antes de usarlos en decisiones de producción.
- Solo cubre albanés (tosk estándar) e inglés; el rendimiento en guego (geg) u otras variedades dialectales no está documentado.
- La cobertura matemática se limita a un 5% del corpus; la fertilidad en LaTeX no se reporta para el held-out de OpenWebMath.
- No es un modelo generativo: no produce texto ni razona; requiere un LLM entrenado con este vocabulario.
- El uso comercial está permitido por Apache 2.0, pero el usuario debe verificar las licencias de los datasets de origen (FineWeb-2, Wikipedia, FineWeb-Edu, OpenWebMath) si redistribuye derivados.
- Las etiquetas think incluidas (`<|thought|>`, `<|/thought|>`) no implican capacidades de razonamiento por sí mismas; solo definen el formato.
- Sin métricas publicadas de latencia o throughput en inferencia; el rendimiento real dependerá del stack de despliegue y del modelo asociado.
- La fecha de creación del repositorio (2026-12-09) y el contador de descargas (0) indican un proyecto muy reciente con poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/ypsilon-lab/shqip-tokenizer-64k
- Variante 16k: https://huggingface.co/ypsilon-lab/shqip-tokenizer-16k
- Variante 32k: https://huggingface.co/ypsilon-lab/shqip-tokenizer-32k
- Variante 48k: https://huggingface.co/ypsilon-lab/shqip-tokenizer-48k
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
- Librería MLX: https://github.com/ml-explore/mlx
- Librería tokenizers: https://github.com/huggingface/tokenizers
