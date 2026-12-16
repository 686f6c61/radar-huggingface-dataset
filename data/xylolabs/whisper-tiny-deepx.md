# Xylolabs/whisper-tiny-DEEPX

## Resumen

whisper-tiny-DEEPX es una conversión a grafos DXNN en INT8 del modelo de reconocimiento automático de voz openai/whisper-tiny, publicada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo nuevo: es una cuantización y empaquetado específico para hardware de borde (edge NPU), con el objetivo de acelerar la inferencia de ASR en dispositivos de bajo consumo con una pérdida mínima de precisión.

La segmentación del cómputo es híbrida: la NPU ejecuta el encoder, todas las proyecciones del decoder y la cabeza de vocabulario (44 grafos, 128,1 MB de memoria de dispositivo), mientras que el host calcula el log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El modelo conserva la arquitectura y los pesos de whisper-tiny (39 M de parámetros, contexto de audio de 30 s), por lo que hereda sus capacidades y limitaciones.

Es relevante porque demuestra un flujo de despliegue de ASR en NPU de borde con un WER de 8,90 % frente al 8,82 % del FP32 de PyTorch en 500 clips de LibriSpeech test-clean, y un factor de tiempo real de 0,0167 (0,185 s para un clip de 11,065 s) sobre una tarjeta DX-M1 M.2 con PCIe Gen3 x4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny), cuantizado a INT8 y compilado a grafos DXNN |
| Parametros totales | 39 M (heredados de openai/whisper-tiny) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Audio de hasta 30 s (ventana nativa de Whisper); no disponible el número de tokens de texto |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | Inglés (en); otros idiomas y traducción no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN empaquetados (repo de 0,1 GB), con runner C++20 y runtime dx-open-runtime |

## Arquitectura y entrenamiento

El modelo subyacente es openai/whisper-tiny, un transformer encoder-decoder de 39 M de parámetros entrenado por OpenAI para reconocimiento de voz y traducción. En esta variante, el encoder, las proyecciones del decoder y la cabeza de vocabulario se han cuantizado a INT8 y compilado a 44 grafos DXNN para la NPU DX-M1. El resto del pipeline (log-mel, LayerNorm, atención del decoder y decodificación greedy) se ejecuta en CPU del host.

No se han publicado datos sobre el proceso de cuantización (calibración, método de cuantización, dataset de calibración) ni sobre el entrenamiento original más allá de lo que documenta la model card de whisper-tiny. La model card indica que el número de tokens generados en el clip de benchmark coincide con el de PyTorch FP32, y que el WER en 500 clips de test-clean es 8,90 % frente a 8,82 % en FP32.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés sobre audio de 16 kHz mono de hasta 30 s.
- Transcripción sin timestamps (el prompt del paquete `pack/manifest.txt` es transcripción en inglés sin marcas de tiempo).
- Decodificación greedy en el host a partir de los IDs de token generados por la NPU.
- Ejecución en NPU de borde DEEPX DX-M1 con el runtime dx-open-runtime.
- No se ha evaluado traducción ni transcripción en otros idiomas.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción en tiempo real en dispositivos de borde: con un factor de tiempo real de 0,0167 sobre DX-M1, el modelo puede transcribir audio de forma continua en un dispositivo embebido con NPU, liberando la CPU del host para otras tareas.
- Subtitulado o dictado en aplicaciones de escritorio con NPU dedicada: el runner C++20 y el runtime dx-open-runtime permiten integrar la transcripción en una aplicación nativa Linux con audio de 16 kHz mono.
- Procesamiento por lotes de grabaciones cortas: clips de hasta 30 s se transcriben en ~0,2 s en el hardware de referencia, lo que permite procesar archivos de audio en pipelines offline con baja latencia.
- Asistentes de voz en local sin conexión: al ejecutarse íntegramente en NPU más host, no requiere servicios en la nube y mantiene el audio en el dispositivo.
- Evaluación y prototipado de pipelines ASR en hardware DEEPX: sirve como referencia para medir el impacto de la cuantización INT8 frente a FP32 (diferencia de WER de 0,08 puntos en el conjunto evaluado).
- Integración en sistemas de registro de reuniones o notas de voz en inglés: la ventana de 30 s cubre segmentos típicos de habla y el modelo puede encadenarse con un segmentador externo para audio más largo.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6), host Ryzen 5 9600X, driver `dxm1-open 3.2.2`, media de 4 medianas de 10 ejecuciones cada una, con temperatura de dispositivo ≤ 70 °C, sobre el clip `6930-75918-0004` de LibriSpeech test-clean (11,065 s) y WER de corpus sobre 500 clips adicionales (10.027 palabras):

| Metrica | Valor |
|---|---|
| Tiempo de transcripcion (clip de 11,065 s) | 0,185 s (factor de tiempo real 0,0167) |
| Tiempo del encoder | 0,089 s |
| Memoria de dispositivo | 128,1 MB (44 grafos) |
| Tokens en el clip de benchmark | igual que PyTorch FP32 |
| WER en 500 clips de test-clean | 8,90 % (PyTorch FP32: 8,82 %) |

La model card remite a `BENCHMARKS.md` para comparaciones con whisper.cpp y con cifras publicadas por DEEPX, pero esos datos no están incluidos en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4, firmware 2.7.6) con el driver `dxm1-open` cargado en Linux.
- Memoria de dispositivo: 128,1 MB para los 44 grafos DXNN.
- Host: CPU x86-64 con soporte C++20 y OpenMP; el benchmark usó un Ryzen 5 9600X con `OMP_NUM_THREADS=6`.
- Memoria de host: el modo `WHISPER_MODE=fast` fija unos 24 MiB para DMA, por lo que `ulimit -l` debe permitir más de esa cantidad.
- No se documenta ejecución en GPU consumer (RTX 4090, etc.) ni en GPU de datacenter (A100, H100): el modelo está empaquetado para NPU DX-M1.
- Despliegue: runner C++20 incluido en `src/` con dx-open-runtime; se anuncia un runner en Rust como trabajo futuro. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,185 s por clip de 11,065 s (encoder 0,089 s) en el hardware de referencia. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-DEEPX | 39 M (INT8, DXNN) | Audio de 30 s | WER 8,90 % en 500 clips test-clean (DX-M1) | Apache 2.0 | Hugging Face, requiere NPU DX-M1 |
| openai/whisper-tiny (FP32) | 39 M | Audio de 30 s | WER 8,82 % en 500 clips test-clean (PyTorch FP32) | Apache 2.0 | Hugging Face, CPU/GPU |
| whisper.cpp (whisper-tiny) | 39 M (cuantizado) | Audio de 30 s | Comparación referenciada en BENCHMARKS.md, no disponible en la información proporcionada | MIT (proyecto) / Apache 2.0 (pesos) | GitHub, CPU/GPU |

## Limitaciones y advertencias

- Solo se ha evaluado transcripción en inglés sin timestamps; otros idiomas y la traducción no se han evaluado.
- El WER de 8,90 % corresponde a LibriSpeech test-clean, un conjunto relativamente limpio; el rendimiento en audio ruidoso, con acento o de dominio específico no está documentado.
- La cuantización INT8 introduce una degradación pequeña pero medible (8,90 % frente a 8,82 % de WER en el conjunto evaluado); no se documenta el método de calibración ni su robustez fuera de ese conjunto.
- El modelo requiere hardware DEEPX DX-M1 y el driver `dxm1-open`; no es portable a GPU o CPU sin volver a los pesos originales de whisper-tiny.
- El runner C++20 es una copia del runtime con el que se midió; el runner en Rust está anunciado pero no disponible.
- El modo `WHISPER_MODE=fast` requiere permisos de bloqueo de memoria (`ulimit -l` > 24 MiB).
- Licencia Apache 2.0 heredada de openai/whisper-tiny; el proyecto es independiente y no está afiliado ni patrocinado por DEEPX Co., Ltd.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de silencio o audio de baja calidad; no se documentan mitigaciones específicas en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-tiny-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-tiny/tree/169d4a4341b33bc18d8881c4b69c2e104e1cc0af
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y proyecto tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
