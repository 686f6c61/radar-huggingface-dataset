# ttv20/zipformer2-he-personal-v6

## Resumen

Zipformer2-he-personal-v6 es un modelo de reconocimiento automatico del habla (ASR) en hebreo, derivado mediante ajuste fino de `ivrit-ai/zipformer2-66m-streaming-he`, a su vez basado en el Zipformer2 de Yakov Kolani. Lo publica el usuario ttv20 como un paquete de exportaciones ONNX en INT8 pensadas para `sherpa-onnx`, con soporte de decodificacion en streaming (chunk 64, contexto izquierdo 512, beam 16) y de transcripcion offline de ficheros. El modelo esta orientado a dictado personal y a reconocimiento de habla en tiempo real, resolviendo el problema de una ASR hebrea ligera y ejecutable en local.

La relevancia de esta version (denominada 20/90) reside en la combinacion de pesos: el encoder emplea un 20 % de pesos ajustados y un 80 % de los originales, mientras que decoder y joiner usan un 90 % ajustado y un 10 % original. Segun el autor, esta interpolacion reduce el error semantico estimado de 6,08 % a 5,46 % de media (mejora relativa del 10,3 %) sobre seis conjuntos publicos. El repositorio ocupa 0,3 GB e incluye varias distribuciones (Live 20/90, General 20/90, Dictation, Soup y Soup Live).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (transformer con atencion eficiente por bloques), exportado a ONNX |
| Parametros totales | 66 M (segun el modelo base `zipformer2-66m-streaming-he`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; en streaming, chunk 64 frames y contexto izquierdo 512 |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | hebreo (he) e ingles (en) |
| Licencia | `zipformer-v6-source-notices` (licencia "other" con avisos de fuentes en `LICENSE.md`) |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo es una instancia de Zipformer2, una arquitectura de tipo transformer con mecanismos de atencion eficientes y escalado de bloques, adaptada originalmente para ASR streaming. Se exporta a ONNX con cuantizacion INT8 para su ejecucion con `sherpa-onnx`, tanto en modo incremental (streaming) como en modo offline sobre ficheros de audio.

El ajuste fino parte del checkpoint `ivrit-ai/zipformer2-66m-streaming-he`. Segun la model card, el checkpoint adaptado promedia tres ejecuciones de ajuste fino con pesos iguales, que emplean CTC auxiliar y aumento de longitud, reequilibrado de dominios o ejemplos adicionales de CoSIH. La variante Dictation anade dos epocas con una mezcla del 25 % de dictado. La version 20/90 combina pesos del modelo base y del ajustado por interpolacion de parametros (20/80 en el encoder, 90/10 en decoder y joiner), sin entrenamiento adicional para la exportacion offline General. No se detallan el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Reconocimiento automatico del habla en hebreo (y soporte declarado de ingles).
- Decodificacion en streaming incremental: chunk 64, contexto izquierdo 512, beam 16.
- Transcripcion offline de ficheros de audio grabados.
- Deteccion de actividad de voz (VAD) compatible con Silero VAD en el flujo de streaming.
- Gestion del final de locucion mediante 1,6 s de silencio de relleno que mejora la exactitud de la ultima palabra.
- Integracion con `sherpa-onnx` mediante API de flujo (`accept_waveform`, `input_finished`, `decode_stream`).

## Casos de uso

- Dictado personal en escritorio: la variante Dictation puede transcribir voz a texto en local con un modelo de 66 M en INT8, sin dependencia de la nube.
- Reconocimiento en tiempo real para aplicaciones interactivas: la variante Live 20/90 procesa audio por bloques con chunk 64 y beam 16, adecuada para asistencia por voz embebida.
- Transcripcion de mensajes de audio: la model card indica que Dictation esta orientada tambien a mensajes entrantes, con la mejor media de error semantico estimado en dos conjuntos personales.
- Transcripcion por lotes de grabaciones externas: la variante General 20/90 esta disenada para habla grabada de fuentes desconocidas.
- Integracion en pipelines de `sherpa-onnx`: las exportaciones ONNX INT8 permiten desplegar ASR en dispositivos con recursos limitados (CPU o GPU modesta).
- Aplicaciones hebreas con soporte puntual de ingles: el modelo declara ambos idiomas y puede cubrir turnos con terminologia en ingles.
- Evaluacion y comparacion de modelos ASR: el repositorio incluye un informe de comparacion en hebreo (`v6-benchmarks.zip`) para reproducir los analisis.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card se refieren a comparaciones internas entre variantes, no a benchmarks estandar tipo MMLU o HumanEval (son irrelevantes para ASR).

| Metrica | Resultado |
|---|---|
| Error semantico estimado medio (6 datasets publicos) | 5,46 % en 20/90 frente a 6,08 % en el modelo original (mejora relativa 10,3 %) |
| Ultima palabra coincidente, padding 0,5 s (7.368 clips) | 41,3 %; 54 salidas vacias; WER medio 16,35 % |
| Ultima palabra coincidente, padding 1,6 s (Live 20/90) | 87,1 %; 1 salida vacia; WER medio 12,25 % |

El autor advierte que estos resultados son estimaciones basadas en comparacion de textos y que la variante se selecciono sobre esos mismos conjuntos, por lo que puede existir sesgo de seleccion.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; el modelo base tiene 66 M de parametros y los pesos se distribuyen en INT8, con un repositorio total de 0,3 GB.
- GPU recomendadas: no especificadas; por tamano, puede ejecutarse en CPU y en GPUs consumer.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con unos pocos cientos de MB de memoria libre (dato no confirmado en la informacion).
- Despliegue: `sherpa-onnx` (opcion principal documentada), con scripts `stream.py` y `transcribe.py` incluidos en los ZIP; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la configuracion de streaming usa chunk 64, contexto izquierdo 512 y beam 16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/streaming | Licencia | Disponibilidad |
|---|---|---|---|---|
| ttv20/zipformer2-he-personal-v6 | 66 M | chunk 64, contexto izquierdo 512 | zipformer-v6-source-notices | ONNX INT8 en Hugging Face |
| ivrit-ai/zipformer2-66m-streaming-he | 66 M | streaming (base de este modelo) | no disponible en la informacion | Hugging Face |
| thewh1teagle/zipformer2-66m-streaming-he | 66 M | streaming | no disponible en la informacion | Hugging Face |

No se dispone de datos comparativos con otros modelos ASR hebreos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `zipformer-v6-source-notices` ("other"): es necesario revisar `LICENSE.md` antes de un uso comercial, ya que incluye avisos de fuentes de los modelos base.
- El autor reconoce que la seleccion de la variante se hizo sobre los mismos conjuntos publicos empleados para evaluarla, lo que puede sobreestimar el rendimiento real.
- Los datos de error semantico son estimaciones por comparacion de textos, no metricas estandar verificadas externamente.
- El streaming requiere anadir 1,6 s de silencio al final de cada flujo; sin ese relleno la coincidencia de la ultima palabra cae al 41,3 %.
- Los scripts incluidos aplican el relleno automaticamente; anadirlo dos veces introduce un error de uso.
- Cobertura linguistica limitada a hebreo e ingles; no se documenta el comportamiento en otros idiomas ni en acentos o dominios muy alejados.
- No se han publicado datos de sesgos ni de tasas de alucinacion en la informacion disponible.
- El numero de descargas es 0 y el modelo es muy reciente (creado el 20 de diciembre de 2026), por lo que no existe validacion comunitaria independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ttv20/zipformer2-he-personal-v6
- Paquete Live 20/90: https://huggingface.co/ttv20/zipformer2-he-personal-v6/resolve/main/v6-zip-live-e20d90-int8.zip?download=true
- Paquete General 20/90: https://huggingface.co/ttv20/zipformer2-he-personal-v6/resolve/main/v6-zip-general-e20d90-offline-int8.zip?download=true
- Paquete Dictation: https://huggingface.co/ttv20/zipformer2-he-personal-v6/resolve/main/v6-zip-dictation-adaptive-int8.zip?download=true
- Paquete Soup Live: https://huggingface.co/ttv20/zipformer2-he-personal-v6/resolve/main/v6-zip-live-adaptive-int8.zip?download=true
- Informe de comparacion: https://huggingface.co/ttv20/zipformer2-he-personal-v6/resolve/main/v6-benchmarks.zip?download=true
- Demo Adva: https://adva.ttv20.com/
- Modelo base: https://huggingface.co/ivrit-ai/zipformer2-66m-streaming-he
- Modelo original: https://huggingface.co/thewh1teagle/zipformer2-66m-streaming-he
