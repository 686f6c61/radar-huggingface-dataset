# transcribe-srt/gigaam-v4-rnnt-streaming-int8

## Resumen

`transcribe-srt/gigaam-v4-rnnt-streaming-int8` es un paquete ONNX de reconocimiento automático de voz (ASR) en streaming, derivado del checkpoint oficial `ai-sage/GigaAM-v4` de SberDevices / Sber AI. No es una publicación oficial de GigaAM: se trata de una exportación de terceros (proyecto `transcribe-srt`) que convierte el modelo base en grafos con estado, caches de encoder y una etapa de encoder cuantizada a INT8, pensados para ejecutarse con ONNX Runtime sobre CPU.

El modelo emplea una arquitectura RNN-T (Transducer) end-to-end con puntuación y capitalización integradas, y añade contexto futuro configurable de 160, 320 o 640 ms (los grafos publicados usan 640 ms). Soporta ruso e inglés y se distribuye bajo licencia MIT, con un total de nueve ficheros de runtime que suman unos 241 MiB (252 844 170 bytes).

Su relevancia práctica reside en que permite transcripción de voz de baja latencia en entornos sin GPU, con un consumo de memoria reducido gracias a la cuantización INT8, lo que facilita el despliegue en servidores modestos, portátiles o dispositivos embebidos. La contrapartida es que el paquete no incluye aplicación de inferencia: requiere un runtime de streaming que entienda el manifiesto de grafos incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (Transducer) end-to-end con encoder con estado, decoder y joint; exportado como grafos ONNX de streaming con caches |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; contexto futuro de audio configurable de 160, 320 o 640 ms (grafos publicados: 640 ms) |
| Tipos de cuantizacion | INT8 (encoder step); el exportador también genera una variante FP32 no publicada en este repositorio |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos de streaming con fichero sidecar `.onnx.data` de inicializadores externos) |

## Arquitectura y entrenamiento

El modelo sigue el esquema RNN-T: un frontend de log-mel en streaming (`v4_rnnt_dynamic_stream_frontend.onnx`), un encoder con estado que mantiene caches entre fragmentos de audio (`v4_rnnt_dynamic_stream_step.int8.onnx`, con sus inicializadores externos en `.onnx.data`), y una cabeza RNN-T compuesta por decoder (`v4_rnnt_dynamic_e2e_decoder.onnx`) y joint (`v4_rnnt_dynamic_e2e_joint.onnx`). El tokenizador se distribuye en formato SentencePiece (`v4_rnnt_dynamic_e2e_tokenizer.model`) junto con el vocabulario (`v4_rnnt_dynamic_e2e_vocabulary.txt`).

La exportación se realiza directamente desde el checkpoint oficial `ai-sage/GigaAM-v4` mediante el cuantizador en Rust `transcribe-srt-quantizer`, que genera los grafos de contexto dinámico y aplica cuantización INT8 al paso de encoder. No se emplea ninguna exportación ONNX de terceros. La model card documenta los hashes SHA-256 del `config.json`, `model.safetensors` y tokenizador de origen, así como los hashes de cada fichero del paquete, lo que permite verificar la procedencia. No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz en streaming con estado persistente entre fragmentos de audio.
- Transcripción en ruso e inglés.
- Puntuación y capitalización integradas de forma end-to-end en la cabeza RNN-T.
- Contexto futuro configurable (160, 320 o 640 ms) para ajustar el equilibrio entre latencia y precisión.
- Ejecución sobre CPU con ONNX Runtime mediante grafos cuantizados a INT8.
- No incluye soporte de tool calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento explícito.

## Casos de uso

- Subtitulado en directo de vídeo o audio en ruso e inglés: el modelo procesa fragmentos de audio de forma incremental con caches de encoder, lo que permite emitir hipótesis parciales con un retardo de contexto futuro de 640 ms, adecuado para generar subtítulos casi en tiempo real.
- Transcripción de reuniones y llamadas: la ejecución en CPU con ONNX Runtime y un paquete de unos 241 MiB permite desplegar el modelo en servidores sin GPU o en portátiles, transcribiendo audio en ruso o inglés con puntuación y mayúsculas ya incorporadas.
- Generación de ficheros SRT en pipelines de postproducción: el proyecto de origen (`transcribe-srt`) está orientado a la creación de subtítulos, por lo que el paquete encaja en flujos por lotes que segmentan audio, transcriben y ensamblan subtítulos.
- Asistentes de voz embebidos: el tamaño reducido y la cuantización INT8 lo hacen viable en dispositivos con recursos limitados que necesiten reconocimiento de voz local sin depender de la nube.
- Análisis de grabaciones de atención al cliente: permite transcribir grandes volúmenes de audio en servidores CPU, con la puntuación y capitalización ya resueltas, para alimentar sistemas de búsqueda o analítica de texto.
- Verificación y auditoría de cadenas de suministro de modelos: los hashes SHA-256 documentados de origen y de cada fichero permiten reproducir la exportación con `transcribe-srt-quantizer` y auditar que el paquete deriva del checkpoint oficial de GigaAM-v4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el objetivo declarado (CPU ONNX Runtime); el paquete ocupa unos 241 MiB en disco y el encoder INT8 con sus inicializadores externos ronda los 240 MB, por lo que la memoria RAM necesaria para cargar los grafos es del orden de unos cientos de megabytes, sin cifra oficial publicada.
- GPU recomendadas: no disponible; la model card indica explícitamente que no se implica soporte CUDA.
- Cabe en hardware consumer: sí, está orientado a CPU, por lo que puede ejecutarse en portátiles y equipos de escritorio convencionales sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime con una implementación de streaming que entienda el manifiesto `v4_rnnt_dynamic.streaming.json` y la configuración `v4_rnnt_dynamic.yaml`; no es compatible con scripts de serving genéricos de GigaAM ni con inferencia por lotes estándar.
- Latencia y throughput estimados: no disponible; el retardo mínimo está condicionado por el contexto futuro de 640 ms de los grafos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / latencia | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `transcribe-srt/gigaam-v4-rnnt-streaming-int8` | No disponible | Contexto futuro de 640 ms en los grafos publicados (configurable 160/320/640 ms) | ru, en | MIT | ONNX de streaming con encoder INT8 |
| `ai-sage/GigaAM-v4` (modelo base oficial) | No disponible | No disponible | ru, en | MIT | safetensors (checkpoint original) |
| Otras exportaciones ONNX de GigaAM | No disponible | No disponible | ru, en | MIT (heredada) | ONNX genérico, sin interfaz de streaming con estado |

La diferencia principal frente al checkpoint oficial es el formato y la interfaz: el modelo base se distribuye en safetensors para inferencia con el código de GigaAM, mientras que este paquete ofrece grafos ONNX con estado y cuantización INT8 para streaming en CPU. No se dispone de datos de benchmarks que permitan comparar la precisión entre ambos.

## Limitaciones y advertencias

- La cuantización INT8 sacrifica una pequeña cantidad de precisión a cambio de tamaño y velocidad en CPU; no se publican métricas concretas de esa pérdida.
- Solo se admiten ruso e inglés; no hay soporte para otros idiomas.
- El paquete está diseñado para CPU ONNX Runtime y para la interfaz de streaming con estado descrita en el manifiesto; no implica soporte CUDA ni compatibilidad con inferencia por lotes genérica.
- No es una publicación oficial de GigaAM ni está afiliada, patrocinada o respaldada por SberDevices / Sber AI.
- No se incluye aplicación de inferencia: el usuario debe aportar un runtime de streaming que interprete el manifiesto.
- Los nueve ficheros de runtime forman una unidad y deben mantenerse juntos con los nombres sin cambios; el sidecar `.onnx.data` es obligatorio para el grafo del encoder.
- Se recomienda verificar los ficheros contra `SHA256SUMS` antes de su uso.
- La licencia MIT del proyecto upstream debe conservarse en cualquier copia o redistribución (`LICENSE` incluido en el repositorio).
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/transcribe-srt/gigaam-v4-rnnt-streaming-int8
- Modelo base oficial: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio GigaAM (código y pesos): https://github.com/salute-developers/GigaAM
- Exportador y cuantizador `transcribe-srt`: https://github.com/zxkr/transcribe-srt
- Documentación del contrato de exportación: https://github.com/zxkr/transcribe-srt/blob/main/docs/MODEL-EXPORT.md
