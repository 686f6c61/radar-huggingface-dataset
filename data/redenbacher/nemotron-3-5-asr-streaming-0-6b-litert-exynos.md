# redenbacher/nemotron-3.5-asr-streaming-0.6b-litert-exynos

## Resumen

Conversión a LiteRT de los grafos NPU del modelo de reconocimiento automático de voz en streaming Nemotron 3.5 ASR Streaming 0.6B, original de NVIDIA, tomados de la revisión `b2a2190cd36b4ca2e43a4f77b5af4c0165db559f` del repositorio `litert-community/nemotron-3.5-asr-streaming-0.6b`. El trabajo lo publica el usuario `redenbacher` y compila por adelantado, con el plugin de Samsung para LiteRT, los ficheros del codificador conformer, el decodificador y el front end mel para que se ejecuten íntegramente en la NPU de los SoC Exynos 2500 (`Samsung_E9955`) y Exynos 2600 (`Samsung_E9965`).

El problema que resuelve es de despliegue: el modelo base trae los pesos del conformer en float16 con operaciones `DEQUANTIZE`, y el compilador de Samsung falla con esa configuración. Esta versión almacena los 274 pesos como float32, elimina las operaciones `DEQUANTIZE` y mantiene el reescalado de LayerNorm del fichero original. El resultado son seis ficheros `.tflite` (pre, decoder y mel para cada uno de los dos SoC) que se cargan mediante `CompiledModel` de LiteRT a través de la librería de despacho de Samsung y el runtime propietario del teléfono (`libenn_public_api_cpp.so`).

La relevancia es acotada y experimental: las pruebas se limitaron a una Galaxy Z Flip7 con entradas pseudoaleatorias (solo `joint` del decodificador y `mel` del front end), sin audio real ni verificación de los ficheros de Exynos 2600. Aun así, es una de las primeras muestras públicas de ASR en streaming de 0,6 B ejecutado en NPU de móvil con LiteRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (codificador) con decodificador transducer y front end mel; grafos LiteRT/TFLite preparados para NPU |
| Parametros totales | 0,6 B (según el nombre del modelo base; recuento exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; streaming con lookahead de 3 y trozos de 320 ms |
| Tipos de cuantizacion | Pesos del conformer en float32 (en origen float16 con `DEQUANTIZE`, eliminadas en esta conversión); decodificador en float32; front end mel sin cambios respecto al original |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | TFLite / LiteRT (`.tflite`), seis grafos compilados; tokenizador y `processor_config.json` provistos como JSON |
| Firmas incluidas | `conformer_pre`, `predict`, `joint`, `mel_first`, `mel` |
| SoC objetivo | Exynos 2500 (`Samsung_E9955`) y Exynos 2600 (`Samsung_E9965`) |
| Herramientas de compilación | LiteRT 2.4.1 con plugin de Samsung (con modificaciones), Samsung Exynos AI LiteCore 1.3.0 |
| Tamano del repo | 3,0 GB |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento de voz en streaming de NVIDIA con arquitectura Conformer en el codificador y decodificador tipo transducer (con firmas separadas `predict` y `joint`), precedido de un front end mel. La inferencia funciona por trozos de 320 ms con lookahead de 3, lo que permite transcripción incremental con latencia controlada. En esta conversión los grafos se han recompilado de modo que cada firma ocupa un bloque NPU y todas las operaciones quedan en la NPU.

Los cambios técnicos respecto al paquete de `litert-community` son tres. Primero, los 274 pesos del conformer pasan de float16 a float32 y se eliminan las operaciones `DEQUANTIZE`, porque el compilador de Samsung se bloquea con ellas; los pesos se colocan detrás del flatbuffer al superar el fichero los 2 GB. Segundo, se conserva el reescalado de LayerNorm del fichero fuente. Tercero, el decodificador y el front end mel se dejan sin modificar. En un PC, los siete grafos de salida son idénticos a los originales con entradas pseudoaleatorias (todo float16 tiene representación exacta en float32). No se detalla en la información disponible el entrenamiento del modelo base (tokens, composición del dataset, técnicas de alineación).

## Capacidades

- Reconocimiento automático de voz en modo streaming con trozos de 320 ms y lookahead de 3.
- Transcripción incremental: el transducer `predict`/`joint` permite emitir tokens de forma progresiva.
- Extracción de características mel como grafo independiente (`mel_first`, `mel`).
- Ejecución íntegra en NPU de Exynos 2500 y Exynos 2600 mediante LiteRT `CompiledModel` y `libenn_public_api_cpp.so`.
- Compatibilidad de firmas, entradas y salidas con el paquete `litert-community/nemotron-3.5-asr-streaming-0.6b`.
- Soporte de tool calling, agentes, razonamiento, visión y multilingüismo: no disponible (el modelo es exclusivamente de ASR).

## Casos de uso

- Dictado en tiempo real en móviles con Exynos 2500/2600: el modelo procesa audio en trozos de 320 ms con lookahead de 3, lo que hace viable la transcripción incremental dentro de una app de teclado o notas sin salir de la NPU.
- Subtitulado y transcripción de llamadas en el dispositivo: al ejecutarse en NPU local con `CompiledModel`, permite transcribir sin enviar audio a la nube, útil por privacidad y consumo de batería.
- Evaluación de NPU de Samsung en pipelines de IA de borde: sirve como referencia de rendimiento para medir latencia de carga (1,0 s para `conformer_pre`, 0,19 s para `joint`, 1,5 s para `mel`) y de ejecución en Galaxy Z Flip7.
- Integración en asistentes de voz embebidos: las firmas `predict`/`joint` permiten conectar el decodificador a un postprocesado de comandos o intenciones en el mismo dispositivo.
- Sustitución del backend de ASR en aplicaciones que ya usan LiteRT: las entradas, salidas y pasos de streaming son los mismos que en el paquete de `litert-community`, de modo que la migración queda acotada a cargar los ficheros compilados del SoC correspondiente.
- Prototipado en I+D de IA on-device: base para comparar el coste de ejecutar un transducer de 0,6 B íntegramente en NPU frente a una ejecución en CPU/GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento facilitados son las medias de carga y ejecución en una Galaxy Z Flip7 con entradas pseudoaleatorias:

| Grafo | Carga | Una ejecución |
|---|---|---|
| `conformer_pre` (un trozo de 320 ms) | 1,0 s | 50-62 ms |
| `joint` | 0,19 s | 2-5 ms |
| `mel` | 1,5 s | 5-10 ms |

Las tres ejecuciones produjeron salidas idénticas y coincidieron con las del fichero original en PC (coseno de al menos 0,99996, sin NaN). No hay mediciones para `predict`, `mel_first` ni para los ficheros de Exynos 2600.

## Requisitos de hardware

- Hardware objetivo exclusivo: SoC Samsung Exynos 2500 (`Samsung_E9955`) y Exynos 2600 (`Samsung_E9965`) con su runtime NPU (`libenn_public_api_cpp.so`).
- No hay versiones para GPU, CPU o NPU de otros fabricantes en esta conversión.
- VRAM o memoria: no disponible de forma explícita; el repositorio ocupa 3,0 GB, el fichero compilado del front end mel ocupa unos 190 MB frente a 1 MB del original, y los pesos del conformer en float32 se almacenan detrás del flatbuffer al superar los 2 GB.
- Despliegue: LiteRT 2.4.1 con su librería de despacho de Samsung y el `CompiledModel` de LiteRT. No se contemplan vLLM, llama.cpp, Ollama ni TGI.
- Latencia observada (Galaxy Z Flip7, entradas pseudoaleatorias): 50-62 ms por trozo en `conformer_pre`, 2-5 ms en `joint` y 5-10 ms en `mel`.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | SoC o backend | Licencia | Estado de verificación |
|---|---|---|---|---|---|
| `redenbacher/nemotron-3.5-asr-streaming-0.6b-litert-exynos` | 0,6 B | Streaming, 320 ms por trozo, lookahead 3 | NPU Exynos 2500 y 2600 (TFLite/LiteRT) | OpenMDW 1.1 | Parcial: solo `joint` y `mel` en Exynos 2500 con entradas pseudoaleatorias |
| `litert-community/nemotron-3.5-asr-streaming-0.6b` | 0,6 B | Las mismas firmas y pasos de streaming | LiteRT, sin compilación específica de NPU Samsung | OpenMDW 1.1 vía NVIDIA | Origen de esta conversión |
| `nvidia/nemotron-3.5-asr-streaming-0.6b` | 0,6 B | Streaming, mismas firmas | Framework de NVIDIA | OpenMDW 1.1 | Modelo base declarado en la model card |

No se dispone de datos de rendimiento (WER, latencia de referencia) de estos modelos en la información proporcionada, por lo que no es posible una comparación cuantitativa de precisión.

## Limitaciones y advertencias

- Verificación muy limitada: solo se ejecutaron los ficheros de Exynos 2500 una vez cada uno en una Galaxy Z Flip7, con entradas pseudoaleatorias, y solo `joint` (no `predict`) y `mel` (no `mel_first`).
- Los ficheros de Exynos 2600 no se han probado y no hay datos de audio real.
- El compilador de Samsung puede producir resultados numéricamente incorrectos sin lanzar errores; el autor recomienda comparar las salidas con los ficheros originales sin compilar antes de confiar en ellos.
- La compilación de los grafos requiere el plugin de Samsung modificado de LiteRT 2.4.1 y Samsung Exynos AI LiteCore 1.3.0, no disponibles de forma estándar.
- El front end mel compilado crece de 1 MB a unos 190 MB, con impacto en el tamaño del paquete desplegado.
- Licencia OpenMDW 1.1: conviene revisar sus términos antes de uso comercial; el repositorio lleva `license: other` y el texto está en el fichero `LICENSE`.
- El modelo es exclusivamente de ASR; no admite tool calling, razonamiento ni multimodalidad.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- Riesgo de alucinación en transcripción: no se documentan medidas de mitigación ni tasas de error.
- Solo es ejecutable en NPU de Exynos 2500/2600; no sirve para otros dispositivos sin recompilación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/redenbacher/nemotron-3.5-asr-streaming-0.6b-litert-exynos
- Paquete LiteRT de origen: https://huggingface.co/litert-community/nemotron-3.5-asr-streaming-0.6b (revisión `b2a2190cd36b4ca2e43a4f77b5af4c0165db559f`)
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Licencia OpenMDW 1.1: fichero `LICENSE` del repositorio
