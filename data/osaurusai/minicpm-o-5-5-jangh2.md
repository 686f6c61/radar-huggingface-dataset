# OsaurusAI/MiniCPM-o-5.5-JANGH2

## Resumen

MiniCPM-o-5.5-JANGH2 es un paquete cuantizado del modelo omnimodal openbmb/MiniCPM-o-5_5, publicado por OsaurusAI para ejecutarse en Apple Silicon con MLX. Se trata de un modelo de mezcla de expertos (MoE) de 35.900 millones de parámetros totales con unos 3.000 millones activos por token, capaz de procesar texto, imagen, vídeo y audio y de generar voz de forma full-duplex.

La cuantizacion reduce los 71,89 GB de pesos BF16 a 12,91 GiB (3,086 bits efectivos por parámetro) mediante el esquema JANGH 2-bit/3-bit con rotacion Hadamard y codebook cubico para los expertos enrutados, mientras mantiene en 8-bit afín o BF16 las partes sensibles (atencion completa, router, normas, codificador de audio y pila TTS). El repo incluye tambien un borrador de decodificacion especulativa (DSpark) de 508,1 MiB.

Es relevante ahora porque acerca un modelo omnimodal MoE de gran tamano a portatiles Mac de gama alta y muy alta, manteniendo una fidelidad reportada frente al maestro BF16 de KL media 0,0734 y coincidencia top-1 del 93,65 % sobre posiciones retenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas con atencion lineal Gated DeltaNet y atencion completa GQA en proporcion 3:1, 256 expertos enrutados con top-8 y experto compartido; cabezales de vision (vpm + merger), audio (apm Whisper-Medium + audio_projection_layer) y TTS (tts + token2wav_causal_vocoder) |
| Parametros totales | 35.900 millones (modelo base) |
| Parametros activos | ~3.000 millones (MoE, top-8 + compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | JANGH 2-bit/3-bit (expertos enrutados), afín 8-bit grupo 64 (atencion, embeddings, lm_head, tronco del borrador), afín 6-bit/8-bit mezclado (encoders de vision y audio), BF16 (routers, normas, conv1d, pila TTS) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | mlx, onnx, safetensors (repo de 15,7 GB; 12,91 GiB de pesos cuantizados + 508,1 MiB de borrador DSpark, alineacion APFS de 16 KiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 40 capas que combina atencion lineal Gated DeltaNet (tres de cada cuatro capas) con atencion completa GQA (una de cada cuatro), 256 expertos enrutados con enrutamiento top-8 mas un experto compartido. Sobre ese nucleo de lenguaje se acoplan modulos especializados para tratar imagen y video (codificador vpm y merger), audio de entrada (apm Whisper-Medium con proyeccion) y sintesis de voz full-duplex (pila tts y vocoder causal token2wav). El repo incorpora ademas un borrador de decodificacion especulativa DSpark con block_size=15 y taps en las capas [3, 11, 19, 27, 35].

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La documentacion del paquete se centra en el proceso de cuantizacion: los expertos enrutados usan JANGH con rotacion Hadamard-32 y codebook cubico, escalas fp16 por fila, y los modulos criticos se conservan en mayor precision. El paquete no incluye tensores MTP (drop_mtp: true) y declara compatibilidad con prefill INT8 NAX en Apple Silicon.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (enable_thinking por defecto en false; tambien modos short, medium y deep thinking).
- Vision: interpretacion de imagenes, graficos, tablas y OCR mediante el codificador vpm y su merger.
- Video: procesamiento de entrada de video a traves del mismo pipeline visual.
- Audio de entrada: preguntas y respuestas sobre audio y reconocimiento automatico del habla (ASR) en ingles y chino.
- Audio de salida: sintesis de voz full-duplex con vocoder causal (token2wav_causal_vocoder).
- Entrada conjunta de audio y vision (omni A/V) en una misma conversacion.
- Llamada a herramientas en XML (tool calling / function calling).
- Uso como agente con razonamiento multi-paso y modo de pensamiento.
- Decodificacion especulativa con el borrador DSpark incluido para entradas de texto y vision (no soporta el modo de audio full-duplex).

## Casos de uso

- Asistencia multimodal en escritorio Mac: ejecutar un asistente local con MLX sobre Apple Silicon que responde a preguntas sobre capturas de pantalla, graficos o tablas sin enviar datos a la nube, aprovechando la cuantizacion de 12,91 GiB.
- Transcripcion y analisis de reuniones: combinar ASR de audio entrada (Whisper-Medium integrado) con razonamiento en texto para extraer resumenes y acciones de audios en ingles o chino.
- Agente con herramientas en local: usar el tool calling XML en pipelines propios para que el modelo decida que funcion invocar en tareas multi-paso, con el modo thinking activado cuando se requiera razonamiento profundo.
- Analisis de video corto para accesibilidad: describir contenido de clips y generar sintesis de voz full-duplex que reproduzca la respuesta en audio.
- OCR y extraccion de datos de documentos: procesar facturas, formularios o tablas en imagen y devolver texto estructurado, apoyandose en la alta fidelidad reportada en la modalidad de vision (top-1 95,90 %).
- Atacacion a problemas de codigo con contexto largo: generar y revisar codigo aprovechando el modo de pensamiento y la decodificacion especulativa DSpark cuando la entrada es solo de texto, evitando el modo duplex de audio no soportado por el borrador.
- Prototipado de interfaces conversacionales voz-a-voz en Mac: construir demos de agente vocal full-duplex en locales sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de cuantizacion frente al maestro BF16 sobre 14.749 posiciones retenidas en 30 prompts:

| Variante | Tamano | KL mediana | KL media | Top-1 | dNLL |
|---|---|---|---|---|---|
| JANGH2 | 12,91 GiB | 7,00e-05 | 0,0734 | 93,65 % | +0,0748 |
| JANGH2 (simulacion prefill INT8 NAX) | 12,91 GiB | 7,00e-05 | 0,0752 | 93,56 % | +0,0769 |

Desglose por modalidad (encoders cuantizados extremo a extremo + LLM):

| Modalidad | KL mediana | KL media | Top-1 | dNLL |
|---|---|---|---|---|
| Texto / razonamiento / codigo / herramientas | 1,70e-04 | 0,0742 | 93,19 % | +0,0761 |
| Vision (imagenes / graficos / tablas / OCR) | 0,00e+00 | 0,0710 | 95,90 % | +0,0690 |
| Audio (QA de voz en EN/ZH y ASR) | 0,00e+00 | 0,0681 | 96,37 % | +0,0649 |
| Audio + vision conjuntos | 0,00e+00 | 0,0526 | 99,03 % | +0,0710 |

Desglose por modo de razonamiento:

| Modo | KL mediana | KL media | Top-1 | dNLL |
|---|---|---|---|---|
| Sin pensamiento | 8,30e-04 | 0,1251 | 91,37 % | +0,1287 |
| Pensamiento corto | 0,00e+00 | 0,0382 | 96,28 % | +0,0359 |
| Pensamiento medio | 8,00e-05 | 0,0647 | 94,22 % | +0,0652 |
| Pensamiento profundo | 4,00e-04 | 0,0729 | 92,69 % | +0,0765 |

Paridad de encoders cuantizados frente a BF16: vision con coseno 0,99953 (rel-L2 0,02903) y audio con coseno 0,999907 (rel-L2 0,01363).

## Requisitos de hardware

- VRAM/unificada estimada: 12,91 GiB para los pesos cuantizados mas aproximadamente 508 MiB del borrador DSpark; conviene reservar margen adicional para la cache KV y las activaciones.
- Plataforma objetivo: Apple Silicon (tags mlx y apple-silicon; compatibilidad declarada con prefill INT8 NAX). Tamano de Mac no especificado en la informacion disponible.
- GPU recomendadas: Mac con memoria unificada suficiente para alojar ~14 GiB de pesos mas cache; en PC no se documenta soporte de este paquete (los pesos estan en formato MLX).
- Opciones de despliegue: runtime Osaurus 1.0.26 o superior (campo required_osaurus_version de osaurus.json) y pila MLX de Apple; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; se incluye DSpark (block_size=15) como mecanismo de decodificacion especulativa para texto y vision, sin datos numericos reportados.
- Nota practica: al no soportar DSpark el modo de audio full-duplex, la aceleracion especulativa solo aplica en entradas de texto y vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o-5.5-JANGH2 (este) | 35,9B totales / ~3B activos (MoE) | no disponible | Fidelidad frente a BF16: KL media 0,0734, top-1 93,65 %; sin benchmarks publicados | Apache-2.0 | Hugging Face (formato MLX), runtime Osaurus |
| openbmb/MiniCPM-o-5_5 (base BF16) | 35,9B totales / ~3B activos | no disponible | Referencia BF16 del paquete | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM-o-5_5-VL-only-DSpark | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas omni/multimodales de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se declaran ingles y chino como idiomas soportados; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion JANGH 2-bit/3-bit introduce degradacion medible frente al BF16: KL media 0,1251 y top-1 91,37 % en modo sin pensamiento, el peor caso del desglose.
- El paquete depende de un runtime concreto (Osaurus 1.0.26 o superior) y de MLX; no es un formato portable directo a CUDA.
- DSpark no soporta el modo de audio full-duplex, de modo que las ventajas de decodificacion especulativa no aplican a esas entradas.
- El modelo base declara no incluir tensores MTP; no se debe asumir esa capacidad.
- Riesgo de alusiones erroneas y alucinacion tipico de modelos de lenguaje; no hay datos publicados de benchmarks independientes que cuantifiquen este riesgo.
- No se han documentado sesgos conocidos en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial con las obligaciones de atribucion del modelo base; no constan restricciones adicionales del paquete cuantizado.

## Enlaces

- Repositorio del paquete: https://huggingface.co/OsaurusAI/MiniCPM-o-5.5-JANGH2
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Variante VL-only con DSpark: https://huggingface.co/openbmb/MiniCPM-o-5_5-VL-only-DSpark
- Web del autor: https://osaurus.ai
