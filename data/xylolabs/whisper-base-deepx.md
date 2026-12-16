# Xylolabs/whisper-base-DEEPX

## Resumen

whisper-base-DEEPX es una cuantización en INT8 del modelo de reconocimiento automático del habla openai/whisper-base, empaquetada como grafos DXNN para ejecutarse sobre la NPU DEEPX DX-M1. La publica Xylolabs como proyecto comunitario independiente, sin afiliación con DEEPX Co., Ltd., y se distribuye bajo licencia Apache 2.0 heredada del modelo original.

El paquete traslada a la NPU el codificador, todas las proyecciones del decodificador y la cabeza de vocabulario, mientras que el host se encarga del cálculo log-mel, las LayerNorm, la atención del decodificador y la decodificación voraz. El modelo base whisper-base tiene 74 millones de parámetros y una ventana de audio de 30 segundos a 16 kHz; esta versión mantiene el pipeline automatic-speech-recognition y está orientada a inferencia de baja latencia en hardware de borde.

Su relevancia radica en el rendimiento medido: 0,343 s para transcribir un clip de 11,065 s de LibriSpeech test-clean (factor de tiempo real 0,0310) con 189,7 MB de memoria de dispositivo repartidos en 58 grafos, y un WER del 6,21 % en 500 clips frente al 6,07 % del modelo PyTorch FP32 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base), cuantizado a INT8 y compilado a grafos DXNN |
| Parametros totales | 74 millones (heredados de openai/whisper-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto de texto; ventana de audio de 30 s a 16 kHz (entrada de hasta 30 s según la model card) |
| Tipos de cuantizacion | INT8 (grafos DXNN para NPU DX-M1) |
| Idiomas soportados | Ingles (solo se evaluo transcripcion en ingles sin timestamps) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (58 grafos) con runner C++20 y libreria dx-open-runtime; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es openai/whisper-base, un transformer encoder-decoder para reconocimiento de voz entrenado por OpenAI sobre datos de audio etiquetados a gran escala; la model card de esta versión no detalla el dataset de entrenamiento original ni si hubo fases de ajuste con RLHF o DPO. La aportación de Xylolabs es exclusivamente de despliegue: cuantización INT8 y compilación a grafos DXNN para la NPU DX-M1, con reparto de cómputo entre dispositivo y host.

En concreto, la NPU ejecuta el codificador, todas las proyecciones del decodificador y la cabeza de vocabulario, mientras que el host calcula el espectrograma log-mel, las LayerNorm, la atención del decodificador y la decodificación voraz. El paquete se apoya en la librería dxrt y en el runtime dx-open-runtime (C++20), con un runner `whisper_dx` que acepta audio mono de 16 kHz en formato f32le de hasta 30 s y un prompt en `pack/manifest.txt` fijado a transcripción en inglés sin timestamps. El modo `WHISPER_MODE=fast` reserva unos 43 MiB de memoria de host para DMA, por lo que `ulimit -l` debe permitir más de esa cantidad.

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio mono de 16 kHz de hasta 30 s por pasada.
- Transcripción sin timestamps mediante el prompt predefinido en `pack/manifest.txt`.
- Ejecución acelerada en NPU DEEPX DX-M1 con cuantización INT8 y 58 grafos DXNN.
- Salida de IDs de token (`out/ids.txt`) decodificables con `WhisperTokenizer` de openai/whisper-base, más tiempos de ejecución en `out/timing.json`.
- No se evaluaron otros idiomas ni transcripción con timestamps ni traducción; la model card indica explícitamente que esas capacidades no están validadas en este paquete.
- No se documenta soporte de tool calling, agentes, visión ni audio más allá del reconocimiento del habla.

## Casos de uso

- Transcripción en tiempo casi real en dispositivos de borde: con un factor de tiempo real de 0,0310 sobre un clip de 11,065 s, el modelo puede transcribir audio en streaming por bloques de hasta 30 s en una NPU DX-M1 de bajo consumo, adecuado para grabadoras, kioscos o equipos industriales sin GPU.
- Subtitulado y actas de reuniones en inglés: el runner procesa audio mono de 16 kHz y devuelve tokens decodificables, de modo que un pipeline puede segmentar grabaciones largas en ventanas de 30 s y unir las transcripciones.
- Procesamiento por lotes en servidores con NPU: los 189,7 MB de memoria de dispositivo y los 58 grafos permiten mantener el modelo residente en la NPU y atender múltiples clips secuenciales con un coste de cómputo de host reducido (log-mel, LayerNorm, atención y decodificación voraz).
- Integración en aplicaciones C++ embebidas: el runner `whisper_dx` se compila con `g++ -O3 -std=c++20 -march=native -fopenmp` y se enlaza con dx-open-runtime, lo que facilita incrustarlo en software de escritorio o sistemas Linux sin dependencias de Python en tiempo de ejecución.
- Evaluación de precisión de cuantización INT8: con un WER del 6,21 % frente al 6,07 % en FP32 sobre 500 clips de LibriSpeech test-clean, sirve como referencia para medir la degradación de la cuantización en pipelines de ASR propios.
- Prototipado de ASR en hardware DEEPX: el paquete incluye el código fuente del runner y la librería de runtime, útil para validar el flujo completo (descarga con `huggingface-cli`, conversión con `ffmpeg` a f32le, ejecución y decodificación con `WhisperTokenizer`) antes de pasar a producción.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`; media de 2 medianas de 10 ejecuciones cada una, en retenciones de dispositivo que arrancan a 70 °C o menos, sobre el clip de 11,065 s de LibriSpeech test-clean `6930-75918-0004`, y WER de corpus sobre otros 500 clips de test-clean (10.027 palabras).

| Metrica | Valor |
|---|---:|
| Tiempo de transcripcion, clip de 11,065 s | 0,343 s (factor de tiempo real 0,0310) |
| Tiempo del codificador | 0,180 s |
| Memoria de dispositivo | 189,7 MB (58 grafos) |
| Tokens en el clip de benchmark | Igual que PyTorch FP32 |
| WER, 500 clips de test-clean | 6,21 % (PyTorch FP32: 6,07 %) |

La model card remite a `BENCHMARKS.md` para las comparaciones con whisper.cpp y con las cifras publicadas por DEEPX; esos datos no están incluidos en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 obligatoria para la inferencia: el paquete son grafos DXNN, no pesos en safetensors ni GGUF, por lo que no se ejecuta en GPU convencional ni en CPU con llama.cpp.
- Memoria de dispositivo: 189,7 MB para los 58 grafos DXNN, según la medición del autor.
- Host: Linux con el driver `dxm1-open` (versión 3.2.2 en las pruebas) y la librería dx-open-runtime; el benchmark usó un Ryzen 5 9600X con `OMP_NUM_THREADS=6`.
- Memoria de host: unos 43 MiB fijados para DMA en modo `WHISPER_MODE=fast`, con `ulimit -l` por encima de esa cifra.
- Tarjeta de referencia: DX-M1 M.2 con enlace PCIe Gen3 x4 y firmware 2.7.6.
- No cabe en GPU de consumo (RTX 4090, etc.) ni se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 0,343 s por clip de 11,065 s (RTF 0,0310) y 0,180 s de codificador en la configuración medida; no se publican cifras de throughput en lote.
- Se planifica un runner en Rust; el runner C++ incluido es la copia del runtime con el que se tomaron las mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-base-DEEPX | 74 M (INT8, grafos DXNN) | Audio de hasta 30 s a 16 kHz | WER 6,21 % en 500 clips de test-clean; RTF 0,0310 en DX-M1 | Apache 2.0 | Hugging Face, requiere NPU DX-M1 |
| openai/whisper-base (FP32) | 74 M | Audio de hasta 30 s a 16 kHz | WER 6,07 % en los mismos 500 clips; tokens idénticos en el clip de benchmark | Apache 2.0 | Hugging Face, ejecutable en GPU/CPU con PyTorch |
| whisper.cpp (whisper-base) | 74 M (cuantizado GGUF) | Audio de hasta 30 s a 16 kHz | No disponible en la informacion proporcionada; la model card remite a BENCHMARKS.md | MIT (proyecto whisper.cpp) | GitHub, ejecutable en CPU y algunas GPU |

## Limitaciones y advertencias

- Solo se evaluó inglés; otros idiomas, la traducción y la transcripción con timestamps no están validadas y el prompt está fijado a transcripción en inglés sin timestamps.
- La cuantización INT8 introduce una degradación leve pero medible: WER del 6,21 % frente al 6,07 % en FP32 sobre 500 clips de test-clean.
- Dependencia estricta de hardware y software: NPU DEEPX DX-M1, driver `dxm1-open` y Linux; no hay ruta de ejecución en GPU de consumo ni formatos GGUF o safetensors.
- El runner C++ es una copia del runtime con el que se midió; el runner en Rust está planificado pero no disponible.
- Entrada limitada a audio mono de 16 kHz en f32le y a clips de hasta 30 s; grabaciones más largas requieren segmentación externa.
- El modo `WHISPER_MODE=fast` exige ampliar `ulimit -l` por encima de unos 43 MiB de memoria fijada para DMA.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Riesgo de alucinación propio de los modelos Whisper en audio ruidoso o silencioso; la model card no documenta mitigaciones específicas.
- La licencia Apache 2.0 se hereda de openai/whisper-base y se remite a `NOTICE` para atribuciones; conviene revisar ese archivo antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-base-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-base/tree/e37978b90ca9030d5170a5c07aadb050351a65bb
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dx-open-driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y utilidades Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio de Hugging Face)
- Licencia: LICENSE y NOTICE (referenciados en la model card del repositorio de Hugging Face)
