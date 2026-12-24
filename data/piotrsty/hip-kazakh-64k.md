# PiotrSty/HIP-kazakh-64k

## Resumen

HIP-kazakh-64k es un tokenizador de tipo byte-level BPE desarrollado por PiotrSty, orientado al idioma kazajo en alfabeto cirílico (código de idioma `kk`) con cobertura secundaria de inglés. No es un modelo de lenguaje, sino una pieza de infraestructura que convierte texto en secuencias de enteros para su uso como componente de entrada/salida en arquitecturas neuronales. Su vocabulario consta de 64.000 tokens, sin tokens adicionales, y mantiene un mapeo sin pérdidas sobre los 256 bytes del alfabeto ByteLevel completo.

El tokenizador está diseñado para reducir la fertilidad (tokens por palabra separada por espacios) en kazajo, lo que se traduce directamente en contextos efectivos más largos y menor coste computacional en modelos que lo adopten. En el corpus de evaluación retenido `test` de Kazakh Open Corpus (6.853 documentos, 24,99 MB, 1,88 M palabras), reporta una fertilidad de 1,6352 frente a 1,7224 del baseline previo `kk-bpe-32k` y 2,5621 de `o200k_base` (GPT-4o/5). Publicado el 16 de diciembre de 2026, el repositorio se distribuye bajo licencia Apache-2.0 con scripts de benchmark reproducibles incluidos.

Aunque no tiene descargas ni "likes" registrados en el momento de redactar esta ficha, su relevancia radica en ser una alternativa medible y verificada para equipos que entrenan o implantan modelos en kazajo, idioma con menor representación en tokenizadores comerciales multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE (ByteLevel, `use_regex=False`) |
| Parametros totales | No aplica (tokenizador, no modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | kazajo (`kk`, cirílico) e inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (formato de Hugging Face `tokenizers`); `tokenizer_config.json` como metadatos |
| Tamano de vocabulario | 64.000 tokens |
| Tokens adicionales | 0 |
| Alfabeto ByteLevel | 256 símbolos completos, 0 símbolos ausentes |
| SHA-256 de `tokenizer.json` | `cf61d6e37a1ff82676be4aaef3971bc4a8e9df96115c7cc267c28e349778bf57` |

## Arquitectura y entrenamiento

Se trata de un tokenizador Byte-level BPE construido con la librería `tokenizers` de Hugging Face. El alfabeto inicial se define con `ByteLevel.alphabet()`, lo que garantiza cobertura de los 256 valores de byte posibles y, en consecuencia, una codificación y decodificación sin pérdidas para cualquier cadena UTF-8 válida. El pre-tokenizador emplea `use_regex=False`, una elección que evita la segmentación por expresiones regulares y concentra la división en el propio algoritmo BPE.

La model card no especifica el número de tokens de entrenamiento del vocabulario, la composición exacta del corpus de entrenamiento ni si hubo etapas de optimización posteriores. Sí documenta que el cálculo de las métricas se realiza sobre tres conjuntos: el split `test` retenido de Kazakh Open Corpus (`PiotrSty/kazakh-open-corpus@c5f7b8f8`), la partición de validación de `Abzalbek89/corpus_clean@ef295ff9` (15.177 documentos, 42,14 MB, 2,97 M palabras) y WikiText-103 raw test (2.891 líneas no vacías) como prueba de contexto en inglés. Los resultados se acompañan de intervalos de confianza bootstrap del 95 % con 1.000 remuestreos y semilla fija, y de ratios pareados por documento.

Destacan dos garantías verificables: la ausencia de documentos con pérdida en ambos corpus de evaluación (0 documentos lossy) y la validación en 8 casos límite, entre ellos bytes NUL y de control, el alfabeto cirílico kazajo, emoji con ZWJ y banderas, puntos de código U+07FF, U+40000 y U+100000, espacios iniciales y finales y saltos de línea.

## Capacidades

- Tokenización byte-level BPE sin pérdidas sobre cualquier cadena UTF-8.
- Vocabulario de 64.000 tokens orientado a kazajo en cirílico.
- Cobertura efectiva del inglés: fertilidad de 1,0911 en WikiText-103 raw test, inferior a la de `kk-bpe-32k` (2,2888) y ligeramente inferior a `o200k_base` (1,1901).
- Ratio de compresión superior en kazajo: 8,126 bytes por token en el test de Kazakh Open Corpus, frente a 7,715 de `kk-bpe-32k` y 5,186 de `o200k_base`.
- Reducción del número de tokens frente a `o200k_base`: −36,2 % en el test de Kazakh Open Corpus y −34,6 % en la validación de `corpus_clean`.
- Verificación de ida y vuelta (`encode`/`decode`) sin tokens especiales añadidos.
- Integración directa con `tokenizers` (`Tokenizer.from_file`), sin dependencias de modelos preentrenados.
- Compatibilidad con cualquier pipeline que consuma `tokenizer.json`, incluidos formatos de Hugging Face Transformers.
- No soporta tool calling, agentes, razonamiento multimodal ni capacidades de generación: es exclusivamente un componente de tokenización.

## Casos de uso

- Entrenamiento o ajuste fino de modelos de lenguaje en kazajo: sustituir el tokenizador multilingüe de un modelo base por HIP-kazakh-64k reduce entre un 5 % y un 36 % los tokens necesarios para el mismo texto, lo que alarga las secuencias efectivas dado un límite de contexto fijo y reduce el coste de entrenamiento por paso.
- Ajuste de contexto efectivo en inferencia con ventanas limitadas: en tareas de comprensión de documentos kazajos, la fertilidad de 1,6352 (frente a 2,5621 de `o200k_base`) permite introducir aproximadamente un 36 % más de texto en un mismo presupuesto de tokens.
- Preparación de corpus para entrenamiento de modelos pequeños en kazajo: al ser byte-level y sin pérdidas, procesa sin errores caracteres raros, dialectalismos, transliteraciones y símbolos mixtos, algo habitual en corpus web kazajos.
- Construcción de pipelines de preprocesado y estadísticas lingüísticas: el script `benchmark.py` sirve como base para medir fertilidad y tasas de compresión sobre corpus propios antes de fijar una arquitectura de modelo.
- Evaluación comparativa de tokenizadores: los intervalos bootstrap y ratios pareados por documento permiten reproducir comparaciones estadísticamente defendibles frente a alternativas comerciales como `o200k_base`.
- Sistemas bilingües kazajo-inglés de recuperación o indexación: la compresión razonable en inglés (4,893 bytes por token) hace viable mantener un único tokenizador en despliegues con contenido mixto.
- Investigación sobre representación de lenguas de bajos recursos: el par de resultados (mejora sobre el baseline previo en el test retenido y empate cercano, +1,24 % de tokens, en la validación histórica) constituye un caso documentado de cómo se comporta un tokenizador entrenado con más vocabulario al cambiar el dominio de evaluación.

## Benchmarks y rendimiento

Los datos siguientes están tomados directamente de la model card y son reproducibles mediante `benchmark.py`.

### Kazakh Open Corpus, split `test` retenido (6.853 documentos, 24,99 MB, 1,88 M palabras)

| Tokenizador | Fertilidad | Tokens / 1k bytes | Bytes / token | Documentos lossy |
|---|---:|---:|---:|---:|
| **HIP-kazakh-64k** | **1,6352** | **123,06** | **8,126** | 0 |
| kk-bpe-32k (mejor previo) | 1,7224 | 129,63 | 7,715 | 0 |
| o200k_base (GPT-4o/5) | 2,5621 | 192,81 | 5,186 | 0 |

Ratios de tokens pareados sobre los mismos documentos: HIP-kazakh-64k usa un −5,1 % de tokens frente a `kk-bpe-32k` (0,9493; IC 95 % 0,9370–0,9616) y un −36,2 % frente a `o200k_base` (0,6382; IC 95 % 0,6267–0,6513).

### Validación de `Abzalbek89/corpus_clean` (15.177 documentos, 42,14 MB, 2,97 M palabras)

| Tokenizador | Fertilidad | Tokens / 1k bytes | Bytes / token | Documentos lossy |
|---|---:|---:|---:|---:|
| HIP-kazakh-64k | 1,7001 | 119,67 | 8,357 | 0 |
| **kk-bpe-32k (mejor previo)** | **1,6793** | **118,20** | **8,460** | 0 |
| o200k_base (GPT-4o/5) | 2,5986 | 182,91 | 5,467 | 0 |

En este conjunto, HIP-kazakh-64k queda a +1,24 % de tokens de `kk-bpe-32k` y ahorra un −34,6 % frente a `o200k_base`. La model card indica que los valores publicados del baseline (1,6793 para `kk-bpe-32k` y 2,5986 para `o200k_base`) se reproducen exactamente.

### Contexto en inglés: WikiText-103 raw test (2.891 líneas no vacías)

| Tokenizador | Fertilidad en inglés | Tokens / 1k bytes | Bytes / token |
|---|---:|---:|---:|
| HIP-kazakh-64k | 1,0911 | 204,38 | 4,893 |
| kk-bpe-32k | 2,2888 | 428,76 | 2,332 |
| o200k_base | 1,1901 | 222,94 | 4,486 |

No hay benchmarks de tareas (MMLU, HumanEval, GSM8K) porque el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no aplica; un tokenizador no requiere memoria de GPU. El fichero `tokenizer.json` con 64.000 entradas ocupa del orden de megabytes y puede cargarse en CPU.
- GPU recomendadas: no aplica. La codificación y decodificación son operaciones de CPU y suelen paralelizarse con `tokenizers` en Rust.
- Cabe en cualquier entorno consumer: portátiles, CPUs de servidor, Raspberry Pi y entornos serverless.
- Despliegue: carga directa con `tokenizers.Tokenizer.from_file("tokenizer.json")` y, si se integra en un pipeline de Hugging Face Transformers, mediante `AutoTokenizer`. No necesita vLLM, llama.cpp ni TGI para funcionar, aunque puede sustituir al tokenizador por defecto en cualquiera de esos motores.
- Latencia y throughput: no se publican medidas en la model card. La latencia dependerá del motor y del tamaño del lote, como ocurre con cualquier tokenizador byte-level BPE.

## Comparativa con modelos similares

| Criterio | HIP-kazakh-64k | kk-bpe-32k (`Abzalbek89`) | o200k_base (GPT-4o/5) |
|---|---|---|---|
| Tipo | Byte-level BPE | BPE para kazajo | BPE multilingüe comercial |
| Vocabulario | 64.000 | 32.000 | No disponible en la model card |
| Fertilidad en kazajo (test) | 1,6352 | 1,7224 | 2,5621 |
| Tokens / 1k bytes (kazajo) | 123,06 | 129,63 | 192,81 |
| Bytes / token (kazajo) | 8,126 | 7,715 | 5,186 |
| Fertilidad en inglés (WikiText-103) | 1,0911 | 2,2888 | 1,1901 |
| Lossless sobre UTF-8 | Sí (0 documentos lossy) | Sí (0 documentos lossy) | Sí (0 documentos lossy) |
| Licencia | Apache-2.0 | No disponible en la comparativa | Comercial, no redistribuible libremente |
| Reproducibilidad del benchmark | Incluye `benchmark.py` y hashes | Usado como baseline | Usado como baseline |

Resumen: HIP-kazakh-64k gana en el test retenido de Kazakh Open Corpus, empata en la práctica en la validación de `corpus_clean` (con un +1,24 % de tokens) y mejora de forma clara a `kk-bpe-32k` en inglés, al tiempo que mantiene la licencia permisiva frente a un tokenizador comercial.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, razona ni responde preguntas. Evaluar la calidad lingüística final requiere un modelo que lo utilice como vocabulario.
- La ventaja sobre `kk-bpe-32k` depende del dominio: en el split `test` retenido de Kazakh Open Corpus reduce un 5,1 % de tokens, pero en la validación de `corpus_clean` supone un +1,24 % de tokens, por lo que la elección debe validarse sobre el corpus objetivo.
- No se documenta el corpus de entrenamiento del vocabulario ni su composición, lo que limita el análisis de sesgos de cobertura hacia registros dialectales, jerga o préstamos recientes.
- Cobertura declarada únicamente de kazajo e inglés; el comportamiento en otros idiomas cirílicos, turkicos o latinos no está medido en la model card.
- El modelo no aplica tokens especiales por defecto (`added tokens: 0`); los proyectos que necesiten tokens de inicio, fin, sistema o herramientas deberán añadirlos y reentrenar o ajustar el modelo correspondiente.
- La licencia Apache-2.0 permite uso comercial, modificación y redistribución con atribución y sin garantías; no contiene restricciones específicas de uso.
- Las métricas publicadas se limitan a fertilidad, tokens por 1k bytes, bytes por token y tasa de documentos lossy; no hay evaluación de tareas downstream.
- El repositorio no tiene todavía historial de uso (0 descargas, 0 "likes") en el momento de redactar la ficha, por lo que el mantenimiento a medio plazo no está contrastado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PiotrSty/HIP-kazakh-64k
- Fichero `tokenizer.json` (dentro del repositorio): https://huggingface.co/PiotrSty/HIP-kazakh-64k/blob/main/tokenizer.json
- Informe de benchmark: https://huggingface.co/PiotrSty/HIP-kazakh-64k/blob/main/benchmark_report.md
- Resultados en JSON: https://huggingface.co/PiotrSty/HIP-kazakh-64k/blob/main/benchmark_results.json
- Script de reproducción: https://huggingface.co/PiotrSty/HIP-kazakh-64k/blob/main/benchmark.py
- Licencia: https://huggingface.co/PiotrSty/HIP-kazakh-64k/blob/main/LICENSE
- Corpus de evaluación principal: https://huggingface.co/datasets/PiotrSty/kazakh-open-corpus
- Corpus de validación histórico: https://huggingface.co/datasets/Abzalbek89/corpus_clean
- Tokenizador baseline previo: https://huggingface.co/Abzalbek89/kk-tokenizer-bpe-32k
- Corpus de referencia en inglés: https://huggingface.co/datasets/Salesforce/wikitext
