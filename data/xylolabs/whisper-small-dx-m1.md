# Xylolabs/whisper-small-DX-M1

## Resumen

whisper-small-DX-M1 es una versión cuantizada a INT8 de openai/whisper-small, empaquetada como grafos DXNN para la NPU DEEPX DX-M1 y distribuida con el runtime dx-open-runtime. La desarrolla Xylolabs y su propósito es ejecutar reconocimiento automático del habla (ASR) en hardware de borde con aceleración NPU, reduciendo el coste computacional frente a la inferencia en FP32 sobre CPU o GPU.

El modelo mantiene la arquitectura original de Whisper small (transformer encoder-decoder, aproximadamente 244 millones de parámetros) pero reparte la ejecución: la NPU ejecuta el encoder, todas las proyecciones del decoder y la cabeza de vocabulario, mientras que el host calcula el log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El resultado es un paquete de 94 grafos que ocupa 430,3 MB de memoria en dispositivo.

Es relevante porque demuestra una ruta práctica de despliegue de ASR en NPUs de bajo consumo con pérdida mínima de precisión: el WER en 500 clips de LibriSpeech test-clean es del 4,42 % frente al 4,39 % de PyTorch FP32, con un factor de tiempo real de 0,0923 sobre un clip de 11,065 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) cuantizado a INT8, grafos DXNN para NPU DX-M1 |
| Parametros totales | no disponible (modelo base whisper-small, aproximadamente 244 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada de hasta 30 s a 16 kHz mono) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | ingles (en); otros idiomas y traduccion no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | grafos DXNN (formato propietario de DEEPX), paquete de 0,5 GB en el repositorio |

## Arquitectura y entrenamiento

El modelo es una cuantización INT8 de openai/whisper-small (commit 973afd24965f) convertida a grafos DXNN para la NPU DEEPX DX-M1. No se ha entrenado desde cero ni se ha aplicado ajuste fino posterior: se trata de una conversión de pesos del modelo original. La partición de cómputo es explícita: la NPU asume el encoder, las proyecciones del decoder y la cabeza de vocabulario, y el host asume el preprocesado log-mel, las LayerNorm, la atención del decoder y la decodificación greedy.

No se dispone de información sobre el proceso de calibración de la cuantización, el conjunto de datos empleado para calibrar los rangos INT8 ni detalles del pipeline de conversión más allá de la referencia al repositorio tensix-bfp-gptq de Xylolabs. El prompt incluido en pack/manifest.txt corresponde a transcripción en inglés sin marcas de tiempo.

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio mono de 16 kHz de hasta 30 s.
- Transcripción sin marcas de tiempo (el prompt del paquete está configurado así).
- Ejecución acelerada en NPU DEEPX DX-M1 mediante el runtime dx-open-runtime.
- Decodificación greedy en host con los IDs de token exportados a out/ids.txt.
- No se ha evaluado traducción ni transcripción multilingüe.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en dispositivos de borde: el modelo cabe en 430,3 MB de memoria de dispositivo en una tarjeta DX-M1 M.2 y procesa audio en tiempo real (RTF 0,0923), lo que permite subtitulado o dictado local sin depender de la nube.
- Procesamiento por lotes de grabaciones cortas: con clips de hasta 30 s y un WER del 4,42 % en LibriSpeech test-clean, es adecuado para transcribir notas de voz, entrevistas o llamadas archivadas en un servidor con NPU.
- Integración en pipelines de audio industriales: el runner C++20 compilable con g++ y OpenMP facilita incrustar la transcripción en aplicaciones Linux con el driver dxm1-open cargado.
- Asistentes de voz locales: al ejecutarse en hardware dedicado de bajo consumo, sirve como etapa ASR en asistentes embebidos que después pasan el texto a un LLM.
- Evaluación y prototipado de NPUs DEEPX: el paquete incluye los 94 grafos y el código del runner, útil para medir latencia, throughput y consumo en una plataforma DX-M1 antes de pasar a producción.
- Generación de subtítulos para vídeo en inglés: la transcripción sin timestamps y el bajo RTF permiten procesar material audiovisual en lotes con requisitos de latencia moderados.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver dxm1-open 3.2.2, mediana de 10 ejecuciones sobre el clip de 11,065 s de LibriSpeech test-clean 6930-75918-0004, y WER de corpus sobre 500 clips adicionales (10.027 palabras):

| Metrica | Valor |
|---|---:|
| Tiempo de transcripcion (clip de 11,065 s) | 1,021 s (RTF 0,0923) |
| Tiempo del encoder | 0,549 s |
| Memoria de dispositivo | 430,3 MB (94 grafos) |
| Tokens en el clip de benchmark | igual que PyTorch FP32 |
| WER en 500 clips test-clean | 4,42 % (PyTorch FP32: 4,39 %) |

No se han publicado en la información disponible comparaciones numéricas con whisper.cpp ni con las cifras publicadas por DEEPX; la model card remite a BENCHMARKS.md para esos datos.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) con firmware 2.7.6 y driver dxm1-open 3.2.2.
- Memoria de dispositivo: 430,3 MB para los 94 grafos DXNN.
- Host Linux x86-64 con g++ compatible con C++20 y OpenMP; el benchmark usó un Ryzen 5 9600X con OMP_NUM_THREADS=6.
- Memoria de host: WHISPER_MODE=fast reserva aproximadamente 116 MiB para DMA, por lo que ulimit -l debe permitir más de esa cantidad.
- No cabe en GPU consumer ni en CPU convencional como paquete DXNN: requiere la NPU DX-M1 y el runtime dx-open-runtime.
- Despliegue: runner C++20 incluido en src/ (whisper_dx) enlazado con src/rt/dx_open_rt.cpp; se anuncia un runner en Rust como trabajo futuro. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,021 s para 11,065 s de audio (RTF 0,0923), con 0,549 s dedicados al encoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-DX-M1 | no disponible (base ~244 M) | audio de hasta 30 s, 16 kHz | WER 4,42 % en 500 clips test-clean | Apache 2.0 | Hugging Face, requiere NPU DX-M1 |
| openai/whisper-small (FP32) | ~244 M | audio de hasta 30 s, 16 kHz | WER 4,39 % en los mismos 500 clips | Apache 2.0 | Hugging Face, CPU/GPU |
| whisper.cpp (small) | ~244 M (GGUF) | audio de hasta 30 s, 16 kHz | no disponible en la informacion proporcionada | MIT (runtime) / Apache 2.0 (pesos) | GitHub, CPU/GPU |

## Limitaciones y advertencias

- Solo se ha evaluado transcripción en inglés sin marcas de tiempo; el propio autor indica que otros idiomas y la traducción no se evaluaron.
- El paquete DXNN es específico de la NPU DEEPX DX-M1 y del runtime dx-open-runtime; no es portable a otras plataformas sin reconversión.
- El runner C++20 requiere compilación manual, driver dxm1-open cargado y ajuste de ulimit -l si se usa WHISPER_MODE=fast.
- La cuantización INT8 introduce una degradación mínima pero medible (4,42 % frente a 4,39 % de WER), que puede ampliarse en dominios de audio distintos de LibriSpeech.
- Riesgo de alucinación típico de Whisper en segmentos con silencio, ruido o audio no inglés, no cuantificado en la información disponible.
- Sesgos del modelo base whisper-small (acentos, variantes dialectales, vocabulario) no documentados en esta ficha.
- Licencia Apache 2.0 heredada de openai/whisper-small, con NOTICE incluido; no se detallan restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-small-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-small/tree/973afd24965f72e36ca33b3055d56a652f456b4d
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-runtime/blob/main/driver/README.md
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio del modelo
- Tokens de salida y tiempos del ejemplo: out/ids.txt y out/timing.json generados por el runner
