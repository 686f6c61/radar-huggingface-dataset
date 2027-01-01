# Xylolabs/whisper-large-v3-turbo-DEEPX

## Resumen

whisper-large-v3-turbo-DEEPX es una cuantizacion en INT8 de `openai/whisper-large-v3-turbo` empaquetada como grafos DXNN para la NPU DEEPX DX-M1, publicada por Xylolabs. Su proposito es ejecutar reconocimiento automatico del habla (ASR) sobre aceleradores NPU de bajo consumo en lugar de GPU o CPU, manteniendo la fidelidad del modelo original.

El paquete contiene 94 grafos compilados que cubren el encoder, las proyecciones del decoder y la cabeza del vocabulario; la NPU ejecuta esas partes mientras que el host se encarga del calculo log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy. En las pruebas del autor sobre LibriSpeech test-clean (100 clips, 2.186 palabras) obtiene un WER del 3,16 % frente al 3,52 % del modelo en FP32 con PyTorch, con un tiempo de proceso de 2,922 s para un clip de 11,065 s (RTF 0,2641) y un uso de memoria de dispositivo de 1113,7 MB.

Es relevante porque demuestra que un modelo Whisper grande puede desplegarse en hardware de borde mediante cuantizacion INT8 y grafos especificos para NPU, con licencia MIT heredada del modelo base y un flujo de ejecucion reproducible en C++20 sobre Linux. El repositorio ocupa 1,3 GB y el modelo esta orientado a audio en ingles sin marcas de tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (openai/whisper-large-v3-turbo), cuantizado en INT8 y compilado como grafos DXNN para NPU DEEPX DX-M1 |
| Parametros totales | No disponible (no se indica el conteo del modelo base cuantizado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de Whisper; el quickstart indica audio de hasta 30 s a 16 kHz mono) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Ingles (en); sin marcas de tiempo |
| Licencia | MIT |
| Formato de pesos | Grafos DXNN (94 grafos) para dx-open-runtime; libreria `dxrt` |

## Arquitectura y entrenamiento

El modelo es una version cuantizada de `openai/whisper-large-v3-turbo` (commit `41f01f3fe87f`). La particion de ejecucion es hibrida: la NPU DX-M1 ejecuta el encoder, las proyecciones del decoder y la cabeza del vocabulario, mientras que el host ejecuta el calculo log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy. El paquete incluye 94 grafos DXNN compilados con el runtime `dx-open-runtime` para el dispositivo DX-M1.

No se proporcionan datos sobre el entrenamiento original (numero de tokens, composicion del dataset, tecnicas de alineacion o fine-tuning) mas alla de la referencia al modelo base de OpenAI. La innovacion tecnica del paquete es la cuantizacion INT8 y la compilacion de los subgrafos para ejecucion en NPU, junto con un flujo de build reproducible en C++20 y un modo `WHISPER_MODE=fast` que fija unos 24 MiB de DMA.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles a partir de audio de hasta 30 s, 16 kHz mono.
- Transcripcion sin marcas de tiempo (el quickstart indica explicitamente "English without timestamps").
- Generacion de tokens mediante decodificacion greedy en host tras ejecutar el encoder y las proyecciones en NPU.
- Ejecucion sobre acelerador NPU DEEPX DX-M1 mediante `dx-open-runtime` y drivers `dxm1-open`.
- Flujo de compilacion y ejecucion reproducible en Linux con `src/whisper_dx.cpp` (C++20) y salida de `out/ids.txt` y `out/timing.json`.
- No se documentan capacidades de tool calling, agentes, vision, audio distinto de ASR, thinking mode ni generacion de texto general.

## Casos de uso

- Transcripcion en dispositivos de borde: el paquete ejecuta el encoder y el decoder en una NPU DX-M1 con 1113,7 MB de memoria de dispositivo, lo que permite integrar ASR en equipos empotrados sin GPU y con consumo reducido.
- Procesamiento batch de audio corto: el quickstart y el modo `WHISPER_MODE=fast` (DMA fijada a ~24 MiB) facilitan ejecutar clips de hasta 30 s en pipelines locales con salida de tokens y tiempos por ejecucion.
- Evaluacion de calidad ASR en ingles: en 100 clips de LibriSpeech test-clean con 2.186 palabras el modelo obtiene WER del 3,16 %, util como referencia para validar despliegues en NPU frente a PyTorch FP32 (3,52 %).
- Integracion en aplicaciones Linux industriales: el build con `g++ -O3 -std=c++20 -march=native -fopenmp` y `-Isrc/rt` permite compilar un binario autonomo que llama al runtime `dx-open-runtime` desde sistemas Linux con `dxm1-open`.
- Prototipado de ASR local con Hugging Face Hub: la descarga mediante `hf download` y la decodificacion de `out/ids.txt` con `WhisperTokenizer` de `transformers` permiten verificar el pipeline sin infraestructura en la nube.
- Medicion de rendimiento y latencia en hardware especifico: la salida `out/timing.json` y la metrica RTF (0,2641 en el clip de 11,065 s) permiten comparar configuraciones de firmware y de `dxm1-open` en el mismo dispositivo.

## Benchmarks y rendimiento

Datos publicados por el autor sobre DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X y `dxm1-open 3.2.2`: mediana de 10 ejecuciones sobre el clip de 11,065 s de LibriSpeech test-clean `6930-75918-0004` y WER de corpus sobre otros 100 clips test-clean (2.186 palabras).

| Metrica | Valor |
|---|---|
| Tiempo del clip de 11,065 s | 2,922 s (RTF 0,2641) |
| Tiempo del encoder | 2,640 s |
| Memoria de dispositivo | 1113,7 MB (94 grafos) |
| Tokens del clip de benchmark | Igual que PyTorch FP32 |
| WER en 100 clips test-clean | 3,16 % (PyTorch FP32: 3,52 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo de ASR.

## Requisitos de hardware

- Acelerador NPU DEEPX DX-M1 (probado en formato M.2 PCIe 3.0 x4 con firmware 2.7.6); el modelo esta compilado como grafos DXNN para ese dispositivo.
- Memoria de dispositivo: 1113,7 MB para los 94 grafos.
- Host Linux con soporte para C++20, OpenMP y el driver `dxm1-open`; el quickstart usa `OMP_NUM_THREADS=6` y `WHISPER_SPIN_US=2000`.
- Plataforma de prueba del autor: Ryzen 5 9600X con `dxm1-open 3.2.2`; no se especifican requisitos minimos de CPU o RAM del host.
- No cabe en GPU de consumo: el artefacto depende de la NPU DX-M1 y del runtime `dx-open-runtime`; no se documentan opciones de despliegue en GPU, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,2641 en el clip de 11,065 s (2,922 s totales, 2,640 s de encoder) sobre la configuracion de referencia; no se publican cifras de throughput agregado.
- Opciones de despliegue documentadas: binario C++ `whisper_dx` compilado desde `src/whisper_dx.cpp` y `src/rt/dx_open_rt.cpp`, con descarga de pesos mediante `hf download` y `uvx`.

## Comparativa con modelos similares

| Modelo | Arquitectura / formato | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| whisper-large-v3-turbo-DEEPX | Whisper large-v3-turbo cuantizado INT8, grafos DXNN para NPU DX-M1 | No disponible | Audio de hasta 30 s (quickstart) | WER 3,16 % en 100 clips test-clean; RTF 0,2641 en DX-M1 | MIT | Hugging Face, repo de 1,3 GB |
| openai/whisper-large-v3-turbo | Whisper transformer encoder-decoder en FP32/FP16 | No disponible en la informacion | Audio de hasta 30 s | WER 3,52 % en el mismo conjunto de 100 clips (PyTorch FP32) | MIT | Hugging Face, modelo base |
| Otras cuantizaciones INT8 de Whisper large-v3-turbo | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`) y transcripcion sin marcas de tiempo; no se documentan otros idiomas ni traduccion.
- El paquete esta acoplado al hardware DEEPX DX-M1 y al runtime `dx-open-runtime`; no es portable a GPU, CPU generica ni a otros aceleradores sin recompilacion.
- Los benchmarks publicados se limitan a un unico clip medido 10 veces y a 100 clips de LibriSpeech test-clean; no hay evaluacion en dominios ruidosos, acentos, audio largo ni en produccion.
- El WER de 3,16 % frente a 3,52 % en FP32 procede de un conjunto pequeno (2.186 palabras) y debe interpretarse como indicativo, no como garantia general.
- Riesgo de alucinacion y errores de transcripcion propio de los modelos Whisper, no cuantificado en la informacion disponible.
- El proyecto es una iniciativa comunitaria independiente y no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- La ejecucion requiere Linux, driver `dxm1-open` y compilacion con `g++` C++20; el quickstart no detalla tolerancia a fallos ni gestion de audio superior a 30 s.
- La licencia MIT se hereda de `openai/whisper-large-v3-turbo`; conviene revisar `NOTICE` y `LICENSE` del repositorio antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/whisper-large-v3-turbo-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- BENCHMARKS.md: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-DEEPX/blob/main/BENCHMARKS.md
- LICENSE: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-DEEPX/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-DEEPX/blob/main/NOTICE
