# TomMathee/whisper-small-sk-ggml

## Resumen

whisper-small-sk-ggml es la conversión al formato GGML del modelo de reconocimiento automático del habla (ASR) `kinit/whisper-small-sk`, desarrollado originalmente por KInIT (Kempelen Institute of Intelligent Technologies). El repositorio, publicado por TomMathee, no introduce cambios en los pesos: únicamente transforma el checkpoint de Hugging Face Transformers a un fichero binario que puede ejecutarse con whisper.cpp, lo que permite transcribir voz en eslovaco de forma totalmente local y sin conexión.

El modelo resuelve el problema de la transcripción de audio en eslovaco, un idioma con menos recursos que el inglés, sobre una arquitectura Whisper small de OpenAI (transformer encoder-decoder con aproximadamente 244 millones de parámetros). Al estar empaquetado en GGML con precisión float16, el fichero resultante ocupa unos 488 MB, lo que lo hace viable en dispositivos móviles y equipos sin GPU dedicada.

Su relevancia radica en la combinación de un modelo ASR ajustado específicamente para eslovaco con un formato de despliegue ligero y portable. Es útil para desarrolladores que necesitan integrar transcripción offline en aplicaciones de escritorio, móviles o sistemas embebidos sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (transformer encoder-decoder) |
| Parametros totales | aproximadamente 244 millones (arquitectura Whisper small) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por segmento, propia de Whisper) |
| Tipos de cuantizacion | float16 (única variante publicada en este repositorio) |
| Idiomas soportados | eslovaco (sk) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (fichero `ggml-kinit-whisper-small-sk-f16.bin`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper small de OpenAI: un transformer encoder-decoder entrenado para ASR multitarea, que procesa espectrogramas mel como entrada y genera tokens de texto. La conversión a GGML se realizó con el script `models/convert-h5-to-ggml.py` de whisper.cpp, partiendo del checkpoint de Transformers `kinit/whisper-small-sk` (revisión `50946518f91432354172a43f6ee009fb3b97c3e2`) y de los filtros mel del repositorio `openai/whisper`. La precisión del fichero resultante es float16 y su tamaño es de 487.601.984 bytes.

No se dispone de información sobre el proceso de ajuste fino que KInIT aplicó al modelo original (volumen de datos, composición del corpus eslovaco, uso de RLHF o DPO). El repositorio de conversión no modifica los pesos más allá del cambio de formato, por lo que todas las características de entrenamiento corresponden al modelo base `kinit/whisper-small-sk`.

## Capacidades

- Transcripción de voz a texto en eslovaco.
- Ejecución offline y local mediante whisper.cpp, sin dependencia de servicios externos.
- Funcionamiento en dispositivos móviles y equipos de bajos recursos gracias al tamaño reducido del fichero GGML.
- Procesamiento de audio por segmentos de 30 segundos, según el diseño estándar de Whisper.
- Detección y manejo del idioma fijado a eslovaco mediante el parámetro `-l sk` de la CLI.
- No se documentan capacidades de traducción, tool calling, agentes ni multimodalidad más allá del ASR.

## Casos de uso

- Transcripción offline en aplicaciones móviles: el fichero GGML de 488 MB puede empaquetarse en una app Android o iOS que use whisper.cpp para transcribir notas de voz en eslovaco sin conexión.
- Subtitulado automático de vídeo local: integración en herramientas de escritorio que generen subtítulos en eslovaco a partir de pistas de audio, ejecutándose en CPU.
- Actas de reuniones en entornos sin red: despliegue en portátiles o mini-PC para transcribir conversaciones internas en organizaciones con requisitos de privacidad.
- Sistemas embebidos y Raspberry Pi: al ser un modelo small en float16, cabe en dispositivos con poca memoria y permite transcripción en campo o en kioscos.
- Investigación en ASR de bajos recursos: punto de partida para experimentos con eslovaco, comparación de formatos GGML frente a Transformers o evaluación de precisión tras la conversión.
- Prototipado rápido con whisper.cpp: uso de la CLI `whisper-cli` para validar pipelines de audio antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero float16 ocupa aproximadamente 488 MB y puede ejecutarse en CPU con unos 1-2 GB de RAM disponibles.
- GPU recomendadas: no necesarias; opcionalmente cualquier GPU compatible con whisper.cpp (CUDA, Metal, Vulkan) para acelerar la inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de memoria libre, aunque el caso típico es ejecución en CPU.
- Opciones de despliegue: whisper.cpp (CLI `whisper-cli`), integrable en aplicaciones propias mediante la librería de whisper.cpp; no es compatible directamente con vLLM, TGI ni Ollama al ser un modelo ASR en formato GGML.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-small-sk-ggml (este) | ~244 M | segmentos de 30 s | eslovaco | Apache 2.0 | GGML f16 |
| kinit/whisper-small-sk | ~244 M | segmentos de 30 s | eslovaco | Apache 2.0 | safetensors (Transformers) |
| openai/whisper-small | ~244 M | segmentos de 30 s | multilingüe (99 idiomas) | Apache 2.0 | safetensors |
| whisper.cpp (modelos oficiales small) | ~244 M | segmentos de 30 s | multilingüe | MIT (código) | GGML |

La diferencia principal frente a `openai/whisper-small` es el ajuste específico para eslovaco, que en principio debería mejorar la precisión en ese idioma a costa de perder cobertura multilingüe. Frente al checkpoint original de KInIT, la única diferencia es el formato, orientado a despliegue ligero.

## Limitaciones y advertencias

- El modelo está especializado únicamente en eslovaco; no debe esperarse un buen rendimiento en otros idiomas.
- No se han publicado métricas de calidad (WER, CER) en la información disponible, por lo que la precisión real en producción no está verificada.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en audio con ruido, silencios largos o habla solapada.
- El procesamiento se realiza en segmentos de 30 segundos, lo que puede afectar a la coherencia en transcripciones muy largas.
- Solo se distribuye la variante float16 en GGML; no hay cuantizaciones más agresivas (q5, q8) en este repositorio, lo que limita aún más el ahorro de memoria.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la conversión no ofrece garantías sobre el modelo; los créditos corresponden a KInIT.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su funcionamiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TomMathee/whisper-small-sk-ggml
- Modelo base: https://huggingface.co/kinit/whisper-small-sk
- KInIT: https://kinit.sk
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Repositorio OpenAI Whisper: https://github.com/openai/whisper
