# Xylolabs/whisper-medium.en-DEEPX

## Resumen

whisper-medium.en-DEEPX es una cuantizacion INT8 en formato DXNN del modelo de reconocimiento automatico del habla openai/whisper-medium.en, publicada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1. El paquete contiene 206 grafos DXNN que cubren el codificador, todas las proyecciones del decodificador y la cabeza de vocabulario; el host se encarga del calculo de log-mel, LayerNorm, la atencion del decodificador y la decodificacion greedy. Se distribuye mediante la libreria dxrt y el runtime dx-open-runtime.

El modelo resuelve la transcripcion de audio en ingles de hasta 30 segundos en hardware de borde con aceleracion NPU, con un factor de tiempo real de 0,2351 sobre un clip de 11,065 s de LibriSpeech test-clean (2,601 s de transcripcion) y un WER del 3,83 % en 500 clips de test-clean, ligeramente mejor que el 3,96 % del modelo original en PyTorch FP32. Es relevante porque demuestra que un Whisper medium cuantizado a INT8 puede ejecutarse integramente en una NPU de bajo consumo con precision equivalente al modelo de referencia.

El repositorio ocupa 1,2 GB e incluye el runner C++20, una copia de dx-open-runtime en `src/rt/` y la documentacion de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) en grafos DXNN INT8 |
| Parametros totales | no disponible en la informacion proporcionada (modelo base: whisper-medium.en) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de hasta 30 s (ventana estandar de Whisper) |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | grafos DXNN (206 grafos, 1157,8 MB en dispositivo) para NPU DX-M1; runtime dxrt |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento a INT8 del checkpoint openai/whisper-medium.en (revision `2e98eb6279ed`) de OpenAI, sin reentrenamiento adicional documentado. La arquitectura subyacente es el transformer encoder-decoder de Whisper: el codificador procesa espectrogramas log-mel de 30 s y el decodificador genera tokens de transcripcion de forma autorregresiva.

La particion de computo es hibrida: la NPU DX-M1 ejecuta el codificador, todas las proyecciones del decodificador y la cabeza de vocabulario; el host ejecuta el calculo de log-mel, las LayerNorm, la atencion del decodificador y la decodificacion greedy. El paquete incluye un runner en C++20 (`src/whisper_dx.cpp`) con soporte OpenMP y un modo `fast` que reserva unos 154 MiB de memoria del host para DMA. No se documenta en la informacion disponible el numero de tokens de entrenamiento ni si el modelo base uso RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre audio mono de 16 kHz de hasta 30 s.
- Transcripcion sin marcas de tiempo (el prompt incluido en `pack/manifest.txt` es transcripcion sin timestamps).
- Ejecucion en NPU DEEPX DX-M1 con cuantizacion INT8 y precision equivalente al modelo FP32 (mismo numero de tokens en el clip de benchmark).
- Salida de IDs de tokens en `out/ids.txt` y tiempos en `out/timing.json`, decodificables con el tokenizer de openai/whisper-medium.en.
- No se documentan capacidades de traduccion, deteccion de idioma, tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Transcripcion en tiempo casi real en dispositivos de borde: con un factor de tiempo real de 0,2351, un clip de 11 s se transcribe en 2,6 s en una tarjeta DX-M1 M.2, lo que permite subtitulado o dictado local sin depender de la nube.
- Procesamiento por lotes de audio en servidores con NPU: el runner admite `--runs` y `--warmup`, y el modelo procesa hasta 30 s por ventana, adecuado para transcribir archivos de test-clean o grabaciones de llamadas en lotes.
- Integracion en pipelines de C++ en Linux: el runner se compila con `g++ -O3 -std=c++20 -march=native -fopenmp` y enlaza directamente con dx-open-runtime, lo que facilita incrustarlo en aplicaciones nativas existentes.
- Asistentes de voz locales con privacidad: al ejecutarse en una NPU de borde, el audio no sale del dispositivo, lo que encaja en escenarios con requisitos de confidencialidad.
- Evaluacion comparativa de cuantizacion INT8: el repositorio incluye BENCHMARKS.md con comparaciones frente a whisper.cpp y las cifras publicadas por DEEPX, util para validar la perdida de precision de una cuantizacion concreta.
- Prototipado de aplicaciones de ASR en hardware DEEPX: el paquete sirve como referencia completa (grafos, runtime, runner y tokenizer) para desplegar Whisper medium en DX-M1 sin partir del modelo original.

## Benchmarks y rendimiento

Medido en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`, media de 2 medianas de 10 ejecuciones cada una, con temperatura del dispositivo igual o inferior a 70 °C, sobre el clip de 11,065 s de LibriSpeech test-clean `6930-75918-0004` y WER de corpus sobre 500 clips adicionales de test-clean (10.027 palabras):

| Metrica | Valor |
|---|---:|
| Tiempo de transcripcion, clip de 11,065 s | 2,601 s (factor de tiempo real 0,2351) |
| Tiempo del codificador | 1,510 s |
| Memoria del dispositivo | 1157,8 MB (206 grafos) |
| Tokens en el clip de benchmark | igual que PyTorch FP32 |
| WER, 500 clips de test-clean | 3,83 % (PyTorch FP32: 3,96 %) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas de texto, al tratarse de un modelo de ASR.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4, firmware 2.7.6) con driver `dxm1-open 3.2.2`; el modelo no esta pensado para GPU convencional.
- Memoria del dispositivo: 1157,8 MB para los 206 grafos DXNN.
- Host Linux con compilador C++20 y OpenMP; el modo `WHISPER_MODE=fast` fija unos 154 MiB de memoria del host para DMA, por lo que `ulimit -l` debe permitir mas de esa cantidad.
- Host de referencia del benchmark: Ryzen 5 9600X con `OMP_NUM_THREADS=6` y `WHISPER_SPIN_US=2000`.
- Opciones de despliegue: runner C++ propio (`src/whisper_dx.cpp`) sobre dx-open-runtime; se menciona un runner en Rust como trabajo futuro. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,601 s por clip de 11,065 s (RTF 0,2351); el codificador consume 1,510 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium.en-DEEPX | no disponible (base whisper-medium.en) | audio de 30 s | WER 3,83 % en 500 clips test-clean; RTF 0,2351 en DX-M1 | Apache 2.0 | Hugging Face, libreria dxrt |
| openai/whisper-medium.en (FP32) | no disponible | audio de 30 s | WER 3,96 % en los mismos 500 clips (referencia del autor) | Apache 2.0 | Hugging Face, transformers |
| whisper.cpp (mencionado en BENCHMARKS.md) | no disponible | audio de 30 s | comparacion incluida en BENCHMARKS.md, sin cifras en la informacion disponible | no disponible en la informacion | no disponible en la informacion |
| Cifras publicadas por DEEPX | no disponible | no disponible | comparacion incluida en BENCHMARKS.md, sin cifras en la informacion disponible | no disponible en la informacion | no disponible en la informacion |

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no se documenta traduccion ni deteccion de idioma.
- Ventana de audio maxima de 30 s por inferencia, heredada de Whisper; audios mas largos requieren segmentacion externa.
- Requiere hardware DEEPX DX-M1 y driver `dxm1-open`; no es ejecutable en GPU consumer ni en CPU con el runtime incluido.
- El runner C++ es una copia del runtime con el que se midio; el runner en Rust esta planificado pero no disponible.
- Riesgo de alucinacion propio de Whisper en audio con ruido, silencios o dominios alejados de LibriSpeech; no se documentan evaluaciones fuera de test-clean.
- La cuantizacion INT8 puede degradar casos limite aunque el WER de corpus sea ligeramente mejor que FP32 en la medicion del autor.
- Licencia Apache 2.0 heredada de openai/whisper-medium.en; el proyecto es independiente y no esta afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-medium.en-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-medium.en/tree/2e98eb6279edf5095af0c8dedb36bdec0acd172b
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y referencia del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y NOTICE: incluidos en el repositorio de Hugging Face (https://huggingface.co/Xylolabs/whisper-medium.en-DEEPX)
