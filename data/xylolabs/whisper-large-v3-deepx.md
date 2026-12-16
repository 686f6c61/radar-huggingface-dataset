# Xylolabs/whisper-large-v3-DEEPX

## Resumen

whisper-large-v3-DEEPX es una implementación cuantizada a INT8 de openai/whisper-large-v3 empaquetada como grafos DXNN para la NPU DEEPX DX-M1, distribuida por Xylolabs. El modelo resuelve la transcripción automática de voz (ASR) en inglés sobre hardware de borde especializado, ejecutando el encoder, todas las proyecciones del decoder y la cabeza de vocabulario en la NPU, mientras el host se encarga del cálculo de log-mel, LayerNorm, la atención del decoder y la decodificación greedy.

El paquete se distribuye con la librería `dxrt` y el runtime `dx-open-runtime`, e incluye un runner en C++20 para hosts Linux con el driver `dxm1-open`. Su relevancia radica en que demuestra una cuantización INT8 funcional de un modelo ASR de ~1.500 millones de parámetros con pérdida mínima de precisión (WER de 2,84 % frente al 3,06 % del modelo original en FP32 sobre 100 clips de LibriSpeech test-clean), lo que permite desplegar transcripción de alta calidad en dispositivos con NPU de bajo consumo.

El repositorio ocupa 2,1 GB y contiene 237 grafos DXNN que consumen 1.920,2 MB de memoria del dispositivo. El modelo base es Whisper large-v3 de OpenAI, con arquitectura transformer encoder-decoder y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | ~1.550 millones (heredados de whisper-large-v3; no se indica cifra exacta en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 30 s por ventana (ventana nativa de Whisper) |
| Tipos de cuantizacion | INT8 (grafos DXNN para NPU DX-M1) |
| Idiomas soportados | Ingles (solo evaluado en ingles; otros idiomas y traduccion no evaluados) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (237 grafos), empaquetados en el repo de 2,1 GB; runtime dxrt / dx-open-runtime |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-large-v3: un transformer encoder-decoder con encoder convolucional inicial para espectrogramas log-mel de 128 bandas, y decoder autorregresivo con atención cruzada. En esta distribución, la NPU DX-M1 ejecuta el encoder completo, todas las proyecciones del decoder y la cabeza de vocabulario; el host ejecuta el preprocesado log-mel, las LayerNorm, la atención del decoder y la decodificación greedy.

No se ha realizado entrenamiento adicional: se trata de una cuantización post-entrenamiento a INT8 del checkpoint `06f233fe06e7` de whisper-large-v3. La model card no detalla el método de cuantización (calibración, dataset, etc.) ni datos de entrenamiento del modelo original. La innovación técnica destacable es el particionado híbrido NPU/host, que permite ejecutar un modelo de ~1,5 mil millones de parámetros en una NPU de borde con un factor de tiempo real de 0,4070 (transcribe un clip de 11,065 s en 4,504 s).

## Capacidades

- Transcripción automática de voz (ASR) en inglés sobre audio de 16 kHz mono de hasta 30 s.
- Salida de IDs de tokens decodificables con el tokenizer de Whisper (`WhisperTokenizer` de transformers).
- Ejecución en NPU DEEPX DX-M1 con driver `dxm1-open` y runtime `dx-open-runtime`.
- Prompt configurado para transcripción en inglés sin timestamps (en `pack/manifest.txt`).
- No se ha evaluado traducción ni transcripción en otros idiomas.
- No se menciona soporte de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en tiempo casi real en dispositivos de borde: con un factor de tiempo real de 0,4070, un clip de 11 s se transcribe en 4,5 s en una tarjeta DX-M1 M.2, adecuado para subtitulado o dictado en equipos embebidos con NPU.
- Procesamiento por lotes de grabaciones en inglés: el modelo procesa clips de hasta 30 s con un WER de 2,84 % en LibriSpeech test-clean, útil para pipelines de archivado o análisis de llamadas.
- Integración en sistemas de voz para kioscos o dispositivos industriales: la ejecución en NPU libera la CPU del host para el resto de la aplicación.
- Evaluación de hardware DEEPX en prototipos: el paquete incluye runner C++20 y benchmarks reproducibles para medir latencia y precisión antes de adoptar la NPU en producción.
- Dictado en aplicaciones de escritorio Linux: el runner `whisper_dx` compila con g++ y requiere el driver `dxm1-open`, permitiendo transcripción local sin servicios en la nube.
- Investigación en cuantización INT8 para ASR: sirve como referencia de cuantización post-entrenamiento de Whisper large-v3 con pérdida de precisión nula o negativa frente a FP32 en el conjunto evaluado.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`, mediana de 10 ejecuciones sobre el clip de LibriSpeech test-clean `6930-75918-0004` de 11,065 s, y WER de corpus sobre 100 clips adicionales (2.186 palabras).

| Metrica | Valor |
|---|---|
| Tiempo de transcripcion (clip de 11,065 s) | 4,504 s (factor de tiempo real 0,4070) |
| Tiempo del encoder | 2,682 s |
| Memoria del dispositivo | 1.920,2 MB (237 grafos) |
| Tokens en el clip de benchmark | Igual que PyTorch FP32 |
| WER en 100 clips test-clean | 2,84 % (PyTorch FP32: 3,06 %) |

La model card remite a `BENCHMARKS.md` para comparaciones con whisper.cpp y cifras publicadas por DEEPX, no incluidas en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) con firmware 2.7.6 y driver `dxm1-open` en host Linux.
- Memoria del dispositivo: 1.920,2 MB para los 237 grafos DXNN.
- Host de referencia: Ryzen 5 9600X; con `WHISPER_MODE=fast` se reservan ~134 MiB de memoria del host para DMA (requiere `ulimit -l` por encima de esa cifra).
- Compilación del runner con g++ (C++20, OpenMP) y `ffmpeg` para convertir audio a 16 kHz mono float32.
- No es compatible con GPU convencionales (A100, H100, RTX 4090) ni con runtimes estándar como vLLM, llama.cpp, Ollama o TGI; el despliegue depende de `dx-open-runtime` y `dxrt`.
- No se proporcionan cifras de throughput más allá del factor de tiempo real de 0,4070 en el benchmark citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-DEEPX | ~1,55 mil millones (INT8) | Audio de hasta 30 s | WER 2,84 % en 100 clips test-clean; RTF 0,4070 en DX-M1 | Apache 2.0 | Hugging Face, requiere NPU DX-M1 |
| openai/whisper-large-v3 (FP32) | ~1,55 mil millones | Audio de hasta 30 s | WER 3,06 % en 100 clips test-clean (referencia de la ficha) | Apache 2.0 | Hugging Face, GPU/CPU |
| whisper.cpp (cuantizado) | ~1,55 mil millones (varias cuantizaciones) | Audio de hasta 30 s | Cifras comparativas en `BENCHMARKS.md`, no disponibles en la ficha | MIT (proyecto) / Apache 2.0 (modelo) | GitHub, CPU/GPU |

## Limitaciones y advertencias

- Solo se ha evaluado transcripción en inglés sin timestamps; otros idiomas y la traducción no están verificados.
- El prompt del paquete está fijado a transcripción en inglés sin timestamps; cambiar de tarea requeriría modificar el manifiesto.
- Dependencia estricta de hardware DEEPX DX-M1, firmware 2.7.6 y driver `dxm1-open`; no hay soporte para GPU ni CPU convencionales en este paquete.
- El runner C++ es una copia del runtime con el que se midió; un runner en Rust está planificado pero no disponible.
- `WHISPER_MODE=fast` reserva ~134 MiB de memoria bloqueada del host; sin `ulimit -l` adecuado la ejecución falla.
- Riesgo de alucinación inherente a Whisper large-v3 en audio ruidoso o silencioso; la cuantización INT8 no elimina este comportamiento.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.
- Licencia Apache 2.0 heredada de openai/whisper-large-v3; revisar `NOTICE` para atribuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-large-v3/tree/06f233fe06e710322aca913c1bc4249a0d71fce1
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
