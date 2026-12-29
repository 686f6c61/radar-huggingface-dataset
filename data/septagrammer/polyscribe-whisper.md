# septagrammer/polyscribe-whisper

## Resumen

Polyscribe-whisper es un repositorio espejo publicado por el usuario septagrammer en Hugging Face que aloja una copia sin modificar del modelo de reconocimiento automático del habla OpenAI Whisper large-v3-turbo, convertido a Core ML por Argmax con un tamaño aproximado de 646 MB (22 archivos). El repositorio no contiene ningún reentrenamiento ni ajuste: todos los archivos son idénticos byte a byte a los originales y su integridad se verifica mediante hashes SHA-256.

Su propósito concreto es servir de origen de descarga para la aplicación Polyscribe para iPhone, que transcribe audio en el propio dispositivo y fija una revisión exacta del repositorio para garantizar la reproducibilidad de la descarga. La relevancia del modelo subyacente reside en la variante turbo de Whisper large-v3, una destilación de large-v3 que reduce el codificador de 32 a 4 capas para acelerar la inferencia manteniendo un rendimiento competitivo en tareas ASR.

Al tratarse de un espejo de un modelo base de OpenAI convertido por Argmax, los datos técnicos disponibles provienen de las fuentes enlazadas (Whisper, whisperkit-coreml), no de documentación propia del autor del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) en version turbo (large-v3 con codificador reducido), convertido a Core ML para WhisperKit |
| Parametros totales | No disponible en la informacion proporcionada (modelo base: whisper-large-v3-turbo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ventana de audio de 30 s típica en Whisper) |
| Tipos de cuantizacion | Compresión Core ML aplicada por Argmax; la cuantizacion exacta no se detalla en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Whisper large-v3-turbo soporta multilingue) |
| Licencia | MIT (con avisos de copyright de OpenAI y Argmax); tokenizer bajo Apache 2.0 |
| Formato de pesos | Core ML (22 archivos, ~646 MB) mas tokenizer en JSON |

## Arquitectura y entrenamiento

El modelo es una copia sin modificaciones de OpenAI Whisper large-v3-turbo, una arquitectura transformer encoder-decoder diseñada para reconocimiento automático del habla. La variante turbo reduce el número de capas del codificador respecto a large-v3 para rebajar el coste de inferencia. La conversión a Core ML y la compresión la realizó Argmax con sus herramientas whisperkittools, y el resultado se publica en whisperkit-coreml. No se documenta en este repositorio información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

Según la model card, el repositorio no incluye ningún reentrenamiento, conversión ni edición propia: la carpeta del modelo Core ML conserva la disposición y el nombre del original (`openai_whisper-large-v3-v20240930_turbo_632MB/`), de modo que WhisperKit puede cargarlo sin cambios. Los archivos del tokenizer proceden de `openai/whisper-large-v3` y la verificación de integridad se hace por SHA-256.

## Capacidades

- Reconocimiento automático del habla (ASR) a partir de audio.
- Inferencia en el dispositivo (on-device) en entornos Apple mediante Core ML y WhisperKit.
- Multilinguaje: no disponible en la información proporcionada (el base Whisper large-v3-turbo es multilingüe).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo orientado exclusivamente a transcripción).
- Capacidades especiales (modo pensamiento, visión, audio en entrada): solo entrada de audio para transcripción según la información disponible.

## Casos de uso

- Transcripción local en la aplicación Polyscribe para iPhone: el modelo se descarga en el primer uso y permite transcribir audio sin enviar datos a servidores externos, verificando cada archivo por SHA-256.
- Aplicaciones de notas de voz en dispositivos Apple: se integra vía WhisperKit para transcribir grabaciones de forma local con el modelo Core ML ya cargado.
- Reproductor de música o eliminación de ruido que requiere transcripción en tiempo real en apps iOS/macOS: el formato Core ML está optimizado para ejecución on-device.
- Herramientas de accesibilidad (subtítulos en directo) en apps iOS: el modelo reduce coste de inferencia gracias a la variante turbo del codificador.
- Pipelines de subtitulado offline para contenido audiovisual en entornos Apple: la transcripción se puede orquestar en un flujo local sin dependencias de red.
- Auditoría y verificación de integridad de modelos: el repositorio sirve como ejemplo de espejo con fijación de commit y comprobación criptográfica de archivos para cadenas de suministro de modelos en apps móviles.
- Base de referencia para desarrolladores que quieran comparar resultados de ASR on-device entre Core ML y otros formatos (GGUF, safetensors) del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la informacion proporcionada; el repo ocupa ~0.6 GB y el conjunto Core ML ~646 MB.
- GPU recomendadas: el formato Core ML está orientado a chips Apple (Neural Engine/GPU/Metal); no se especifican GPUs de NVIDIA.
- Compatibilidad con GPU de consumo: no disponible para hardware NVIDIA; diseñado para ejecución on-device en dispositivos Apple compatibles con Core ML.
- Opciones de despliegue: WhisperKit (Swift, Core ML), mediante la librería whisperkit; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| septagrammer/polyscribe-whisper (espejo Core ML de whisper-large-v3-turbo) | No disponible | 30 s de audio (ventana típica de Whisper, no confirmado en la ficha) | MIT (tokenizer Apache 2.0) | Hugging Face (espejo) |
| openai/whisper-large-v3-turbo | No disponible en la información | No disponible | MIT/Apache 2.0 según model card upstream | Hugging Face (upstream) |
| argmaxinc/whisperkit-coreml (original Core ML) | No disponible | No disponible | Según repo original | Hugging Face (upstream) |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la información proporcionada; por tanto la comparación de benchmarks no está disponible.

## Limitaciones y advertencias

- Es un espejo sin mantenimiento propio: la model card recomienda usar los repositorios upstream (OpenAI y Argmax), que sí reciben actualizaciones.
- La licencia MIT aplicada al conjunto convive con avisos de copyright de OpenAI (2022) y Argmax (2024), y los archivos del tokenizer proceden de openai/whisper-large-v3 bajo Apache 2.0; conviene revisar el cumplimiento de ambos.
- Riesgo de alucinación propio de los modelos Whisper en audio de baja calidad, silencios o idiomas con pocos datos; no se aportan métricas de fiabilidad en la información proporcionada.
- Solo se documenta ejecución mediante Core ML/WhisperKit; no hay evidencia de soporte para despliegues en servidores GPU convencionales.
- Idiomas soportados no documentados en este repositorio; aunque el modelo base es multilingüe, la ficha no lo confirma explícitamente.
- No debe interpretarse como un modelo ajustado o especializado para un dominio concreto: es una copia byte a byte del original.
- En producción, fijar el commit de descarga y validar los hashes SHA-256 tal como hace la app Polyscribe.

## Enlaces

- Hugging Face: https://huggingface.co/septagrammer/polyscribe-whisper
- Modelo base (OpenAI Whisper large-v3-turbo): https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio Whisper de OpenAI: https://github.com/openai/whisper
- Conversión Core ML de Argmax: https://huggingface.co/argmaxinc/whisperkit-coreml
- Carpeta origen en whisperkit-coreml (commit indicado): https://huggingface.co/argmaxinc/whisperkit-coreml/tree/0f63a7800b00dd0226abd051b906c246e1907482/openai_whisper-large-v3-v20240930_turbo_632MB
- Tokenizer origen Whisper large-v3: https://huggingface.co/openai/whisper-large-v3/tree/06f233fe06e710322aca913c1bc4249a0d71fce1
- Herramientas whisperkittools: https://github.com/argmaxinc/whisperkittools
- WhisperKit (argmax-oss-swift): https://github.com/argmaxinc/argmax-oss-swift
