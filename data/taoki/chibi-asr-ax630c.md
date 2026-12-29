# taoki/chibi-asr-ax630c

## Resumen

chibi-asr-ax630c es un port no oficial del modelo de reconocimiento automático del habla (ASR) chibi-asr, desarrollado por el usuario taoki a partir del modelo base de simulacra-inc, optimizado para ejecutarse en el acelerador NPU AX630C de Axera, utilizado en dispositivos embebidos como el módulo M5Stack LLM. El modelo realiza el reconocimiento de voz en japonés combinando ejecución en NPU (las 12 capas del encoder Conformer y la LayerNorm final) con procesamiento en CPU (extracción de características y decodificación del texto japonés).

Se distribuye como repositorio con el modelo convertido a formato `axmodel` (generado con Pulsar2 6.0 Lite, objetivo AX620E), código de inferencia en Rust, un runtime de conexión via AxEngine y scripts de construcción y despliegue. Este tipo de port permite ejecutar ASR japonés completamente offline en hardware de bajo consumo, algo relevante para aplicaciones de voz en dispositivos IoT y embebidos sin acceso a la nube.

El alcance del proyecto es muy específico: un único dispositivo (AX630C con AArch64 Linux y AxEngine 2.6.3sp), y depende de librerías propietarias del firmware y de un GGUF INT8 separado para el procesamiento en CPU. No es un modelo para servidores GPU, sino una pieza de ingeniería de despliegue edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer (12 capas) ejecutado en NPU + decodificador y extracción de características en CPU; derivado de chibi-asr |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de audio; procesamiento CPU si el input submuestreado supera 80 frames) |
| Tipos de cuantizacion | Modelo NPU en `axmodel` (formato propietario de Axera); modelo CPU en GGUF INT8 (`chibi-asr-int8.gguf`) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | `axmodel` (Pulsar2), GGUF INT8 para la parte CPU, y ONNX exportado en los scripts de reconversión |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de chibi-asr: un encoder Conformer de 12 capas más una LayerNorm final, acompañado de un pipeline de extracción de características y decodificación japonés que se ejecuta en CPU. En este port, el encoder y la LayerNorm se han convertido a formato `axmodel` mediante Pulsar2 6.0 Lite con objetivo AX620E para su ejecución en la NPU del AX630C. La extracción de características de audio y la decodificación (que produce el texto y la lectura en kana en formato JSON) permanecen en CPU, con una pasada de decodificación del modelo INT8 en GGUF.

El repositorio incluye el runtime en Rust (`src/`, `worker.py`, `run.sh`) que conecta con AxEngine, scripts de preparación que descargan chibi-runtime y añaden operaciones NEON y llamadas a NPU, y utilidades en `tools/` para reconvertir desde ONNX. No se detallan datos de entrenamiento (número de tokens, composición del dataset ni método de ajuste) en la información disponible, más allá de que el modelo procede del finetune de `simulacra-inc/chibi-asr` sobre el proyecto chibi-runtime.

## Capacidades

- Reconocimiento automático del habla en japonés a partir de audio PCM de 16 kHz, mono, signed 16-bit little endian sin cabecera.
- Salida en JSON con el texto reconocido (`sel`) y la lectura en kana (`kana`).
- Ejecución completamente offline tras la preparación.
- Uso de NPU para el encoder Conformer y fallback a CPU si la NPU no está disponible o si la entrada submuestreada supera 80 frames.
- Comunicación de tiempos de ejecución de NPU por stderr (`AxEngine ms`) para diagnóstico.
- No dispone de capacidades de visión, audio de salida, tool calling, agentes ni razonamiento multi-step.

## Casos de uso

- **Transcripción de voz offline en el módulo M5Stack LLM**: el caso natural es usar el diagnóstico `run.sh sample.pcm` para transcribir audio grabado en el dispositivo sin conectividad, aprovechando la NPU para el encoder y evitando dependencias de nube.
- **Aplicaciones IoT con reconocimiento de voz japonés**: en un dispositivo con AX630C se puede montar un flujo de captura de audio y transcripción local para comandos o notas de voz, con la latencia controlada por la ejecución en NPU.
- **Dictado y notas de voz en entorno aislado**: el modelo permite convertir audio PCM a texto JSON y kana en un entorno sin red, útil en contextos de privacidad o con red restringida.
- **Integración en pipelines de Rust**: el runtime en Rust (`ax630c-asr`) puede embeberse en aplicaciones ya escritas en Rust que se compilen para `aarch64-unknown-linux-musl` con `rust-lld`, integrando la transcripción como biblioteca o binario.
- **Productos de accesibilidad con japonés embebido**, por ejemplo transcripción de indicaciones de voz en un panel o dispositivo de bajo coste sin GPU.
- **Prototipado y benchmarking de ASR edge**: el proyecto incluye herramientas de reconversión ONNX/Pulsar2 para experimentar con optimizaciones, cuantización o cambios del pipeline NPU/CPU, útil para evaluación de latencia en hardware concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: dispositivo con NPU AX630C y AArch64 Linux, por ejemplo el M5Stack LLM Module con Ubuntu 22.04 (versión del 21 de noviembre de 2025).
- Firmware: requiere `libax_engine.so` y `libax_sys.so` compatibles en el dispositivo, además de AxEngine 2.6.3sp.
- VRAM o memoria: no se indican cifras concretas; el README advierte de evitar el doble lanzamiento de ASR en dispositivos con poca memoria.
- Software en dispositivo: Python 3.10, NumPy 2.1.3, `pyaxengine` (commit `3554448a01a6990a28951f43683c3bedc877f124`), dependencias `cffi==2.1.1`, `pycparser==2.22`, `ml-dtypes==0.5.1` y el GGUF INT8 `chibi-asr-int8.gguf`.
- Build en host: Python 3.10 o superior, pip, Rust stable con rustup, target `aarch64-unknown-linux-musl`, y `CARGO_TARGET_AARCH64_UNKNOWN_LINUX_MUSL_RUSTFLAGS` con `target-cpu=cortex-a53`, `linker=rust-lld`, `strip=symbols`.
- Despliegue: transferencia del directorio `device/` al dispositivo mediante `adb push` (por ejemplo a `/opt/chibi-asr`) y ejecución con `sh run.sh sample.pcm`.
- No está pensado para GPU (A100, H100, RTX 4090) ni para motores como vLLM, llama.cpp, Ollama o TGI; el formato `axmodel` es específico de Axera.
- Latencia y throughput: no se proporcionan cifras; solo se indica que el script imprime los milisegundos de ejecución de AxEngine.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados. La siguiente tabla recoge los pocos extremos disponibles frente a la referencia directa (el modelo base del que deriva), indicando lo no disponible:

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| taoki/chibi-asr-ax630c | no disponible | no disponible | Apache-2.0 | NPU AX630C + CPU AArch64 | port no oficial con encoder Conformer en `axmodel` |
| simulacra-inc/chibi-asr | no disponible | no disponible | no disponible (el repo base figura como referencia del base_model) | CPU/GPU según el proyecto chibi-runtime | modelo original en japonés del que deriva |
| Otros modelos ASR japonés | no disponible | no disponible | no disponible | no disponible | no se ha facilitado información |

## Limitaciones y advertencias

- Es un port no oficial: el rendimiento y el mantenimiento dependen del autor y del firmware de Axera, no del autor del modelo original.
- Solo soporta japonés (ja); cualquier audio en otro idioma no está cubierto.
- Depende de formatos y librerías propietarias: `axmodel` generado con Pulsar2 6.0 Lite, AxEngine 2.6.3sp, `libax_engine.so` y `libax_sys.so` del firmware; no es portable a otras NPUs sin reconversión.
- Requiere el GGUF INT8 separado `chibi-asr-int8.gguf` obtenido del repositorio de `simulacra-inc/chibi-asr` para el procesamiento en CPU.
- La entrada de audio está restringida por el manejo de frames: si el input submuestreado supera 80 frames, se procesa en CPU, lo que reduce las prestaciones; no se documenta la duración máxima de audio.
- Riesgo de errores de transcripción y de alucinación inherente a un modelo ASR de este tipo, más aún en la versión cuantizada INT8; no se han publicado métricas de WER.
- En dispositivos con memoria escasa recomienda no lanzar dos instancias de ASR simultáneamente.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias propietarias del firmware de Axera y las librerías de terceros pueden tener sus propias condiciones.
- Proyecto creado y actualizado el 29 de diciembre de 2026, con 0 descargas y 0 likes: estado inicial, sin evidencias de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/taoki/chibi-asr-ax630c
- Modelo base chibi-asr: https://huggingface.co/simulacra-inc/chibi-asr
- GGUF INT8 para CPU: https://huggingface.co/simulacra-inc/chibi-asr/blob/main/chibi-runtime/chibi-asr-int8.gguf
- chibi-runtime: https://github.com/simulacra-inc/chibi-runtime/tree/5108208f8384fe90f5bcc4cec58a6d9a9b08fb5d
- pyaxengine (AXERA-TECH): https://github.com/AXERA-TECH/pyaxengine
