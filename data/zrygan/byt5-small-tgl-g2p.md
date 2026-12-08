# zrygan/byt5-small-tgl-g2p

## Resumen

`zrygan/byt5-small-tgl-g2p` es un modelo de conversión grafema-a-fonema (G2P) especializado en tagalo/filipino, desarrollado por Zhean Ganituen (usuario `zrygan`) mediante ajuste fino de `google/byt5-small`. Su función es mapear palabras escritas en tagalo (en minúsculas) a su representación fonémica en IPA separada por espacios, una tarea fundamental para sistemas de síntesis de voz (TTS), reconocimiento automático de habla (ASR) y herramientas de lexicografía computacional.

El modelo parte de la arquitectura ByT5-small de Google, un encoder-decoder basado en transformer que opera directamente sobre bytes UTF-8 en lugar de tokens subword, lo que lo hace robusto frente a vocabulario fuera de distribución y adecuado para lenguas con ortografía transparente como el tagalo. Con 299.637.760 parámetros, es un modelo compacto pensado para despliegue ligero.

Su relevancia radica en que cubre una lengua de bajos recursos (filipino/tagalo) con un rendimiento medido de 1,16 % de PER multi-referencia en el conjunto de test combinado, un resultado muy bajo para una tarea G2P. La licencia Apache 2.0 y su tamaño reducido lo hacen directamente utilizable en producción sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ByT5, operación a nivel de bytes) |
| Parametros totales | 299.637.760 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ByT5-small soporta secuencias de hasta 1024 bytes según la arquitectura base; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tl (tagalo/filipino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `google/byt5-small`, un transformer encoder-decoder que procesa secuencias como bytes UTF-8 crudos, sin tokenizador subword. Esta elección elimina problemas de vocabulario fuera de distribución y es especialmente adecuada para G2P, donde la relación entre grafemas y fonemas puede ser irregular. La tarea se plantea como traducción secuencia-a-secuencia: entrada de la palabra en tagalo y salida de la transcripción IPA separada por espacios.

El entrenamiento se realizó sobre transcripciones amplias de tagalo del corpus WikiPron (`tgl_latn_broad.tsv`), con 22.205 filas de entrenamiento, 1.824 de validación y 3.446 de test. Se ajustó durante 15 épocas con el optimizador Adafactor (learning rate 3e-4, batch size 32, semilla 43), seleccionando el checkpoint con menor PER multi-referencia en validación. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Conversión grafema-a-fonema (G2P) de palabras en tagalo a IPA separada por espacios.
- Normalización a minúsculas de la entrada antes de la conversión.
- Generación secuencia-a-secuencia determinista (greedy, `num_beams=1`, `do_sample=False` en el ejemplo de uso).
- Manejo robusto de ortografía no vista gracias a la tokenización a nivel de bytes de ByT5.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad monolingüe: únicamente tagalo/filipino.

## Casos de uso

- Síntesis de voz (TTS) en tagalo: el modelo proporciona la transcripción IPA necesaria para alimentar un sintetizador fonético, con un PER de 1,16 % que garantiza pronunciaciones correctas en la mayoría de palabras.
- Reconocimiento automático de habla (ASR) en filipino: se puede usar para generar léxicos de pronunciación que alimenten el diccionario del decodificador acústico.
- Lexicografía computacional: generación automática de entradas fonéticas para diccionarios digitales de tagalo a partir de listas de palabras.
- Enseñanza de pronunciación: herramienta para estudiantes de filipino que necesiten la transcripción IPA de vocabulario, dado el bajo error del modelo.
- Preprocesamiento en pipelines de datos lingüísticos: normalización fonémica de corpus de texto tagalo para investigación fonológica o comparativa.
- Sistemas de lectura asistida: conversión de texto a fonemas para aplicaciones de accesibilidad que requieran representación fonética explícita.

## Benchmarks y rendimiento

Resultados de PER (phoneme error rate) multi-referencia publicados en la model card para el checkpoint con semilla 43:

| Split | Palabras | PER multi-referencia |
|---|---|---|
| Test original | 1.824 | 1,10 % |
| `new_test` (ortografía no vista) | 1.622 | 1,23 % |
| Test combinado | 3.446 | 1,16 % |

Promedio sobre 3 semillas (67, 42, 43): 1,20 % en test combinado y 1,12 % en el split de 1.824 palabras. No se han publicado comparaciones con otros modelos G2P de tagalo en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos; en fp16 alrededor de 0,6 GB. Con overhead de activaciones, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, A100, H100); el modelo no requiere hardware de gama alta.
- Cabe en GPU consumer y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` (AutoModelForSeq2SeqLM), potencialmente ONNX Runtime y TGI; no se confirma soporte de llama.cpp ni Ollama (formatos GGUF no disponibles en la información).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zrygan/byt5-small-tgl-g2p | 299,6 M | no disponible | G2P tagalo | Apache 2.0 | Hugging Face |
| google/byt5-small (base) | 299,6 M | hasta 1024 bytes (arquitectura) | Texto general | Apache 2.0 | Hugging Face |
| Modelos G2P específicos de tagalo | no disponible | no disponible | G2P tagalo | no disponible | no disponible |

No se dispone de información sobre otros modelos G2P de tagalo comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente con entradas de una sola palabra procedentes de Wiktionary/WikiPron, no con frases completas; su uso en texto continuo requerirá segmentación previa.
- Para homógrafos (grafías con varias pronunciaciones válidas, a menudo diferenciadas por la oclusiva glotal `ʔ`), el modelo predice una única pronunciación a partir de la grafía, sin contexto.
- Capacidad monolingüe: no debe esperarse un comportamiento correcto fuera del tagalo.
- Riesgo de alucinación fonémica en palabras muy alejadas de la distribución de entrenamiento, aunque la tokenización a nivel de bytes mitiga parcialmente este problema.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero se recomienda validar el rendimiento en el dominio concreto de despliegue.
- No se han publicado análisis de sesgos; al tratarse de una tarea fonética, el riesgo de sesgo social es bajo, pero la cobertura dialectal del tagalo puede ser limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zrygan/byt5-small-tgl-g2p
- Modelo base: https://huggingface.co/google/byt5-small
- Blog del autor, parte 1: https://zrygan.github.io/pages/blog/zrygan_0003.html
- Blog del autor, parte 2: https://zrygan.github.io/pages/blog/zrygan_0004.html
- Corpus WikiPron: https://github.com/CUNY-CL/wikipron
- DOI del modelo: https://doi.org/10.57967/hf/12230
