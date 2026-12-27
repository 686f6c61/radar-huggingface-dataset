# Xylolabs/whisper-medium.en-DEEPX

## Resumen

whisper-medium.en-DEEPX es una version cuantizada a INT8 del modelo de reconocimiento automatico del habla openai/whisper-medium.en, publicada por Xylolabs y empaquetada como grafos DXNN para la NPU DEEPX DX-M1. El objetivo es ejecutar transcripcion en ingles sobre aceleradores de borde (edge NPU) con un runtime propio, sin depender de GPUs de gran consumo.

El repositorio incluye 206 grafos DXNN (1,2 GB) y un ejemplo en C++20 (`whisper_dx.cpp`) que se compila contra el runtime dx-open-runtime y el driver dxm1-open. La NPU ejecuta el encoder, las proyecciones del decoder y la cabeza del vocabulario; el host se encarga del log-mel, LayerNorm, la atencion del decoder y la decodificacion greedy.

Es relevante porque demuestra una ruta de despliegue completa para Whisper medium en hardware especializado de bajo consumo, con una perdida minima de precision: el autor reporta un WER de 3,83 % frente al 3,96 % del modelo original en FP32 sobre 500 clips de LibriSpeech test-clean.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium.en), grafos DXNN cuantizados a INT8 |
| Parametros totales | No disponible en la informacion proporcionada (modelo base: whisper-medium.en) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; ventana de audio de entrada de hasta 30 s a 16 kHz mono |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (206 grafos), libreria dxrt; repo de 1,2 GB |

## Arquitectura y entrenamiento

Se parte de openai/whisper-medium.en (commit `2e98eb6279ed`) y se generan grafos DXNN en INT8 para la NPU DEEPX DX-M1. El reparto de computo es hibrido: la NPU ejecuta el encoder, las proyecciones del decoder y la cabeza del vocabulario, mientras que el host ejecuta el preprocesado log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni el procedimiento exacto de cuantizacion (calibracion, conjunto de datos, metodo post-entrenamiento o QAT). Tampoco se menciona el uso de RLHF o DPO. El unico dato de proceso es que la salida es en ingles y sin marcas de tiempo.

## Capacidades

- Reconocimiento automatico del habla en ingles para audio mono a 16 kHz de hasta 30 segundos por pasada.
- Transcripcion sin timestamps (modo soportado por el ejemplo incluido).
- Inferencia en NPU de borde mediante el runtime dx-open-runtime y el driver dxm1-open.
- Ejecucion en modo `fast` con fijacion de aproximadamente 24 MiB de DMA (`ulimit -l`).
- Salida de tokens en `out/ids.txt` y metricas de tiempo en `out/timing.json`, decodificables con el tokenizer de openai/whisper-medium.en.
- No se mencionan capacidades de tool calling, agentes, vision, audio mas alla de ASR ni modos de razonamiento.

## Casos de uso

- Transcripcion local en dispositivos de borde: el modelo cabe en una NPU DX-M1 M.2 y procesa audio de 16 kHz sin GPU, adecuado para dictado o notas de voz en equipos embebidos.
- Subtitulado de contenido en ingles: el pipeline genera tokens y tiempos de proceso; aunque el ejemplo no emite timestamps, el modelo base Whisper medium.en los soporta en otras rutas de ejecucion.
- Analisis de llamadas o reuniones en ingles: con un RTF de 0,2351 sobre el clip de prueba, un audio de 11 s se transcribe en unos 2,6 s, lo que permite procesar grabaciones por lotes con baja latencia.
- Integracion en pipelines de servidores pequenos o industriales: el runtime C++20 se compila para Linux con OpenMP y solo requiere el driver dxm1-open, sin pila CUDA.
- Evaluacion de cuantizacion INT8 frente a FP32: el autor ofrece BENCHMARKS.md con metodologia comparable, util para validar perdida de precision antes de desplegar en produccion.
- Automatizacion asistida por agentes de codigo: la model card incluye un prompt para que un agente de programacion ejecute el quickstart, pensado para reproducir el despliegue de forma rapida.

## Benchmarks y rendimiento

Datos publicados por el autor (DX-M1 M.2 por PCIe 3.0 x4, firmware 2.7.6, Ryzen 5 9600X, dxm1-open 3.2.2; media de 2 medianas de 10 ejecuciones a temperatura de dispositivo igual o inferior a 70 grados C):

| Metrica | Valor |
|---|---:|
| Clip LibriSpeech test-clean de 11,065 s (`6930-75918-0004`) | 2,601 s (RTF 0,2351) |
| Tiempo del encoder | 1,510 s |
| Memoria de dispositivo | 1157,8 MB (206 grafos) |
| Tokens del clip de benchmark | Igual que PyTorch FP32 |
| WER en 500 clips de test-clean (10 027 palabras) | 3,83 % (PyTorch FP32: 3,96 %) |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente en el dispositivo: 1157,8 MB de memoria para los 206 grafos DXNN en INT8.
- Acelerador: NPU DEEPX DX-M1 (probado en formato M.2 con PCIe 3.0 x4 y firmware 2.7.6).
- Host: no se especifican requisitos minimos; el benchmark usa un Ryzen 5 9600X con 6 hilos OpenMP (`OMP_NUM_THREADS=6`).
- Compatibilidad con GPU de consumo: no disponible; el despliegue documentado depende de la NPU DX-M1.
- Opciones de despliegue: dx-open-runtime con driver dxm1-open (Linux) y el ejecutable `whisper_dx` compilado desde `src/whisper_dx.cpp`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,601 s para un clip de 11,065 s (RTF 0,2351), con 1,510 s solo de encoder; en modo `fast` se fijan unos 24 MiB de DMA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium.en-DEEPX | No disponible | Hasta 30 s, ingles | WER 3,83 % (500 clips), RTF 0,2351 en DX-M1 | Apache 2.0 | Hugging Face, runtime DX |
| openai/whisper-medium.en (FP32) | No disponible | Hasta 30 s, ingles | WER 3,96 % (500 clips, PyTorch FP32) | Apache 2.0 | Hugging Face |
| whisper-medium multilingue | No disponible | Hasta 30 s, multilingue | No disponible en la informacion | Apache 2.0 | Hugging Face |
| whisper-small.en | No disponible | Hasta 30 s, ingles | No disponible en la informacion | Apache 2.0 | Hugging Face |

Los datos de parametros y de rendimiento de las alternativas no estan detalladas en la informacion proporcionada; la unica comparacion cuantitativa disponible es la del propio autor frente a la version FP32.

## Limitaciones y advertencias

- Solo soporta ingles; no transcribe audio multilingue.
- El ejemplo incluido transcripcion sin timestamps.
- Audio limitado a 30 s por pasada y a 16 kHz mono en el flujo documentado.
- Riesgo de alucinacion propio de Whisper en audio con ruido, silencios largos o baja calidad; no se documentan mitigaciones en esta version.
- Requiere hardware DEEPX DX-M1 y los drivers/runtimes asociados (dx-open-runtime, dxm1-open); no es ejecutable directamente en GPU o CPU convencionales con este paquete.
- El modo `fast` necesita `ulimit -l` para reservar unos 24 MiB de DMA.
- Licencia Apache 2.0 heredada de openai/whisper-medium.en; revisar NOTICE para atribuciones.
- Proyecto comunitario independiente y no afiliado a DEEPX Co., Ltd.; el entorno de despliegue es menos habitual que CUDA o PyTorch y aun cuenta con 0 descargas y 0 likes, sin validacion amplia de la comunidad.
- No se dispone de informacion sobre sesgos del modelo cuantizado ni de pruebas fuera de LibriSpeech test-clean.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-medium.en-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-medium.en
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/whisper-medium.en-deepx/
- Suite abierta: https://github.com/XylolabsInc/dx-open-suite
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y scripts: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE y NOTICE dentro del repositorio de Hugging Face
