# PiotrSty/HIP-kazakh-unigram-64k

## Resumen

HIP-kazakh-unigram-64k es un tokenizador de tipo Unigram (estilo SentencePiece) para kazajo (kk, alfabeto cirílico) con un vocabulario de 64 000 unidades léxicas, desarrollado por PiotrSty dentro de la familia HIP Kazakh. No es un modelo de lenguaje generativo: se trata de un componente de preprocesamiento que convierte texto kazajo en secuencias de identificadores y viceversa, con el objetivo de reducir el número de tokens por palabra (fertilidad) y de alinear mejor los segmentos con la morfología aglutinante del kazajo.

Su relevancia inmediata es práctica: los tokenizadores genéricos multilingües, como o200k de GPT-4o, fragmentan el kazajo en exceso (fertilidad de 2,5989 frente a 1,6318 de este tokenizador en el benchmark público de fertilidad kazaja), lo que encarece el entrenamiento y la inferencia y degrada la representación de sufijos. Este tokenizador se ha entrenado sobre una muestra de 350 millones de caracteres de texto kazajo con licencias abiertas (200 millones de texto general y 150 millones de texto jurídico).

Con 64 000 entradas, es la variante de mayor tamaño de la línea Unigram "quality-focused" de la familia HIP Kazakh, complementaria a HIP-kazakh-unigram-32k, y logra la mejor puntuación medida en alineamiento morfológico kazajo (recall 0,823 y precisión 0,741 en MorphScore v2) entre los tokenizadores comparados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (estilo SentencePiece) con normalización NFKC y pre-tokenización Metaspace (`▁`) |
| Parámetros totales | No aplica (no es una red neuronal; contiene pesos de probabilidad Unigram) |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible (no aplica a un tokenizador) |
| Tipos de cuantización | No disponible (no aplica) |
| Idiomas soportados | Kazajo (kk, cirílico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (formato de la librería `tokenizers`) |
| Tamaño de vocabulario | 64 000 tokens |
| Token de fuera de vocabulario | `<unk>` |
| Datos de entrenamiento | 350 M de caracteres de `PiotrSty/kazakh-open-corpus` (≈200 M texto general + ≈150 M texto jurídico) |
| Fecha de publicación | 2027-01-01 |

## Arquitectura y entrenamiento

El tokenizador emplea un modelo de lenguaje Unigram: aprende una distribución de probabilidad sobre piezas de subpalabra y segmenta cada texto eligiendo la secuencia de segmentos de máxima verosimilitud, con vocabulario derivado de las 64 000 unidades más probables. Aplica normalización NFKC antes de la tokenización y usa Metaspace como esquema de pre-tokenización, de modo que los límites de palabra se representan explícitamente con el prefijo `▁`. La decodificación invierte ambos pasos y permite reconstruir la cadena original salvo por las plegaduras propias de NFKC.

El entrenamiento se realizó sobre una muestra fija de 350 millones de caracteres del corpus abierto `PiotrSty/kazakh-open-corpus` (licencias por registro), compuesta por unos 200 millones de caracteres de texto general y unos 150 millones de texto jurídico. Es exactamente la misma muestra utilizada para la variante de 32 000 tokens, lo que permite comparar de forma aislada el efecto del tamaño de vocabulario. No se documenta ningún innovación algorítmica adicional (no hay decodificación especulativa, ni atención lineal, ni etapas de RLHF; no aplican a un tokenizador).

## Capacidades

- Codificación y decodificación de texto en kazajo cirílico mediante la librería `tokenizers`.
- Segmentación en subpalabras con vocabulario de 64 000 entradas y token `<unk>` para entradas desconocidas.
- Normalización NFKC previa a la tokenización, con pre-tokenización Metaspace (`▁`) para marcar fronteras de palabra.
- Alta fidelidad morfológica en kazajo: recall de 0,823 y precisión de 0,741 en MorphScore v2 (n = 2 444, UD Kazakh-KTB), las mejores cifras medidas entre los tokenizadores comparados.
- Baja fertilidad en texto kazajo retenido: 1,6318 tokens/palabra en el benchmark público y 1,3526 en el conjunto de validación propio.
- No ofrece generación de texto, razonamiento, visión, tool calling ni capacidades de agente: es exclusivamente un componente de tokenización.
- Cobertura limitada al kazajo; no está validado para otros idiomas túrquicos ni para transliteraciones latinas.

## Casos de uso

- **Entrenamiento de modelos de lenguaje específicos para kazajo**: usar este tokenizador como capa de entrada de un LLM o de un modelo de embeddings kazajo. Su fertilidad de 1,6318 frente a 2,5989 de o200k (GPT-4o) implica aproximadamente un 37 % menos de tokens por palabra en el mismo texto, lo que reduce el coste de entrenamiento y el tamaño de las secuencias a longitud de contexto igual.
- **Ajuste fino de modelos existentes sobre corpus jurídicos kazajos**: el vocabulario se entrenó con un 43 % de texto jurídico (150 de 350 millones de caracteres), por lo que los términos y fórmulas recurrentes de normativa se compactan en pocos tokens y el modelo necesita menos ejemplos para cubrir el dominio.
- **Sistemas de búsqueda y recuperación documental en kazajo**: alineación morfológica alta (recall 0,823) permite construir índices invertidos o representaciones dispersas que conservan los sufijos aglutinantes como unidades reconocibles, mejorando la coincidencia entre consultas flexionadas y documentos.
- **Análisis morfológico y etiquetado lingüístico**: el tokenizador sirve como paso previo a analizadores morfológicos o a tareas de etiquetado de casos y sufijos, ya que su precisión morfológica de 0,741 supera a la de tokenizadores BPE estándar (0,319–0,404 en los comparados).
- **Preprocesamiento de datasets kazajos en pipelines de datos**: sustituir el tokenizador por defecto de un corpus kazajo por este reduce la longitud media de tokenización (0,203 tokens/carácter) y, por tanto, el almacenamiento y el tiempo de procesamiento en tareas de filtrado por perplejidad o deduplicación.
- **Evaluación comparativa de tokenizadores**: dado que el autor publica métricas reproducibles (fertilidad en dos conjuntos retenidos y MorphScore v2 con configuración explícita), el tokenizador es un elemento de referencia para validar nuevos tokenizadores kazajos o para justificar elecciones de vocabulario en proyectos multilingües.

## Benchmarks y rendimiento

Fertilidad en conjuntos retenidos (tokens / palabra separada por espacios; menor es mejor). Conjunto del benchmark: `Abzalbek89/corpus_clean` validación (15 177 documentos, 23,3 M caracteres, 2,97 M palabras). Conjunto propio: validación de `kazakh-open-corpus` (6 791 documentos, 13,2 M caracteres, 1,75 M palabras).

| Tokenizador | Vocabulario | Fertilidad (benchmark) | Fertilidad (validación propia) |
|---|---:|---:|---:|
| HIP-kazakh-128k (BPE) | 128 000 | 1,2845 | 1,0812 |
| HIP-kazakh-64k-v2 (BPE) | 64 000 | 1,4462 | 1,2194 |
| **HIP-kazakh-unigram-64k** | 64 000 | 1,6318 | 1,3526 |
| kk-bpe-32k (Abzalbek89) | 32 000 | 1,6844 | 1,5992 |
| kk-sp-bpe-32k | 32 000 | 1,7657 | 1,6279 |
| kk-sp-unigram-32k | 32 000 | 1,7725 | 1,6299 |
| HIP-kazakh-unigram-32k | 32 000 | 1,7897 | 1,4424 |
| kk-hf-unigram-32k | 32 000 | 2,0315 | 2,0365 |
| o200k (GPT-4o) | 200 019 | 2,5989 | 2,5278 |

Frente a la variante de 32 000 del mismo modelo, la de 64 000 mejora la fertilidad un 8,8 % en el benchmark (1,7897 → 1,6318) y un 6,2 % en la validación propia (1,4424 → 1,3526).

MorphScore v2 en kazajo (n = 2 444, datos UD Kazakh-KTB de `catherinearnett/morphscore`, configuración `freq_scale=True`, `exclude_single_tok=False`):

| Tokenizador | Recall ↑ | Precisión ↑ | Tokens/carácter medio |
|---|---:|---:|---:|
| **HIP-kazakh-unigram-64k** | 0,823 | 0,741 | 0,203 |
| HIP-kazakh-unigram-32k | 0,807 | 0,679 | 0,229 |
| Qwen3 (151k) | 0,683 | 0,159 | 0,668 |
| HIP-kazakh-morphbpe-32k | 0,617 | 0,319 | 0,319 |
| o200k (GPT-4o) | 0,610 | 0,239 | 0,428 |
| HIP-kazakh-64k (BPE) | 0,598 | 0,319 | 0,328 |
| HIP-kazakh-128k (BPE) | 0,592 | 0,404 | 0,283 |
| control vanilla BPE 32k | 0,582 | 0,325 | 0,315 |
| HIP-kazakh-64k-v2 (BPE) | 0,578 | 0,347 | 0,306 |

## Requisitos de hardware

- Inferencia en CPU: el tokenizador es un componente determinista y ligero; puede ejecutarse en una máquina de portátil sin GPU. El tamaño de `tokenizer.json` no se indica en la información disponible, pero los vocabularios de 64 000 entradas Unigram suelen quedar en el rango de pocos megabytes.
- VRAM: no aplica; no requiere GPU. En caso de usar GPU para el preprocesamiento en lote, el consumo viene determinado por el framework marco y no por el tokenizador.
- GPU recomendadas: no aplica (no se requiere ninguna; la ejecución en CPU es el escenario habitual).
- Cabe en cualquier GPU consumer porque no necesita GPU en absoluto.
- Opciones de despliegue: carga directa con `tokenizer.json` mediante la librería `tokenizers` (por ejemplo, `Tokenizer.from_file(...)`), e integración en marcos que acepten vocabularios SentencePiece o Unigram. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI específicos para este tokenizador.
- Latencia y throughput: no disponibles en la información proporcionada. La relación tokens/carácter de 0,203 da una idea indirecta de la compresión, no de la velocidad.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Fertilidad (benchmark) | Recall MorphScore | Precisión MorphScore | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| **HIP-kazakh-unigram-64k** | 64 000 | 1,6318 | 0,823 | 0,741 | Apache 2.0 | Hugging Face (PiotrSty) |
| HIP-kazakh-128k (BPE) | 128 000 | 1,2845 | 0,592 | 0,404 | Apache 2.0 (según la familia; no verificado en la información) | Hugging Face (PiotrSty) |
| HIP-kazakh-64k-v2 (BPE) | 64 000 | 1,4462 | 0,578 | 0,347 | Apache 2.0 (según la familia; no verificado) | Hugging Face (PiotrSty) |
| kk-bpe-32k (Abzalbek89) | 32 000 | 1,6844 | No disponible | No disponible | No disponible | Hugging Face |
| o200k (GPT-4o) | 200 019 | 2,5989 | 0,610 | 0,239 | No abierta (propietaria de OpenAI) | No disponible como tokenizador abierto aparte |
| Qwen3 tokenizador | 151 000 | No disponible | 0,683 | 0,159 | No disponible en la información | Repositorio de Qwen |

El compromiso es claro: las variantes BPE de la misma familia obtienen mejor fertilidad (1,2845–1,4462 frente a 1,6318), mientras que la variante Unigram de 64 000 gana en alineamiento morfológico (0,823/0,741 frente a 0,592–0,598/0,319–0,404). Frente a o200k y a Qwen3, el tokenizador kazajo reduce la fertilidad entre un 37 % y un 56 % y multiplica la precisión morfológica.

## Limitaciones y advertencias

- La normalización NFKC no es estrictamente sin pérdida para caracteres de compatibilidad; el ejemplo que cita el autor es `№` → `No`. Esto puede alterar la decodificación exacta de cadenas con símbolos tipográficos.
- Solo cubre kazajo cirílico; no está evaluado para otros idiomas túrquicos, para kazajo en alfabeto latino ni para texto mezclado con ruso o inglés de forma intensiva.
- La fertilidad es peor que la de las variantes BPE de la propia familia con el mismo tamaño (1,6318 frente a 1,4462 de HIP-kazakh-64k-v2), de modo que la elección entre ambas depende de si prioriza compresión o alineación morfológica.
- El vocabulario está entrenado sobre una muestra de 350 millones de caracteres con un 43 % de texto jurídico; dominios muy alejados (oral coloquial, redes sociales, jerga técnica) pueden presentar más fragmentación de la medida en los conjuntos retenidos.
- Es un tokenizador, no un modelo generativo: no produce texto, no razona y no puede usarse como sustituto de un LLM.
- Aunque la licencia declarada es Apache 2.0, el autor indica que los datos de entrenamiento conservan sus propias licencias abiertas atribuidas en `NOTICE`; conviene revisar ese archivo antes de redistribuir derivados.
- Los resultados de MorphScore dependen de la configuración exacta (`freq_scale=True`, `exclude_single_tok=False`) y del conjunto UD Kazakh-KTB; no son directamente comparables con métricas obtenidas con otra configuración.
- No se dispone de información sobre sesgos, alucinación o latencia, por tratarse de un componente de tokenización y no de un sistema generativo.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-kazakh-unigram-64k
- Dataset de entrenamiento: https://huggingface.co/datasets/PiotrSty/kazakh-open-corpus
- Benchmark de fertilidad kazaja: https://huggingface.co/Abzalbek89/corpus_clean
- MorphScore: https://huggingface.co/datasets/catherinearnett/morphscore
- Fabryka AI (agradecimientos): https://fabryka.ai/
