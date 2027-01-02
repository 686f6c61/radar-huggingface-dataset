# strickvl/khuskhus-asr

## Resumen

KhusKhus (खुसखुस) es un modelo de reconocimiento automático del habla (ASR) para nepalí desarrollado por strickvl, presentado como un ajuste fino de TinyASR de TelegramMessenger. Su objetivo es transcribir voz en nepalí a texto en escritura devanagari de forma totalmente offline sobre CPU, con un peso de solo 35,27 MiB (53,08 MiB incluyendo los ficheros del modelo de lenguaje offline), lo que lo hace apto para dispositivos con recursos muy limitados.

El modelo emplea la arquitectura TinyASR (runtime propio basado en Rust) con cuantización int4 y soporta tanto transcripción por ficheros como decodificación en streaming en fragmentos de 320 ms. Sobre las 726 grabaciones de test de FLEURS en nepalí, reduce la tasa de error de palabra (WER) del 32,66 % del TinyASR-ne original al 23,80 % en modo fichero y al 20,85 % con re-scoring offline, una mejora de entre 7 y 9 puntos porcentuales.

Es relevante ahora porque demuestra que es posible obtener transcripción de calidad razonable en un idioma de bajos recursos como el nepalí sin GPU y sin conexión, con un paquete de inferencia de decenas de megabytes. El modelo está publicado con licencia CC-BY-SA-4.0 y su receta de entrenamiento e inferencia es abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyASR (ZapFormer), runtime propio en Rust |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa audio en fragmentos de 320 ms en modo streaming) |
| Tipos de cuantizacion | int4 |
| Idiomas soportados | nepalí (ne) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | .tzf.gz (runtime TinyASR); no compatible con Transformers |

## Arquitectura y entrenamiento

KhusKhus es un ajuste fino (finetune) de TelegramMessenger/TinyASR, un modelo compacto etiquetado con la arquitectura ZapFormer y cuantizado a int4. Los pesos se distribuyen en formato `.tzf.gz`, que requiere el runtime TinyASR (Rust, Cargo) y no puede cargarse con una pipeline estándar de Transformers. La inferencia incluye un detector de voz Silero de 2,10 MiB descargado en la instalación, y el pipeline completo funciona offline una vez instalado.

El entrenamiento utilizó los siguientes conjuntos de datos: google/fleurs, ai4bharat/IndicVoices, kiranpantha/no-filter-raw-NepaliParliamentDSv2 y ai4bharat/IndicCorpV2. La selección de pesos y ajustes se realizó sobre 305 grabaciones de desarrollo de FLEURS en nepalí. No se detalla en la información disponible el número de tokens de audio, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. El modo offline añade un trigrama aprendido del mismo texto y un modelo de lenguaje neuronal para re-scoring, además de un modelo de lenguaje nepalí opcional para elegir la mejor hipótesis entre alternativas.

## Capacidades

- Transcripción de voz en nepalí a texto devanagari, en modo fichero y en modo streaming (fragmentos de 320 ms).
- Decodificación con beam search (ancho 4 por defecto en modo fichero; hasta beam 32 y 64 candidatos en la evaluación offline).
- Re-scoring offline con trigrama y modelo de lenguaje neuronal.
- Segmentación opcional por pausas (`--split-on-pauses`) para ficheros largos con silencios de al menos 0,8 segundos.
- Detección de voz integrada (Silero) para localizar actividad vocal.
- Ejecución offline en CPU, sin GPU ni conexión a red tras la instalación.
- Salida en JSON con metadatos como `segment_count` y contadores de vista previa en streaming.
- No soporta identificación de hablantes, traducción ni certificación de exactitud de la transcripción.

## Casos de uso

- Transcripción privada de entrevistas y notas de voz: el modelo procesa ficheros de audio localmente en CPU con 53 MiB de pesos, lo que permite transcribir grabaciones personales sin enviar datos a servicios en la nube.
- Borradores de búsqueda y notas personales: al ser offline y ligero, puede integrarse en herramientas de escritorio para indexar audio en nepalí y permitir búsquedas textuales sobre las transcripciones.
- Procesamiento de audio largo con pausas: con `--split-on-pauses` se realizan pasadas independientes a cada lado de pausas de 0,8 s, útil para entrevistas y sesiones parlamentarias (el modelo se entrenó con el dataset del parlamento nepalí).
- Streaming en tiempo real: el modo stream reproduce audio en fragmentos de 320 ms y devuelve transcripciones preliminares, adecuado para subtitulado aproximado o monitorización en directo en dispositivos de bajos recursos.
- Evaluación comparativa de ASR en idiomas de bajos recursos: el paquete incluye receta de entrenamiento y resultados medidos sobre FLEURS, lo que permite reproducir y comparar con otros reconocedores compactos.
- Integración en dispositivos embebidos: al ejecutarse en CPU con un runtime Rust y pesos int4, puede desplegarse en equipos sin GPU para aplicaciones de accesibilidad o dictado en nepalí.

## Benchmarks y rendimiento

Evaluación sobre las 726 grabaciones de test de Nepali FLEURS (13.385 palabras, 343 prompts distintos; etiquetadas todas como voz masculina):

| Decodificador CPU | Errores de palabra | WER | CER |
|---|---:|---:|---:|
| TinyASR-ne, fichero | 4.372 | 32,66 % | 12,75 % |
| KhusKhus, fichero | 3.185 | 23,80 % | 7,92 % |
| KhusKhus, stream final | 3.190 | 23,83 % | 7,94 % |
| TinyASR-ne, búsqueda offline equivalente | 3.755 | 28,05 % | 11,57 % |
| KhusKhus, re-scoring offline | 2.791 | 20,85 % | 7,35 % |

La mejora de TinyASR-ne a KhusKhus fue de −8,87 puntos porcentuales en modo fichero y de −7,20 con scoring offline; los intervalos bootstrap pareados al 95 % fueron de −9,91 a −7,86 y de −8,27 a −6,21, respectivamente (10.000 remuestreos agrupados por prompt). En los 193 clips con dígitos o letras latinas, el WER offline fue del 25,33 %, frente al 19,05 % en los otros 533. La evaluación normaliza a NFC, pasa dígitos devanagari a ASCII, ignora controles de formato y separa la puntuación; los errores de carácter cuentan puntos de código Unicode, incluidos espacios.

## Requisitos de hardware

- VRAM estimada: 0 MiB, ya que la inferencia está diseñada para CPU; el decodificador, el audio y los buffers de trabajo usan memoria adicional no cuantificada en la documentación.
- Peso en disco: 35,27 MiB del modelo de voz, 53,08 MiB incluyendo los ficheros del modelo de lenguaje offline y 2,10 MiB del detector de voz Silero.
- GPU recomendadas: no aplica; el modelo está pensado para CPU.
- Cabe en cualquier equipo con macOS o Linux, Bash, uv, Rust estable con Cargo, Git, curl y gzip.
- Opciones de despliegue: runtime TinyASR (obligatorio) mediante el CLI `scripts/transcribe.py`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se indica que el modo streaming trabaja en fragmentos de 320 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER en Nepali FLEURS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KhusKhus (strickvl) | no disponible (35,27 MiB int4) | no disponible | 23,80 % (20,85 % con rescoring) | CC-BY-SA-4.0 | Hugging Face / GitHub |
| TinyASR-ne (TelegramMessenger) | no disponible | no disponible | 32,66 % | no disponible | Hugging Face |
| TinyASR-ne con búsqueda offline | no disponible | no disponible | 28,05 % | no disponible | no disponible |
| Otros reconocedores compactos nepalíes | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es contra TinyASR-ne y su variante con búsqueda offline equivalente, ambos evaluados con la misma metodología.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para nepalí; no traduce ni soporta otros idiomas.
- El test de evaluación cubre solo habla leída y todas las grabaciones están etiquetadas como voz masculina, por lo que el rendimiento en habla espontánea, femenina o con acento marcado no está medido.
- En clips con dígitos o letras latinas el WER sube al 25,33 %; no hay formato fiable para palabras inglesas en escritura latina.
- La salida es texto plano con puntuación y mayúsculas inconsistentes; no identifica hablantes.
- Riesgo de alucinación y errores en nombres propios, números, acrónimos y límites de palabra; se recomienda revisar contenido importante contra la grabación.
- El detector de voz puede perder pausas o partir frases en lugares incorrectos en modo `--split-on-pauses`.
- El modo streaming puede cambiar hipótesis anteriores en la pasada final.
- La licencia CC-BY-SA-4.0 impone atribución y compartir igual, lo que debe revisarse antes de uso comercial o de integrar el modelo en productos derivados.
- No es compatible con pipelines estándar de Transformers ni con servidores de inferencia convencionales; requiere el runtime TinyASR en Rust y, para el setup, conexión a red para descargar dependencias.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strickvl/khuskhus-asr
- Pesos de voz: https://huggingface.co/strickvl/khuskhus-asr/resolve/main/models/khuskhus-ne.tzf.gz
- Código y receta de entrenamiento: https://github.com/strickvl/khuskhus-asr
- Resultados de test: https://github.com/strickvl/khuskhus-asr/blob/main/docs/results.md
- Baselines históricos: https://github.com/strickvl/khuskhus-asr/blob/main/docs/baselines.md
- Quickstart en GitHub: https://github.com/strickvl/khuskhus-asr#transcribe-a-recording
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset FLEURS (ne_np): https://huggingface.co/datasets/google/fleurs/tree/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/ne_np
