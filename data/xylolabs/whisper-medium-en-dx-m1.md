# Xylolabs/whisper-medium.en-DX-M1

## Resumen

`Xylolabs/whisper-medium.en-DX-M1` es una exportación en formato DXNN con cuantización INT8 de `openai/whisper-medium.en`, orientada a la inferencia de reconocimiento automático del habla (ASR) sobre la NPU de borde DEEPX DX-M1. El modelo lo publica Xylolabs, proyecto comunitario no afiliado a DEEPX, y se apoya en el runtime `dx-open-runtime` junto con el driver `dxm1-open`. La precisión del checkpoint original se conserva razonablemente tras la cuantización: sobre 500 clips de LibriSpeech test-clean (10.027 palabras) obtiene un WER del 3,83 %, frente al 3,96 % del modelo Whisper FP32 en PyTorch.

El paquete contiene 206 grafos DXNN que ocupan 1.157,8 MB en memoria de dispositivo, y el repositorio completo pesa 1,2 GB. En una DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6) con Ryzen 5 9600X, un clip de 11,065 s se transcribe en 2,601 s (RTF 0,2351), de los cuales 1,510 s corresponden al encoder. La distribución de cómputo es híbrida: la NPU ejecuta el encoder, las proyecciones del decoder y la cabeza de vocabulario, mientras que el host asume el log-mel, los LayerNorm, la atención del decoder y la decodificación greedy.

Es relevante ahora porque demuestra una ruta de despliegue de Whisper medium en hardware de borde con aceleración NPU real y sin degradación medible de WER, algo poco común en el ecosistema abierto. El alcance está acotado: solo inglés, sin timestamps y clips de hasta 30 s de audio mono a 16 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) exportado a grafos DXNN para NPU DX-M1 |
| Parametros totales | No disponible explícitamente; el modelo base es Whisper medium (769 M según el checkpoint original de OpenAI) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de hasta 30 s (16 kHz mono); contexto textual equivalente al de Whisper medium |
| Tipos de cuantizacion | INT8 (grafos DXNN); no se documentan formatos GGUF/GGML |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (heredada de openai/whisper-medium.en, con NOTICE) |
| Formato de pesos | DXNN (206 grafos) para runtime `dx-open-runtime`; librería `dxrt` |

## Arquitectura y entrenamiento

El modelo base es `openai/whisper-medium.en` (commit `2e98eb6279ed`), un transformer encoder-decoder entrenado por OpenAI para transcripción de voz en inglés, con entrada de espectrograma log-mel y salida de tokens de texto. Xylolabs no reentrena el modelo: cuantiza a INT8 las partes que se ejecutan en la NPU y genera grafos DXNN específicos para el DX-M1. La partición de cómputo deja en el acelerador el encoder, las proyecciones del decoder y la cabeza de vocabulario, y en la CPU el preprocesado log-mel, la normalización por capas, la autoatención y la decodificación greedy.

No hay detalles en la model card sobre el dataset de entrenamiento original, el número de tokens, ni sobre fases de RLHF o DPO, ya que es un checkpoint cuantizado, no un modelo nuevo. La innovación técnica del paquete es la exportación a DXNN con cuantización INT8 y la integración con la API `dxrt`; el modo `fast` (`WHISPER_MODE=fast`) fija aproximadamente 24 MiB de memoria DMA, lo que obliga a ajustar `ulimit -l`.

## Capacidades

- Transcripción de voz a texto en inglés para clips de hasta 30 s a 16 kHz mono.
- Detección de actividad de voz y puntuación implícita en la salida del modelo base.
- Decodificación greedy (no se documenta beam search ni decodificación especulativa).
- La salida son IDs de tokens que se decodifican con `WhisperTokenizer` de `openai/whisper-medium.en`.
- No incluye timestamps (la model card indica explícitamente "English without timestamps").
- No contempla tool calling, capacidades de agente ni razonamiento multi-paso: es un modelo puramente ASR.
- Multilingüe: no disponible, solo inglés.

## Casos de uso

- Transcripción en dispositivos de borde: integrar la NPU DX-M1 en un sistema embebido para transcribir audio corto en local, sin enviar voz a la nube, con un RTF de 0,235 que permite operar en tiempo real holgado.
- Subtitulado de clips y notas de voz: procesar segmentos de hasta 30 s en una aplicación de grabación de audio y construir subtítulos fragmentados, teniendo en cuenta que el paquete no genera timestamps.
- Kioscos y asistentes por voz en local: usar el modelo como primer eslabón ASR en un pipeline que envíe después la transcripción a un LLM, aprovechando que la salida es texto plano y el modelo no necesita red.
- Vigilancia y monitoreo con privacidad por diseño: transcripción on-device de audio ambiental en oficinas o salas de reuniones, con WER del 3,83 % en LibriSpeech test-clean y sin exfiltración de voz.
- Evaluación de plataformas de borde: usar este paquete como banco de pruebas de rendimiento de la DX-M1 (2,601 s para 11,065 s de audio, 1.510 s de encoder), útil para comparar latencia del acelerador con otras opciones de despliegue.
- Prototipado de pipelines ASR en C++: la muestra de uso (`src/whisper_dx.cpp` con C++20 y OpenMP) sirve como base para incorporar transcripción en aplicaciones nativas Linux sobre `dxm1-open`.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X y `dxm1-open 3.2.2`, media de 2 medianas de 10 ejecuciones con temperatura de dispositivo <= 70 °C:

| Metrica | Valor |
|---|---:|
| Tiempo clip de 11,065 s | 2,601 s (RTF 0,2351) |
| Tiempo de encoder | 1,510 s |
| Memoria de dispositivo | 1.157,8 MB (206 grafos) |
| Tokens del clip de prueba | Igual que PyTorch FP32 |
| WER (500 clips LibriSpeech test-clean, 10.027 palabras) | 3,83 % (PyTorch FP32: 3,96 %) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, al no ser un modelo de propósito general. El único punto de referencia es el WER frente al checkpoint FP32, que muestra una mejora de 0,13 puntos porcentuales tras la cuantización INT8 (posiblemente por efectos menores de regularización del quantizado o diferencias de decodificación).

## Requisitos de hardware

- VRAM / memoria de dispositivo: 1.157,8 MB en la DX-M1 (206 grafos DXNN); adicionalmente ~24 MiB de DMA en modo `fast`.
- Acelerador objetivo: NPU DEEPX DX-M1 (benchmark en formato M.2 con PCIe 3.0 x4, firmware 2.7.6). No está pensado para GPU NVIDIA/AMD.
- CPU host: se requiere Linux con el driver `dxm1-open`; el benchmark se ejecutó con un Ryzen 5 9600X y 6 hilos OpenMP.
- Cabe en consumer GPU: no aplica: el paquete usa `dxrt` y grafos DXNN, no safetensors ni GGUF.
- Opciones de despliegue: únicamente a través de `dx-open-runtime` / `dxm1-open` con la muestra C++ `src/whisper_dx.cpp`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,2351 en el clip de 11,065 s (2,601 s totales, 1,510 s de encoder). No se publican cifras de throughput agregado en tiempo real ni latencia por token.
- Limitaciones de memoria: el empaquetado `WHISPER_MODE=fast` requiere ajustar `ulimit -l` (~24 MiB de DMA).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/whisper-medium.en-DX-M1 | Whisper medium INT8 (769 M aprox.) | Hasta 30 s, inglés | WER 3,83 % (LibriSpeech test-clean, 500 clips) | Apache-2.0 | Hugging Face, librería `dxrt` |
| openai/whisper-medium.en | 769 M aprox. | Hasta 30 s, inglés | WER 3,96 % (FP32 en PyTorch, mismo corpus) | Apache-2.0 | Hugging Face, transformers |
| openai/whisper-small.en | 244 M aprox. | Hasta 30 s, inglés | No disponible en la información proporcionada; inferior en la documentación de OpenAI | Apache-2.0 | Hugging Face, transformers |
| whisper-large-v3 | 1.550 M aprox. | Hasta 30 s, multilingüe | No disponible en la información proporcionada | MIT (según documentación de OpenAI) | Hugging Face, transformers |

La comparación directa sólo es fiable con el checkpoint `whisper-medium.en` FP32 por compartir base y corpus de evaluación; `whisper-small.en` y `whisper-large-v3` se incluyen como referencias de la familia Whisper, sin datos de rendimiento en la información disponible.

## Limitaciones y advertencias

- Solo inglés: el modelo no transcribe otros idiomas, a diferencia de `whisper-large-v3` o `whisper-medium` multilingüe.
- No genera timestamps, lo que impide alinear la transcripción con marcas de tiempo o construir subtítulos SRT de precisión.
- Ventana de audio limitada a 30 s; para grabaciones más largas hay que trocear y gestionar solapamientos manualmente.
- El cálculo se reparte entre NPU y host: los LayerNorm, la atención del decoder y la decodificación greedy corren en CPU, por lo que el rendimiento depende de la CPU host (benchmark con Ryzen 5 9600X y OpenMP).
- Dependencia de hardware y driver específicos (DX-M1 + `dxm1-open` + `dx-open-runtime`); no es portable a GPU sin reexportar el modelo.
- Requiere ajustar `ulimit -l` (~24 MiB de DMA) en modo `fast`; sin este ajuste puede fallar el arranque.
- Cuantización INT8: aunque en el benchmark el WER es ligeramente mejor que FP32, la degradación puede aparecer en dominios acústicos distintos al de LibriSpeech (ruido, acentos, jerga); se recomienda evaluar con el corpus de destino.
- Riesgo de alucinación propia de Whisper en segmentos silenciosos o música, aunque no está documentado en la model card; aplicar VAD es recomendable en producción.
- Restricción de licencia: aunque Apache-2.0 permite uso comercial, se debe preservar el `LICENSE` y `NOTICE` de OpenAI; el proyecto se declara no afiliado a DEEPX, y el uso de las marcas DEEPX/DX-M1 tiene restricciones de marca.
- Descargas y likes: 0 en el momento de la consulta (creado el 15 de diciembre de 2026), por lo que la madurez de la comunidad y el soporte son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-medium.en-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-medium.en/tree/2e98eb6279edf5095af0c8dedb36bdec0acd172b
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio auxiliar citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Metodología de benchmarks: `BENCHMARKS.md` dentro del repositorio del modelo (no enlazado externamente en la información disponible)
