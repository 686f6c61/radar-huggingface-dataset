# PiotrSty/HIP-kazakh-unigram-32k

## Resumen

HIP-kazakh-unigram-32k es un tokenizador Unigram (estilo SentencePiece) para kazajo (código de idioma `kk`, alfabeto cirílico) con un vocabulario de 32.000 tokens, desarrollado por PiotrSty (firmado como Piotr Styla). No es un modelo de lenguaje: es el componente de tokenización que convierte texto kazajo en identificadores que alimentan a un LM, o que lo reconstruye a partir de ellos. Emplea normalización NFKC y pre-tokenización Metaspace con marca de frontera de palabra (`▁`), la misma receta que usan otros tokenizadores SentencePiece para kazajo.

Se entrenó sobre una muestra de 350 millones de caracteres del corpus abierto `PiotrSty/kazakh-open-corpus`: unos 200 millones de caracteres de texto general (Wikipedia en kazajo, web, transcripciones de voz, cadenas de localización, 50 fuentes) y unos 150 millones de caracteres de texto jurídico, muestreados proporcionalmente por fuente.

Su relevancia radica en que cubre la variante de calidad de la familia HIP para kazajo: el autor señala que, en la familia homóloga para coreano, cambiar de BPE a Unigram con vocabulario de 32k redujo la `val_loss` del LM unas 2,5 veces (2,278 → 0,900) con el mismo vocabulario y parámetros, porque Unigram produce una distribución de tokens más equilibrada mientras BPE gana en compresión bruta. La ficha se publicó el 31 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (estilo SentencePiece) con normalización NFKC y pre-tokenización Metaspace (`▁`) |
| Parámetros totales | No aplica (tokenizador; el vocabulario tiene 32.000 entradas) |
| Parámetros activos | No aplica |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; no define ventana de contexto) |
| Tipos de cuantización | No aplica (no hay pesos cuantizables; el artefacto es un fichero de tokenizador) |
| Idiomas soportados | Kazajo (`kk`) |
| Licencia | Apache-2.0 (según los metadatos y la model card; el texto remite además a los ficheros `LICENSE` y `NOTICE` del repositorio) |
| Formato de pesos | `tokenizer.json` (formato de la librería `tokenizers`); el autor indica que no contiene texto fuente reproducido, solo estadísticas aprendidas (pesos unigram y fusiones) |
| Vocabulario | 32.000 tokens |
| Token de desconocido | `<unk>` |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto es un modelo de lenguaje Unigram implementado con la librería `tokenizers` en estilo SentencePiece. Aplica normalización NFKC a la entrada, segmenta con Metaspace (marcando las fronteras de palabra con `▁`) y resuelve los caracteres fuera de vocabulario mediante el token `<unk>`. El vocabulario resultante tiene 32.000 entradas.

El entrenamiento se realizó sobre una muestra de 350 millones de caracteres del dataset `PiotrSty/kazakh-open-corpus`, cuyos registros tienen licencias abiertas individuales: aproximadamente 200 millones de caracteres de texto general (Wikipedia kk, web, transcripciones de voz y cadenas de localización, procedentes de 50 fuentes) y unos 150 millones de caracteres de texto jurídico, muestreados de forma proporcional entre fuentes. El autor indica que no hubo pérdida de normalización más allá del paso NFKC. No se documentan fases de RLHF, DPO ni ajuste por refuerzo (no aplican a un tokenizador). La elección de Unigram frente a BPE se justifica con el experimento citado en la familia coreana, donde el cambio de BPE a Unigram a 32k redujo la `val_loss` del LM de 2,278 a 0,900 con idéntico vocabulario y parámetros.

La compresión se midió con la métrica de fertilidad (tokens por palabra separada por espacios; menor es mejor) sobre dos conjuntos de validación: `Abzalbek89/corpus_clean` (15.177 documentos, 23,3 millones de caracteres, 2,97 millones de palabras) y la validación propia de `kazakh-open-corpus` (6.791 documentos, 13,2 millones de caracteres, 1,75 millones de palabras). Los resultados publicados en la model card son:

| Tokenizador | Vocabulario | Fertilidad banco | Fertilidad val. propia |
|---|---:|---:|---:|
| HIP-kazakh-128k (BPE, propio) | 128.000 | 1,2845 | 1,0812 |
| HIP-kazakh-64k-v2 (BPE, propio) | 64.000 | 1,4462 | 1,2194 |
| **HIP-kazakh-unigram-32k** | 32.000 | **1,7897** | **1,4424** |
| kk-bpe-32k (Abzalbek89) | 32.000 | 1,6844 | 1,5992 |
| kk-sp-bpe-32k | 32.000 | 1,7657 | 1,6279 |
| kk-sp-unigram-32k | 32.000 | 1,7725 | 1,6299 |
| kk-hf-unigram-32k | 32.000 | 2,0315 | 2,0365 |
| o200k (GPT-4o) | 200.019 | 2,5989 | 2,5278 |

A igual vocabulario de 32k, el modelo queda cerca del Unigram de referencia del banco (`kk-sp-unigram-32k`) y claramente por delante en la validación propia del autor; el propio autor advierte de que no es un campeón de compresión, ya que las variantes BPE con vocabularios mayores ganan en ese eje.

## Capacidades

- Segmentación y codificación de texto kazajo en cirílico en tokens de un vocabulario de 32.000 entradas.
- Decodificación de identificadores de vuelta a texto mediante `Tokenizer.from_file(...)` y los métodos `encode` y `decode`.
- Normalización NFKC de la entrada antes de la segmentación.
- Gestión de caracteres fuera de vocabulario mediante el token `<unk>`.
- Pre-tokenización Metaspace con fronteras de palabra explícitas (`▁`), compatible con el ecosistema SentencePiece.
- Uso directo con la librería `tokenizers` de Hugging Face y, por extensión, con pipelines que acepten un `tokenizer.json`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente: no es un modelo de lenguaje.
- No soporta otros idiomas distintos del kazajo de forma documentada.

## Casos de uso

- Entrenamiento de modelos de lenguaje en kazajo: el tokenizador sirve como capa de entrada de un LM desde cero o de un ajuste continuado, ya que la model card documenta que la variante Unigram a 32k reduce la `val_loss` frente a BPE en la familia coreana del mismo autor con el mismo presupuesto de vocabulario.
- Sustitución de tokenizadores multilingües de propósito general (como o200k de GPT-4o) en corpus kazajo: la fertilidad medida es de 1,7897 frente a 2,5989 en el banco, lo que reduce el número de tokens por palabra con un vocabulario casi siete veces menor.
- Análisis de corpus jurídicos en kazajo: la muestra de entrenamiento incluye unos 150 millones de caracteres de texto jurídico, por lo que la segmentación de terminología legal es estable para tareas de búsqueda, clasificación o recuento de tokens en esos documentos.
- Procesamiento de transcripciones de voz y cadenas de localización: ambas fuentes están representadas en el corpus de entrenamiento (200 millones de caracteres de texto general con 50 fuentes), así que la segmentación de texto no estándar y de interfaz es coherente con la distribución real.
- Control de presupuesto de tokens en pipelines de despliegue: con `tokenizer.json` se puede calcular con precisión cuántos tokens consume un prompt kazajo antes de enviarlo a un servicio de inferencia, algo crítico en lenguas con tokenización ineficiente en modelos multilingües.
- Evaluación comparativa de tokenizadores: el propio autor publica la metodología de fertilidad sobre dos conjuntos de validación, lo que permite reproducir el banco y comparar candidatos en condiciones equivalentes.
- Preprocesamiento para búsqueda y recuperación: la tokenización Unigram con `<unk>` y NFKC se puede integrar en índices de texto kazajo para normalizar variantes de compatibilidad antes de indexar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican, al tratarse de un tokenizador y no de un modelo de lenguaje. Los únicos datos cuantitativos publicados son las métricas de fertilidad recogidas en la tabla de la sección de arquitectura y entrenamiento (fertilidad de 1,7897 en el banco y 1,4424 en la validación propia).

## Requisitos de hardware

- VRAM de inferencia: no aplica; el artefacto es un fichero `tokenizer.json` que se ejecuta en CPU.
- GPU recomendadas: ninguna requerida; funciona en CPU y no depende de CUDA.
- GPU de consumo: no aplica, pero cualquier equipo con CPU convencional puede ejecutarlo.
- Despliegue: mediante la librería `tokenizers` de Hugging Face (`Tokenizer.from_file`), o como componente del tokenizador en pipelines de `transformers`, `vLLM`, `llama.cpp` (conversión previa del vocabulario) o integraciones que admitan el formato `tokenizer.json`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Fertilidad banco | Fertilidad val. propia |
|---|---:|---:|---:|
| HIP-kazakh-unigram-32k | 32.000 | 1,7897 | 1,4424 |
| kk-bpe-32k (Abzalbek89) | 32.000 | 1,6844 | 1,5992 |
| kk-sp-unigram-32k | 32.000 | 1,7725 | 1,6299 |
| kk-sp-bpe-32k | 32.000 | 1,7657 | 1,6279 |
| kk-hf-unigram-32k | 32.000 | 2,0315 | 2,0365 |
| HIP-kazakh-64k-v2 (BPE, propio) | 64.000 | 1,4462 | 1,2194 |
| HIP-kazakh-128k (BPE, propio) | 128.000 | 1,2845 | 1,0812 |
| o200k (GPT-4o) | 200.019 | 2,5989 | 2,5278 |

Comparado con `kk-sp-unigram-32k`, el modelo obtiene una fertilidad muy próxima en el banco (1,7897 frente a 1,7725) y notablemente mejor en la validación propia del autor (1,4424 frente a 1,6299). Frente al mejor de 32k en el banco, `kk-bpe-32k`, pierde en compresión (1,7897 frente a 1,6844) pero gana en la validación propia (1,4424 frente a 1,5992). Las variantes BPE con vocabularios de 64k y 128k del mismo autor superan a todos los modelos de 32k en ambos conjuntos, a costa de un vocabulario entre dos y cuatro veces mayor. No se dispone de datos de los otros modelos de la tabla sobre licencia, contexto o disponibilidad más allá de lo que figura en la model card.

## Limitaciones y advertencias

- Normalización NFKC no estrictamente sin pérdida para caracteres de compatibilidad: el propio autor pone como ejemplo que `№` se transforma en `No`, la misma contrapartida que asume cualquier tokenizador SentencePiece o klue.
- Cobertura monolingüe: el tokenizador está entrenado solo para kazajo (`kk`); no está documentado su comportamiento en ruso, turco u otras lenguas usadas en el contexto kazajo.
- Compresión inferior a la de las variantes BPE de mayor vocabulario: la fertilidad de 1,7897 en el banco es peor que la de `HIP-kazakh-64k-v2` (1,4462) y `HIP-kazakh-128k` (1,2845).
- Uso de `<unk>`: los caracteres no vistos se colapsan en el token de desconocido, con la consiguiente pérdida de información en vocabulario cerrado.
- Licencia: Apache-2.0 en los metadatos y en la model card, pero el texto remite a los ficheros `LICENSE` y `NOTICE` del repositorio, y los datos de entrenamiento conservan sus licencias abiertas propias; conviene revisar ambos ficheros antes de un uso comercial en producción.
- Corpus de entrenamiento de 350 millones de caracteres, de los que unos 150 millones son texto jurídico: el sesgo del vocabulario está desplazado hacia el dominio legal y hacia las 50 fuentes seleccionadas.
- Madurez y adopción nulas en el momento de la consulta: 0 descargas y 0 likes, sin pipeline asignado y con fecha de creación y actualización del 31 de diciembre de 2026 (dos segundos de diferencia), lo que indica un repositorio recién publicado y sin validación independiente.
- No dispone de ficha de modelo de lenguaje: no aporta embeddings, contexto, ni comportamiento de generación, por lo que su evaluación depende enteramente del modelo al que se conecte.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-kazakh-unigram-32k
- Dataset de entrenamiento: https://huggingface.co/datasets/PiotrSty/kazakh-open-corpus
- Benchmark de fertilidad citado: `Abzalbek89/corpus_clean` (referencia tal cual aparece en la model card; no se proporciona URL)
- Fabryka AI: https://fabryka.ai/
