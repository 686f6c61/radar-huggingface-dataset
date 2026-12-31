# NikitHamal/consica-v11

## Resumen

Consica v11 es un tokenizador de nivel de byte, sin pérdida y orientado al nepalí, desarrollado por NikitHamal (Consica Labs) y publicado en Hugging Face bajo el identificador `NikitHamal/consica-v11`. No se trata de un modelo de lenguaje con pesos, sino de un tokenizador en formato Unigram compatible con las librerías `tokenizers` y `transformers` de Hugging Face, diseñado para cubrir nepalí en devanagari, nepalí romanizado, inglés, varias lenguas regionales en devanagari (hindi, marathi, maithili, bhojpuri, awadhi, magahi, sánscrito y chhattisgarhi), código y matemáticas.

El problema que aborda es el bajo rendimiento de los tokenizadores genéricos (entrenados mayoritariamente en inglés y lenguas europeas) sobre texto devanagari: fragmentación excesiva de aksharas, tokens huérfanos iniciados por signos diacríticos y pérdida de información en la normalización. Consica v11 afirma evitar ambos problemas mediante una puntuación calibrada que hace que la decodificación Viterbi sobre una red de nivel de byte calcule exactamente la segmentación de mínimo número de tokens, y mediante una guarda de aksharas que impide que signos vocálicos combinantes, virama, nukta y ZWJ/ZWNJ aparezcan como primer carácter de un token.

Se publica en tres tamaños de vocabulario (32 768, 65 536 y 131 072 tokens, cada uno con 1 024 identificadores reservados para tokens especiales) y destaca por su idempotencia byte a byte con un 100 % de ida y vuelta sin pérdida, sin tokens desconocidos y sin normalizador que altere NFC o NFD. Es relevante ahora porque, aunque el autor no ha publicado pesos de modelo asociados, un tokenizador nativo con buen *fertility* en nepalí y en registros mixtos (code-mixing, JSON, fórmulas) es el prerrequisito para reducir longitud efectiva de contexto y coste de entrenamiento e inferencia en futuros modelos nepalíes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador subword de nivel de byte en formato Unigram (Hugging Face `tokenizers`), con decodificación Viterbi de mínimo número de tokens |
| Parametros totales | No aplica (no es un modelo con pesos neuronales; tamaño del repo 0.0 GB) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (los tokenizadores no tienen ventana de contexto; el contexto efectivo depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | ne (nepalí), en (inglés), hi (hindi), mr (marathi), mai (maithili), bho (bhojpuri), awa (awadhi), mag (magahi), sa (sánscrito), hne (chhattisgarhi) |
| Licencia | No disponible |
| Formato de pesos | Archivos del tokenizador de Hugging Face (`tokenizer.json`, `tokenizer_config.json`) organizados en subcarpetas `32k`, `64k` y `128k`; sin pesos GGUF ni safetensors |

## Arquitectura y entrenamiento

Consica v11 es un tokenizador de tipo Unigram sobre una red de nivel de byte. Cada byte del texto de entrada participa en la red, y las puntuaciones de los tokens están calibradas de modo que la decodificación Viterbi devuelva la segmentación de mínimo número de tokens (lo que el autor llama *Exact Minimum-Token Encoding*). Al operar sobre bytes, cualquier secuencia Unicode tiene respaldo garantizado, lo que se traduce en ausencia de tokens `<unk>` y en una tasa de ida y vuelta del 100 % declarada (3023/3023 casos de prueba adversariales y aleatorios).

La innovación principal declarada es la *guarda de aksharas en devanagari* (*Zero-Split Devanagari Akshara Guard*): el tokenizador no permite que un token comience por un signo vocálico combinante, virama, nukta ni ZWJ/ZWNJ. El autor reporta una tasa de tokens iniciados en marcas de 0.00000 en nepalí y que los 65/65 caracteres base nepalíes de uso cotidiano quedan representados como tokens individuales. Además, el tokenizador no incluye normalizador, de modo que las formas NFC y NFD se preservan literalmente.

El autor ha publicado tres vocabularios (32k, 64k y 128k, con 1 024 identificadores reservados para tokens especiales en cada uno) y evaluaciones en 19 suites con *bootstrap* emparejado (IC 95 %, 10 000 remuestreos) frente a otros tokenizadores como Ancoda y la familia Yak v1.0/v1.0-phrase/v2.0, además de GPT-4o en el tamaño de 128k. No se indica en la información disponible el corpus de entrenamiento exacto, el número de tokens vistos ni la composición del dataset.

## Capacidades

- Segmentación subword de nivel de byte sin pérdida (round-trip exacto, sin tokens `<unk>`).
- Cobertura específica de nepalí en devanagari y de nepalí romanizado (incluido *nepanglish* y registros code-mixed).
- Cobertura de nueve lenguas regionales en devanagari además del nepalí: hindi, marathi, maithili, bhojpuri, awadhi, magahi, sánscrito y chhattisgarhi.
- Buen comportamiento en código fuente, JSON y LaTeX (medido en las suites de estrés del autor, con *fertility* de 2.286 en 64k y 2.082 en 128k para el caso Code+JSON+LaTeX).
- Preservación de formas NFC/NFD sin normalización destructiva.
- Protección de aksharas: no generación de tokens iniciados por signos diacríticos combinantes.
- Compatible como *drop-in* con `transformers.AutoTokenizer` y con la librería `tokenizers`, con subcarpetas seleccionables (`32k`, `64k`, `128k`).
- Tamaños de vocabulario seleccionables según restricciones de modelo y memoria.
- No ofrece generación de texto, razonamiento, tool calling ni capacidades de agentes: es exclusivamente un tokenizador y esas capacidades dependen del modelo de lenguaje que se entrene o se combine con él.

## Casos de uso

- Entrenamiento de modelos de lenguaje nepalíes desde cero: el uso directo es como vocabulario y segmentador del corpus previo al entrenamiento. Su *fertility* medida en nepalí (FLORES `npi` de 1.1928 en 128k) reduce el número de tokens por frase, lo que disminuye el coste de cómputo en entrenamiento y el tamaño efectivo de la ventana.
- Tokenización de datos mixtos en registro *nepanglish*: en el corpus de estrés, la variante de 64k obtiene *fertility* de 1.661 en nepalí romanizado mezclado con inglés, y 1.521 en 128k, lo que facilita entrenar modelos capaces de alternar entre nepalí en devanagari, romanizaciones y préstamos ingleses sin fragmentaciones absurdas.
- Procesamiento de documentos legales en nepalí: con *fertility* de 1.123 (64k) y 1.007 (128k) en la suite de nepalí legal, es adecuado para pipelines de indexación, búsqueda y resumen de normativa o contratos, donde la conservación exacta del texto (sin normalización) evita pérdidas de marcas.
- Herramientas de IA para código con documentación en nepalí: el *fertility* de 2.286 (64k) y 2.082 (128k) en el caso Code+JSON+LaTeX indica que el tokenizador mantiene los payloads de código manejables, útil en asistentes de programación que atienden comentarios y prompts en nepalí.
- Normalización y tokenización para modelos multilingües del sur de Asia: el vocabulario compartido cubre hindi, marathi, maithili, bhojpuri, awadhi, magahi, sánscrito y chhatgarhi; válido como base para modelos regionales con un único tokenizador y sin colapsos de vocabulario.
- Análisis financiero y extracción de fechas en nepalí: con *fertility* de 2.144 (64k) y 1.973 (128k) en la suite Finance/Dates, se puede emplear para tokenizar formularios, extractos y noticias económicas antes de pasarlas a un modelo de extracción de información.
- Robustez ante ruido de OCR o transcripción: *fertility* de 1.415 (64k) y 1.291 (128k) cruzando un 10 % de caracteres corruptos en nepalí, útil para pipelines de digitalización de prensa o documentos escaneados.

## Benchmarks y rendimiento

Los datos siguientes son los publicados por el autor en la model card (bootstrap emparejado, IC 95 %, 10 000 remuestreos, 19 suites de evaluación). La métrica principal es *fertility* (menor es mejor).

| Tamaño | Build | FLORES `npi` | FLORES `eng` | Media Deva-7 | Code | Math | vs Ancoda (mismo tamaño) | vs Yak v1.0/v1.0-phrase/v2.0 | Mark-Initial (`npi`) |
|---|---|---|---|---|---|---|---|---|---|
| 32k | `consica-v11-32k` | 1.5393 | 1.3499 | 1.5411 | 3.0570 | 1.7046 | 19/0/0 | 19/0/0 (v1.0) | 0.00000 |
| 64k | `consica-v11-64k` | 1.3138 | 1.2405 | 1.4124 | 2.8238 | 1.5808 | 19/0/0 (incluye `ancoda-ne-64k`) | 19/0/0 (las tres) | 0.00000 |
| 128k | `consica-v11-128k` | 1.1928 | 1.0938 | 1.2732 | 2.5330 | 1.4121 | 19/0/0 | 19/0/0 (las tres) y 19/0/0 frente a GPT-4o | 0.00000 |

La notación «19/0/0» significa que el tokenizador gana en las 19 suites evaluadas, sin empates ni derrotas, según los intervalos reportados por el autor.

Suite de estrés en mundo real (*fertility*, menor es mejor):

| Build | Nepanglish | Legal nepali | Conjuntos con ZWJ | Code+JSON+LaTeX | Finance/Dates | 10 % nepalí ruidoso | Round-Trip |
|---|---|---|---|---|---|---|---|
| `consica-v11-64k` | 1.661 | 1.123 | 2.156 | 2.286 | 2.144 | 1.415 | 64/64 |
| `consica-v11-128k` | 1.521 | 1.007 | 1.862 | 2.082 | 1.973 | 1.291 | 64/64 |

## Requisitos de hardware

- VRAM: no aplica, el tokenizador no ejecuta operaciones en GPU; se ejecuta en CPU con decodificación Viterbi por secuencia.
- GPU: no se requiere ninguna. No hay cifras publicadas de latencia ni de rendimiento.
- Memoria RAM: dependiente del tamaño del vocabulario y de las estructuras de la librería `tokenizers`; el repositorio en disco es de 0.0 GB según Hugging Face, por lo que la huella de almacenamiento es mínima.
- Opciones de despliegue: `transformers.AutoTokenizer` y `tokenizers` de Hugging Face en Python; se puede integrar en cualquier servidor de inferencia que cargue el tokenizador del modelo correspondiente (vLLM, TGI, etc.) siempre que se use junto a unos pesos de lenguaje; no se distribuye en formatos GGUF ni Ollama.
- Cabe en cualquier máquina, incluidos portátiles sin GPU y dispositivos de borde, porque el cuello de botella no es la memoria sino el ciclo de CPU destinado a la decodificación de cada secuencia.

## Comparativa con modelos similares

| Tokenizador | Tamaños de vocabulario | Soporte de nepalí / devanagari | Métrica de referencia (FLORES `npi`, menor mejor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Consica v11 (`NikitHamal/consica-v11`) | 32k, 64k, 128k | Npalí devanagari y romanizado; 9 idiomas regionales | 1.5393 (32k) / 1.3138 (64k) / 1.1928 (128k) | No disponible | Hugging Face, formato `tokenizers` |
| Ancoda (referencia citada en la model card) | Incluye `ancoda-ne-64k` | No disponible en detalle | El autor reporta 19/0/0 a favor de Consica v11 en 64k | No disponible | No disponible |
| Yak v1.0 / v1.0-phrase / v2.0 (referencia citada) | No disponible | No disponible | El autor reporta 19/0/0 a favor de Consica v11 en 64k y 128k | No disponible | No disponible |
| GPT-4o (tokenizador, referencia citada) | No disponible | Genérico multilingüe | El autor reporta 19/0/0 a favor de Consica v11 128k | Propietaria | Servicio de OpenAI |

Nota: los datos de Ancoda, Yak y GPT-4o no se han verificado de forma independiente y proceden de la model card del propio autor. La licencia y el acceso a los tokenizadores de referencia figuran como no disponibles.

## Limitaciones y advertencias

- Tamaño del repositorio de 0.0 GB: no se publican pesos de modelo; el artefacto útil es el tokenizador, no un modelo de lenguaje. Cualquier expectativa de generación de texto supone entrenar o conectar un modelo adicional.
- Licencia no disponible: no consta el tipo de licencia (MIT, Apache-2.0, otras). Para uso comercial o distribución en producción debe aclararse con el autor antes de integrarlo en un producto.
- Descargas y likes en cero en el momento de la ficha: no existe validación externa ni comunidad reportada; las métricas de benchmarks son autoinformadas y no replicadas por terceros.
- Riesgo de sesgo del vocabulario hacia las variedades y registros presentes en el corpus de entrenamiento (no publicado): el devanagari de nepalí y las lenguas indo-arias del norte de la India son el foco, y las variantes dialectales o el nepalí en registros orales/coloquiales pueden quedar peor cubiertos de lo que indica el promedio.
- Las cifras de *fertility* se presentan con decimales de precisión poco habituales en la literatura de tokenizadores, y el número reducido de chars para los conjuntos ZWJ y code/LaTeX (64 muestras) limita la generalización de esas estimaciones.
- Aunque el autor afirma 100 % de *round-trip* sin pérdida, esta propiedad es del tokenizador y no garantiza que un modelo entrenado con él no normalice o recorte el texto aguas abajo.
- No hay soporte ni documentación publicados en castellano; la única documentación disponible es la model card en inglés.
- Al ser un tokenizador custom, los ratios de compresión y las ventanas de contexto efectivas deben recalcularse caso por caso; no son comparables con los tokens de tokenizadores más extendidos (tiktoken, Llama, SentencePiece).

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/consica-v11
- Repositorio de la librería `tokenizers`: https://github.com/huggingface/tokenizers
- Repositorio de `transformers`: https://github.com/huggingface/transformers
- Model card del propio modelo (documentación principal): https://huggingface.co/NikitHamal/consica-v11/raw/main/README.md

No se han encontrado en la búsqueda web otros enlaces a papers, blogs, demos ni repositorios asociados a Consica v11.
