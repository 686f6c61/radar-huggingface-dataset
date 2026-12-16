# Xylolabs/whisper-small.en-DEEPX

## Resumen

`Xylolabs/whisper-small.en-DEEPX` es una version cuantizada a INT8 de `openai/whisper-small.en`, empaquetada como grafos DXNN para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime`. El modelo mantiene la tarea original de reconocimiento automatico del habla (ASR) en ingles y esta pensado para despliegues en el borde (edge) sobre hardware de bajo consumo, no para servidores GPU.

La particularidad del paquete es la division de trabajo entre NPU y host: la NPU ejecuta el encoder, todas las proyecciones del decoder y la cabeza de vocabulario, mientras que el host calcula los log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy. El resultado es un pipeline hibrido con 107 grafos y 452,3 MB de memoria de dispositivo.

Es relevante porque demuestra una via practica de llevar Whisper small a aceleradores NPU dedicados con una perdida de calidad muy contenida: sobre 500 clips de LibriSpeech test-clean el WER es del 3,87 % frente al 3,78 % del modelo original en PyTorch FP32, con un factor de tiempo real de 0,0857 en un clip de 11,065 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) cuantizado a INT8, exportado como grafos DXNN |
| Parametros totales | no disponible (el modelo base es whisper-small, ~244 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de hasta 30 s (ventana estandar de Whisper); no disponible el detalle de tokens |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | grafos DXNN (107 grafos) para la NPU; runtime C++20 `dx-open-runtime` en el host |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento a INT8 del checkpoint `openai/whisper-small.en` (revision `e8727524f962`) de OpenAI. No se ha reentrenado: la model card indica que el numero de tokens generados en el clip de benchmark coincide con el de PyTorch FP32, lo que sugiere que la cuantizacion no altera la trayectoria de decodificacion en ese caso.

La innovacion tecnica no esta en el modelo sino en el particionado de la inferencia. La NPU DX-M1 asume las partes densas y de mayor coste computacional (encoder completo, proyecciones del decoder y cabeza de vocabulario), y el host asume las operaciones no soportadas o mas convenientes en CPU (log-mel, LayerNorm, atencion del decoder y decodificacion greedy). El runtime se distribuye como codigo C++20 con `dx-open-runtime` embebido en `src/rt/`, y se compila con `g++ -O3 -std=c++20 -march=native -fopenmp`. Existe un modo `WHISPER_MODE=fast` que reserva unos 116 MiB de memoria del host para DMA, por lo que `ulimit -l` debe permitir mas de esa cantidad.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre audio mono de 16 kHz de hasta 30 s.
- Transcripcion sin marcas de tiempo (el prompt del manifiesto `pack/manifest.txt` es transcripcion sin timestamps).
- Decodificacion greedy en el host a partir de los logits producidos por la NPU.
- Ejecucion en NPU DEEPX DX-M1 con runtime propio; no requiere GPU.
- No se documentan capacidades de traduccion, identificacion de idioma, tool calling, agentes, vision ni audio mas alla del ASR en ingles.

## Casos de uso

- Transcripcion de voz en dispositivos de borde: el modelo cabe en 452,3 MB de memoria de dispositivo en una tarjeta DX-M1 M.2 (PCIe Gen3 x4) y procesa un clip de 11,065 s en 0,948 s, lo que permite dictado o subtitulado local sin depender de la nube.
- Subtitulado de video en tiempo casi real: con un factor de tiempo real de 0,0857 sobre audio de 16 kHz, un flujo de video en ingles puede transcribirse en local con margen amplio de CPU/NPU.
- Asistentes de voz embebidos: el particionado NPU+host permite integrar ASR en un sistema empotrado Linux con NPU dedicada, manteniendo el modelo en dispositivo y evitando enviar audio a terceros.
- Analisis de llamadas o reuniones en ingles: procesado por lotes de clips de hasta 30 s con WER del 3,87 % en LibriSpeech test-clean, adecuado para transcripcion de calidad media-alta en entornos controlados.
- Pipelines de accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en kioscos o terminales con NPU DEEPX.
- Evaluacion y prototipado de hardware DX-M1: el paquete sirve como referencia reproducible (runner C++, manifiesto y benchmark documentado) para medir latencia y WER en una NPU concreta antes de decidir un despliegue.

## Benchmarks y rendimiento

Datos medidos por el autor en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6), host Ryzen 5 9600X, driver `dxm1-open 3.2.2`, media de 2 medianas de 10 ejecuciones cada una, en condiciones de temperatura de dispositivo igual o inferior a 70 °C, sobre el clip de LibriSpeech test-clean `6930-75918-0004` (11,065 s) y WER de corpus sobre 500 clips adicionales (10.027 palabras):

| Metrica | Valor |
|---|---|
| Tiempo de transcripcion, clip de 11,065 s | 0,948 s (factor de tiempo real 0,0857) |
| Tiempo del encoder | 0,544 s |
| Memoria de dispositivo | 452,3 MB (107 grafos) |
| Tokens en el clip de benchmark | igual que PyTorch FP32 |
| WER, 500 clips test-clean | 3,87 % (PyTorch FP32: 3,78 %) |

No se han publicado en la informacion disponible resultados de benchmarks estandar adicionales (MMLU, HumanEval, GSM8K u otros), que ademas no aplican a un modelo ASR.

## Requisitos de hardware

- NPU: DEEPX DX-M1 (probado en tarjeta M.2 con PCIe Gen3 x4, firmware 2.7.6).
- Memoria de dispositivo: 452,3 MB para los 107 grafos DXNN.
- Host: Linux con el driver `dxm1-open` cargado; el benchmark se realizo con un Ryzen 5 9600X y `OMP_NUM_THREADS=6`.
- Memoria del host: en modo `WHISPER_MODE=fast` se reservan aproximadamente 116 MiB para DMA; `ulimit -l` debe permitir mas de esa cantidad.
- No cabe en GPU consumer ni en GPU de servidor: el paquete esta ligado a la NPU DX-M1 y al runtime `dx-open-runtime`.
- Opciones de despliegue: runner C++20 propio (`src/whisper_dx.cpp` + `src/rt/dx_open_rt.cpp`), compilado con `g++ -O3 -std=c++20 -march=native -fopenmp`; un runner en Rust esta planificado segun la model card. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,948 s por clip de 11,065 s (RTF 0,0857); encoder 0,544 s. No se proporcionan cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/whisper-small.en-DEEPX` | no disponible (base whisper-small) | audio hasta 30 s | WER 3,87 % en 500 clips test-clean; RTF 0,0857 en DX-M1 | Apache 2.0 | Hugging Face, runtime C++ propio |
| `openai/whisper-small.en` (FP32) | no disponible en la informacion | audio hasta 30 s | WER 3,78 % en los mismos 500 clips | Apache 2.0 | Hugging Face |
| `whisper.cpp` (mencionado en BENCHMARKS.md) | no disponible | no disponible | comparativa referenciada, sin cifras en la informacion proporcionada | no disponible | no disponible |

La model card remite a `BENCHMARKS.md` para la comparativa con `whisper.cpp` y con las cifras publicadas por DEEPX, pero esos numeros no estan incluidos en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay traduccion ni deteccion de idioma.
- La cuantizacion INT8 introduce una degradacion pequena pero medible: WER 3,87 % frente a 3,78 % en FP32 sobre el mismo conjunto de 500 clips.
- El modelo esta acoplado a hardware DEEPX DX-M1 y al driver `dxm1-open`; no es portable a GPU ni a CPU generica sin reexportar los grafos.
- El runner C++ actual es una copia del runtime con el que se midio; el runner en Rust solo esta planificado.
- El modo `WHISPER_MODE=fast` exige permisos de bloqueo de memoria (`ulimit -l` superior a ~116 MiB).
- Los benchmarks se tomaron con el dispositivo a 70 °C o menos; el rendimiento en condiciones termicas distintas no esta documentado.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Riesgo de alucinacion propio de Whisper en audio con ruido, silencios largos o dominio muy alejado de LibriSpeech; no se documentan evaluaciones fuera de test-clean.
- No se documentan sesgos especificos del modelo cuantizado; hereda los del checkpoint original de OpenAI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-small.en-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-small.en/tree/e8727524f962ee844a7319d92be39ac1bd25655a
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio auxiliar referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa completa (referenciada, no incluida en la informacion): `BENCHMARKS.md` dentro del repositorio del modelo
- Licencia: `LICENSE` y `NOTICE` dentro del repositorio del modelo
