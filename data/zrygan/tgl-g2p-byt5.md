# zrygan/tgl-g2p-byt5

## Resumen

byt5-small-tgl-g2p es un modelo de conversion grafema-a-fonema (G2P) para tagalo/filipino, desarrollado por Zhean Ganituen (usuario zrygan) mediante fine-tuning de google/byt5-small. Su funcion es transformar palabras escritas en tagalo a su representacion fonetica en IPA (Alfabeto Fonetica Internacional), separada por espacios. Resuelve un problema especifico dentro del procesado de voz y texto para filipino: la ausencia de herramientas G2P fiables para esta lengua, necesarias en sintesis de voz (TTS), reconocimiento de voz (ASR) y sistemas de transliteracion.

El modelo parte de la arquitectura ByT5-small, una variante byte-a-byte del transformer T5 que opera directamente sobre bytes UTF-8 en lugar de tokens subword. Con 299.637.760 parametros, es un modelo compacto orientado a una tarea concreta y acotada, no a generacion general de texto. Se entreno sobre transcripciones amplias de tagalo extraidas de WikiPron, con 22.205 filas de entrenamiento.

Su relevancia actual radica en que cubre un nicho poco atendido: el filipino cuenta con pocos recursos foneticos abiertos, y este modelo ofrece una licencia Apache 2.0 permisiva con un rendimiento reportado de 1,16% de PER multi-referencia en el conjunto de test combinado, lo que lo hace util para integrarlo en pipelines de voz en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder ByT5 (T5 byte-a-byte) |
| Parametros totales | 299.637.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tl (tagalo/filipino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ByT5-small, una variante de T5 que elimina el tokenizador subword y procesa directamente secuencias de bytes UTF-8. Esta eleccion es especialmente adecuada para G2P en lenguas con ortografia relativamente transparente como el tagalo, ya que evita problemas de cobertura del vocabulario y permite mapear caracteres individuales a fonemas sin depender de segmentaciones aprendidas. La arquitectura es encoder-decoder, con generacion autorregresiva de la secuencia de fonemas IPA separados por espacios.

El entrenamiento consistio en un fine-tuning de google/byt5-small durante 15 epocas con el optimizador Adafactor, tasa de aprendizaje 3e-4, tamano de lote 32 y semilla 43. El dataset procede de las transcripciones amplias de tagalo de WikiPron (fichero tgl_latn_broad.tsv), dividido en 22.205 filas de entrenamiento, 1.824 de validacion y 3.446 de test. Se selecciono el checkpoint con menor PER multi-referencia en validacion. No se reporta uso de RLHF ni DPO; es un fine-tuning supervisado clasico sobre pares grafema-fonema.

## Capacidades

- Conversion grafema-a-fonema (G2P) de palabras en tagalo a IPA separado por espacios.
- Procesamiento byte-a-byte que tolera entradas con caracteres fuera del vocabulario habitual.
- Manejo de palabras individuales segun entradas de diccionario (no frases completas).
- Salida determinista mediante decodificacion greedy (num_beams=1, do_sample=False) en el ejemplo de uso.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada exclusivamente al tagalo/filipino.

## Casos de uso

- Sintesis de voz (TTS) en filipino: el modelo convierte cada palabra de un texto a su secuencia IPA, que alimenta un sintetizador fonetico. Su tamano reducido (300M parametros) permite inferencia rapida en CPU o GPU modesta dentro del pipeline de TTS.
- Reconocimiento de voz (ASR) con lexico fonetico: genera pronunciaciones IPA para construir diccionarios de pronunciacion usados por decodificadores de ASR basados en fonemas en tagalo.
- Normalizacion de texto para pipelines de voz: integrado como etapa previa que transforma texto ortografico en representacion fonetica antes de la sintesis o el alineamiento.
- Investigacion linguistica computacional: permite generar transcripciones foneticas masivas de lexicos tagalo para estudios de fonologia o comparativas dialectales.
- Ensenanza de pronunciacion: alimenta aplicaciones educativas que muestran la transcripcion IPA de palabras filipinas para aprendices.
- Generacion de datasets foneticos aumentados: produce etiquetas IPA para corpus de texto tagalo que carecen de transcripcion, ampliando recursos para entrenar otros modelos de voz.
- Preprocesamiento en sistemas de transliteracion o busqueda fonetica: permite indexar palabras por su forma hablada en lugar de su grafia.

## Benchmarks y rendimiento

Resultados de PER (phoneme error rate) multi-referencia reportados por el autor para el checkpoint con semilla 43:

| Split | Palabras | PER multi-referencia |
|---|---|---|
| Test original | 1.824 | 1,10% |
| Test de grafias no vistas (new_test) | 1.622 | 1,23% |
| Test combinado | 3.446 | 1,16% |

Media en 3 semillas (67, 42, 43): 1,20% PER combinado y 1,12% en el split de test de 1.824 palabras. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) por no ser aplicables a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos, mas overhead de activaciones; en la practica cabe en GPUs con 2-4 GB.
- En fp16/bf16 el modelo ocupa alrededor de 0,6 GB de pesos, por lo que es viable en GPUs consumer muy modestas (GTX 1650, RTX 3050, etc.) e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100/H100 no son necesarias para esta carga.
- Cabe en practicamente cualquier GPU consumer y en inferencia solo CPU con latencia aceptable por palabra.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM), y potencialmente exportacion a ONNX; no se documenta soporte especifico para vLLM, llama.cpp u Ollama, que no estan orientados a este tipo de tarea seq2seq.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zrygan/tgl-g2p-byt5 | 299,6M | G2P tagalo a IPA | no disponible | apache-2.0 | Hugging Face |
| google/byt5-small (base) | 299,6M | Texto general byte-a-byte | no disponible | apache-2.0 | Hugging Face |
| Modelos G2P multilingues genericos (p. ej. basados en eSpeak o Phonemizer) | variable | G2P multilingue | no aplica | variable | software externo |

No se dispone de datos de benchmarks comparativos con otras alternativas G2P especificas para tagalo en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre entradas de una sola palabra procedentes de diccionarios (Wiktionary/WikiPron), no sobre frases completas; su uso en texto continuo requiere segmentacion previa en palabras.
- Para homografos con multiples pronunciaciones validas (a menudo diferenciadas por oclusion glotal), el modelo predice una unica pronunciacion a partir de la grafia, sin contexto.
- Cobertura limitada al tagalo/filipino; no es un modelo multilingue ni de generacion general.
- Riesgo de alucinacion fonetica en palabras fuera de distribucion (prestamos recientes, nombres propios, siglas) no vistas durante el entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de exactitud fonetica en dominios especializados.
- No apto para tareas de razonamiento, codigo, matematicas ni dialogo; su uso fuera de G2P producira resultados sin sentido.
- El rendimiento reportado (PER ~1,2%) procede de evaluacion sobre el mismo corpus de WikiPron; el rendimiento en dominios distintos puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zrygan/tgl-g2p-byt5
- Modelo base: https://huggingface.co/google/byt5-small
- Codigo: https://github.com/zrygan/tgl-g2p-rhl
- Write-up parte 1: https://zrygan.github.io/pages/blog/zrygan_0003.html
- Write-up parte 2: https://zrygan.github.io/pages/blog/zrygan_0004.html
- Dataset WikiPron: https://github.com/CUNY-CL/wikipron
