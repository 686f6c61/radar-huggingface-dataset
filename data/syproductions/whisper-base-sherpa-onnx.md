# SYProductions/whisper-base-sherpa-onnx

## Resumen

`SYProductions/whisper-base-sherpa-onnx` es una réplica (mirror) del modelo Whisper base de OpenAI convertido al formato sherpa-onnx con cuantización int8, tal y como lo publicó el usuario csukuangfj. El modelo original Whisper base es un sistema de reconocimiento automático del habla (ASR) de código abierto desarrollado por OpenAI, y esta variante está empaquetada específicamente para su uso con el runtime sherpa-onnx, orientado a inferencia local y en dispositivos con recursos limitados.

El propósito de esta réplica no es técnico sino logístico: SY Productions mantiene una copia inmutable para que su aplicación NCTranslator disponga siempre de una URL fija desde la que descargar los pesos. La aplicación verifica el tamaño y el hash SHA-256 de cada fichero antes de utilizarlo, lo que garantiza la integridad del artefacto.

El repositorio ocupa 0,2 GB, no registra descargas ni likes, y su relevancia es limitada fuera del ecosistema de la aplicación que lo consume. Se trata de un artefacto de despliegue, no de un modelo con mejoras propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base de OpenAI) |
| Parametros totales | 74 millones (Whisper base original; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 30 segundos de audio por ventana (característica de Whisper) |
| Tipos de cuantizacion | int8 (cuantizacion del runtime sherpa-onnx) |
| Idiomas soportados | no disponible en la model card (Whisper base soporta multilingue) |
| Licencia | MIT |
| Formato de pesos | ONNX (sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper base, un transformer encoder-decoder entrenado por OpenAI para transcripción y traducción de voz a texto. La arquitectura procesa audio en ventanas de 30 segundos y genera tokens de texto de forma autorregresiva. Whisper base es la segunda variante de la familia, con 74 millones de parámetros, y fue entrenado con datos de audio supervisados multilingües.

Esta versión concreta no introduce cambios en arquitectura ni en entrenamiento: es una conversión a ONNX con cuantización int8 realizada por csukuangfj para el runtime sherpa-onnx, que permite ejecutar el modelo de forma eficiente en CPU y dispositivos embebidos. No se dispone de información sobre el proceso de conversión, el dataset de calibración de la cuantización ni métricas de degradación respecto al modelo original.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Traducción de voz a texto (capacidad heredada de Whisper, aunque no confirmada explícitamente en la model card).
- Ejecución local mediante el runtime sherpa-onnx, sin dependencias de servicios en la nube.
- Inferencia en CPU y dispositivos con recursos limitados gracias a la cuantización int8.
- Verificación de integridad de ficheros mediante SHA-256 en la aplicación consumidora.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Transcripción local en aplicaciones de escritorio: NCTranslator utiliza este artefacto como fuente fija de pesos para transcribir audio sin depender de servicios externos, aprovechando la URL estable y la verificación de hash.
- Subtitulado de audio en tiempo casi real en dispositivos de gama baja: la cuantización int8 reduce el consumo de memoria y permite ejecutar Whisper base en CPU sin GPU.
- Procesamiento por lotes de grabaciones en servidores sin acelerador: sherpa-onnx ofrece inferencia en CPU con un footprint reducido, adecuado para pipelines de transcripción masiva.
- Integración en aplicaciones móviles o embebidas: el formato ONNX y el runtime sherpa-onnx están diseñados para despliegues ligeros en Android, iOS y sistemas embebidos.
- Traducción de contenido hablado en herramientas de accesibilidad: Whisper base puede transcribir y traducir audio en múltiples idiomas, útil en aplicaciones de apoyo a personas con discapacidad auditiva.
- Reproducibilidad de despliegues: al ser una copia inmutable con hashes verificables, sirve como artefacto fijado en pipelines de CI/CD que necesitan una fuente determinista de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 74 millones de parámetros en int8, el modelo ocupa aproximadamente 75-100 MB en memoria, por lo que puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente para inferencia en tiempo real o casi real.
- Cabe en GPU consumer: sí, en cualquier GPU consumer, aunque no es necesario.
- Opciones de despliegue: sherpa-onnx (runtime principal), con soporte para CPU, Android, iOS y plataformas embebidas. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a modelos ASR.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Whisper base (original, OpenAI) | 74 M | 30 s de audio | MIT | PyTorch / safetensors | Hugging Face, ampliamente disponible |
| Whisper base int8 (sherpa-onnx, csukuangfj) | 74 M | 30 s de audio | MIT | ONNX | Hugging Face |
| Este repositorio (SYProductions) | 74 M | 30 s de audio | MIT | ONNX | Hugging Face (mirror) |

La diferencia entre este repositorio y el original de csukuangfj es únicamente la procedencia: se trata de una copia sin modificaciones. Respecto al Whisper base de OpenAI, la diferencia está en el formato (ONNX frente a PyTorch) y en la cuantización int8, que reduce el tamaño a costa de una posible pérdida de precisión no cuantificada en la documentación.

## Limitaciones y advertencias

- Es una réplica sin modificaciones; no aporta mejoras técnicas respecto al original de csukuangfj.
- La cuantización int8 puede degradar la precisión de transcripción respecto al modelo en punto flotante; no se documenta el impacto.
- La model card no especifica los idiomas soportados ni el dataset de entrenamiento.
- Whisper base tiene una ventana de 30 segundos por segmento; audios más largos requieren segmentación previa.
- Riesgo de alucinación en audio con ruido, silencios prolongados o voces poco claras, comportamiento conocido de la familia Whisper.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el texto de licencia incluido en el repositorio.
- El repositorio no registra descargas ni likes, lo que sugiere un uso muy limitado fuera de la aplicación que lo consume.
- No se dispone de información sobre el proceso de conversión ni de validación de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/SYProductions/whisper-base-sherpa-onnx
- Licencia de Whisper (OpenAI): https://raw.githubusercontent.com/openai/whisper/main/LICENSE
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Repositorio de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
