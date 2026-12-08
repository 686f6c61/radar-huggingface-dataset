# zrygan/tgl-g2p-byt5

## Resumen

`tgl-g2p-byt5` es un modelo de conversión grafema-fonema (G2P, grapheme-to-phoneme) especializado en filipino (tagalo), desarrollado por Zhean Ganituen (usuario `zrygan` en Hugging Face). Se trata de un ajuste fino de `google/byt5-small` que transforma palabras escritas en tagalo a su representación fonética en AFI (IPA), con los fonemas separados por espacios. El modelo resuelve un problema concreto dentro de los pipelines de síntesis de voz (TTS) y reconocimiento de voz (ASR) para tagalo: obtener transcripciones fonéticas fiables a partir de la ortografía.

La arquitectura subyacente es ByT5, una variante de T5 que opera directamente sobre bytes UTF-8 en lugar de sobre tokens de subpalabras, lo que la hace especialmente adecuada para tareas a nivel de carácter y para idiomas con tokenizadores pobres. El modelo cuenta con 299.637.760 parámetros (aproximadamente 300 millones) y un repositorio de 1,2 GB. La relevancia actual del modelo reside en su error fonético muy bajo (1,16 % de PER combinado) sobre el conjunto de evaluación de WikiPron, lo que lo convierte en una pieza útil para integrar en sistemas de voz en tagalo.

El modelo está publicado bajo licencia Apache 2.0, lo que permite uso comercial, y se distribuye en formato safetensors compatible con la librería Transformers. Su ámbito es deliberadamente estrecho: no es un modelo de propósito general, sino un componente especializado en una única tarea y un único idioma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ByT5 (variante de T5 que opera sobre bytes UTF-8), encoder-decoder |
| Parámetros totales | 299.637.760 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ByT5-small admite secuencias cortas; la model card no especifica el límite) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | tagalo/filipino (`tl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `google/byt5-small`, un transformer encoder-decoder de tipo T5 que tokeniza la entrada a nivel de byte (UTF-8) en lugar de usar un vocabulario de subpalabras. Esta decisión de diseño elimina el problema de vocabulario fuera de dominio y permite manejar directamente caracteres del tagalo sin depender de un tokenizador específico del idioma. El ajuste fino se realizó para la tarea seq2seq de mapear la grafía en minúsculas a una secuencia de fonemas AFI separados por espacios.

El entrenamiento utilizó las transcripciones amplias de tagalo de WikiPron (`tgl_latn_broad.tsv`), divididas en 22.205 filas de entrenamiento, 1.824 de validación y 3.446 de test. Se ajustó durante 15 épocas con el optimizador Adafactor (tasa de aprendizaje 3e-4, tamaño de lote 32, semilla 43), seleccionando el checkpoint con el menor error fonético multi-referencia en validación. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación; se trata de un ajuste fino supervisado estándar sobre pares grafía-fonema.

## Capacidades

- Conversión grafema-fonema (G2P) de palabras en tagalo a fonemas AFI separados por espacios.
- Normalización implícita a minúsculas mediante `word.lower()` en el ejemplo de uso (el modelo espera entrada en minúsculas).
- Generación seq2seq determinista con decodificación greedy (`num_beams=1`, `do_sample=False`) en el ejemplo del autor.
- Manejo a nivel de byte, lo que le permite procesar caracteres del tagalo sin tokenizador específico.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- No tiene capacidades de visión, audio ni modo de razonamiento (thinking).
- Capacidad multilingüe limitada al tagalo; no se documenta soporte para otros idiomas.

## Casos de uso

- Síntesis de voz (TTS) en tagalo: el modelo genera la secuencia de fonemas AFI necesaria para alimentar un sintetizador fonético, sustituyendo reglas manuales de conversión y reduciendo errores en palabras irregulares.
- Reconocimiento de voz (ASR) en tagalo: se puede usar para construir el léxico de pronunciación (lexicón) que necesita un decodificador ASR basado en fonemas, mapeando cada palabra del vocabulario a su forma fonética.
- Normalización de texto para pipelines de voz: integrado como paso previo en un pipeline TTS/ASR para convertir texto escrito en representación fonética antes de la síntesis o alineamiento.
- Investigación lingüística computacional sobre el tagalo: permite generar transcripciones fonéticas masivas de léxicos y corpus para estudios de fonología, variación o análisis de correspondencias grafía-sonido.
- Evaluación y comparación de sistemas G2P: sirve como referencia o componente base en experimentos que comparan enfoques basados en reglas, en modelos neuronales o en modelos multilingües para el tagalo.
- Enseñanza de pronunciación: puede alimentar herramientas educativas que muestren la transcripción AFI de palabras tagalas para estudiantes de filipino o de lingüística.
- Preprocesamiento para modelos de voz multilingües: al proporcionar fonemas AFI estándar, facilita la integración del tagalo en sistemas de voz que trabajan con representaciones fonéticas compartidas entre idiomas.

## Benchmarks y rendimiento

El autor publica el error fonético multi-referencia (PER) sobre el conjunto de evaluación de WikiPron:

| Split | Palabras | PER multi-referencia |
|---|---|---|
| `test` original | 1.824 | 1,10 % |
| `new_test` (grafías no vistas) | 1.622 | 1,23 % |
| `test` combinado | 3.446 | 1,16 % |

El autor indica además que, promediando sobre tres semillas (67, 42 y 43), el ajuste fino base alcanza un PER combinado medio del 1,20 % (1,12 % sobre el split `test` de 1.824 palabras). No se proporcionan comparaciones con otros modelos G2P en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB solo para los pesos (300 M de parámetros), más memoria para activaciones; en la práctica, menos de 3 GB en FP32 para entradas cortas.
- En FP16/BF16: alrededor de 0,6 GB para los pesos, cómodo en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es más que suficiente. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna (GTX 1650 en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: Transformers (`AutoModelForSeq2SeqLM`), ONNX Runtime, TorchScript; el despliegue con vLLM, llama.cpp u Ollama no está documentado para este modelo (llama.cpp y Ollama no soportan arquitecturas encoder-decoder T5/ByT5 de forma estándar).
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un modelo de 300 M de parámetros con entradas de una sola palabra, la latencia por palabra es baja, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zrygan/tgl-g2p-byt5` | ~300 M | no disponible | G2P tagalo | Apache 2.0 | Hugging Face |
| `google/byt5-small` (base) | ~300 M | no disponible | Seq2seq byte-level general | Apache 2.0 | Hugging Face |
| `charsiu/g2p_multilingual_byT5_small_100` | ~300 M | no disponible | G2P multilingüe (incluye tagalo) | no disponible en la información | Hugging Face |
| `facebook/mms-tts-tgl` (TTS tagalo) | no disponible | no disponible | TTS tagalo (no G2P puro) | no disponible en la información | Hugging Face |

La comparación con alternativas específicas de G2P para tagalo no está documentada en la información proporcionada; los modelos citados son referencias de la misma familia o categoría, pero no se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- Entrenado sobre entradas de una sola palabra procedentes de diccionarios de Wiktionary/WikiPron, no sobre frases completas; su comportamiento en texto continuo o con puntuación no está validado.
- Para homógrafos (grafías con varias pronunciaciones válidas, a menudo diferenciadas por la oclusiva glotal `ʔ`), el modelo predice una única pronunciación a partir de la grafía, sin desambiguación contextual.
- El modelo espera entrada en minúsculas; no se documenta el comportamiento con mayúsculas, números o signos de puntuación.
- Riesgo de alucinación: como modelo generativo seq2seq, puede producir secuencias de fonemas plausibles pero incorrectas en palabras fuera de distribución o con grafías poco frecuentes.
- Sesgos: al derivarse de WikiPron, hereda los sesgos y la cobertura del diccionario de origen; la representación fonética puede no reflejar todas las variantes dialectales del tagalo.
- Limitación de idioma: solo tagalo; no se documenta soporte para otros idiomas filipinos (cebuano, ilocano, etc.).
- Licencia Apache 2.0: permite uso comercial, pero se recomienda citar el trabajo del autor según el BibTeX de la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validación por la comunidad es aún inexistente; conviene evaluarlo en el dominio concreto de producción antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zrygan/tgl-g2p-byt5
- Modelo base: https://huggingface.co/google/byt5-small
- Blog del autor, parte 1: https://zrygan.github.io/pages/blog/zrygan_0003.html
- Blog del autor, parte 2: https://zrygan.github.io/pages/blog/zrygan_0004.html
- Dataset WikiPron: https://github.com/CUNY-CL/wikipron
- DOI del modelo: https://doi.org/10.57967/hf/12230
