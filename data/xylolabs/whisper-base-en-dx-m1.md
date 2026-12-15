# Xylolabs/whisper-base.en-DX-M1

## Resumen

whisper-base.en-DX-M1 es una version cuantizada a INT8 de openai/whisper-base.en, empaquetada en grafos DXNN para ejecutarse en la NPU DEEPX DX-M1. Lo publica Xylolabs y su proposito es llevar el reconocimiento automatico del habla en ingles a hardware de borde con aceleracion NPU, reduciendo el consumo y la latencia frente a una ejecucion en CPU o GPU. El modelo no entrena pesos nuevos: es una conversion del checkpoint oficial de OpenAI (commit `911407f4214e`) con la libreria `dxrt` y el runtime `dx-open-runtime`.

La arquitectura subyacente es el encoder-decoder transformer de Whisper en su variante `base.en`, con aproximadamente 74 millones de parametros y una ventana de audio de 30 segundos a 16 kHz. La particularidad de este paquete es el reparto de computo: la NPU ejecuta el encoder, todas las proyecciones del decoder y la cabeza de vocabulario, mientras que el host se encarga del calculo log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy. El resultado es un modelo de transcripcion de un solo idioma (ingles) pensado para despliegues embebidos, no para servidores de proposito general.

Es relevante porque demuestra un flujo de cuantizacion INT8 especifico para NPU con perdida de calidad muy contenida: 5,53 % de WER frente al 5,39 % del modelo en FP32 sobre 500 clips de LibriSpeech test-clean, con un factor de tiempo real de 0,0316 en una tarjeta DX-M1 M.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | ~74 millones (heredados de whisper-base.en; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s a 16 kHz (entrada de audio); longitud de contexto textual no disponible |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (52 grafos, 184,7 MB en dispositivo); no se distribuyen safetensors ni GGUF |
| Libreria de inferencia | dxrt / dx-open-runtime |
| Hardware objetivo | NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | openai/whisper-base.en (commit 911407f4214e) |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada de openai/whisper-base.en, que a su vez es un transformer encoder-decoder entrenado por OpenAI sobre datos de audio etiquetados a gran escala (el detalle exacto del dataset y del numero de tokens no se incluye en la model card). No hay entrenamiento adicional ni fine-tuning por parte de Xylolabs: la relacion declarada con el modelo base es `quantized`.

La innovacion tecnica esta en la particion del grafo computacional entre NPU y host. La NPU DX-M1 ejecuta el encoder completo, todas las proyecciones lineales del decoder y la cabeza de vocabulario, mientras que el host calcula la representacion log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy. El paquete contiene 52 grafos DXNN que ocupan 184,7 MB de memoria de dispositivo. El runner de referencia es C++20 con OpenMP, usa `WHISPER_MODE=fast` con unos 43 MiB de memoria de host fijada para DMA, y existe un runner en Rust planificado pero no publicado.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre audio de 16 kHz mono de hasta 30 segundos por ventana.
- Transcripcion sin marcas de tiempo (el prompt incluido en `pack/manifest.txt` es de transcripcion sin timestamps).
- Ejecucion en NPU de borde con cuantizacion INT8, orientada a latencia baja y consumo reducido.
- Salida en tokens de Whisper, decodificables con `WhisperTokenizer` de `openai/whisper-base.en`.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo ASR puro.
- No dispone de modo thinking, vision ni audio generativo.
- Capacidad multilingue limitada al ingles; no hay soporte declarado para otros idiomas.

## Casos de uso

- Transcripcion en dispositivos de borde: el modelo cabe en 184,7 MB de memoria de NPU y procesa un clip de 11 segundos en 0,350 s, lo que permite integrarlo en grabadoras, wearables o terminales industriales sin GPU.
- Subtitulado en tiempo casi real de audio en ingles: con un factor de tiempo real de 0,0316 en DX-M1, se puede transcribir flujo de audio por ventanas de hasta 30 s con margen amplio sobre el tiempo real.
- Asistentes de voz locales para comandos en ingles: al ejecutarse en NPU dedicada, libera la CPU del host para el resto del pipeline (log-mel, LayerNorm, decodificacion) y reduce el consumo en equipos alimentados por bateria.
- Procesado por lotes de grabaciones en kioscos o equipos de campo: el runner C++ admite modo `run pack` con warmup configurable, adecuado para transcribir colas de ficheros WAV en entornos sin conexion.
- Integracion en pipelines de accesibilidad: transcripcion de reuniones o notas de voz en ingles en hardware de bajo coste, con calidad cercana a FP32 (5,53 % de WER frente a 5,39 %).
- Evaluacion y prototipado de despliegues NPU: el repositorio incluye el runner de referencia y el runtime, util para medir latencia y throughput antes de portar el modelo a un producto final.
- Analisis de audio en entornos aislados (edge/air-gapped): al no requerir servicios en la nube, encaja en escenarios con requisitos de privacidad o conectividad limitada.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`, mediana de 10 ejecuciones sobre el clip de 11,065 s de LibriSpeech test-clean `6930-75918-0004`, y WER de corpus sobre 500 clips adicionales de test-clean (10.027 palabras):

| Metrica | Valor |
|---|---:|
| Tiempo de transcripcion, clip de 11,065 s | 0,350 s (factor de tiempo real 0,0316) |
| Tiempo del encoder | 0,181 s |
| Memoria de dispositivo | 184,7 MB (52 grafos) |
| Tokens en el clip de benchmark | igual que PyTorch FP32 |
| WER, 500 clips test-clean | 5,53 % (PyTorch FP32: 5,39 %) |

La model card remite a `BENCHMARKS.md` para comparaciones con whisper.cpp y con cifras publicadas por DEEPX; esos datos no estan incluidos en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 obligatoria para ejecutar los grafos DXNN; no hay soporte declarado para CPU, GPU ni otros aceleradores.
- Memoria de dispositivo: 184,7 MB para los 52 grafos DXNN.
- Host Linux con el driver `dxm1-open` (version de referencia 3.2.2) y compilador C++20 con OpenMP.
- Memoria de host: unos 43 MiB fijados para DMA en modo `WHISPER_MODE=fast`; es necesario ajustar `ulimit -l` por encima de ese valor.
- No cabe en GPU de consumo porque el formato de pesos es DXNN y depende de la NPU; no se distribuyen pesos en safetensors ni GGUF.
- Opciones de despliegue: runner C++20 incluido en `src/` con `dx-open-runtime`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,350 s por clip de 11,065 s (RTF 0,0316) en la configuracion de referencia; el throughput para lotes mayores no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-base.en-DX-M1 | ~74 M | Audio de 30 s a 16 kHz | WER 5,53 % en 500 clips test-clean; RTF 0,0316 en DX-M1 | Apache 2.0 | Hugging Face (Xylolabs), requiere NPU DX-M1 |
| openai/whisper-base.en (FP32) | ~74 M | Audio de 30 s a 16 kHz | WER 5,39 % en el mismo conjunto de 500 clips | Apache 2.0 | Hugging Face (OpenAI), CPU/GPU |
| whisper.cpp (base.en, cuantizado) | ~74 M | Audio de 30 s a 16 kHz | Comparativa referenciada en `BENCHMARKS.md`, no incluida en la informacion disponible | MIT (proyecto) | GitHub, CPU/GPU |
| DEEPX (cifras publicadas) | no disponible | no disponible | Referenciadas en `BENCHMARKS.md`, no incluidas en la informacion disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo ingles: no transcribe otros idiomas ni mezclas de idiomas.
- Ventana de audio limitada a 30 segundos por inferencia; audios mas largos requieren segmentacion externa.
- Dependencia total de hardware DEEPX DX-M1 y del driver `dxm1-open`; no es portable a GPU o CPU sin reconvertir el modelo.
- La cuantizacion INT8 introduce una perdida pequena pero medible: 5,53 % frente a 5,39 % de WER en el conjunto evaluado.
- El runner de referencia es C++20 y el runner en Rust esta planificado pero no disponible.
- El modo `WHISPER_MODE=fast` exige permisos de memoria bloqueada (`ulimit -l` superior a ~43 MiB); sin ellos puede fallar el arranque.
- Riesgo de alucinacion tipico de Whisper en audio ruidoso, silencios largos o dominios alejados del entrenamiento; no se documentan mitigaciones especificas en la model card.
- Sesgos de genero, acento y dominio heredados del modelo base de OpenAI; no se aportan evaluaciones de sesgo en la informacion disponible.
- Licencia Apache 2.0 heredada de openai/whisper-base.en, con aviso adicional en `NOTICE`; conviene revisar ese fichero antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-base.en-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-base.en/tree/911407f4214e0e1d82085af863093ec0b66f9cd6
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-runtime/blob/main/driver/README.md
- Repositorio de referencia de cuantizacion (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio del modelo (no se proporciona URL directa en la informacion disponible)
