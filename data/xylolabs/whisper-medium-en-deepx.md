# Xylolabs/whisper-medium.en-DEEPX

## Resumen

whisper-medium.en-DEEPX es una exportación en formato DXNN con cuantización INT8 del modelo openai/whisper-medium.en, preparada por Xylolabs para ejecutarse sobre el acelerador NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El objetivo es llevar el reconocimiento automático de voz (ASR) de Whisper a hardware de borde con bajo consumo, manteniendo una calidad de transcripción equivalente a la versión FP32 original.

El paquete divide la carga de trabajo: la NPU ejecuta el encoder, las proyecciones del decoder y la cabeza de vocabulario, mientras que el host se encarga del cálculo log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El repositorio ocupa 1,2 GB e incluye 206 grafos DXNN que consumen 1157,8 MB de memoria en el dispositivo.

Es relevante para desarrolladores que quieran desplegar ASR en inglés sobre DX-M1 (por ejemplo, en formatos M.2 con PCIe 3.0 x4) sin GPU dedicada, con un factor de tiempo real (RTF) de 0,2351 y una tasa de error de palabra (WER) de 3,83 % en 500 clips de LibriSpeech test-clean, ligeramente mejor que el 3,96 % de PyTorch FP32 según los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) exportado a grafos DXNN INT8 para NPU DX-M1 |
| Parametros totales | no disponible (derivado de whisper-medium.en; el autor no publica el conteo en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la implementación de referencia admite audio de hasta 30 s a 16 kHz mono) |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (206 grafos) para dx-open-runtime; repo de 1,2 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización INT8 del checkpoint openai/whisper-medium.en (commit 2e98eb6279ed), un transformer encoder-decoder entrenado originalmente por OpenAI para transcripción de voz. Xylolabs no reentrena el modelo: compila el encoder, las proyecciones del decoder y la cabeza de vocabulario en grafos DXNN que se ejecutan en la NPU DX-M1, y deja en el host el front-end log-mel, las LayerNorm, la atención del decoder y la decodificación greedy.

El pipeline de uso es una herramienta en C++20 (`src/whisper_dx.cpp`) que enlaza con `dx_open_rt.cpp` y el driver dxm1-open en Linux. La salida son ficheros `out/ids.txt` (IDs de tokens) y `out/timing.json`; la decodificación a texto se hace con `WhisperTokenizer` de Transformers usando el tokenizer de openai/whisper-medium.en. El modo `WHISPER_MODE=fast` fija unos 24 MiB de DMA y requiere ajustar `ulimit -l`. No se detallan en la ficha el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, porque son datos heredados de OpenAI y no se reproducen aquí.

## Capacidades

- Transcripción de voz a texto en inglés para audio mono de 16 kHz de hasta 30 s.
- Salida sin marcas de tiempo (la implementación de referencia no las genera).
- Ejecución en NPU DX-M1 con cuantización INT8, descargando el encoder y parte del decoder al dispositivo.
- Benchmark declarado por el autor: WER de 3,83 % en 500 clips de LibriSpeech test-clean (10 027 palabras), comparable al 3,96 % de PyTorch FP32.
- No se documentan capacidades de traducción, identificación de idioma, tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en dispositivos de borde: integrar el modelo en un equipo con DX-M1 para procesar audio localmente sin GPU, aprovechando el RTF de 0,2351 (un clip de 11 s se transcribe en 2,6 s) y el bajo consumo de la NPU.
- Subtitulado y actas de reuniones en inglés: convertir grabaciones de hasta 30 s por segmento en texto y encadenar segmentos en el host, con la decodificación greedy y el tokenizer de Whisper.
- Procesamiento por lotes de corpus en servidor con acelerador: usar la herramienta C++ en modo `fast` para transcribir cientos de clips (el benchmark usa 500 clips de LibriSpeech) con un consumo de memoria de dispositivo de unos 1,2 GB.
- Integración en pipelines de datos para entrenamiento de ASR: generar transcripciones de referencia sobre audio inglés limpio con una calidad cercana a FP32 (3,83 % frente a 3,96 % de WER) y menor huella energética.
- Kioscos y asistentes de voz en inglés: alimentar un sistema de comandos por voz con la salida de tokens y aplicar la capa de intención en el host, sin depender de servicios en la nube.
- Evaluación y prototipado de hardware DEEPX: usar el paquete como referencia reproducible (fw 2.7.6, dxm1-open 3.2.2, Ryzen 5 9600X) para medir latencia y memoria en DX-M1 antes de portar otros modelos Whisper.

## Benchmarks y rendimiento

Datos publicados por el autor en la ficha del modelo (DX-M1 M.2, PCIe 3.0 x4, firmware 2.7.6, Ryzen 5 9600X, dxm1-open 3.2.2; media de 2 medianas de 10 ejecuciones, con el dispositivo a 70 °C o menos, sobre el clip de 11,065 s `6930-75918-0004` de LibriSpeech test-clean y WER de corpus en 500 clips):

| Metrica | Valor |
|---|---|
| Tiempo del clip de 11,065 s | 2,601 s (RTF 0,2351) |
| Tiempo del encoder | 1,510 s |
| Memoria de dispositivo | 1157,8 MB (206 grafos) |
| Tokens del clip de benchmark | iguales que PyTorch FP32 |
| WER (500 clips) | 3,83 % (PyTorch FP32: 3,96 %) |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- NPU DEEPX DX-M1 (probado en formato M.2 con PCIe 3.0 x4 y firmware 2.7.6); memoria de dispositivo requerida: 1157,8 MB para los 206 grafos.
- Host Linux con driver dxm1-open (probado con la versión 3.2.2) y compilador C++20; el benchmark usó un Ryzen 5 9600X con 6 hilos OpenMP.
- Memoria DMA: el modo `WHISPER_MODE=fast` fija unos 24 MiB y requiere revisar `ulimit -l`.
- No cabe en GPU consumer porque no es un formato estándar de PyTorch/GGUF; requiere el runtime dx-open-runtime y la NPU DX-M1. La versión original openai/whisper-medium.en sí puede ejecutarse en GPU, pero este paquete no.
- Opciones de despliegue: herramienta C++ `whisper_dx` con `dx_open_rt.cpp` y el driver dxm1-open; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 2,601 s para un clip de 11,065 s (encoder 1,510 s); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium.en-DEEPX | no disponible (base whisper-medium.en) | hasta 30 s, 16 kHz mono | WER 3,83 % en 500 clips test-clean; RTF 0,2351 en DX-M1 | Apache 2.0 | Hugging Face, requiere DX-M1 |
| openai/whisper-medium.en (FP32) | 769 M (dato público de OpenAI, no incluido en la ficha) | hasta 30 s, 16 kHz mono | WER 3,96 % en el mismo conjunto según el autor | Apache 2.0 | Hugging Face, PyTorch |
| whisper-small.en | no disponible en la información | hasta 30 s, 16 kHz mono | no disponible | Apache 2.0 | Hugging Face |
| whisper-large-v3 | no disponible en la información | hasta 30 s, 16 kHz mono | no disponible | Apache 2.0 | Hugging Face |

La comparativa con whisper-small.en y whisper-large-v3 se incluye solo como referencia de familia; la ficha no aporta datos de rendimiento ni de parámetros para esos modelos.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe ni traducción.
- Sin marcas de tiempo: la salida es únicamente texto (IDs de tokens decodificados con el tokenizer).
- Límite de audio de 30 s por invocación en la implementación de referencia; para audio más largo hay que segmentar en el host.
- Dependencia de hardware y software específicos: NPU DX-M1, firmware 2.7.6, dxm1-open 3.2.2 y Linux; no es portable a GPU sin volver al modelo original.
- La cuantización INT8 puede degradar la transcripción en audio ruidoso o con acentos; el benchmark solo cubre LibriSpeech test-clean.
- Riesgo de alucinación típico de Whisper en silencios, música o audio de baja calidad; conviene aplicar detección de voz y filtros en producción.
- Sesgos heredados del modelo base de OpenAI; no se documentan análisis de sesgo específicos.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE; el proyecto es independiente y no está afiliado a DEEPX Co., Ltd.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta; conviene validar la reproducibilidad del benchmark en el hardware propio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-medium.en-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-medium.en/tree/2e98eb6279edf5095af0c8dedb36bdec0acd172b
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets/scripts: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado: BENCHMARKS.md (referenciado en la ficha del modelo, dentro del repositorio)
