# veripazari/turkish_BPE-32k-baseline

## Resumen

`veripazari/turkish_BPE-32k-baseline` es un tokenizador byte-level BPE de 32.768 tokens (8 tokens especiales incluidos) entrenado específicamente sobre texto en turco. Lo desarrolló originalmente batuhanturkyilmaz y lo archiva la plataforma VeriPazarı con la documentación original intacta. No es un modelo de lenguaje: es el componente de tokenización que se sitúa antes de un LLM, y su interés radica en que sirve como línea base reproducible para comparar estrategias de tokenización en turco.

Su relevancia técnica está en que el turco es una lengua aglutinante y de morfología rica, donde los tokenizadores genéricos multilingües (tipo BPE entrenado sobre corpus mixtos) fragmentan excesivamente las palabras y desperdician contexto. Este tokenizador se entrenó sobre 703.590 documentos (2,0 GB) de fuentes turcas y se publica como referencia frente a `turkish_superBPE-32k`, una variante que aprende tokens que abarcan varias palabras y reduce el número de tokens en un 6,5 % sobre el corpus de evaluación del proyecto.

La ficha describe un artefacto de infraestructura, no un modelo generativo: no hay pesos, ni arquitectura de red, ni benchmarks de razonamiento. Toda la evaluación disponible es de fertilidad y compresión de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (librería `tokenizers` 0.23.3) |
| Parametros totales | No aplica (no es un modelo de red neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (determinada por el modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (formato de la librería `tokenizers`) |

Datos adicionales del tokenizador:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 32.768 tokens (8 especiales incluidos) |
| Frecuencia minima de par | 2 |
| Normalizacion | NFC (sin conversión a minúsculas) |
| Pre-tokenizador | `tr-pretok-v1` |
| Semilla | 42 |
| Post-procesador | Ninguno (no añade BOS/EOS automáticamente) |
| Chat template | No incluye |
| Corpus de entrenamiento | 703.590 documentos, 2,0 GB |

Tokens especiales:

| id | token | rol |
|---:|---|---|
| 0 | `<\|pad\|>` | pad_token |
| 1 | `<\|unk\|>` | unk_token |
| 2 | `<\|bos\|>` | bos_token |
| 3 | `<\|eos\|>` | eos_token |
| 4 | `<\|system\|>` | adicional |
| 5 | `<\|user\|>` | adicional |
| 6 | `<\|assistant\|>` | adicional |
| 7 | `<\|endofturn\|>` | adicional |

## Arquitectura y entrenamiento

El tokenizador emplea BPE a nivel de byte con normalización NFC y sin conversión a minúsculas, entrenado con la librería `tokenizers` 0.23.3, frecuencia mínima de par 2 y semilla 42. El pre-tokenizador `tr-pretok-v1` está diseñado para el turco: mantiene enteros los sufijos tras apóstrofo (`'dan`, `'te`), adjunta un espacio inicial a palabras, números y secuencias de símbolos, y divide los números en grupos de como máximo tres dígitos. La expresión regular completa del pre-tokenizador está documentada en la model card.

El corpus de entrenamiento consta de 703.590 documentos (2,0 GB), el mismo texto que la etapa 1 del tokenizador SuperBPE. La composición por fuente es la siguiente: `AdaMLLab/TurMix` con 489.088 documentos (1,5 GB, 76,1 %), `turkish-nlp-suite/ForumSohbetleri` con 129.372 documentos (453,4 MB, 23,0 %), `fthbrmnby/turkish_product_reviews` con 35.100 documentos (6,0 MB, 0,3 %), `winvoker/turkish-sentiment-analysis-dataset` con 26.375 documentos (6,0 MB, 0,3 %), `turkish-nlp-suite/MusteriYorumlari` con 14.290 documentos (1,4 MB, 0,1 %), `TFLai/Turkish-Dialog-Dataset` con 8.560 documentos (5,2 MB, 0,3 %) y `3nesdeniz/turkish-daily-dialogues-5k` con 805 documentos (252,4 KB, 0,0 %).

La innovación destacable no está en este tokenizador sino en su relación con SuperBPE: el tokenizador SuperBPE parte de los primeros merges de esta línea base (hasta t = 29.491) y luego aprende tokens que abarcan varias palabras. Este artefacto se publica precisamente para que la comparación sea verificable, y la propia model card recomienda usar el tokenizador SuperBPE si el objetivo es entrenar o servir un modelo.

## Capacidades

- Tokenización y detokenización de texto en turco con round-trip del 100,0 % sobre el corpus de evaluación del proyecto.
- Manejo correcto de sufijos turcos tras apóstrofo, conservándolos como unidad de pre-tokenización.
- Segmentación de números en grupos de hasta tres dígitos.
- Normalización NFC integrada en el propio tokenizador.
- Vocabulario de 32.768 tokens con ocho tokens especiales orientados a conversación multi-turno (`system`, `user`, `assistant`, `endofturn`).
- No añade BOS/EOS automáticamente y no incluye chat template: el formateo de conversaciones queda a cargo del pipeline que lo utilice.
- No dispone de capacidades de generación, razonamiento, código, matemáticas, visión, audio ni tool calling, al no ser un modelo de lenguaje.
- Las cadenas de tokens especiales presentes en texto crudo se convierten en tokens especiales por defecto; puede desactivarse con `tok.encode_special_tokens = True`.

## Casos de uso

- Entrenamiento de LLM en turco desde cero: el tokenizador define el vocabulario del modelo y su fertilidad condiciona directamente el coste computacional por token y la longitud efectiva de contexto disponible. Con 1,616 tokens por palabra, un modelo con 8.192 tokens de contexto cubre aproximadamente 5.000 palabras de turco.
- Línea base reproducible para investigación en tokenización: permite medir el efecto de cambios en el pre-tokenizador, en el tamaño de vocabulario o en estrategias como SuperBPE sobre un mismo corpus y comparar con métricas de fertilidad y bytes por token.
- Evaluación comparativa de tokenizadores turcos: el script `public_benchmark/public_benchmark.py` descarga conjuntos de test abiertos (FLORES-101, WMT24++, Universal Dependencies) y mide cualquier tokenizador con el mismo procesado, lo que permite situar este baseline frente a alternativas.
- Integración en pipelines de preprocesado de datos turcos: al mantener los sufijos con apóstrofo y segmentar números de forma controlada, reduce la fragmentación en corpus de reseñas de producto, foros y diálogos, que son los dominios mayoritarios del entrenamiento.
- Análisis de coste de inferencia y presupuesto de contexto: conocer la fertilidad exacta (1,616 tokens por palabra) permite estimar de antemano cuántos tokens consumirá un corpus turco y dimensionar ventanas de contexto y costes de API.
- Componente de referencia en la formación de modelos de clasificación o embeddings turcos: el vocabulario de 32.768 tokens y el pre-tokenizador específico son reutilizables en arquitecturas encoder como BERT turco, siempre que se entrene el modelo con este vocabulario.
- Reproducción de experimentos de la familia SuperBPE: al ser la etapa 1 del entrenamiento de SuperBPE, permite auditar los primeros 29.491 merges y verificar la ganancia del 6,5 % en número de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de razonamiento o generación en la información disponible, al no tratarse de un modelo de lenguaje. Los datos de evaluación disponibles son métricas de tokenización.

Evaluación sobre el corpus interno del proyecto (50,0 MB en 9 categorías, no publicado):

| Metrica | Este tokenizador | SuperBPE-32k |
|---|---:|---:|
| Fertilidad (tokens / palabra) | 1,616 | 1,510 |
| Bytes por token | 4,98 | 5,33 |
| Round-trip | 100,0 % | 100,0 % |
| Fertilidad sin documentos de evaluación presentes en entrenamiento | 1,618 | 1,512 |

Evaluación sobre conjuntos de test abiertos de turco (11.783 documentos, 1,0 MB), con fertilidad = tokens / palabra (menor es mejor):

| Categoria | Fuente | Licencia | Texto |
|---|---|---|---|
| flores101 | FLORES-101 (turco dev + devtest) | CC-BY-SA-4.0 | traducido del inglés |
| wmt24pp_literary | WMT24++ en-tr_TR, literario (post-editado) | Apache-2.0 | traducido del inglés |
| wmt24pp_news | WMT24++ en-tr_TR, noticias (post-editado) | Apache-2.0 | traducido del inglés |
| wmt24pp_social | WMT24++ en-tr_TR, social (post-editado) | Apache-2.0 | traducido del inglés |
| wmt24pp_speech | WMT24++ en-tr_TR, habla (post-editado) | Apache-2.0 | traducido del inglés |
| ud_boun | Universal Dependencies UD_Turkish-BOUN (dev + test) | CC-BY-SA-4.0 | nativo: noticias y no ficción |
| ud_kenet | Universal Dependencies UD_Turkish-Kenet (dev + test) | CC-BY-SA-4.0 | nativo: ejemplos de gramática |
| ud_tourism | Universal Dependencies UD_Turkish-Tourism (dev + test) | CC-BY-SA-4.0 | nativo: reseñas de turismo |

La tabla comparativa de fertilidad por categoría de la model card aparece truncada en la información proporcionada (la primera fila visible corresponde a `dbmdz/bert-base-turkish` y no se incluyen los valores numéricos), por lo que los resultados desglosados de este tokenizador frente a terceros no están disponibles.

## Requisitos de hardware

- VRAM para inferencia: no aplica como modelo; el tokenizador es un fichero `tokenizer.json` de pocos megabytes que se carga en CPU.
- GPU recomendadas: ninguna. La tokenización con la librería `tokenizers` se ejecuta en CPU y puede paralelizarse por hilos.
- Cabe en cualquier máquina, incluidos portátiles y entornos sin GPU.
- Opciones de despliegue: cualquier pipeline que use la librería `tokenizers`; también puede exportarse a formatos compatibles con llama.cpp u Ollama si el modelo que lo emplea lo requiere, aunque el artefacto publicado es únicamente `tokenizer.json`.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un BPE de 32.768 tokens con pre-tokenizador por expresión regular, el coste dominante es el pre-tokenizado y no el número de merges.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|
| `veripazari/turkish_BPE-32k-baseline` | 32.768 | Byte-level BPE específico para turco | Apache-2.0 | Hugging Face (archivo de VeriPazarı) |
| `batuhanturkyilmaz/turkish_superBPE-32k` | 32.768 | SuperBPE con tokens multi-palabra, 6,5 % menos tokens | No disponible en la información | Hugging Face |
| `dbmdz/bert-base-turkish` (tokenizador) | No disponible | Tokenizador asociado a BERT turco | No disponible en la información | Hugging Face |
| Tokenizadores multilingües genéricos | Variable | BPE entrenado sobre corpus mixtos | Variable | Hugging Face |

La comparación cuantitativa frente a `dbmdz/bert-base-turkish` y otros tokenizadores aparece iniciada en la model card pero truncada en la información disponible; no se pueden reportar cifras.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no puede usarse como sustituto de un LLM. Su función es exclusivamente la tokenización.
- La model card recomienda explícitamente usar `turkish_superBPE-32k` en lugar de este tokenizador si el objetivo es entrenar o servir un modelo; este artefacto existe para auditar la comparación.
- No incluye post-procesador: no añade BOS ni EOS automáticamente, por lo que el pipeline debe gestionarlos de forma explícita.
- No incluye chat template: los tokens `system`, `user`, `assistant` y `endofturn` están definidos pero el formato de conversación debe implementarse aparte.
- Las cadenas de tokens especiales en texto crudo se convierten en tokens especiales por defecto, lo que puede ser un riesgo de inyección si el texto de entrada no es de confianza; debe desactivarse con `tok.encode_special_tokens = True` cuando proceda.
- No aplica conversión a minúsculas: el vocabulario distingue mayúsculas y minúsculas, lo que aumenta la fragmentación en texto con capitalización inconsistente.
- El corpus de entrenamiento está dominado por dos fuentes (TurMix con el 76,1 % y ForumSohbetleri con el 23,0 %), de modo que el dominio de foros y texto web condiciona la calidad de la segmentación en otros registros como el jurídico o el técnico.
- La evaluación interna se realizó sobre un corpus de 50,0 MB que no se publica, lo que impide reproducir esas cifras; la evaluación pública se ofrece como alternativa verificable.
- El corpus público de evaluación incluye textos traducidos del inglés (FLORES-101, WMT24++), que pueden no representar la distribución nativa del turco.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación del aviso de licencia; no impone restricciones de uso adicionales conocidas.
- El artefacto es un archivo de la comunidad: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado, lo que implica ausencia de soporte y de mantenimiento verificable.
- Existe una discrepancia entre la fecha de creación registrada (2026-12-15) y la información de la model card; debe tratarse como dato no verificado.

## Enlaces

- Hugging Face: https://huggingface.co/veripazari/turkish_BPE-32k-baseline
- Tokenizador original: https://huggingface.co/batuhanturkyilmaz/turkish_BPE-32k-baseline
- Tokenizador SuperBPE (recomendado por el autor): https://huggingface.co/batuhanturkyilmaz/turkish_superBPE-32k
- Plataforma VeriPazarı: https://veripazari.com.tr
- Dataset `AdaMLLab/TurMix`
- Dataset `turkish-nlp-suite/ForumSohbetleri`
- Dataset `turkish-nlp-suite/MusteriYorumlari`
- Dataset `fthbrmnby/turkish_product_reviews`
- Dataset `winvoker/turkish-sentiment-analysis-dataset`
- Dataset `TFLai/Turkish-Dialog-Dataset`
- Dataset `3nesdeniz/turkish-daily-dialogues-5k`
- Referencias arXiv citadas en los metadatos: arXiv:2502.12404, arXiv:2512.18834, arXiv:2403.01308, arXiv:2506.20920, arXiv:2506.13487
