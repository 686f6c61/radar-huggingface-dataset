# strangelab/Cohere-Transcribe-2.0-Nano-Voxtype-GGUF

## Resumen

Cohere-Transcribe-2.0-Nano-Voxtype-GGUF es una cuantización GGUF del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario strangelab y optimizada para su uso dentro de Voxtype, una aplicación de dictado offline para Linux. El paquete reduce el modelo base a un único archivo de 371 MB en cuantización Q4_K-Q8_0, pensado para ejecutarse sin servidor separado en equipos ARM64 y x86 con memoria limitada.

El modelo resuelve transcripción de voz a texto multilingüe (inglés, alemán, francés y español) en local, con un enfoque práctico: menos huella de disco y de memoria que la variante Q8 incluida en el catálogo de Voxtype (528 MB), a cambio de seleccionar el idioma de forma explícita en la configuración en lugar de usar el selector de bandeja. Con 456 millones de parámetros, es un modelo pequeño orientado a dictado de escritorio, no a transcripción de grandes volúmenes en servidor.

Su relevancia actual radica en que demuestra que un ASR multilingüe de calidad razonable (WER agregado del 2,744 % en el conjunto de pruebas del autor) puede caber en menos de 400 MB y ejecutarse íntegramente offline en un portátil ARM64, con licencia Apache 2.0 y sin dependencias de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento automático del habla; arquitectura interna del base no detallada en la información proporcionada) |
| Parametros totales | 456.018.823 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K-Q8_0 (cuantización mixta: Q4_K para la mayoría de tensores y Q8_0 para los sensibles) |
| Idiomas soportados | inglés (en), alemán (de), francés (fr), español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 371 MB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0-nano, más allá de que se trata de un modelo de reconocimiento automático del habla con 456 millones de parámetros. Esta ficha es una cuantización GGUF del modelo base, no un modelo entrenado desde cero: el autor ha convertido los pesos originales a formato GGUF con cuantización mixta Q4_K-Q8_0 para reducir el tamaño en disco un 29,7 % respecto a la variante Q8 del catálogo de Voxtype (371 MB frente a 528 MB).

Tampoco se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de ajuste. La model card del autor se centra en la integración con Voxtype 1.4.4/1.4.5 y 2.0.0 RC5 en Debian ARM64 y Apple silicon, y en las pruebas comparativas entre esta cuantización y la Q8.

## Capacidades

- Transcripción de voz a texto (speech-to-text) offline en cuatro idiomas: inglés, alemán, francés y español.
- Dictado en tiempo real dentro de Voxtype, sin servidor separado ni conexión a internet.
- Selección explícita de idioma mediante configuración (`voxtype config set cohere.language en|de|fr|es`), necesaria porque el selector de bandeja no reconoce el nombre de archivo de esta cuantización.
- Transcripción de archivos WAV mono a 16 kHz mediante el comando `voxtype transcribe`.
- Funcionamiento en Linux ARM64 (probado en Debian ARM64) y en Apple silicon (probado con Voxtype 2.0.0 RC5 en línea de comandos).
- Integración con el filtro de muletillas de Voxtype, que protege palabras alemanas comunes como "um" y "er" cuando se selecciona `de` explícitamente.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado de escritorio offline en Linux: el modelo se instala como archivo único en `~/.local/share/voxtype/models` y permite dictar en cualquier editor sin conexión, con un pico de memoria mediano de 502 MiB durante el dictado (512 MiB incluyendo el arranque) en ARM64.
- Equipos con memoria limitada: al ahorrar un 27,9 % de memoria frente a la variante Q8 (502 MiB frente a 697 MiB durante el dictado), es adecuado para portátiles ARM64 o máquinas con 4-8 GB de RAM donde la Q8 resulta ajustada.
- Transcripción por lotes de grabaciones cortas: el comando `voxtype transcribe` procesa archivos WAV completos sin el límite de 60 segundos del dictado en vivo, útil para notas de voz de hasta varios minutos.
- Dictado multilingüe en entornos profesionales: con selección explícita de idioma, cubre inglés, alemán, francés y español, por ejemplo para redactar correos o documentación en el idioma de trabajo sin cambiar de herramienta.
- Integración en pipelines de accesibilidad: al ejecutarse sin servidor y con licencia Apache 2.0, puede empaquetarse en distribuciones Linux o imágenes de escritorio para usuarios con movilidad reducida que necesiten dictado local.
- Prototipado de aplicaciones ASR: el formato GGUF permite cargarlo con llama.cpp u otros runtimes compatibles para experimentar con transcripción multilingüe en hardware modesto antes de escalar a un modelo mayor (el autor enlaza una versión 2B de 1,59 GB para ese salto).
- Verificación de calidad en pruebas de regresión: el conjunto de 48 clips en cuatro idiomas (LibriSpeech clean validation y MLS dev) sirve como referencia reproducible para comparar cuantizaciones antes de desplegar en producción.

## Benchmarks y rendimiento

| Modelo | Conjunto | Metrica | Valor |
|---|---|---|---|
| Cohere Transcribe 2.0 Nano for Voxtype (esta cuantización) | LibriSpeech clean validation + MLS dev (48 clips, cuatro idiomas) | WER agregado (%) | 2,744 |
| Cohere Transcribe 2.0 Nano (catálogo Q8 de Voxtype) | Mismo conjunto | WER agregado (%) | 2,81 (según la model card) |

Desglose por idioma publicado en la model card (errores sobre palabras de referencia, esta cuantización frente a Q8):

| Idioma | Palabras de referencia | Errores esta Nano | Errores Q8 |
|---|---:|---:|---:|
| Inglés | 258 | 0 | 0 |
| Francés | 457 | 20 | 22 |
| Alemán | 374 | 8 | 8 |
| Español | 405 | 13 | 12 |

Las transcripciones completas coincidieron exactamente en 42 de 48 clips. El autor advierte que una palabra de diferencia no establece una ventaja de precisión. En una prueba de dictado en vivo con 1.494 palabras se registraron 41 errores con esta cuantización frente a 42 con la Q8. Los resultados están declarados por el autor y no verificados de forma independiente (`verified: false`).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico mediano de 502 MiB durante el dictado y 512 MiB incluyendo el arranque en ARM64 (frente a 697 MiB y 786 MiB de la variante Q8).
- Tamaño en disco: 371 MB para el archivo GGUF único.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución en CPU dentro de Voxtype.
- Cabe en GPU de consumo: no disponible; no se documenta uso de GPU.
- Plataformas probadas: Debian ARM64 (Voxtype 1.4.4/1.4.5) y Apple silicon (Voxtype 2.0.0 RC5 en línea de comandos).
- Opciones de despliegue: Voxtype (integración nativa con soporte Cohere), descarga mediante Hugging Face CLI (`hf download`), y en principio cualquier runtime compatible con GGUF, aunque la model card solo documenta Voxtype.
- Latencia y throughput: no disponible.
- Nota operativa: el límite de grabación en vivo por defecto de Voxtype es de 60 segundos; para dictados más largos hay que ajustar `audio.max_duration_secs` (por ejemplo a 90) y reiniciar la aplicación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (conjunto del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta cuantización (Cohere Transcribe 2.0 Nano Voxtype GGUF, Q4_K-Q8_0) | 456 M | no disponible | 2,744 % | Apache 2.0 | Hugging Face, 371 MB, 790 descargas |
| Cohere Transcribe 2.0 Nano Q8 (catálogo Voxtype) | 456 M | no disponible | 2,81 % | Apache 2.0 | Incluido en Voxtype, 528 MB |
| Cohere Transcribe 2.0 (versión 2B Voxtype GGUF) | ~2B (según el autor) | no disponible | no disponible | Apache 2.0 (presumible, no confirmado en la información) | Hugging Face, 1,59 GB |

No se dispone de datos de otros modelos ASR comparables (Whisper, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Alucinación en silencio: en dos pruebas en vivo con detección de voz desactivada, tres segundos de silencio digital produjeron palabras en el editor; con `vad.enabled true` el clip silencioso no generó texto, pero la detección puede descartar palabras suaves.
- Archivos WAV silenciosos: en Apple silicon, esta cuantización generó palabras en los seis archivos all-zero probados (de 0,5 a 10 segundos); conviene descartar archivos cuyo audio decodificado sea todo ceros antes de transcribir.
- Nombres propios: en un clip en español escribió "Cleves" donde la referencia y la Q8 tenían "Clay"; hay que revisar nombres antes de enviar texto.
- Selección de idioma manual: el selector de bandeja de Voxtype no reconoce el nombre de archivo de esta cuantización; el idioma debe fijarse por configuración. Para alemán es obligatorio elegir `de` explícitamente para activar el filtro de muletillas.
- Límite de grabación en vivo: 60 segundos por defecto en Voxtype; un clip de 64,6 segundos perdió la última frase hasta subir el límite a 90 segundos.
- Inserción de texto no ASCII en X11: las tres grabaciones con caracteres no ASCII requirieron pegado manual; con xdotool y xclip configurados como drivers se resuelve, pero el pegado reemplaza el contenido del portapapeles.
- Nivel de entrada: el habla muy baja puede no activar la grabación; el autor subió 6 dB la entrada para una prueba, advirtiendo que un exceso de ganancia satura el habla fuerte.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no obstante, el modelo base es de CohereLabs y esta es una cuantización de terceros, por lo que conviene verificar la licencia del base antes de redistribuir.
- Calidad de los benchmarks: los resultados están declarados por el autor y no verificados de forma independiente; el conjunto de 48 clips es pequeño y de lecturas de audiolibros, no de audio espontáneo.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-Nano-Voxtype-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Versión 2B para Voxtype: https://huggingface.co/strangelab/Cohere-Transcribe-2.0-Voxtype-GGUF
- Voxtype 1.4.4: https://github.com/peteonrails/voxtype/releases/tag/v1.4.4
- Voxtype 2.0.0 RC5: https://github.com/peteonrails/voxtype/releases/tag/v2.0.0-rc.5
- Filtro de muletillas de Voxtype: https://github.com/peteonrails/voxtype/blob/daff7e54d18e419ccf80ad98413ae8afd8bf943c/src/text/mod.rs#L87-L100
- LibriSpeech clean validation: https://huggingface.co/datasets/openslr/librispeech_asr
- Multilingual LibriSpeech dev: https://huggingface.co/datasets/facebook/multilingual_librispeech
