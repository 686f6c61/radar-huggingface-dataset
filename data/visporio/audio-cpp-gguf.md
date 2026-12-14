# visporio/audio-cpp-gguf

## Resumen

`visporio/audio-cpp-gguf` es un repositorio de pesos en formato GGUF para `audio.cpp`, una implementación de inferencia de modelos de audio en C/C++. No se trata de un modelo entrenado por el autor, sino de una colección de checkpoints convertidos a GGUF a partir de dos modelos de reconocimiento automático del habla (ASR) de terceros: `ai-sage/GigaAM-v4` (en variantes RNNT Q8_0 y F16) y `openai/whisper-large-v3-turbo` (en variantes Q8_0 y F16). La conversión se realizó con la herramienta `0xShug0/audio.cpp` en su versión `v0.9.8-mr3-acemusic`.

El propósito del repositorio es ofrecer artefactos listos para usar con el runtime `audio.cpp`, de modo que desarrolladores que quieran desplegar ASR en entornos C/C++ (sin dependencias de Python ni de frameworks de deep learning pesados) dispongan de pesos ya cuantizados y verificables mediante SHA-256. El repositorio incluye un fichero `CONVERSION_RECEIPT.json` con la procedencia completa y los hashes de la herramienta de conversión, lo que facilita la reproducibilidad.

La relevancia de este repositorio es doble: por un lado, expone dos familias de ASR con enfoques distintos (GigaAM-v4, orientado a ruso, y Whisper Large v3 Turbo, multilingüe) en un mismo formato y runtime; por otro, demuestra un flujo de conversión reproducible con revisión fijada (*pinned revision*) de los checkpoints originales. El recuento de parámetros de pesos completos reportado por los metadatos del Hub es de 240.919.325, aunque este dato no se desglosa por fichero en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos ASR de terceros: GigaAM-v4 y Whisper Large v3 Turbo) |
| Parametros totales | 240.919.325 (metadatos del Hub, agregado del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y F16 |
| Idiomas soportados | no disponible (GigaAM-v4 orientado a ruso; Whisper Large v3 Turbo multilingüe, segun modelos originales) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Este repositorio no contiene entrenamiento propio: son conversiones de pesos. Los modelos subyacentes son `ai-sage/GigaAM-v4` (revisión `180301a192bb45bc2b2ca122e0d4aab24ffe7a96`) y `openai/whisper-large-v3-turbo` (revisión `41f01f3fe87f28c78e2fbf8b568835947dd65ed9`). GigaAM-v4 se distribuye con cabecera RNNT (transductor recurrente), según el nombre del fichero `gigaam-v4-rnnt-q8_0.gguf`; Whisper Large v3 Turbo es un modelo encoder-decoder transformer con decodificación autorregresiva y 809 millones de parámetros en su versión original, aunque el dato exacto del checkpoint convertido no se detalla en la información disponible.

La innovación técnica del repositorio es el propio proceso de conversión: se han generado variantes Q8_0 (cuantización de 8 bits) y F16 (precisión media original) para cada modelo, con tamaños que van desde 258,36 MiB (GigaAM-v4 Q8_0) hasta 1547,32 MiB (Whisper Large v3 Turbo F16). Cada fichero incluye su hash SHA-256, lo que permite verificar la integridad de la descarga. No se proporcionan datos sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF/DPO; esa información correspondería a las model cards de los modelos upstream, no a este repositorio.

## Capacidades

- Reconocimiento automático del habla (ASR) mediante dos familias de modelos: GigaAM-v4 (con cabecera RNNT) y Whisper Large v3 Turbo.
- Transcripción de audio a texto en formato GGUF, ejecutable con el runtime `audio.cpp`.
- Dos niveles de precisión por modelo: Q8_0 (menor huella) y F16 (mayor fidelidad).
- Verificación de integridad mediante SHA-256 por fichero.
- Reproducibilidad de la conversión gracias a `CONVERSION_RECEIPT.json` y a las revisiones fijadas de los checkpoints upstream.
- Capacidades multilingües heredadas de Whisper Large v3 Turbo (no detalladas en la información disponible).
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo en este repositorio.

## Casos de uso

- Transcripción de reuniones en local: desplegar `whisper-large-v3-turbo-q8_0.gguf` con `audio.cpp` en un servidor sin GPU dedicada, aprovechando la cuantización Q8_0 (891,07 MiB) para reducir el consumo de memoria frente a la variante F16 (1547,32 MiB).
- Subtitulado de vídeo en pipelines C/C++: integrar el runtime `audio.cpp` en una herramienta nativa de procesado de vídeo para generar subtítulos sin depender de Python ni de PyTorch.
- Reconocimiento de voz en ruso: usar `gigaam-v4-rnnt-q8_0.gguf` (258,36 MiB) como motor ASR específico para ruso, con una huella de memoria muy reducida.
- Despliegue en dispositivos embebidos o de borde: la variante Q8_0 de GigaAM-v4 ocupa menos de 260 MiB, lo que la hace candidata para entornos con RAM limitada.
- Verificación de cadena de suministro de modelos: emplear los hashes SHA-256 y el `CONVERSION_RECEIPT.json` para auditar que los pesos desplegados corresponden exactamente a los checkpoints upstream fijados.
- Evaluación comparativa de ASR: disponer de GigaAM-v4 y Whisper Large v3 Turbo en el mismo formato y runtime facilita comparar ambos motores sobre el mismo conjunto de audio con un único stack de inferencia.
- Prototipado rápido de aplicaciones de voz en C++: al estar en GGUF y con licencia MIT, se pueden incorporar a productos comerciales sin restricciones adicionales de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella en disco por fichero: GigaAM-v4 Q8_0 258,36 MiB; GigaAM-v4 F16 466,60 MiB; Whisper Large v3 Turbo Q8_0 891,07 MiB; Whisper Large v3 Turbo F16 1547,32 MiB.
- VRAM/RAM estimada para inferencia: no disponible de forma oficial; como referencia, la variante Q8_0 de Whisper Large v3 Turbo debería caber en GPUs de consumo con 4 GB o más, y la F16 en torno a 2 GB de pesos más overhead del runtime.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) debería poder ejecutar las variantes Q8_0.
- Cabe en GPU de consumo: probable para todas las variantes según los tamaños de fichero, aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: runtime `audio.cpp` (versión de conversión `v0.9.8-mr3-acemusic`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-v4 (via este repo, Q8_0) | no disponible (258,36 MiB en disco) | no disponible | GGUF | MIT | Hugging Face |
| Whisper Large v3 Turbo (via este repo, Q8_0) | no disponible (891,07 MiB en disco) | no disponible | GGUF | MIT | Hugging Face |
| Whisper Large v3 Turbo (original, OpenAI) | ~809 M | 30 s por ventana (aprox.) | safetensors/PyTorch | MIT | Hugging Face |
| GigaAM-v4 (original, ai-sage) | no disponible | no disponible | safetensors/PyTorch | MIT | Hugging Face |

La comparativa se limita a los modelos de origen, ya que no se dispone de datos de benchmarks ni de parámetros desglosados por fichero en la información proporcionada.

## Limitaciones y advertencias

- Repositorio de conversión, no de entrenamiento: cualquier limitación de los modelos upstream (sesgos, alucinaciones en la transcripción, cobertura lingüística) se hereda sin cambios.
- Idiomas: no se detallan en la información disponible; GigaAM-v4 está orientado a ruso y Whisper Large v3 Turbo es multilingüe, pero no se confirma el conjunto exacto de idiomas soportados en estos GGUF.
- Contexto de audio: no se especifica la duración máxima de audio procesable por fichero.
- Runtime: la única herramienta de despliegue documentada es `audio.cpp`; no hay garantía de compatibilidad con otros runtimes GGUF.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los checkpoints upstream por si hubiera términos adicionales no reflejados aquí.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación comunitaria.
- No se documentan procesos de alineación, filtrado de sesgos ni evaluaciones de robustez para estos pesos convertidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/visporio/audio-cpp-gguf
- Modelo upstream GigaAM-v4: https://huggingface.co/ai-sage/GigaAM-v4
- Modelo upstream Whisper Large v3 Turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Herramienta de conversión `audio.cpp`: https://github.com/0xShug0/audio.cpp
