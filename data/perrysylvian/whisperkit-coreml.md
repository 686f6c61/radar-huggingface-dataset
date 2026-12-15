# PerrySylvian/whisperkit-coreml

## Resumen

WhisperKit es un paquete de pesos de Whisper convertidos al formato Core ML para ejecución en el dispositivo (on-device) sobre Apple Silicon, publicado en Hugging Face por el usuario PerrySylvian bajo la librería `whisperkit`. Se trata de una redistribución de los modelos de reconocimiento automático del habla (ASR) de OpenAI, empaquetados para el SDK WhisperKit de Argmax, que permite transcripción local en macOS, iOS y otros dispositivos Apple sin depender de servicios en la nube.

El repositorio ocupa 28,0 GB y agrupa múltiples variantes del modelo Whisper (distintos tamaños y niveles de cuantización), lo que explica el volumen del artefacto. La ficha del repositorio no documenta qué variantes concretas incluye, sus parámetros exactos ni los idiomas cubiertos. La relevancia actual radica en que WhisperKit ha sido presentado en ICML 2025 y forma parte de Argmax OSS, una iniciativa de código abierto para ASR en Apple Silicon; sin embargo, este repositorio concreto es una réplica de terceros con 0 descargas y 0 likes, por lo que conviene tratarlo como un espejo no verificado del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) convertido a Core ML; no se detalla la variante exacta |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper trabaja sobre ventanas de audio de 30 s por defecto, aunque la model card no lo especifica) |
| Tipos de cuantizacion | cuantizado (tag `quantized`); no se detallan los niveles concretos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlmodelc` / `.mlpackage`), segun los tags `coreml` y `whisperkit` |
| Tamano del repositorio | 28,0 GB |
| Libreria | whisperkit |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento. Por los tags (`whisper`, `coreml`, `whisperkit`) se deduce que se trata de modelos Whisper de OpenAI convertidos a Core ML para su ejecución con el runtime de WhisperKit. Whisper es un modelo encoder-decoder basado en transformer que procesa espectrogramas de audio y genera tokens de texto; la conversión a Core ML implica optimizaciones específicas para el Neural Engine y la GPU de Apple Silicon.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas en esta réplica. El proyecto original WhisperKit (Argmax) sí publica un paper en ICML 2025, pero esta ficha no puede atribuir sus detalles a este repositorio de terceros.

## Capacidades

- Reconocimiento automático del habla (ASR) en local sobre Apple Silicon.
- Transcripción de audio a texto mediante el pipeline `automatic-speech-recognition`.
- Ejecución on-device con Core ML, sin necesidad de conexión a internet.
- Cuantización para reducir el tamaño y acelerar la inferencia en hardware Apple.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes ni modo de razonamiento.
- El soporte multilingüe no está confirmado en la información disponible.

## Casos de uso

- Transcripción de reuniones en macOS: el modelo puede ejecutarse localmente con WhisperKit para convertir audio de reuniones en texto sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de vídeo en dispositivos Apple: integración en apps de edición para generar subtítulos automáticos aprovechando la aceleración de Core ML en el Neural Engine.
- Dictado por voz en aplicaciones iOS/macOS: el formato Core ML permite baja latencia en el dispositivo, adecuado para entrada de texto por voz en tiempo real.
- Accesibilidad: transcripción de audio para personas con discapacidad auditiva en apps nativas de Apple, con procesamiento local que evita costes de API.
- Anotación de audio en investigación: uso de variantes cuantizadas para procesar grandes volúmenes de grabaciones en un Mac con Apple Silicon.
- Prototipado de pipelines ASR: evaluación de distintas variantes de Whisper incluidas en el repositorio para comparar precisión y velocidad en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con Neural Engine; Core ML no está pensado para GPUs NVIDIA.
- VRAM/RAM estimada: no disponible; el repositorio completo ocupa 28,0 GB, pero cada variante individual será mucho menor. No se especifica el tamaño por variante.
- GPU recomendadas: no aplica en el sentido habitual; se ejecuta en GPU integrada y Neural Engine de Apple Silicon.
- Cabe en consumer GPU: sí, en equipos Apple Silicon con memoria unificada suficiente; no es compatible con GPUs NVIDIA/AMD convencionales.
- Opciones de despliegue: WhisperKit (Argmax OSS) y el runtime de Core ML de Apple; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PerrySylvian/whisperkit-coreml | no disponible | no disponible | Core ML | MIT | Hugging Face (0 descargas) |
| Whisper original (OpenAI) | hasta 1550 M (large-v3) | ventanas de 30 s de audio | PyTorch / safetensors | MIT | Hugging Face, ampliamente usado |
| whisper.cpp (ggerganov) | mismos que Whisper | ventanas de 30 s de audio | GGUF | MIT | GitHub, multiplataforma |
| WhisperKit oficial (Argmax) | mismos que Whisper | ventanas de 30 s de audio | Core ML | MIT | GitHub argmaxinc/argmax-oss-swift |

La diferencia principal frente a Whisper original y whisper.cpp es el formato Core ML, orientado exclusivamente a Apple Silicon. Frente al WhisperKit oficial de Argmax, este repositorio es una réplica de terceros sin verificar y sin métricas de uso.

## Limitaciones y advertencias

- Repositorio de terceros con 0 descargas y 0 likes: no hay evidencia de que los pesos hayan sido verificados o mantenidos.
- No se documentan los idiomas soportados ni las variantes incluidas en los 28,0 GB.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en audio con ruido o silencios largos.
- Restricción de plataforma: Core ML solo funciona en hardware Apple; no es desplegable en servidores Linux con GPU NVIDIA.
- La licencia MIT del repositorio no aclara si cubre los pesos derivados de Whisper de OpenAI; conviene revisar la licencia original de Whisper antes de uso comercial.
- No hay información sobre sesgos, calidad de transcripción ni evaluación comparativa en esta ficha.
- El campo `viewer: false` en la model card sugiere que el visor de Hugging Face está desactivado para este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/PerrySylvian/whisperkit-coreml
- Repositorio Argmax OSS (WhisperKit): https://github.com/argmaxinc/argmax-oss-swift
- Paper ICML 2025: https://icml.cc/virtual/2025/47854
- Argmax Pro SDK: https://www.argmaxinc.com/blog/argmax-sdk-2
