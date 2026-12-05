# ozankaraali/qitv-asr-tr-moonshine-small

## Resumen

QiTV ASR: Turkish Moonshine Small es un modelo de reconocimiento automatico de voz (ASR) para turco, con soporte tambien de ingles, desarrollado por ozankaraali como parte del proyecto QiTV, una aplicacion de subtitulos en tiempo real que se ejecuta localmente en el equipo del usuario. El modelo parte de Moonshine Streaming Small de moonshine-ai y ha sido entrenado adicionalmente con unas 7.700 horas de habla turca, en su mayor parte conversacional.

Su proposito principal es generar subtitulos en vivo para dialogos de television turca, ejecutandose sin conexion en una CPU ordinaria, pensado para equipos donde el modelo mediano (qitv-asr-tr-moonshine-mid) resulta demasiado lento. Ofrece texto con mayusculas y puntuacion, y esta optimizado para el domino de series y dramas turcos, donde supera a otros cuatro modelos turcos abiertos comparados (14,3 % de WER frente a 19,2 %-26,2 %). Tiene 117,5 millones de parametros y licencia CC BY 4.0, lo que permite uso comercial sin coste solo con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moonshine Streaming (encoder-decoder para ASR streaming) |
| Parametros totales | 117.458.744 (según safetensors; el modelo base contado igual tiene 140M por vocabulario mayor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | segmentos de habla de hasta unos 25 segundos (audio de 16 kHz mono) |
| Tipos de cuantizacion | fp32 (safetensors) e int8 (ONNX, pesos sin signo) |
| Idiomas soportados | turco (tr) e ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (PyTorch/Transformers) y ONNX (encoder + decoder merged, int8) |

## Arquitectura y entrenamiento

El modelo se basa en Moonshine Streaming Small, una arquitectura encoder-decoder para ASR con capacidad de transcripcion en flujo (streaming), alternativa ligera a modelos tipo Whisper. El autor lo ha sometido a entrenamiento adicional (fine-tuning) con aproximadamente 7.700 horas de habla turca, mayoritariamente conversacional, lo que lo especializa en dialogo de television y habla espontanea en lugar de habla leida.

El resultado conserva la salida bilingue turco-ingles del modelo base y usa un vocabulario SentencePiece de 10.623 piezas turcas e inglesas. Ademas, el repositorio incluye un modelo de lenguaje LSTM de dos capas (estado oculto de dimension 1408, exportado con eje de batch dinamico) sobre el mismo vocabulario, destinado a beam search para elegir entre lecturas acusticamente similares la que resulta mas plausible en turco. No se ha publicado informacion sobre el uso de tecnicas como RLHF (no aplicable a ASR) ni sobre la composicion detallada del dataset.

## Capacidades

- Transcripcion de voz a texto en turco, optimizada para dialogo de television y series turcas (14,3 % de WER en su test "Drama A").
- Transcripcion de voz en ingles (heredada del modelo base Moonshine).
- Transcripcion de letras cantadas, donde tambien supera a los modelos turcos abiertos comparados.
- Salida lista para subtitulos: texto con mayusculas y puntuacion, numeros escritos en palabras ("on yedi") con scripts de conversion a digitos ("saat on beş otuzda" → "saat 15.30'da") y palabrotas transcritas tal como se dicen.
- Ejecucion offline en CPU mediante archivos ONNX int8 con sherpa-onnx, sin envio de audio a servidores.
- Compatible con la libreria Transformers de Hugging Face (clase MoonshineStreamingForConditionalGeneration) para uso en PyTorch.
- Pesos, archivos ONNX y scripts de entrenamiento y evaluacion publicos para fine-tuning propio.
- Soporte de beam search con modelo de lenguaje LSTM int8 incluido en el repositorio.

## Casos de uso

- **Subtitulos en vivo para television y streaming locales:** el caso de uso original (QiTV). El modelo transcribe dialogo turco en tiempo real en el dispositivo del espectador, sin conexion ni coste por minuto, ideal para personas sordas o con dificultades auditivas.
- **Subtitulado de series y dramas turcas:** su especializacion en habla conversacional turca lo hace mas preciso que otros modelos abiertos turcos precisamente en dialogo de ficcion.
- **Transcripcion en equipos antiguos o sin GPU:** los archivos int8 se leen con exactitud incluso en procesadores x86 sin VNNI, por lo que sirve en portatiles antiguos donde otros modelos son demasiado lentos.
- **Aprendizaje del turco:** los subtitulos generados ayudan a estudiantes del idioma a seguir contenido turco; la salida con puntuacion y mayusculas facilita la lectura.
- **Transcripcion bilingue turco-ingles:** un unico modelo cubre mezclas o contenido en ambos idiomas sin necesidad de deteccion de idioma previa.
- **Integracion en aplicaciones de notas o dictado offline:** mediante sherpa-onnx o Transformers, puede incorporarse a apps que transcriban audio localmente garantizando privacidad (el audio nunca sale del equipo).
- **Base para fine-tuning:** los pesos, scripts de entrenamiento y evaluacion publicos permiten adaptarlo a dominios concretos (call centers, podcasts, medicina) con datos propios.

## Benchmarks y rendimiento

El autor publica resultados propios de evaluacion en dominios turcos, comparando con cuatro modelos turcos abiertos. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, etc.), algo no aplicable a un modelo de ASR.

| Dominio / prueba | qitv-asr-tr-moonshine-small | Modelos turcos abiertos comparados (mihu-v2, zipformer-asr-turkish-v1, ufakzeka-kulak, balbal-v2) |
|---|---|---|
| Dialogo de drama turco (WER, test "Drama A") | 14,3 % | 19,2 % – 26,2 % |
| Letras cantadas | mejor de los comparados (sin cifra publicada) | — |
| Habla leida y noticias | peor que varios comparados; mihu-v2 es el mas preciso (sin cifras publicadas) | — |

## Requisitos de hardware

- **VRAM / memoria:** diseñado para ejecutarse sin GPU; con los archivos ONNX int8 (75 MB encoder + 69 MB decoder, mas 56 MB de LM opcional) funciona en CPU ordinaria con RAM modesta. No se ha publicado un consumo de memoria concreto.
- **GPU recomendadas:** no necesita GPU; si se usa en PyTorch fp32 (471 MB de checkpoint), cualquier GPU de consumo moderna lo ejecuta con holgura.
- **Consumer GPU:** sobrado para cualquier GPU actual; el objetivo de diseño es CPU-only.
- **Opciones de despliegue:** sherpa-onnx 2.0.1 (via `OfflineRecognizer.from_moonshine_v2`, el metodo usado por QiTV), Hugging Face Transformers 5.22.1 (PyTorch). No se menciona soporte en vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput:** especificados implicitamente como "mas rapido que el modelo mediano" y apto para subtitulos en vivo en CPU; no hay cifras concretas de RTF publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Fortaleza | Licencia |
|---|---|---|---|---|
| qitv-asr-tr-moonshine-small | 117,5M | tr, en | Dialogo de TV turco (14,3 % WER Drama A), CPU offline, streaming | CC BY 4.0 |
| qitv-asr-tr-moonshine-mid (hermano) | ~el doble (no disponible en cifras) | tr, en | Mas preciso, pero mas lento en CPU | CC BY 4.0 (segun model card del hermano) |
| mihuai/turkish-stt-66m-v2 | 66M | tr | El mas preciso en habla leida y noticias | no disponible |
| zipformer-asr-turkish-v1 / ufakzeka-kulak / balbal-v2 | no disponible | tr | Mas precisos en habla leida; detras en dialogo y canto | no disponible |
| moonshine-ai/moonshine-streaming-small (base) | 140M (mismo conteo) | en (+tr tras fine-tune) | Modelo base generico, sin especializacion turca | no disponible en esta ficha |

## Limitaciones y advertencias

- En habla leida y noticias, varios modelos turcos abiertos son mas precisos; el propio autor lo reconoce y recomienda mihu-v2 para ese dominio.
- Los segmentos de audio no deben superar unos 25 segundos: en segmentos mucho mas largos, la decodificacion puede empezar a repetirse; conviene cortar el audio en pausas (idealmente con un VAD).
- Al ser un modelo entrenado sobre todo con habla conversacional turca, puede rendir peor en acentos, ruido de fondo o dominios no representados en sus 7.700 horas; no se han documentado sesgos especificos.
- Riesgo de alucinacion tipico de ASR encoder-decoder (repeticiones en segmentos largos); no hay metricas de alucinacion publicadas.
- El texto de salida escribe los numeros en palabras; para mostrar digitos hace falta el script de conversion incluido en el repositorio.
- Licencia CC BY 4.0: permite uso comercial sin coste, pero exige atribucion al autor.
- El modelo de lenguaje para beam search (`lm/lm.int8.onnx`) es opcional y su integracion depende de sherpa-onnx; sin el, la precision en lecturas ambiguas puede ser menor.
- Proyecto de autor individual con descargas todavia bajas (118); conviene validar estabilidad y soporte antes de uso en produccion critico.

## Enlaces

- Model card: https://huggingface.co/ozankaraali/qitv-asr-tr-moonshine-small
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming-small
- Modelo hermano (mediano): https://huggingface.co/ozankaraali/qitv-asr-tr-moonshine-mid
- Modelo hermano (FastConformer streaming turco): https://huggingface.co/ozankaraali/qitv-asr-tr-conformer
- Repositorio del proyecto QiTV: https://github.com/ozankaraali/QiTV
- Scripts de entrenamiento y evaluacion: https://github.com/ozankaraali/qitv-asr
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo comparado mihu-v2: https://huggingface.co/mihuai/turkish-stt-66m-v2
