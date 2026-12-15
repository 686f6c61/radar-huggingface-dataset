# Xylolabs/whisper-medium.en-DX-M1

## Resumen

whisper-medium.en-DX-M1 es una versión cuantizada a INT8 del modelo de reconocimiento automático del habla openai/whisper-medium.en, empaquetada en grafos DXNN para la NPU DEEPX DX-M1 y distribuida a través de la librería dxrt. El modelo mantiene la arquitectura encoder-decoder transformer de Whisper en su variante medium (769 millones de parámetros en el original) y está orientado exclusivamente al reconocimiento de voz en inglés.

La relevancia de esta ficha radica en que demuestra un flujo de despliegue de Whisper sobre hardware de inferencia en el borde (edge NPU) con cuantización INT8, sin pérdida medible de precisión frente a la versión PyTorch FP32: el WER sobre 500 clips de LibriSpeech test-clean es del 3,90 % frente al 3,96 % del modelo original. El repositorio ocupa 1,1 GB e incluye los grafos DXNN, el runner en C++20 y la librería de runtime necesaria.

El modelo está pensado para desarrolladores que quieran ejecutar transcripción de audio de hasta 30 segundos por ventana sobre una tarjeta DX-M1 M.2, con un factor de tiempo real de 0,2404 en el clip de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder transformer (base: openai/whisper-medium.en) |
| Parametros totales | 769 M (modelo base; no se indica recuento tras cuantización) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 30 s por ventana (límite estándar de Whisper) |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (182 grafos, 1081,2 MB en dispositivo); runtime dxrt |

## Arquitectura y entrenamiento

El modelo es una cuantización INT8 de openai/whisper-medium.en, un transformer encoder-decoder entrenado por OpenAI para transcripción de voz. En este despliegue, la NPU DX-M1 ejecuta el encoder, todas las proyecciones del decoder y la cabeza de vocabulario; el host (CPU) se encarga del cálculo log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El empaquetado se realizó con la librería dxrt y el runtime dx-open-runtime.

No se dispone de información sobre el proceso de cuantización (calibración, método exacto), ni sobre datos de entrenamiento adicionales o ajuste fino. El modelo base fue entrenado por OpenAI con el corpus y metodología de Whisper, pero esos detalles no se documentan en la información proporcionada. La innovación técnica destacable es el particionado encoder/NPU + decoder-host, que permite ejecutar el modelo en una NPU de borde con 1,08 GB de memoria de dispositivo.

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio de 16 kHz mono de hasta 30 segundos por ventana.
- Transcripción sin marcas de tiempo (el prompt del manifiesto es transcripción sin timestamps).
- Decodificación greedy en el host.
- No se documentan capacidades de traducción, identificación de idioma, tool calling, agentes, visión ni audio más allá de la transcripción.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción en tiempo real en dispositivos de borde: con un factor de tiempo real de 0,2404, el modelo puede transcribir audio en directo en una tarjeta DX-M1 M.2 integrada en un equipo industrial o un PC con Ryzen 5 9600X, sin depender de la nube.
- Subtitulado de vídeo o grabaciones: el modelo procesa ventanas de hasta 30 s y produce IDs de tokens que se decodifican con el tokenizer de Whisper, adecuado para generar subtítulos en inglés en pipelines locales.
- Asistentes de voz embebidos: la combinación NPU + host permite integrar transcripción en aplicaciones de voz de bajo consumo, donde la NPU ejecuta la parte pesada del encoder y el host gestiona la decodificación.
- Procesamiento por lotes en servidores con NPU: el runner C++ admite múltiples ejecuciones (`--runs`) y calentamiento, útil para transcribir grandes volúmenes de audio en inglés en entornos con tarjetas DX-M1.
- Investigación en cuantización y despliegue en edge: el repositorio incluye el código fuente del runner y las comparativas con whisper.cpp y las cifras publicadas de DEEPX (BENCHMARKS.md), lo que lo convierte en una referencia para estudiar el rendimiento de Whisper en NPU.
- Integración en sistemas de accesibilidad: transcripción local de dictado o comandos de voz en inglés sin enviar audio a servicios externos, con la licencia Apache 2.0 permitiendo uso comercial.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`; mediana de 10 ejecuciones sobre el clip de 11,065 s de LibriSpeech test-clean `6930-75918-0004`, y WER de corpus sobre 500 clips test-clean (10.027 palabras).

| Metrica | Valor |
|---|---:|
| Tiempo de transcripcion, clip de 11,065 s | 2,660 s (factor de tiempo real 0,2404) |
| Tiempo del encoder | 1,521 s |
| Memoria de dispositivo | 1081,2 MB (182 grafos) |
| Tokens en el clip de benchmark | Igual que PyTorch FP32 |
| WER, 500 clips test-clean | 3,90 % (PyTorch FP32: 3,96 %) |

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) con firmware 2.7.6 y driver `dxm1-open 3.2.2`.
- Memoria de dispositivo: 1081,2 MB para los 182 grafos DXNN.
- Host Linux con el driver dxm1-open cargado; el benchmark usó un Ryzen 5 9600X.
- En modo `WHISPER_MODE=fast` se fijan unos 154 MiB de memoria de host para DMA, por lo que `ulimit -l` debe permitir más de esa cantidad.
- Despliegue: runtime dx-open-runtime con runner C++20 (se compila con `g++ -O3 -std=c++20 -march=native -fopenmp`); hay un runner en Rust planificado.
- No cabe en GPU consumer: requiere la NPU DX-M1. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,660 s para un clip de 11,065 s (RTF 0,2404) en la configuración de benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium.en-DX-M1 | 769 M (base) | 30 s de audio | WER 3,90 % (test-clean, 500 clips); RTF 0,2404 en DX-M1 | Apache 2.0 | Hugging Face (dxrt) |
| openai/whisper-medium.en (FP32) | 769 M | 30 s de audio | WER 3,96 % (test-clean, 500 clips) | Apache 2.0 | Hugging Face |
| whisper.cpp (mencionado en BENCHMARKS.md) | No disponible en la informacion | No disponible | Comparativa disponible en BENCHMARKS.md del repo | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües ni traducción.
- Ventana de audio limitada a 30 s por transcripción; audios más largos requieren segmentación.
- La cuantización INT8 puede introducir diferencias en casos fuera de dominio; el benchmark solo cubre LibriSpeech test-clean.
- El despliegue está atado a hardware DEEPX DX-M1 y a un driver específico (`dxm1-open 3.2.2`); no es portable a GPU o CPU sin reempaquetar.
- El runner incluido es C++ y el runner en Rust está planificado, no disponible.
- Riesgo de alucinación típico de Whisper en audio con ruido o silencios largos; no se documentan mecanismos de mitigación.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE del modelo base.
- No se documentan sesgos específicos del modelo en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-medium.en-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-medium.en/tree/2e98eb6279edf5095af0c8dedb36bdec0acd172b
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de referencia de cuantización (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativas detalladas: BENCHMARKS.md (en el repositorio del modelo)
- Licencia: LICENSE y NOTICE (en el repositorio del modelo)
