# Saystroke/whisper-medium-gguf

## Resumen

Whisper Medium GGUF es una cuantización en formato GGUF (Q8_0) del modelo de reconocimiento automático del habla openai/whisper-medium, publicada por el usuario Saystroke para su uso con el runtime transcribe.cpp dentro de su aplicación de transcripción local. El modelo original lo desarrolló OpenAI y esta redistribución mantiene los pesos sin cambios, con un total de 763.874.400 parámetros y un tamaño en disco de 831,5 MB.

Resuelve el problema de transcribir audio en local, sin depender de servicios en la nube, cubriendo 99 códigos de idioma, detección automática de idioma, marcas de tiempo y traducción. Es relevante ahora porque permite ejecutar un modelo de reconocimiento de voz de calidad media (2,64 % de WER en LibriSpeech test-clean según las mediciones upstream) en equipos de consumo mediante cuantización de 8 bits y un runtime ligero.

La ficha documenta la versión redistribuida; las características arquitectónicas y de entrenamiento corresponden al modelo base de OpenAI, ya que la model card no aporta detalles adicionales sobre el proceso de conversión más allá del formato y el hash del archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (modelo base openai/whisper-medium) |
| Parametros totales | 763.874.400 (764M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper opera sobre ventanas de audio de 30 segundos; no se indica en la información proporcionada) |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | 99 códigos: af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo whisper-medium-Q8_0.gguf, SHA-256 09e6a65e7de377aa5b10bae24608bc6f8ca2ed04b3993ef10d4a02bcd9a82adf) |

## Arquitectura y entrenamiento

El modelo es una cuantización Q8_0 del checkpoint openai/whisper-medium, un transformer encoder-decoder diseñado para reconocimiento automático del habla. La conversión a GGUF la realizó Handy (handy-computer/whisper-medium-gguf) y Saystroke la redistribuye sin modificaciones; no se detalla en la información disponible si hubo calibración específica durante la cuantización.

No se proporcionan datos sobre el conjunto de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card solo documenta el formato, el runtime (transcribe.cpp), las características funcionales (detección automática de idioma, traducción, marcas de tiempo) y el tamaño en disco.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 99 códigos de idioma.
- Detección automática del idioma del audio.
- Traducción de audio a texto en inglés (según las características declaradas: "translation").
- Generación de marcas de tiempo en la transcripción.
- Ejecución local mediante el runtime transcribe.cpp, sin conexión a servicios externos.
- Integración en la aplicación Saystroke (selección del modelo, descarga y uso desde la interfaz).
- No se declaran capacidades de tool calling, agentes, visión ni audio-vision.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo convierte grabaciones en texto sin enviar audio a la nube, con detección automática de idioma para equipos multilingües.
- Subtitulado de vídeo: las marcas de tiempo permiten generar subtítulos sincronizados en 99 idiomas para contenido interno o publicaciones.
- Accesibilidad: transcripción de audio a texto para personas con discapacidad auditiva en entornos donde no se permite el envío de datos a terceros.
- Archivo y búsqueda de entrevistas: transcripción masiva de grabaciones periodísticas o de investigación para indexar y buscar por texto.
- Traducción de audio a inglés: uso de la función de traducción para entender contenido hablado en otros idiomas sin pasar por un sistema separado.
- Integración en pipelines de transcripción con transcribe.cpp: despliegue embebido en aplicaciones de escritorio o servidores ligeros gracias al formato GGUF Q8_0 y a su tamaño de 831,5 MB.
- Procesamiento de audio en entornos con requisitos de privacidad: al ejecutarse en local, el audio no sale del equipo, lo que resulta adecuado para datos sensibles.

## Benchmarks y rendimiento

La model card incluye una única medición upstream (no reproducida independientemente por Saystroke) para esta cuantización:

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 2.64% |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 831,5 MB en disco; la model card indica que hay que reservar memoria adicional para el motor y los buffers de audio. No se da una cifra de VRAM exacta.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no se especifica; el tamaño del archivo (831,5 MB) es compatible con GPUs de consumo, pero la model card no confirma requisitos concretos.
- Opciones de despliegue: transcribe.cpp (runtime declarado) y la aplicación Saystroke; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/whisper-medium-gguf (Q8_0) | 764M | no disponible | WER 2,64 % en LibriSpeech test-clean | Apache 2.0 | Hugging Face, runtime transcribe.cpp |
| openai/whisper-medium (original) | 764M | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| handy-computer/whisper-medium-gguf | 764M | no disponible | WER 2,64 % (medición citada) | no disponible en la información proporcionada | Hugging Face |

Saystroke/whisper-medium-gguf es una redistribución sin cambios de la conversión de Handy del modelo de OpenAI; la diferencia principal frente al original es el formato GGUF Q8_0 y el runtime transcribe.cpp.

## Limitaciones y advertencias

- Riesgo de alucinación en transcripciones: los modelos Whisper pueden generar texto plausible en segmentos con silencio o ruido; conviene revisar las salidas en producción.
- Sesgos: no se documentan sesgos específicos en la información disponible; al ser una redistribución del modelo de OpenAI, hereda los sesgos del modelo base.
- Cobertura idiomática: se declaran 99 códigos de idioma, pero no se aportan métricas de calidad por idioma; el único WER publicado es en inglés (LibriSpeech test-clean).
- Licencia: Apache 2.0 para el modelo, separada de la licencia MIT de la aplicación Saystroke; se permite uso comercial según Apache 2.0, pero debe conservarse la atribución y el NOTICE.
- Verificación: Saystroke no ha reproducido independientemente las métricas upstream; el WER de 2,64 % procede de la documentación de Handy.
- Sin datos de contexto, latencia ni requisitos de hardware detallados: no se puede garantizar el rendimiento en un despliegue concreto sin pruebas propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Saystroke/whisper-medium-gguf
- Descarga GGUF: https://huggingface.co/Saystroke/whisper-medium-gguf/resolve/main/whisper-medium-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/whisper-medium-gguf/blob/main/LICENSE
- Créditos: https://huggingface.co/Saystroke/whisper-medium-gguf/blob/main/NOTICE
- Modelo base: https://huggingface.co/openai/whisper-medium
- Conversión upstream (Handy): https://huggingface.co/handy-computer/whisper-medium-gguf/blob/ec78f06fded51aa82cde751678b78f76f78c8b7f/README.md
- Perfil del autor: https://huggingface.co/Saystroke
- Catálogo de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
