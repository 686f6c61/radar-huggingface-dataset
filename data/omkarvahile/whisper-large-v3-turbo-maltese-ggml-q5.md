# OmkarVahile/whisper-large-v3-turbo-maltese-ggml-q5

## Resumen

Whisper Large-v3-Turbo Maltese (GGML Q5_0) es una exportación cuantizada del modelo de reconocimiento automático de voz (ASR) `sam8000/whisper-large-v3-turbo-maltese-malta`, publicado por el usuario OmkarVahile. Se trata de un ajuste fino de Whisper large-v3-turbo especializado en maltés, convertido al formato GGML y cuantizado a Q5_0 para su uso con `whisper.cpp` (versión 1.8.3). El objetivo es permitir reconocimiento de voz offline en maltés en dispositivos Android y escritorio dentro del proyecto Phravia / VoiceFlow-Android.

El modelo deriva de la arquitectura Whisper large-v3-turbo de OpenAI (transformer encoder-decoder con decodificación optimizada) y se distribuye como un único fichero de 574.041.195 bytes con checksum SHA-256 público. Al estar cuantizado y en GGML, está pensado para inferencia en CPU o hardware modesto, no para despliegue en GPU de servidor mediante frameworks como vLLM o TGI.

Su relevancia radica en que el maltés es un idioma de recursos limitados: la disponibilidad de un ASR ajustado, cuantizado y con licencia MIT ofrece una opción reproducible para aplicaciones offline en este idioma. No obstante, el repositorio tiene 0 descargas y 0 likes, y no aporta métricas de evaluación, por lo que debe considerarse un artefacto experimental derivado de un modelo de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | no disponible (large-v3-turbo de OpenAI reporta ~809 M; la ficha no lo especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estándar de Whisper: 30 s; no indicado en la ficha) |
| Tipos de cuantizacion | GGML Q5_0 |
| Idiomas soportados | maltés (mt) |
| Licencia | MIT |
| Formato de pesos | GGML (`ggml-q5_0.bin`) |

## Arquitectura y entrenamiento

El modelo es un export GGML de `sam8000/whisper-large-v3-turbo-maltese-malta` (commit fijado `7dd71982816b695939ac6b26fd1ac3b04efef381`), que a su vez es un fine-tuning de Whisper large-v3-turbo sobre maltés. Whisper large-v3-turbo es una variante optimizada de Whisper large-v3 en la que se reduce el número de capas del decodificador para acelerar la inferencia manteniendo la calidad del encoder. La ficha no detalla la composición del dataset de ajuste fino, el número de tokens/horas de audio, ni si se aplicó RLHF, DPO u otras técnicas de optimización.

La operación técnica documentada es la conversión y cuantización: se ejecutó `convert-h5-to-ggml.py` y posteriormente `whisper-quantize ... q5_0` con `whisper.cpp v1.8.3`. El resultado es un único fichero `ggml-q5_0.bin` de 574.041.195 bytes con SHA-256 `ebbcf396b8241176520070340ad534e9dbb293bf274e082a70e74cd452a4ad6a`. No se describen innovaciones adicionales propias (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Reconocimiento automático de voz (ASR) en maltés.
- Funcionamiento offline mediante `whisper.cpp` en Android y escritorio.
- Inferencia en CPU compatible con el formato GGML.
- Transcripción de audio de duración estándar soportada por Whisper (ventana de 30 s por defecto; no confirmado en la ficha).
- No se documentan capacidades de traducción, diarización, timestamps a nivel de palabra ni tool calling.
- No se documenta soporte multilingüe más allá del maltés.
- No se documentan modos especiales (thinking, visión, audio adicional).

## Casos de uso

- Transcripción offline en aplicaciones Android: el modelo puede integrarse en apps mediante la librería `whisper.cpp` para transcribir audio en maltés sin conexión, gracias al formato GGML que evita dependencias de servidores externos.
- Dictado por voz en escritorio: en herramientas de escritorio con `whisper.cpp` (Windows, macOS, Linux) permite convertir voz a texto en maltés para editores, notas o formularios.
- Accesibilidad para usuarios con discapacidad auditiva: transcripción local de conversaciones en maltés en dispositivos modestos, sin enviar audio a la nube.
- Investigación en ASR para idiomas de recursos limitados: sirve como punto de partida cuantizado para evaluar la calidad del ajuste fino de `sam8000` en maltés y como base para nuevos fine-tunings.
- Archivo y búsqueda de audio: transcribir grabaciones históricas o entrevistas en maltés para indexar contenido textual sin infraestructura de servidor.
- Integración en el proyecto Phravia / VoiceFlow-Android: es el caso explícito del autor, orientado a reconocimiento de voz offline en la app VoiceFlow-Android.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El fichero cuantizado Q5_0 ocupa 574 MB en disco; la VRAM/RAM necesaria en inferencia será del orden de ese tamaño más overhead de `whisper.cpp` (no confirmado en la ficha).
- GPU recomendadas: no disponibles en la ficha. El diseño GGML/`whisper.cpp` prioriza CPU.
- Compatibilidad con GPU de consumo: al ser GGML orientado a CPU, es apta para equipos sin GPU; el rendimiento en GPU no está documentado.
- Despliegue: `whisper.cpp v1.8.3`, con el binario `ggml-q5_0.bin`. No hay soporte documentado para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper Large-v3-Turbo Maltese (GGML Q5_0) | ~809 M (no confirmado en la ficha) | 30 s de audio (estándar Whisper) | sin benchmarks | MIT | Hugging Face (0 descargas) |
| `sam8000/whisper-large-v3-turbo-maltese-malta` (base) | mismo backbone | mismo | no disponible | no disponible en esta búsqueda | Hugging Face |
| Whisper large-v3 (OpenAI, multilingüe) | ~1.55 B | 30 s de audio | benchmarks públicos de OpenAI | MIT | OpenAI / Hugging Face |
| Whisper large-v3-turbo (OpenAI, multilingüe) | ~809 M | 30 s de audio | benchmarks públicos de OpenAI | MIT | OpenAI / Hugging Face |

## Limitaciones y advertencias

- Repositorio sin descargas ni likes y sin información de evaluación: la calidad real del ASR en maltés es desconocida.
- Especializado únicamente en maltés; no debe usarse como ASR multilingüe general.
- El maltés es un idioma de recursos limitados, por lo que cabe esperar más errores en acentos, nombres propios y jerga que en idiomas mayoritarios.
- Riesgo de alucinación inherente a Whisper en audio ruidoso, silencios o música.
- La cuantización Q5_0 puede degradar la precisión de transcripción frente a los pesos originales no cuantizados.
- Aunque la licencia es MIT (heredada del upstream), conviene revisar posibles restricciones del modelo base de OpenAI/Whisper y del ajuste fino `sam8000` antes de uso comercial en producción.
- Depende de una versión concreta de `whisper.cpp` (v1.8.3); la compatibilidad con versiones futuras no está garantizada.
- No se documenta comportamiento con audio de más de 30 s sin segmentación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmkarVahile/whisper-large-v3-turbo-maltese-ggml-q5
- Modelo base: https://huggingface.co/sam8000/whisper-large-v3-turbo-maltese-malta
- Proyecto VoiceFlow-Android: https://github.com/Omkar-glitch/VoiceFlow-Android
- Repositorio `whisper.cpp`: https://github.com/ggerganov/whisper.cpp
- Repositorio OpenAI Whisper: https://github.com/openai/whisper
