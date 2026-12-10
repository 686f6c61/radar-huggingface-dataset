# ypsilon-lab/shqip-tokenizer-32k

## Resumen

`ypsilon-lab/shqip-tokenizer-32k` es un tokenizador Byte-Level BPE de vocabulario 32.768 entrenado desde cero para el albanés (variante estándar tosca, `sq`) con cobertura equilibrada de inglés educativo y matemáticas. Lo desarrolla el laboratorio independiente ypsilon-lab y se publica bajo licencia Apache 2.0. No es un modelo de lenguaje: es el componente de tokenización que se usaría como base para entrenar o adaptar LLMs bilingües albanés-inglés de escala pequeña o media (150M-1B parámetros, según la recomendación del autor).

El problema que aborda es la baja eficiencia de los tokenizadores multilingües genéricos sobre albanés: un vocabulario no específico fragmenta palabras con `ë`/`ç` y aumenta el número de tokens por palabra, encareciendo entrenamiento e inferencia. Este tokenizador declara 1,45 tokens por palabra (4,36 bytes/token) sobre texto web albanés no visto y 1,65 tokens por palabra sobre Wikipedia albanesa, con una tasa de round-trip exacto del 100%.

La relevancia es de nicho pero clara: el albanés es un idioma de bajos recursos con poca representación en tokenizadores comerciales, y la familia Shqip ofrece cuatro tamaños de vocabulario (16k, 32k, 48k, 64k) con el mismo corpus y preprocesado, lo que permite elegir el compromiso entre compresión y tamaño de embedding. El entrenamiento se realizó íntegramente en Apple Silicon con MLX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Byte-Level BPE (256 bytes base + 32.496 merges aprendidos + 16 tokens especiales) |
| Parámetros totales | no disponible (no es un modelo neuronal; el vocabulario es de 32.768 entradas) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que use el tokenizador) |
| Tipos de cuantización | no disponible (no aplica a un tokenizador) |
| Idiomas soportados | albanés (`sq`), inglés (`en`); cobertura parcial de matemáticas/LaTeX |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos de la librería `tokenizers` (vocab/merges, `tokenizer.json`, `tokenizer_config.json`); no disponible el detalle exacto de ficheros |

## Arquitectura y entrenamiento

Tokenizador Byte-Level BPE entrenado desde cero en Python sobre MLX, usando cuatro kernels Metal personalizados (`mlx.core.fast.metal_kernel`) sobre una Apple M4 Pro con 48 GB de memoria unificada. El entrenamiento completo declarado duró 23,01 s (1.252 super-pasos de GPU), con un throughput efectivo de 1.412,3 merges/s y una tabla hash de pares de 16.777.216 slots (128 MB). Las primeras 512 fusiones se aplicaron estrictamente de una en una; a partir de ahí se usó batching disjunto sin conflictos (ratio ≥ 0,96, batch máximo 64), una innovación de ingeniería orientada a paralelizar el algoritmo BPE en GPU sin alterar el resultado.

El corpus efectivo es de 3,0 GB UTF-8 con mezcla 70/10/15/5: FineWeb-2 `als_Latn` (2.100 MB, 781.823 documentos), Wikipedia `20231101.sq` (300 MB efectivos con upsampling 1,51×, 104.754 documentos), FineWeb-Edu `sample-10BT` (450 MB, 93.303 documentos) y OpenWebMath (150 MB, 20.062 documentos). Se reservaron los primeros 100 documentos de cada fuente (400 en total) como held-out. El pre-tokenizador aplica normalización Unicode NFC y una regex estilo Llama-3/GPT-4 con manejo de clíticos albaneses (`t'i`, `s'ka`) y contracciones inglesas. Del corpus se extrajeron 4.724.899 chunks únicos y se cargaron los 1.499.875 más frecuentes (13.306.887 tokens byte iniciales, `min_word_freq >= 2`). El vocabulario está alineado a múltiplos de 128/256/1024 para matmuls de embedding eficientes en GPU, y 5.577 tokens (17,16 %) codifican directamente morfemas e inflexiones con `ë`/`ç`.

## Capacidades

- Tokenización Byte-Level BPE sin token `<unk>`: cobertura total de cualquier secuencia UTF-8 mediante los 256 bytes base.
- Round-trip exacto del 100 % en los 400 documentos held-out (decodificación byte a byte idéntica).
- Paridad exacta de IDs entre el runtime nativo MLX y la librería Hugging Face `tokenizers`.
- Compresión específica para albanés: 1,45 tokens/palabra en web y 1,65 en Wikipedia; 1,48 tokens/palabra en inglés educativo.
- Normalización NFC que garantiza formas canónicas de `ë`/`Ë`/`ç`/`Ç`.
- Tokens especiales de chat y LLM: `<|begin_of_text|>`, `<|end_of_text|>`, `<|pad|>`, `<|im_start|>`, `<|im_end|>`, más etiquetas think (`<|thought|>` y `<|/thought|>`).
- Plantilla ChatML incluida en `tokenizer_config.json`.
- Segmentación de clíticos albaneses y contracciones inglesas en el pre-tokenizador.
- No realiza generación de texto, razonamiento, código, visión ni tool calling: es exclusivamente un componente de tokenización.

## Casos de uso

- Entrenamiento de LLMs bilingües albanés-inglés de 150M-1B parámetros: el tamaño de vocabulario de 32k es el recomendado por el autor para esa escala, equilibrando compresión y coste de la matriz de embedding.
- Reducción de coste de inferencia en productos para el mercado albanés: al bajar a 1,45 tokens/palabra frente a tokenizadores multilingües genéricos, se reduce el número de tokens procesados por petición y, con ello, la factura de API o el tiempo de generación.
- Adaptación de un modelo base existente al albanés: se puede sustituir el tokenizador y reentrenar embeddings, o usar este como referencia para evaluar la degradación de un tokenizador genérico sobre `sq`.
- Preprocesado de corpus albaneses para investigación lingüística: la segmentación consciente de clíticos y la normalización NFC facilitan análisis morfológico reproducible.
- Fine-tuning con formato ChatML: los tokens especiales y la plantilla incluidos permiten entrenar modelos conversacionales sin definir un esquema propio.
- Tokenización en pipelines sobre Apple Silicon: el runtime MLX nativo evita depender de implementaciones Python puras y mantiene paridad de IDs con Hugging Face para despliegues mixtos.
- Evaluación comparativa de eficiencia de tokenizadores: la familia Shqip (16k/32k/48k/64k) permite medir el impacto del tamaño de vocabulario sobre la fertilidad en albanés con un corpus controlado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre 400 documentos held-out:

| Fuente held-out | Docs | Bytes/token | Chars/token | Fertilidad (tokens/palabra) | Round-trip exacto |
|---|---:|---:|---:|---:|---:|
| FineWeb-2 (`als_Latn`, web albanés) | 100 | 4,361 | 4,07 | 1,451 | 100,0 % |
| Wikipedia (`20231101.sq`, albanés) | 100 | 4,079 | 3,85 | 1,654 | 100,0 % |
| FineWeb-Edu (`sample-10BT`, inglés) | 100 | 4,14 | 4,13 | 1,48 | 100,0 % |
| OpenWebMath (matemáticas/LaTeX) | 100 | no disponible | no disponible | no disponible | no disponible |

Comparativa interna de la familia Shqip declarada por el autor:

| Repositorio | Vocabulario | Fertilidad albanés | Bytes/token albanés | Fertilidad inglés | Fertilidad matemáticas | Escala recomendada |
|---|---:|---:|---:|---:|---:|---|
| shqip-tokenizer-16k | 16.384 | 1,70 | 3,85 | 1,65 | 2,04 | Edge, ≤150M parámetros |
| shqip-tokenizer-32k | 32.768 | 1,55 | 4,21 | 1,48 | 1,85 | 150M-1B parámetros |
| shqip-tokenizer-48k | 49.152 | 1,49 | 4,40 | 1,41 | 1,77 | LLMs bilingües 1B-7B |
| shqip-tokenizer-64k | 65.536 | 1,44 | 4,53 | 1,37 | 1,73 | Compresión máxima, 7B+ |

## Requisitos de hardware

- VRAM para inferencia: no aplica como modelo; el tokenizador ocupa del orden de megabytes en memoria (vocabulario de 32.768 entradas y tabla de merges).
- GPU recomendadas: cualquiera; el entrenamiento se realizó en una Apple M4 Pro con 48 GB de memoria unificada mediante MLX, y la inferencia de tokenización no requiere acelerador.
- Cabe en cualquier GPU de consumo e incluso en CPU; no hay requisito de VRAM relevante.
- Opciones de despliegue: librería `tokenizers` de Hugging Face (incluida en `transformers`), runtime nativo MLX en Apple Silicon, y cualquier servidor de inferencia que consuma `tokenizer.json` (vLLM, TGI, llama.cpp) siempre que el modelo asociado use este vocabulario.
- Latencia y throughput: no disponible para inferencia de tokenización; el autor solo publica telemetría de entrenamiento (23,01 s totales, 1.412,3 merges/s).

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Fertilidad albanés | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| shqip-tokenizer-32k | 32.768 | sq, en | 1,45-1,65 | Apache 2.0 | Hugging Face |
| shqip-tokenizer-16k | 16.384 | sq, en | 1,70 | Apache 2.0 | Hugging Face |
| shqip-tokenizer-48k | 49.152 | sq, en | 1,49 | Apache 2.0 | Hugging Face |
| shqip-tokenizer-64k | 65.536 | sq, en | 1,44 | Apache 2.0 | Hugging Face |
| Tokenizadores multilingües genéricos (p. ej. los de Llama-3 o GPT-4) | 100k+ | multilingüe | no disponible en la información proporcionada | varía | varía |

No se dispone en la información proporcionada de datos de fertilidad sobre albanés para tokenizadores genéricos de referencia, por lo que no es posible cuantificar la mejora frente a ellos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; solo convierte texto en IDs y viceversa.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; los valores de fertilidad en la tabla de la familia Shqip no coinciden exactamente con los del model-index (1,55 frente a 1,451-1,654 según la fuente held-out), lo que conviene tener en cuenta al citarlos.
- El soporte declarado es albanés estándar tosca e inglés; el rendimiento sobre dialectos (guego) u otras variedades no está documentado.
- La cobertura de matemáticas es limitada (fertilidad 1,85 en el conjunto de evaluación del autor); no es un tokenizador especializado en código o notación científica.
- Al ser un tokenizador nuevo, no es compatible con los pesos de ningún modelo preentrenado: usarlo requiere entrenar un modelo desde cero o reajustar embeddings, lo que invalida la comparación directa con modelos existentes.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es nula.
- La reproducibilidad del entrenamiento depende de MLX y Apple Silicon; no se documenta una ruta de entrenamiento equivalente en CUDA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ypsilon-lab/shqip-tokenizer-32k
- Variante 16k: https://huggingface.co/ypsilon-lab/shqip-tokenizer-16k
- Variante 48k: https://huggingface.co/ypsilon-lab/shqip-tokenizer-48k
- Variante 64k: https://huggingface.co/ypsilon-lab/shqip-tokenizer-64k
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia (20231101.sq): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
- Librería MLX (Apple): https://github.com/ml-explore/mlx
- Librería Hugging Face tokenizers: https://github.com/huggingface/tokenizers
