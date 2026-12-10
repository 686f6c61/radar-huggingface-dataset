# ypsilon-lab/shqip-tokenizer-16k

## Resumen

shqip-tokenizer-16k es un tokenizador Byte-Level BPE de vocabulario 16.384 entrenado desde cero por ypsilon-lab para el albanés (sq, albanés estándar tosco) con cobertura equilibrada de inglés educativo y matemáticas. No es un modelo de lenguaje, sino el componente de tokenización que se usaría como base para entrenar o adaptar LLMs compactos orientados al albanés. Forma parte de una familia de cuatro variantes (16k, 32k, 48k y 64k) que comparten corpus, normalizador y pipeline de entrenamiento.

El tokenizador está pensado para modelos pequeños y de borde (hasta unos 150M de parámetros), donde un vocabulario reducido libera parámetros de embedding y reduce el coste de inferencia. Su rasgo diferencial es la compresión en albanés: 1,58 tokens por palabra y 3,99 bytes por token sobre texto web albanés no visto, con una tasa de round-trip sin pérdidas del 100% gracias a la biyección completa del esquema byte-level.

La relevancia actual es práctica: el albanés está infrarrepresentado en los tokenizadores multilingües de referencia, y un vocabulario dedicado con normalización NFC y regex pre-tokenizador adaptado a clíticos albaneses reduce el número de tokens necesarios por documento, lo que se traduce directamente en menor coste de contexto y de cómputo para modelos entrenados sobre él.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Byte-Level BPE (tokenizador, no modelo neuronal) |
| Parámetros totales | no disponible (no es un modelo de parámetros) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantización | no aplica (tokenizador) |
| Idiomas soportados | albanés (sq) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizers (JSON de vocabulario y merges); runtime nativo MLX y compatible con Hugging Face `tokenizers` |
| Tamaño de vocabulario | 16.384 (256 bytes base + 16.112 merges + 16 tokens especiales) |
| Alineación de vocabulario | múltiplo de 128/256/1024 para matmuls de embedding eficientes en GPU |
| Normalización | Unicode NFC |
| Pre-tokenizador | regex Unicode estilo Llama-3/GPT-4 con manejo de clíticos albaneses (`t'i`, `s'ka`) y contracciones inglesas |
| Tokens especiales | `<|begin_of_text|>`, `<|end_of_text|>`, `<|pad|>`, `<|im_start|>`, `<|im_end|>`, `<|thought|>`, `<|/thought|>` y otros hasta 16 |
| Plantilla de chat | ChatML incluida en `tokenizer_config.json` |

## Arquitectura y entrenamiento

El tokenizador es un Byte-Level BPE puro entrenado desde cero en Python sobre kernels Metal personalizados de Apple Silicon mediante MLX (`mlx.core.fast.metal_kernel`). El vocabulario se compone de 256 bytes base, 16.112 merges aprendidos y 16 tokens especiales, totalizando 16.384 entradas alineadas a potencias de 2 para facilitar las operaciones de embedding en GPU.

El corpus efectivo es de 3,0 GB UTF-8 con una mezcla 70/10/15/5: FineWeb-2 `als_Latn` (2.100 MB, 781.823 documentos), Wikipedia `20231101.sq` (300 MB efectivos con upsample 1,51x, 104.754 documentos), FineWeb-Edu `sample-10BT` (450 MB, 93.303 documentos) y OpenWebMath (150 MB, 20.062 documentos). Se reservaron los primeros 100 documentos de cada fuente (400 en total) como held-out antes del entrenamiento. La pre-tokenización aplica normalización NFC y una regex Unicode que cubre letras, números en grupos de 1 a 3 y clíticos albaneses.

La innovación técnica destacable es el entrenamiento BPE en GPU con cuatro kernels Metal y una estrategia de merges por lotes: los primeros 512 merges son estrictamente secuenciales y a partir de ahí se aplica un batching disjunto sin conflictos (ratio >= 0,96, batch máximo de 64). El entrenamiento completo consumió 18,05 segundos en 992 super-pasos sobre una Apple M4 Pro con 48 GB de memoria unificada, con un throughput efectivo de 892,4 merges por segundo y una tabla hash de pares de 16.777.216 slots (128 MB). El resultado declara paridad exacta de IDs entre el runtime MLX nativo y Hugging Face `tokenizers`.

## Capacidades

- Tokenización byte-level sin tokens `<unk>`: cualquier secuencia de bytes es representable.
- Round-trip lossless del 100% en los 400 documentos held-out (decodificación exacta byte a byte).
- Compresión nativa de ortografía albanesa: 2.695 tokens aprendidos (16,73% del vocabulario) codifican directamente morfemas e inflexiones con `ë`/`ç`.
- Normalización Unicode NFC que garantiza formas canónicas de `ë`/`Ë`/`ç`/`Ç`.
- Cobertura bilingüe albanés-inglés con 1,65 tokens por palabra en texto educativo inglés.
- Soporte de matemáticas y LaTeX vía inclusión de OpenWebMath en el corpus (2,04 tokens por palabra en matemáticas).
- Plantilla ChatML integrada y tokens de chat/razonamiento listos para LLM.
- Compatibilidad con la librería `tokenizers` de Hugging Face y con runtime MLX nativo.
- No realiza generación de texto, razonamiento, código, visión ni tool calling por sí mismo: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de LLMs compactos en albanés: usar el vocabulario de 16.384 como capa de embedding de un modelo de hasta ~150M de parámetros, donde un vocabulario menor reduce el coste de la matriz de embedding y acelera la inferencia en dispositivos de borde.
- Modelos en Apple Silicon: el runtime MLX nativo y la paridad exacta de IDs permiten tokenizar en GPU dentro de pipelines de entrenamiento e inferencia sobre M-series sin cuello de botella en CPU.
- Reducción de coste de contexto: con 3,99 bytes por token en web albanesa, un mismo documento ocupa menos tokens que con tokenizadores multilingües genéricos, lo que amplía el contexto efectivo para un presupuesto fijo.
- Fine-tuning bilingüe albanés-inglés: la mezcla 70/10/15/5 con FineWeb-Edu y OpenWebMath permite adaptar modelos que deben manejar texto educativo y matemático además de albanés general.
- Pipelines de datos y preprocesado: tokenizar corpus albaneses a gran escala con round-trip exacto para tareas de filtrado, deduplicación o cálculo de perplejidad sin pérdida de información.
- Asistentes conversacionales en albanés: la plantilla ChatML y los tokens `<|im_start|>`/`<|im_end|>` permiten construir diálogos multi-turno directamente sobre el tokenizador al entrenar el modelo asociado.
- Evaluación comparativa de tokenizadores: servir como referencia de compresión para albanés frente a vocabularios multilingües de mayor tamaño.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 400 documentos held-out:

| Fuente held-out | Documentos | Bytes/token | Chars/token | Fertilidad (tok/palabra) | Round-trip exacto |
|---|---:|---:|---:|---:|---:|
| FineWeb-2 (`als_Latn`, web albanés) | 100 | 3,99 | 3,73 | 1,58 | 100,0% |
| Wikipedia (`20231101.sq`, albanés) | 100 | 3,73 | 3,52 | 1,81 | 100,0% |
| FineWeb-Edu (`sample-10BT`, inglés) | 100 | 3,73 | 3,71 | 1,65 | 100,0% |
| OpenWebMath (matemáticas/LaTeX) | 100 | no disponible en el extracto | no disponible | no disponible | no disponible |

Comparativa interna de la familia shqip (fertilidad albanesa, menor es mejor):

| Repositorio | Vocabulario | Fertilidad sq | Bytes/token sq | Fertilidad en | Fertilidad math | Escala recomendada |
|---|---:|---:|---:|---:|---:|---|
| shqip-tokenizer-16k | 16.384 | 1,70 | 3,85 | 1,65 | 2,04 | ≤150M parámetros |
| shqip-tokenizer-32k | 32.768 | 1,55 | 4,21 | 1,48 | 1,85 | 150M–1B parámetros |
| shqip-tokenizer-48k | 49.152 | 1,49 | 4,40 | 1,41 | 1,77 | 1B–7B parámetros |
| shqip-tokenizer-64k | 65.536 | 1,44 | 4,53 | 1,37 | 1,73 | 7B+ parámetros |

## Requisitos de hardware

- VRAM para inferencia: no aplica al tokenizador; el coste lo determina el modelo que lo utilice. El vocabulario de 16.384 entradas implica una matriz de embedding pequeña (por ejemplo, ~8,4M de parámetros en fp32 para dimensión 512, o ~16,8M en fp16 para dimensión 1024).
- GPU recomendadas: cualquiera; el entrenamiento del propio tokenizador se realizó en una Apple M4 Pro con 48 GB de memoria unificada.
- Cabe en cualquier GPU de consumo: el proceso de tokenización es ligero en memoria y CPU-friendly con la librería `tokenizers`.
- Opciones de despliegue: Hugging Face `tokenizers`, runtime MLX nativo en Apple Silicon; integrable en pipelines de vLLM, TGI o llama.cpp como componente de tokenización del modelo asociado.
- Latencia y throughput: el entrenamiento reporta 892,4 merges/segundo; no se publican cifras de latencia de tokenización en inferencia.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Fertilidad albanesa | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| shqip-tokenizer-16k | 16.384 | sq, en | 1,58–1,81 | Apache 2.0 | Hugging Face |
| shqip-tokenizer-32k | 32.768 | sq, en | 1,55 | Apache 2.0 | Hugging Face |
| shqip-tokenizer-48k | 49.152 | sq, en | 1,49 | Apache 2.0 | Hugging Face |
| shqip-tokenizer-64k | 65.536 | sq, en | 1,44 | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con tokenizadores multilingües de terceros (por ejemplo, los de Llama o GPT) sobre albanés; esos datos figuran como no disponibles.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo de lenguaje: no genera texto ni razona por sí mismo; debe combinarse con un modelo entrenado sobre este vocabulario.
- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); conviene reproducirlos antes de tomar decisiones de producción.
- La cobertura lingüística se limita a albanés e inglés; otros idiomas pueden sufrir una fertilidad alta y un uso ineficiente del contexto.
- El corpus está dominado por web albanés (70%), lo que puede introducir sesgos de dominio y de registro propios de FineWeb-2.
- El vocabulario de 16.384 es el más pequeño de la familia: ofrece peor compresión que las variantes 32k/48k/64k y está pensado para modelos pequeños, no para LLMs grandes.
- La licencia Apache 2.0 permite uso comercial, pero no cubre los datos de entrenamiento subyacentes ni exime de las obligaciones de atribución correspondientes.
- La paridad exacta de IDs entre MLX y Hugging Face está declarada por el autor; verificar en el entorno de producción concreto.
- No se publican datos de rendimiento del tokenizador en OpenWebMath en el extracto disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ypsilon-lab/shqip-tokenizer-16k
- Variante 32k: https://huggingface.co/ypsilon-lab/shqip-tokenizer-32k
- Variante 48k: https://huggingface.co/ypsilon-lab/shqip-tokenizer-48k
- Variante 64k: https://huggingface.co/ypsilon-lab/shqip-tokenizer-64k
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia (20231101.sq): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
- Librería MLX: https://github.com/ml-explore/mlx
- Librería tokenizers: https://github.com/huggingface/tokenizers
