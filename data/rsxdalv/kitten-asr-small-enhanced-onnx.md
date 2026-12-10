# rsxdalv/kitten-asr-small-enhanced-onnx

## Resumen

Kitten-ASR Small Enhanced es un modelo de reconocimiento automatico del habla (ASR) desarrollado por KittenML, distribuido originalmente en PyTorch y aqui reconvertido a ONNX e int8 por un tercero (rsxdalv) para su uso con el runtime sherpa-onnx. Se trata de una adaptacion de Qwen3-ASR con clases renombradas: el codigo de exportacion de sherpa-onnx funciono sobre los pesos originales sin modificaciones en los nombres de las capas. El modelo tiene 782 millones de parametros y su rasgo diferencial es que no solo transcribe palabras, sino que anade etiquetas inline en el texto que describen *como* se dijo: emociones, enfasis, pausas, eventos no verbales y acento.

La relevancia de esta conversion es practica: elimina la dependencia de PyTorch y Python en produccion. Con sherpa-onnx, el modelo corre en CPU con un frontend convolucional en fp32 (44 MB), un encoder int8 (183 MB) y un decoder Qwen3 int8 con KV cache (756 MB). La cuantizacion es dinamica por canal (simetrica, sobre operaciones MatMul y Gather) aplicada con onnxruntime sobre los grafos fp32 exportados.

El modelo soporta seis idiomas (ingles, espanol, aleman, italiano, frances y ruso), aunque el propio autor indica que el ingles funciona mejor. La licencia es Apache-2.0, heredada del modelo original. Es importante senalar que esta es una conversion no oficial: todos los creditos del modelo pertenecen a KittenML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder con frontend convolucional), adaptada por KittenML |
| Parametros totales | 782 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en total (limite del decoder exportado); clips de hasta ~30 s (~375 tokens de audio) |
| Tipos de cuantizacion | int8 dinamica (onnxruntime, por canal, simetrica, MatMul y Gather); frontend convolucional en fp32 |
| Idiomas soportados | en, es, de, it, fr, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8 + fp32); tokenizer incluido en `tokenizer/` |
| Tamano del repo | 1.9 GB |
| Tamano de artefactos | conv_frontend.onnx 44 MB, encoder.int8.onnx 183 MB, decoder.int8.onnx 756 MB, tokenizer 16 MB |
| Runtime | sherpa-onnx (probado con 2.0.4) |
| Modelo base | KittenML/kitten-asr-small-enhanced |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3-ASR: un frontend convolucional que procesa el audio, un encoder que lo proyecta a la dimension del modelo y un decoder Qwen3 con KV cache que genera texto autoregresivamente. KittenML renombro las clases del modelo original; los nombres de los pesos coinciden sin cambios, lo que permitio reutilizar el exportador oficial de sherpa-onnx (`scripts/qwen3-asr/export_onnx.py`, Apache-2.0) con tres ajustes: lectura de `thinker_config` (Kitten anida ahi la configuracion de Qwen3-ASR), escritura del decoder fp32 como datos externos al superar 2 GiB (3,0 GB) y un workaround para el dimensionado de protobuf.

El entrenamiento original de KittenML no se detalla en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). La innovacion tecnica del modelo es la "enriquecimiento del habla": genera etiquetas inline como `[Happy]...[/Happy]`, `[Accent='american-english']`, `[Pause_medium]`, `[Whispering]`, `(emphasis)` y eventos como `[laugh]`. Estas etiquetas son texto ordinario, no tokens especiales, y siempre se generan detras de un mensaje de sistema con el formato `Reference Transcript: {reference}\nEnriched Transcript:`.

## Capacidades

- Transcripcion de voz a texto en seis idiomas (en, es, de, it, fr, ru), con mejor calidad en ingles.
- Etiquetado de emociones inline (por ejemplo, `[Happy]...[/Happy]`).
- Marcado de acento (`[Accent='american-english']`).
- Marcado de enfasis con parentesis `(palabra)`.
- Marcado de pausas y delivery (`[Pause_medium]`, `[Whispering]`).
- Deteccion de eventos no verbales como risas (`[laugh]`).
- Funcionamiento en CPU sin PyTorch ni Python (via sherpa-onnx).
- Soporte de prompt de referencia (transcripcion previa) para mejorar la estabilidad de las etiquetas.
- No se menciona soporte de tool calling, agentes ni vision.

## Casos de uso

- Subtitulado enriquecido: generar subtitulos que incluyan emocion, enfasis y pausas, utiles para accesibilidad y para produccion audiovisual, aprovechando que las etiquetas son texto plano facil de postprocesar.
- Analisis de llamadas de atencion al cliente: transcribir conversaciones y extraer senales de emocion y delivery para control de calidad, con despliegue en CPU sin GPU dedicada.
- Investigacion en paralinguistica: obtener anotaciones automaticas de emocion y acento sobre corpus de audio para estudios linguisticos, dado que el modelo emite las etiquetas de forma explicita.
- Transcripcion on-premise en entornos sin GPU: el modelo corre con sherpa-onnx en CPU (probado en x86-64, 4 nucleos), lo que facilita despliegues en servidores modestos o dispositivos edge.
- Generacion de datos para TTS expresivo: usar las transcripciones enriquecidas como referencia para entrenar o condicionar sintesis de voz con marcado de emocion y pausas.
- Preprocesado de audio para pipelines de analisis: segmentar clips de hasta ~30 s y obtener transcripcion con metadatos de delivery para indexacion o busqueda.
- Transcripcion multilingue basica en aplicaciones de notas de voz, con la advertencia de que la calidad fuera del ingles es inferior segun el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (WER, MMLU, etc.) en la informacion disponible. El autor proporciona pruebas de paridad y de cuantizacion:

| Prueba | Resultado |
|---|---|
| Paridad exportacion fp32 ONNX vs PyTorch (frontend conv) | diferencia maxima 3e-6 |
| Paridad exportacion fp32 ONNX vs PyTorch (encoder) | diferencia maxima 1e-6 |
| Paridad exportacion fp32 ONNX vs PyTorch (logits decoder) | diferencia maxima 1,2e-4, mismo argmax |
| int8, clip 1 (LibriSpeech, 6,6 s, ingles) | identico a PyTorch |
| int8, clip 2 (5,5 s, voz expresiva sintetica) | etiquetas presentes; ultimas palabras difieren de PyTorch (ruido de cuantizacion) |
| F1 de etiquetas int8 vs bf16 (reportado por KittenML) | 0,95 |

El autor indica que el int8 desplaza mas los marcados de enfasis, pausas y delivery que las palabras, y que mantener el `lm_head` en fp32 no corrigio la diferencia en el clip 2. No se probaron Windows, macOS, GPU, otras versiones de sherpa-onnx, clips de mas de 7 s, otros idiomas ni habla emocional humana real.

## Requisitos de hardware

- VRAM/RAM: el modelo completo en int8 ocupa aproximadamente 1 GB en disco (44 + 183 + 756 MB); en ejecucion en CPU el consumo de memoria es del orden de 1-2 GB, aunque no se especifica cifra exacta.
- GPU: no probado en GPU segun el autor; el diseno apunta a CPU.
- Consumer GPU: al ser un modelo pequeno (782 M) cabria en cualquier GPU consumer, pero no hay datos de rendimiento en GPU.
- Despliegue: sherpa-onnx (probado con 2.0.4) mediante el binario `sherpa-onnx-offline` o el script `export/test_with_kitten_prompt.py`. Requiere `pip install sherpa-onnx soundfile numpy`.
- Latencia y throughput: no disponibles; las pruebas se hicieron en Linux x86-64, CPU, 4 nucleos, sin cifras de tiempo.
- Limitacion de longitud: `--qwen3-asr-max-total-len=1024` y `--qwen3-asr-max-new-tokens=384`; clips de mas de ~30 s deben dividirse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kitten-ASR Small Enhanced (este, ONNX int8) | 782 M | 1024 tokens | en, es, de, it, fr, ru | Apache-2.0 | ONNX int8 | Etiquetas de emocion/acento/delivery; CPU via sherpa-onnx |
| KittenML/kitten-asr-small-enhanced (original) | 782 M | no disponible | en, es, de, it, fr, ru | Apache-2.0 | PyTorch (bf16/fp32), int8 e int4 GPTQ propios | Requiere PyTorch; referencia de calidad |
| Whisper (variantes small/medium) | 244 M / 769 M | 1500 posiciones (~30 s) | multilingue | MIT/Apache-2.0 | multiples (incl. ONNX, GGUF) | ASR estandar sin etiquetas de emocion; ampliamente soportado |
| Qwen3-ASR (base arquitectonica) | no disponible | no disponible | no disponible | no disponible | no disponible | Arquitectura de la que deriva Kitten-ASR |

La comparacion con Whisper es orientativa: no hay datos de WER publicados para Kitten-ASR en la informacion disponible, por lo que no puede afirmarse superioridad o inferioridad en precision de transcripcion.

## Limitaciones y advertencias

- Conversion no oficial: realizada por un tercero, no es un release de KittenML; los creditos del modelo pertenecen a KittenML.
- Calidad desigual por idioma: el ingles funciona mejor; espanol, aleman, italiano, frances y ruso estan listados como soportados pero no fueron probados en esta conversion.
- No probado en Windows, macOS ni GPU; solo Linux x86-64 con sherpa-onnx 2.0.4.
- Limite de longitud: clips de mas de ~30 s requieren segmentacion; el decoder no admite mas de 1024 tokens en total.
- Ruido de cuantizacion: el int8 altera marcados de enfasis, pausas y delivery mas que las palabras; se observaron diferencias en las ultimas palabras de un clip expresivo.
- Dependencia del prompt: las etiquetas se generan con menos estabilidad si no se pasa el mensaje de sistema `Reference Transcript: ...\nEnriched Transcript:` via `--qwen3-asr-hotwords`; no se verifico token a token que coincida con el prompt de kittenml.
- No probado con habla emocional humana real, solo con clips sinteticos y de LibriSpeech.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero inherente a modelos generativos; las etiquetas de emocion son predicciones, no mediciones.
- Licencia Apache-2.0 permite uso comercial, pero al ser una conversion de terceros conviene verificar los terminos del modelo base.
- Los propios builds int8 e int4 GPTQ de KittenML no pudieron reutilizarse; esta cuantizacion es distinta y sus resultados no son directamente comparables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rsxdalv/kitten-asr-small-enhanced-onnx
- Modelo base: https://huggingface.co/KittenML/kitten-asr-small-enhanced
- KittenML (GitHub): https://github.com/KittenML/KittenTTS
- sherpa-onnx (GitHub): https://github.com/k2-fsa/sherpa-onnx
- Exportador Qwen3-ASR de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/blob/a6c85a24d201c8665ec1129d17396fbbb1040548/scripts/qwen3-asr/export_onnx.py
