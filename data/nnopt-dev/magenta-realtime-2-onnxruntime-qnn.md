# nnopt-dev/magenta-realtime-2-ONNXRuntime-QNN

## Resumen

Magenta RealTime 2 es un modelo de generacion de musica a partir de texto desarrollado por el equipo Magenta de Google. Esta ficha documenta el port realizado por nnopt-dev sobre el modelo base `google/magenta-realtime-2`, en concreto el checkpoint `mrt2_small`, exportado a ONNX y optimizado para ejecutarse en la NPU Hexagon de un Samsung Galaxy S26+ (SoC Snapdragon 8 Elite Gen 5, SM8850). El objetivo del port es la inferencia en tiempo real completamente en dispositivo, sin depender de la nube.

El resultado son 7 grafos ONNX (1,14 GB) que cubren el transformer temporal, el decodificador de profundidad con muestreo, el decodificador SpectroStream y el encoder, todos en FP16 sobre la NPU, mas MusicCoCa en FP32 sobre la CPU para el acondicionamiento de texto. La generacion se hace por tramas de 40 ms de audio estereo a 48 kHz, con un factor de tiempo real de 0,342 y 187 ms hasta el primer audio.

La relevancia actual es doble: por un lado demuestra que un modelo generativo de audio puede correr en tiempo real en un telefono de consumo gracias a la NPU; por otro, el repositorio incluye el runner Android y el proceso de build reproducido, lo que lo convierte en una referencia practica para despliegues de audio generativo en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer temporal + decodificador de profundidad + decodificador SpectroStream + encoder; acondicionamiento de texto MusicCoCa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: prompt de texto; salida por tramas de 40 ms) |
| Tipos de cuantizacion | FP16 en NPU (HTP), FP32 en CPU para MusicCoCa |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (pesos del modelo); Apache 2.0 (codigo de Magenta RealTime) |
| Formato de pesos | ONNX (7 grafos, 1,14 GB), `spm_vocab.bin`, `mapper_noise.f32` |

## Arquitectura y entrenamiento

El modelo base `google/magenta-realtime-2` es un generador de audio condicionado por texto. En este port, la inferencia se descompone en varios grafos ONNX: un transformer temporal que procesa la secuencia, un decodificador de profundidad que aplica muestreo, un decodificador SpectroStream que convierte las representaciones en audio estereo a 48 kHz y un encoder. El acondicionamiento de texto se hace con MusicCoCa, que se ejecuta una vez por peticion en FP32 sobre la CPU, mientras que el resto de operaciones por trama corren en FP16 sobre la NPU Hexagon HTP v81.

El port usa ONNX Runtime 1.29.0 con el execution provider QNN (qnn-runtime 2.42.0), ambos descargados desde Maven Central por `build.sh`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable de este repositorio es el despliegue en dispositivo con descomposicion por grafos, cache de contexto HTP y streaming por tramas de 40 ms, con verificacion contra el codigo de referencia del modelo original.

## Capacidades

- Generacion de musica a partir de un prompt de texto, con salida de audio estereo a 48 kHz.
- Generacion en streaming por tramas de 40 ms, apta para reproduccion en tiempo real.
- Control por semilla (`--seed`) y duracion configurable (`--seconds`).
- Ejecucion completamente en dispositivo en la NPU del telefono, sin llamadas a la nube.
- Acondicionamiento de texto con MusicCoCa, ejecutado una vez por peticion.
- Runner Android incluido con scripts de build, despliegue y ejecucion (`build.sh`, `deploy.sh`, `run.sh`).
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Generacion musical en el propio telefono: el modelo crea pistas a partir de un prompt de texto sin conexion, adecuado para apps de creacion musical movil gracias al streaming por tramas de 40 ms.
- Acompanamiento musical en tiempo real: la latencia de 13,7 ms por trama permite integrar el modelo en bucles de generacion continua dentro de una app de audio.
- Prototipado de bandas sonoras: un desarrollador puede generar fragmentos de 10 s en el dispositivo para iterar rapidamente sobre ideas musicales.
- Demostraciones y demos offline: el repositorio incluye `demo/prompt.txt` y `demo/output.wav`, util para validar el pipeline completo en un telefono real.
- Investigacion en despliegue en el borde: sirve como referencia reproducible para portar modelos de audio a NPUs Hexagon con ONNX Runtime y QNN.
- Evaluacion de rendimiento en hardware movil: los scripts y `REPRO.md` permiten medir RTF, latencia y memoria en un SM8850 o SM8750.
- Integracion en apps Android nativas: el runner compilado con el NDK y las librerias ORT/QNN se puede empaquetar en una aplicacion que consuma el modelo localmente.

## Benchmarks y rendimiento

Resultados verificados por nnopt sobre un Samsung Galaxy S26+ (Snapdragon 8 Elite Gen 5, Hexagon HTP v81):

| Metrica | Resultado | Umbral de referencia |
|---|---|---|
| Checks superados | 7 de 7 en 15 casos | barras de precision original |
| Coincidencia de elecciones de muestreo | 99,9% | 99% |
| Correlacion de margen | 0,997 | 0,99 |
| Acuerdo de tokens | 99,7% | no disponible |
| SNR en audio forzado (peor caso) | 39,5 dB | 30 dB |
| Tiempo por trama de 40 ms | 13,7 ms | no disponible |
| Factor de tiempo real (RTF) | 0,342 | no disponible |
| Tiempo hasta el primer audio | 187 ms | no disponible |
| Tiempo de carga | 920 ms | no disponible |
| Memoria pico | 679 MB | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de generacion de audio.

## Requisitos de hardware

- Dispositivo de destino: telefono Snapdragon con HTP v81 (SM8850) o v79 (SM8750), Android 14 o superior, y adb.
- Memoria pico medida en el dispositivo: 679 MB.
- Almacenamiento: 1,14 GB de grafos ONNX mas las librerias ORT/QNN descargadas en el build.
- Host de compilacion: Linux x86-64 o macOS arm64 con bash, curl, unzip, python3 y compilador de C; `build.sh` descarga el NDK r27d.
- Despliegue: ONNX Runtime 1.29.0 con execution provider QNN (qnn-runtime 2.42.0) desde Maven Central.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el despliegue es especifico para Android con QNN.
- Latencia y throughput medidos: 13,7 ms por trama de 40 ms (RTF 0,342), 187 ms hasta el primer audio, 920 ms de carga.
- Re-exportar los grafos requiere torch, onnx y onnxslim, ademas del checkpoint original.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos comparables de generacion de musica a partir de texto ni sus especificaciones, por lo que no se puede establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- El port esta verificado unicamente en Samsung Galaxy S26+ con SM8850; el soporte para SM8750 se menciona como requisito, pero no se documenta verificacion en ese chip.
- La precision es FP16 en NPU y FP32 en CPU para MusicCoCa; no se documentan otras cuantizaciones.
- El modelo base puede presentar sesgos derivados de sus datos de entrenamiento; no se detalla informacion al respecto.
- Riesgo de alucinacion en la generacion de audio: la salida puede no corresponder fielmente al prompt de texto.
- No se documentan idiomas soportados para el prompt de texto.
- La licencia CC BY 4.0 permite uso comercial con atribucion; el codigo de Magenta RealTime es Apache 2.0. ONNX Runtime y QNN runtime tienen sus propias licencias y no se incluyen en el repositorio.
- El proceso de build descarga dependencias de Maven Central y del NDK, lo que requiere conectividad y puede afectar a la reproducibilidad a largo plazo.
- La construccion de las cache de contexto HTP tarda aproximadamente 70 s en el despliegue.
- No hay datos publicados de benchmarks estandar ni de calidad musical subjetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nnopt-dev/magenta-realtime-2-ONNXRuntime-QNN
- Carpeta del port: https://huggingface.co/nnopt-dev/magenta-realtime-2-ONNXRuntime-QNN/tree/main/sm8850-npu-fp16
- Modelo base: https://huggingface.co/google/magenta-realtime-2
- Plataforma nnopt: https://nnopt.dev
