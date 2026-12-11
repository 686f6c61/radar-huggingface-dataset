# zrygan/byt5-small-tgl-g2p

## Resumen

`byt5-small-tgl-g2p` es un modelo de conversión grafema-fonema (G2P) para tagalo/filipino, desarrollado por Zhean Ganituen (usuario `zrygan`) mediante fine-tuning de `google/byt5-small`. El modelo transforma palabras escritas en tagalo (en minúsculas) a su representación fonética en IPA, con los fonemas separados por espacios. Resuelve un problema concreto y bien delimitado: la transcripción automática de ortografía tagala a fonemas, tarea necesaria en síntesis de voz (TTS), reconocimiento de voz (ASR) y herramientas de aprendizaje de idiomas.

Técnicamente es un modelo encoder-decoder de tipo T5 con tokenización a nivel de byte (ByT5), lo que le permite operar directamente sobre caracteres sin depender de un vocabulario de subpalabras. Cuenta con 299.637.760 parámetros (aproximadamente 300 millones) y está entrenado sobre las transcripciones amplias de WikiPron para tagalo, con 22.205 ejemplos de entrenamiento y un conjunto de test combinado de 3.446 palabras.

Su relevancia es acotada pero clara: es una herramienta especializada, ligera y de licencia permisiva (Apache 2.0) para un idioma con recursos limitados en el ámbito del procesado fonético. No es un modelo de propósito general, sino un componente de pipeline. La información disponible no incluye fecha de publicación fiable ni datos de benchmarks más allá del PER reportado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo T5 con tokenización a nivel de byte (ByT5) |
| Parametros totales | 299.637.760 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (modelo entrenado sobre palabras individuales) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantización estándar de la librería transformers/GGUF vía conversión, no documentada por el autor) |
| Idiomas soportados | tl (tagalo/filipino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/byt5-small`, un encoder-decoder basado en la arquitectura T5 pero con tokenización a nivel de byte en lugar de SentencePiece. Esta decisión es relevante para G2P porque evita problemas de vocabulario abierto y permite representar cualquier grafema de entrada, incluyendo caracteres diacríticos o variantes ortográficas. La salida es una secuencia de fonemas IPA separados por espacios.

El fine-tuning se realizó sobre las transcripciones amplias de tagalo de WikiPron (`tgl_latn_broad.tsv`), divididas en 22.205 filas de entrenamiento, 1.824 de validación y 3.446 de test (combinación de test original y un `new_test` de ortografías no vistas). Se entrenó durante 15 épocas con el optimizador Adafactor, learning rate 3e-4, batch size 32 y semilla 43, seleccionando el checkpoint con menor PER multi-referencia en validación. El autor reporta resultados con tres semillas (67, 42, 43). No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Conversión grafema-fonema para palabras en tagalo/filipino, con salida en IPA separada por espacios.
- Normalización implícita a minúsculas (el ejemplo de uso aplica `.lower()` antes de la inferencia).
- Manejo de ortografías no vistas en entrenamiento (evaluado con el split `new_test`, PER 1,23 %).
- Generación determinista mediante `generate` con `num_beams=1` y `do_sample=False`.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni uso como agente.
- Capacidad multilingüe limitada exclusivamente al tagalo.
- No dispone de modo thinking, visión ni audio.
- Trabaja a nivel de palabra individual, no de frase completa.

## Casos de uso

- Síntesis de voz (TTS) en tagalo: el modelo proporciona la secuencia de fonemas IPA necesaria para alimentar un sintetizador fonético; su tamaño reducido (300 M parámetros) permite ejecutarlo en CPU o GPU modesta dentro del pipeline de TTS.
- Reconocimiento automático de voz (ASR) con léxico fonético: se puede usar para construir el diccionario de pronunciación que emplea el decodificador de un sistema ASR para tagalo.
- Herramientas de aprendizaje de pronunciación: aplicación educativa que, dada una palabra tagala escrita, muestra su transcripción IPA al estudiante; el PER de ~1,2 % es suficiente para este uso.
- Preprocesado en pipelines de lingüística computacional: normalización fonética de corpus tagalos antes de análisis de rimas, aliteraciones o estudios de frecuencia fonémica.
- Generación de datasets fonéticos aumentados: convertir listas de vocabulario tagalo a IPA para entrenar otros modelos o para evaluación cruzada.
- Componente en sistemas de transliteración o búsqueda fonética: indexar palabras por su forma IPA para permitir búsquedas tolerantes a variaciones ortográficas.
- Integración en correctores o asistentes de dictado: validar la pronunciación esperada de una palabra antes de pasarla a un motor de voz.

## Benchmarks y rendimiento

El autor reporta únicamente la tasa de error fonémico multi-referencia (PER) sobre los splits de WikiPron. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Split | Palabras | PER multi-referencia |
|---|---|---|
| Test original | 1.824 | 1,10 % |
| `new_test` (ortografías no vistas) | 1.622 | 1,23 % |
| Test combinado | 3.446 | 1,16 % |

Promedio sobre tres semillas (67, 42, 43) con fine-tuning base: 1,20 % en test combinado y 1,12 % en el split original de 1.824 palabras.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,2 GB (tamaño del repo de safetensors); en fp16 aproximadamente 0,6 GB; en int8 alrededor de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona también en CPU sin problemas por el tamaño reducido.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1660, e incluso en iGPU modernas.
- Opciones de despliegue: `transformers` (AutoModelForSeq2SeqLM), exportación a ONNX, conversión a GGUF para `llama.cpp` (no documentada por el autor), TorchScript. vLLM y TGI no están optimizados para este tipo de modelo seq2seq de 300 M, aunque podrían ejecutarlo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera decodificación de una palabra en decenas de milisegundos en CPU y pocos milisegundos en GPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables publicados para G2P de tagalo. Como referencia estructural, se compara con su modelo base y con alternativas genéricas de G2P multilingüe, aunque no se dispone de métricas de estos últimos sobre tagalo en la información proporcionada.

| Modelo | Parametros | Contexto | PER tagalo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zrygan/byt5-small-tgl-g2p` | 299,6 M | no disponible (palabra a palabra) | 1,16 % (test combinado) | Apache 2.0 | Hugging Face |
| `google/byt5-small` (base, sin fine-tuning) | 299,6 M | 512 tokens aprox. (configuración T5) | no disponible | Apache 2.0 | Hugging Face |
| Modelos G2P multilingües tipo `charsiu/g2p_multilingual_byT5_small_100` | ~300 M | no disponible | no disponible para tagalo | Apache 2.0 | Hugging Face |

La comparación cuantitativa con alternativas específicas de tagalo no está disponible.

## Limitaciones y advertencias

- Entrenado sobre entradas de diccionario de una sola palabra (WikiPron/Wiktionary), no sobre frases completas; no debe esperarse un comportamiento correcto con oraciones o con contexto.
- Los homógrafos (palabras con varias pronunciaciones válidas, a menudo diferenciadas por la oclusiva glotal `ʔ`) reciben una única pronunciación predicha a partir de la ortografía, sin desambiguación contextual.
- El modelo solo cubre tagalo/filipino; no es multilingüe pese a estar basado en ByT5.
- Riesgo de alucinación fonémica en palabras fuera de distribución, siglas, préstamos recientes o nombres propios no presentes en WikiPron.
- No se documentan sesgos específicos, pero al derivar de un corpus lexicográfico puede reflejar las convenciones de transcripción de Wiktionary.
- Licencia Apache 2.0 permite uso comercial y modificación, con obligación de mantener el aviso de licencia y atribución; conviene revisar la licencia del modelo base `google/byt5-small` (también Apache 2.0).
- El número de descargas (12) y likes (0) indica adopción muy baja; no hay validación independiente del rendimiento reportado.
- La fecha de creación del repositorio (2026-12-07) no es verificable en la información disponible; tratar con cautela cualquier referencia temporal.
- Para producción, conviene evaluar el PER sobre el dominio concreto de aplicación, ya que el 1,16 % corresponde al conjunto de test de WikiPron y no necesariamente se traslada a otros corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zrygan/byt5-small-tgl-g2p
- Modelo base: https://huggingface.co/google/byt5-small
- Código del proyecto: https://github.com/zrygan/tgl-g2p-rhl
- Write-up parte 1: https://zrygan.github.io/pages/blog/zrygan_0003.html
- Write-up parte 2: https://zrygan.github.io/pages/blog/zrygan_0004.html
- Dataset WikiPron: https://github.com/CUNY-CL/wikipron
