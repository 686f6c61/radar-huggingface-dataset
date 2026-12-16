# Xylolabs/whisper-tiny.en-DEEPX

## Resumen

whisper-tiny.en-DEEPX es una cuantizacion INT8 del modelo de reconocimiento automatico del habla openai/whisper-tiny.en, empaquetada como grafos DXNN para la NPU DEEPX DX-M1 y ejecutable mediante el runtime dx-open-runtime. La publica Xylolabs como proyecto comunitario independiente, sin afiliacion con DEEPX Co., Ltd., y su proposito es acelerar la inferencia de Whisper tiny en hardware de borde (edge) con una NPU de bajo consumo en lugar de una GPU.

El modelo es un transformer encoder-decoder de Whisper en su variante tiny (unos 39 millones de parametros en el modelo base) con ventana de audio de 30 segundos a 16 kHz. La particularidad del paquete es el reparto de trabajo: la NPU ejecuta el encoder, todas las proyecciones del decoder y la cabeza de vocabulario, mientras que el host calcula el log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy. El resultado medido es una transcripcion de un clip de 11,065 s en 0,179 s (factor de tiempo real 0,0162) con un WER de 7,12 % frente al 6,98 % del modelo FP32 original en 500 clips de LibriSpeech test-clean.

Es relevante para desarrolladores que despliegan ASR en dispositivos empotrados o edge con Linux y una tarjeta DX-M1 M.2, porque ofrece un camino de inferencia INT8 con perdida de precision muy contenida (0,14 puntos de WER) y sin dependencia de PyTorch en tiempo de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny), cuantizado a INT8 y compilado a grafos DXNN |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base whisper-tiny.en tiene ~39 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como tokens; ventana de audio de 30 s a 16 kHz (entrada de hasta 30 s) |
| Tipos de cuantizacion | INT8 (grafos DXNN para NPU DX-M1) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN empaquetados (44 grafos, 128,1 MB de memoria de dispositivo); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es openai/whisper-tiny.en (commit 87c7102498dc), un transformer encoder-decoder entrenado por OpenAI para transcripcion de audio en ingles. Sobre ese checkpoint, Xylolabs aplica cuantizacion INT8 y compila el grafo a formato DXNN para la NPU DX-M1. El despliegue divide la carga computacional: la NPU ejecuta el encoder, todas las proyecciones del decoder y la cabeza de vocabulario; el host se encarga del calculo del espectrograma log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy. El paquete contiene 44 grafos que ocupan 128,1 MB de memoria de dispositivo.

No se proporcionan datos sobre el proceso de cuantizacion (calibracion, metodo de cuantizacion por capas o por tensor), ni sobre el dataset de entrenamiento original de Whisper tiny, ni sobre si hubo ajuste fino posterior. El runner de referencia es C++20 con OpenMP, y se menciona un runner en Rust planificado pero no disponible. El modo `WHISPER_MODE=fast` reserva unos 24 MiB de memoria del host para DMA, por lo que `ulimit -l` debe permitir mas de esa cantidad.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre audio mono a 16 kHz de hasta 30 segundos.
- Transcripcion sin timestamps (el prompt del manifiesto `pack/manifest.txt` es transcripcion sin marcas de tiempo).
- Salida en IDs de token que se decodifican con el tokenizador de openai/whisper-tiny.en.
- Ejecucion en NPU DX-M1 con inferencia INT8 y bajo consumo, orientada a dispositivos de borde.
- No soporta traduccion, deteccion de idioma ni otros idiomas distintos del ingles (el modelo base es la variante `.en`).
- No dispone de tool calling, modo de razonamiento, vision ni audio de salida.

## Casos de uso

- Transcripcion en dispositivos empotrados: integracion en equipos Linux con tarjeta DX-M1 M.2 para convertir voz en texto localmente, sin enviar audio a la nube, con un factor de tiempo real de 0,0162 en un clip de 11 s.
- Subtitulado y actas de reuniones en ingles: procesamiento por lotes de clips de hasta 30 s con el runner C++ y decodificacion posterior con el tokenizador de Whisper, adecuado para entornos donde no hay GPU.
- Asistentes de voz locales: dictado y comandos de voz en ingles en aplicaciones de escritorio o kioscos con NPU, donde la latencia de 0,179 s por clip de 11 s permite interaccion casi en tiempo real.
- Pipelines de accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en aulas o salas de reunion, con coste de memoria de dispositivo de 128,1 MB.
- Investigacion en cuantizacion y edge AI: punto de partida reproducible para comparar INT8 DXNN frente a PyTorch FP32 (WER 7,12 % frente a 6,98 %) y frente a whisper.cpp.
- Evaluacion de hardware DEEPX: banco de pruebas para validar el driver dxm1-open y el runtime dx-open-runtime en condiciones controladas (firmware 2.7.6, driver dxm1-open 3.2.2).

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`; media de 4 medianas de 10 ejecuciones cada una, en retenciones de dispositivo que comienzan a 70 °C o menos, sobre el clip `6930-75918-0004` de LibriSpeech test-clean (11,065 s) y WER de corpus sobre 500 clips adicionales de test-clean (10.027 palabras).

| Metrica | Valor |
|---|---|
| Tiempo de transcripcion (clip de 11,065 s) | 0,179 s (factor de tiempo real 0,0162) |
| Tiempo del encoder | 0,088 s |
| Memoria de dispositivo | 128,1 MB (44 grafos) |
| Tokens en el clip de benchmark | Igual que PyTorch FP32 |
| WER en 500 clips de test-clean | 7,12 % (PyTorch FP32: 6,98 %) |

No se incluyen en la informacion proporcionada resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, ya que el modelo es de ASR. Se menciona que existe un archivo BENCHMARKS.md con comparaciones frente a whisper.cpp y las cifras publicadas por DEEPX, pero no se dispone de su contenido.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato tarjeta M.2 (PCIe Gen3 x4), con firmware 2.7.6 y driver dxm1-open 3.2.2.
- Memoria de dispositivo: 128,1 MB para los 44 grafos DXNN.
- Host Linux con el driver dxm1-open cargado; el runner se compila con g++ (`-O3 -std=c++20 -march=native -fopenmp`) y requiere OpenMP.
- Memoria del host: unos 24 MiB adicionales para DMA en modo `WHISPER_MODE=fast`, con `ulimit -l` configurado por encima de esa cifra.
- No se especifica VRAM de GPU ni se indica compatibilidad con CUDA, porque la inferencia se ejecuta en la NPU DX-M1; no cabe en GPU de consumo por no ser un formato GGUF ni safetensors.
- Opciones de despliegue: runner C++ de referencia incluido en `src/` con el runtime dx-open-runtime; se menciona un runner en Rust planificado. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,179 s para 11,065 s de audio (RTF 0,0162) y 0,088 s para el encoder, en la configuracion de benchmark descrita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny.en-DEEPX | No disponible (base ~39 M) | Audio de 30 s a 16 kHz | WER 7,12 % en 500 clips test-clean; RTF 0,0162 en DX-M1 | Apache 2.0 | Hugging Face, grafos DXNN para NPU DX-M1 |
| openai/whisper-tiny.en (FP32) | ~39 M | Audio de 30 s a 16 kHz | WER 6,98 % en los mismos 500 clips | Apache 2.0 | Hugging Face, PyTorch |
| whisper.cpp (whisper-tiny.en) | ~39 M | Audio de 30 s a 16 kHz | Comparativa referenciada en BENCHMARKS.md, sin cifras en la informacion disponible | MIT (proyecto) / Apache 2.0 (modelo) | Repositorio whisper.cpp, CPU/GPU |

No se dispone de cifras de whisper.cpp ni de las cifras publicadas por DEEPX en la informacion proporcionada; la comparativa con esos sistemas se remite a BENCHMARKS.md.

## Limitaciones y advertencias

- Solo soporta ingles; el modelo base es la variante `.en` y no realiza deteccion de idioma ni traduccion.
- La ventana de audio esta limitada a 30 segundos por pasada; clips mas largos deben segmentarse.
- El WER empeora ligeramente respecto al modelo FP32 (7,12 % frente a 6,98 %), un coste de 0,14 puntos por la cuantizacion INT8.
- El paquete no es portable a GPU ni a CPU generica: requiere la NPU DX-M1, el driver dxm1-open y el runtime dx-open-runtime.
- El reparto host/NPU implica que el host calcula log-mel, LayerNorm, atencion del decoder y decodificacion greedy, por lo que el rendimiento depende tambien del host.
- El modo `WHISPER_MODE=fast` reserva unos 24 MiB de memoria bloqueada y falla si `ulimit -l` no lo permite.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Como todo modelo ASR, puede alucinar texto en silencios o audio ruidoso; no se han publicado analisis de sesgos en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se debe revisar NOTICE y LICENSE del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-tiny.en-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-tiny.en/tree/87c7102498dcde7456f24cfd30239ca606ed9063
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y proyecto tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card, sin URL directa en la informacion proporcionada)
- LICENSE y NOTICE (referenciados en la model card, sin URL directa en la informacion proporcionada)
