# yzk9/whisper-ja-760M-ggml

## Resumen

whisper-ja-760M-ggml es una cuantización en formato GGML del modelo whisper-ja-760M, un ajuste fino de Whisper especializado en reconocimiento automático de voz (ASR) en japones. Lo publica el usuario yzk9 a partir del modelo base efwkjn/whisper-ja-760M, y esta pensado para ejecutarse en local con whisper.cpp en dispositivos de consumo, incluidos moviles Android.

El modelo resuelve la transcripcion de audio en japones a subtitulos sin depender de la nube, con un enfoque claro en aplicaciones de reproduccion de audio (el reproductor Yogurt para Android y la herramienta de escritorio KotobaSub). Su relevancia radica en que ofrece una alternativa ligera (452 MiB en Q4_0) para ASR japones offline, con verificacion de integridad mediante SHA-256 y licencia Apache 2.0.

La arquitectura subyacente es la de Whisper (transformer encoder-decoder con atencion, ~760M de parametros segun el nombre del modelo), convertida a GGML y cuantizada para inferencia en CPU/GPU via whisper.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), convertida a GGML |
| Parametros totales | ~760M (segun el nombre del modelo; no se detalla en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (452.4 MiB), Q8_0 (0.87 GB), F16 (1.62 GB) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 (modelo base); pesos originales OpenAI Whisper bajo MIT |
| Formato de pesos | GGML (.bin) para whisper.cpp |

## Arquitectura y entrenamiento

El modelo deriva de Whisper, la arquitectura encoder-decoder de OpenAI para reconocimiento de voz, en una variante de aproximadamente 760M de parametros. El ajuste fino original (efwkjn/whisper-ja-760M) especializa el modelo en transcripcion de japones. La version publicada aqui es una conversion a GGML y cuantizacion para whisper.cpp, no un entrenamiento nuevo.

La conversion restaura las posiciones originales de tokens usando el archivo `mapping.txt` del proyecto upstream, y la aplicacion Yogurt enmascara los tokens podados durante la decodificacion. No se proporcionan datos sobre el corpus de entrenamiento, numero de tokens, ni si hubo RLHF/DPO. La model card tampoco detalla innovaciones tecnicas adicionales mas alla de la cuantizacion GGML y la verificacion de integridad por SHA-256.

## Capacidades

- Reconocimiento automatico de voz (ASR) en japones con salida en japones.
- Generacion de subtitulos a partir de audio, con transcripcion alineada a la reproduccion.
- Ejecucion offline en dispositivo mediante whisper.cpp.
- Verificacion de integridad de archivos (tamano y SHA-256) para descargas.
- Integracion con reproductores y herramientas de subtitulado (Yogurt, KotobaSub).
- No se documentan capacidades de tool calling, agentes, vision, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Subtitulado offline de audio en japones en Android: el reproductor Yogurt usa el modelo para transcribir cerca de la posicion de reproduccion, permitiendo escuchar y releer lineas de audio dojin sin conexion.
- Subtitulado de escritorio: KotobaSub descarga el GGML en el primer uso (Q8_0 por defecto, F16 disponible) para generar subtitulos en japones de archivos locales.
- Transcripcion de contenido de audio en japones en entornos sin internet: al ejecutarse con whisper.cpp, el modelo procesa audio localmente sin enviar datos a la nube.
- Integracion en pipelines de accesibilidad: generacion de subtitulos para videos o podcasts en japones en dispositivos de consumo con recursos limitados.
- Prototipado de aplicaciones ASR en japones: el formato GGML permite probar rapidamente el modelo en CPU o GPU modesta con whisper.cpp antes de escalar a un modelo mayor.
- Archivado y busqueda de audio: transcripcion de bibliotecas de audio en japones para indexar y localizar fragmentos por texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_0 ~452 MiB, Q8_0 ~0.87 GB, F16 ~1.62 GB (tamanos de archivo; el consumo real depende de la implementacion de whisper.cpp).
- GPU recomendadas: no se especifican; al ser GGML/whisper.cpp, el modelo puede ejecutarse en CPU y en GPU de consumo.
- Cabe en GPU de consumo: si, en tarjetas con al menos ~2 GB de memoria para F16 y menos para cuantizaciones Q4_0/Q8_0; tambien en moviles Android (caso de uso declarado).
- Opciones de despliegue: whisper.cpp (formato nativo), aplicaciones Yogurt (Android) y KotobaSub (escritorio); otras herramientas compatibles con GGML no se mencionan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-ja-760M-ggml (este) | ~760M | no disponible | no disponible | Apache 2.0 | GGML para whisper.cpp |
| whisper-ja-51M-ggml (yzk9) | ~51M | no disponible | no disponible | no disponible en la ficha | GGML para whisper.cpp |
| whisper-large-v2-translate-zh-v0.2-st-ggml (yzk9) | large-v2 (tamano no detallado) | no disponible | no disponible | no disponible en la ficha | GGML para whisper.cpp |
| Whisper original de OpenAI | 39M–1550M (segun variante) | 30 s de audio por ventana | no disponible | MIT | amplia |

Los modelos comparables listados son otros GGML del mismo autor; no se dispone de datos de benchmarks para comparar rendimiento.

## Limitaciones y advertencias

- Solo soporta japones; no se documenta multilingue.
- No hay benchmarks publicados que permitan evaluar la precision frente a otros modelos.
- El modelo base proviene de un ajuste fino comunitario (efwkjn), no de OpenAI; la calidad del fine-tuning no esta verificada en la model card.
- La conversion GGML restaura posiciones de tokens con `mapping.txt` y requiere enmascarar tokens podados durante la decodificacion; un uso incorrecto de la integracion puede degradar la salida.
- Riesgo de alucinacion inherente a los modelos ASR, especialmente en audio con ruido o poco claro; no se documentan medidas de mitigacion.
- La licencia Apache 2.0 aplica al modelo base; los pesos originales de Whisper estan bajo MIT. Debe respetarse ambas.
- La ficha registra 0 descargas y 0 likes, lo que indica un modelo muy reciente o poco adoptado; no hay evidencia de uso en produccion.
- No se documentan sesgos conocidos especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yzk9/whisper-ja-760M-ggml
- Modelo base: https://huggingface.co/efwkjn/whisper-ja-760M/tree/c20dcc99c561d20f2fa20986bb82f3fbc1dde16c
- Descarga Q4_0: https://huggingface.co/yzk9/whisper-ja-760M-ggml/resolve/main/whisper-ja-760M-q4_0.bin
- Descarga Q8_0: https://huggingface.co/yzk9/whisper-ja-760M-ggml/resolve/main/whisper-ja-760M-q8_0.bin
- Descarga F16: https://huggingface.co/yzk9/whisper-ja-760M-ggml/resolve/main/whisper-ja-760M-f16.bin
- Checksums SHA-256: https://huggingface.co/yzk9/whisper-ja-760M-ggml/blob/main/SHA256SUMS
- Yogurt (Android player): https://github.com/ribeye0/yogurt-player
- whisper-ja-51M-ggml: https://huggingface.co/yzk9/whisper-ja-51M-ggml
- whisper-large-v2-translate-zh-v0.2-st-ggml: https://huggingface.co/yzk9/whisper-large-v2-translate-zh-v0.2-st-ggml
