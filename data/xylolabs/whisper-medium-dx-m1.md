# Xylolabs/whisper-medium-DX-M1

## Resumen

`whisper-medium-DX-M1` es una conversión a grafos INT8 DXNN de `openai/whisper-medium` realizada por Xylolabs, pensada para ejecutarse en la NPU de borde DEEPX DX-M1 mediante el runtime `dx-open-runtime` y la librería `dxrt`. El modelo resuelve reconocimiento automático de voz (ASR) en inglés con un pipeline híbrido: la NPU ejecuta el encoder, las proyecciones del decoder y la cabeza de vocabulario, mientras que el host se encarga del log-mel, los LayerNorm, la atención del decoder y la decodificación greedy.

La relevancia de esta ficha está en que demuestra que un Whisper medium (769 M de parámetros en su versión original) puede ejecutarse en hardware de borde con NPU dedicada manteniendo una calidad muy cercana al modelo FP32 de referencia: 3,56 % de WER frente al 3,53 % de PyTorch FP32 en 500 clips de LibriSpeech test-clean, con un tiempo de 2,687 s para un clip de 11,065 s (RTF 0,2428) sobre una DX-M1 M.2 en PCIe 3.0 x4.

Es un proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd., y se distribuye bajo licencia Apache 2.0 heredada de `openai/whisper-medium`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) cuantizado a INT8 en grafos DXNN |
| Parametros totales | No disponible en la model card (el modelo base `openai/whisper-medium` tiene 769 M, dato no explicito en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (grafos DXNN); el repo ocupa 1,2 GB |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN para `dxrt` / `dx-open-runtime` (226 grafos, 1155,1 MB de memoria de dispositivo) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-medium` en la revisión `abdf7c39ab9d` y lo convierte a grafos DXNN de precisión INT8 para la NPU DEEPX DX-M1. La partición de cómputo es híbrida: la NPU ejecuta el encoder completo, las proyecciones del decoder y la cabeza de vocabulario (226 grafos, 1155,1 MB de memoria de dispositivo), mientras que el host ejecuta el preprocesado log-mel, los LayerNorm, la atención del decoder y la decodificación greedy. No se indica en la model card si hubo GPTQ, calibración específica, QAT ni qué proceso de cuantización se siguió más allá de la etiqueta `int8` y de los grafos DXNN publicados.

No se aportan datos de entrenamiento propios: el modelo hereda los pesos y el entrenamiento de `openai/whisper-medium` (Whisper no publica número exacto de tokens ni composición detallada del dataset en esta ficha). Tampoco se documenta RLHF ni DPO. La innovación técnica relevante es la propia partición NPU/host y el empaquetado en grafos DXNN que permite ejecutar Whisper medium en una NPU de borde con DMA fijado en unos 24 MiB en modo `fast`.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés, sin marcas de tiempo en la salida (`English without timestamps`).
- Transcripción de audio de hasta 30 s en formato 16 kHz mono, según el flujo de `Slowstart for humans`.
- Ejecución en NPU de borde DEEPX DX-M1 con runtime `dx-open-runtime` y librería `dxrt`.
- Benchmark publicado sobre LibriSpeech test-clean con WER de 3,56 % en 500 clips (10.027 palabras).
- Salida de tokens por fichero (`out/ids.txt`) y métricas de tiempo (`out/timing.json`), decodificables con `WhisperTokenizer`.
- No se documentan capacidades de traducción, detección de idioma, timestamps, tool calling, agentes ni visión en esta ficha.

## Casos de uso

- Transcripción en dispositivos de borde con NPU DX-M1: el modelo ejecuta el encoder y proyecciones en la NPU con 1155,1 MB de memoria de dispositivo, adecuado para cajas, gateways o equipos industriales con NPU DEEPX donde no hay GPU.
- Subtitulado o transcripción offline de grabaciones en inglés de hasta 30 s por fragmento: el flujo `Slowstart for humans` convierte audio a `f32le` 16 kHz mono con `ffmpeg` y produce `out/ids.txt` con los tokens.
- Evaluación comparativa de cuantización INT8 frente a FP32: el WER de 3,56 % frente a 3,53 % de PyTorch FP32 en 500 clips permite validar la pérdida de precisión de la cuantización en un entorno reproducible.
- Procesamiento de voz en kioscos o puntos de atención con requisitos de latencia fijos: el RTF 0,2428 medido en DX-M1 M.2 (PCIe 3.0 x4, fw 2.7.6) permite estimar el rendimiento antes de desplegar.
- Integración en pipelines C++20 sobre Linux con driver `dxm1-open`: el repositorio incluye `src/whisper_dx.cpp` y `src/rt/dx_open_rt.cpp`, compilables con `g++ -O3 -std=c++20 -march=native -fopenmp`.
- Pruebas de concepto con agentes de código: la model card indica un prompt para que un agente ejecute el modelo siguiendo el flujo `Slowstart for humans`, útil para reproducir el montaje en entornos de desarrollo.
- Evaluación de ASR en entornos sin GPU: al delegar en NPU y CPU del host, permite estudiar rendimiento en plataformas como Ryzen 5 9600X con `OMP_NUM_THREADS=6` y `WHISPER_SPIN_US=2000`.

## Benchmarks y rendimiento

Mediciones publicadas en la model card: DX-M1 M.2 (PCIe 3.0 x4, fw 2.7.6), Ryzen 5 9600X, `dxm1-open 3.2.2`, media de 2 medianas de 10 ejecuciones cada una, en periodos con la NPU a 70 °C o menos, sobre el clip `6930-75918-0004` de LibriSpeech test-clean (11,065 s) y con corpus de 500 clips adicionales (10.027 palabras).

| Metrica | Valor |
|---|---:|
| Tiempo del clip de 11,065 s | 2,687 s (RTF 0,2428) |
| Tiempo de encoder | 1,502 s |
| Memoria de dispositivo | 1155,1 MB (226 grafos) |
| Tokens del clip de benchmark | Iguales que PyTorch FP32 |
| WER (500 clips) | 3,56 % (PyTorch FP32: 3,53 %) |

No se publican MMLU, HumanEval, GSM8K ni benchmarks de clasificación en esta informacion disponible (no aplican al tipo de modelo).

## Requisitos de hardware

- Memoria de dispositivo en la NPU: 1155,1 MB (226 grafos DXNN).
- Memoria DMA fijada en modo `fast`: aproximadamente 24 MiB (`ulimit -l`).
- Hardware NPU objetivo: DEEPX DX-M1, en formato M.2 PCIe 3.0 x4 con firmware 2.7.6 según el benchmark.
- Entorno probado con CPU Ryzen 5 9600X y 6 hilos OpenMP (`OMP_NUM_THREADS=6`).
- Driver y runtime: `dxm1-open 3.2.2` (repo `dx-open-driver`), `dx-open-runtime` y librería `dxrt`.
- Compilación: C++20 con `g++ -O3 -std=c++20 -march=native -fopenmp`, sobre Linux.
- Preprocesado de audio: `ffmpeg` para convertir a 16 kHz mono `f32le`.
- Rendimiento: RTF 0,2428 y tiempo de encoder de 1,502 s en el setup de benchmark.
- Opciones de despliegue: la model card solo documenta el flujo con `whisper_dx` y `dx-open-runtime`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/whisper-medium-DX-M1` | No disponible (base Whisper medium: 769 M) | No disponible | WER 3,56 % en 500 clips; RTF 0,2428 en DX-M1 | Apache 2.0 | Hugging Face, grafos DXNN |
| `openai/whisper-medium` (FP32 de referencia) | 769 M | No disponible | WER 3,53 % en los mismos 500 clips | Apache 2.0 | Hugging Face |
| Alternativas cuantizadas para CPU/GPU | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación explícita de la ficha es frente a la versión FP32 del propio `openai/whisper-medium`: la pérdida de precisión es de 0,03 puntos de WER (3,56 % frente a 3,53 %) y los tokens generados coinciden en el clip de benchmark.

## Limitaciones y advertencias

- Idiomas: solo inglés (`language: en`); no se documenta multilingüismo ni detección de idioma.
- Sin marcas de tiempo: la model card indica explícitamente que el flujo produce inglés sin timestamps.
- Duración de audio: el procedimiento descrito cubre clips de hasta 30 s; no se documenta streaming ni audio largo.
- Despliegue atado al ecosistema DEEPX: requiere NPU DX-M1, driver `dxm1-open`, `dx-open-runtime` y grafos DXNN; no es un checkpoint `safetensors` ni GGUF estándar.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el proyecto es comunitario y no está respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Riesgo de alucinación y sesgo: propio de Whisper medium; no se aportan datos adicionales de evaluación de sesgos ni de robustez.
- Cifras de rendimiento dependientes del entorno: RTF y tiempos se midieron con firmware 2.7.6, `dxm1-open 3.2.2` y temperatura de dispositivo igual o inferior a 70 °C; otros entornos pueden variar.
- Popularidad y soporte: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no hay resultados de benchmarks adicionales publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-medium-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-medium/tree/abdf7c39ab9d0397620ccaea8974cc764cd0953e
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/whisper-medium-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (recursos graficos): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y NOTICE: referenciados en la model card (ficheros del propio repositorio de Hugging Face)
