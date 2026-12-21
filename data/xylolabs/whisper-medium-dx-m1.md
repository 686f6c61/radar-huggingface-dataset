# Xylolabs/whisper-medium-DX-M1

## Resumen

whisper-medium-DX-M1 es una versión cuantizada a INT8 del modelo de reconocimiento automático del habla openai/whisper-medium, empaquetada como grafos DXNN para la NPU DEEPX DX-M1 y distribuida por Xylolabs a través de la librería dxrt. El modelo mantiene la arquitectura original de Whisper (encoder-decoder transformer) y ejecuta en la NPU el encoder, las proyecciones del decoder y la cabeza de vocabulario, mientras que la máquina anfitriona se encarga del log-mel, las LayerNorm, la atención del decoder y la decodificación greedy.

El artefacto está pensado para despliegue en el borde (edge) sobre aceleradores DX-M1 en formato M.2 con PCIe 3.0 x4, con un consumo de memoria de dispositivo de 1155,1 MB repartido en 226 grafos. La relevancia de esta ficha radica en que demuestra que un Whisper medium cuantizado a INT8 puede ejecutarse en hardware NPU de bajo consumo manteniendo una tasa de error por palabra (WER) prácticamente idéntica a la del modelo FP32 original: 3,56 % frente a 3,53 % en 500 clips de LibriSpeech test-clean.

El modelo está orientado exclusivamente al inglés, no soporta timestamps en el flujo de uso documentado y se distribuye bajo licencia Apache 2.0 heredada del modelo base de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | No disponible en la información proporcionada (el modelo base Whisper medium tiene 769 M, dato no confirmado en esta ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de hasta 30 s a 16 kHz mono (ventana estándar de Whisper) |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (226 grafos) empaquetados para dxrt; tamaño del repo 1,2 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento a INT8 de openai/whisper-medium (commit abdf7c39ab9d), sin reentrenamiento ni fine-tuning adicional documentado. La partición de cómputo es híbrida: la NPU DX-M1 ejecuta el encoder completo, las proyecciones del decoder y la cabeza de vocabulario; el host ejecuta el preprocesado log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. Esta división permite aprovechar el acelerador para las operaciones densas de mayor coste mientras se mantienen en CPU las capas con menor paralelismo o mayor sensibilidad numérica.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que se trata de una conversión de un modelo preexistente. La innovación técnica destacable es el empaquetado específico para DX-M1 con 226 grafos y una huella de 1155,1 MB en memoria de dispositivo, junto con un modo de ejecución "fast" que fija aproximadamente 24 MiB de DMA mediante `ulimit -l`.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés sobre audio de hasta 30 s a 16 kHz mono.
- Transcripción de audio sin timestamps en el flujo de uso documentado.
- Ejecución en NPU DEEPX DX-M1 con runtime dx-open-runtime y driver dxm1-open.
- Integración con el tokenizador de Whisper (`WhisperTokenizer`) para decodificar los IDs de salida.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada distinto de ASR ni modo de razonamiento.
- Capacidad multilingüe limitada al inglés según la etiqueta `language: en`.

## Casos de uso

- Transcripción en el borde para dispositivos con NPU DX-M1: el modelo procesa audio de hasta 30 s en 2,687 s (RTF 0,2428) sobre un DX-M1 M.2 con PCIe 3.0 x4, lo que permite transcripción casi en tiempo real en equipos embebidos sin GPU dedicada.
- Subtitulado y actas de reuniones en inglés: con una ventana de 30 s por segmento y un WER de 3,56 % en LibriSpeech test-clean, es adecuado para generar transcripciones de calidad cercana al modelo FP32 en entornos de oficina o salas de conferencias.
- Asistentes de voz locales con privacidad: al ejecutarse íntegramente en hardware local (NPU más host), el audio no sale del dispositivo, lo que encaja en aplicaciones sanitarias, industriales o de consumo con requisitos de confidencialidad.
- Pipelines de transcripción por lotes en servidores compactos: el bajo consumo de memoria de dispositivo (1155,1 MB) y el empaquetado en 226 grafos facilitan desplegar múltiples instancias en un mismo host con NPU.
- Integración en sistemas de atención al cliente con grabaciones: el modelo puede transcribir llamadas en inglés para su posterior análisis, clasificación o búsqueda, aprovechando la licencia Apache 2.0 para uso comercial.
- Evaluación y prototipado de modelos ASR en hardware NPU: sirve como referencia para medir el impacto de la cuantización INT8 frente a FP32 (diferencia de WER de 0,03 puntos porcentuales en el benchmark publicado).
- Aplicaciones de accesibilidad en tiempo real: la tasa de procesamiento RTF 0,2428 permite alimentar interfaces de transcripción en vivo en inglés sobre equipos de bajo consumo.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X, `dxm1-open 3.2.2`, media de 2 medianas de 10 ejecuciones cada una, con el dispositivo a 70 °C o menos, sobre el clip LibriSpeech test-clean `6930-75918-0004` de 11,065 s y sobre 500 clips adicionales (10.027 palabras):

| Metrica | Valor |
|---|---|
| Tiempo del clip de 11,065 s | 2,687 s (RTF 0,2428) |
| Tiempo del encoder | 1,502 s |
| Memoria de dispositivo | 1155,1 MB (226 grafos) |
| Tokens del clip de benchmark | Igual que PyTorch FP32 |
| WER (500 clips) | 3,56 % (PyTorch FP32: 3,53 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo específico de ASR.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 con PCIe 3.0 x4 y firmware 2.7.6 (entorno de benchmark documentado).
- Memoria de dispositivo: 1155,1 MB para los 226 grafos DXNN.
- Memoria DMA: aproximadamente 24 MiB fijados en modo `WHISPER_MODE=fast` (requiere ajustar `ulimit -l`).
- Host: Linux con compilador C++20 (`g++ -O3 -std=c++20 -march=native -fopenmp`), driver dxm1-open y runtime dx-open-runtime; el benchmark usó un Ryzen 5 9600X con `OMP_NUM_THREADS=6`.
- No cabe en GPU consumer convencional porque el formato de pesos es DXNN específico para NPU DX-M1; no se documenta despliegue en CUDA, ROCm ni CPU pura.
- Opciones de despliegue: compilación del binario `whisper_dx` desde `src/whisper_dx.cpp` y `src/rt/dx_open_rt.cpp`, ejecución con `WHISPER_MODE=fast` y `WHISPER_SPIN_US=2000`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,687 s para un clip de 11,065 s (RTF 0,2428), con 1,502 s dedicados al encoder; no se documenta throughput agregado en clips por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium-DX-M1 (este) | No disponible (base Whisper medium) | Audio hasta 30 s, 16 kHz mono | WER 3,56 % en 500 clips LibriSpeech test-clean | Apache 2.0 | Hugging Face, formato DXNN para NPU DX-M1 |
| openai/whisper-medium (FP32) | No disponible en esta ficha | Audio hasta 30 s, 16 kHz mono | WER 3,53 % en el mismo conjunto de 500 clips | Apache 2.0 | Hugging Face, safetensors/PyTorch |
| Otras cuantizaciones INT8 de Whisper medium | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base porque la información proporcionada no incluye datos de otras alternativas cuantizadas para NPU. La diferencia de WER entre la versión DX-M1 INT8 y el original FP32 es de 0,03 puntos porcentuales en el benchmark publicado.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta multilingüismo pese a que el modelo base Whisper medium lo soporta.
- No genera timestamps en el flujo de uso documentado.
- Ventana de audio limitada a 30 s por segmento a 16 kHz mono; audios más largos requieren segmentación externa.
- Dependencia estricta de hardware DEEPX DX-M1 y del runtime dx-open-runtime; no es portable a GPU o CPU sin reconversión.
- El proyecto es una iniciativa comunitaria independiente y no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- Riesgo de alucinación inherente a modelos Whisper en audio con ruido, silencios o acentos no representados; no se documentan evaluaciones específicas de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se documentan requisitos de versión mínima del firmware ni del driver más allá de los usados en el benchmark (fw 2.7.6, dxm1-open 3.2.2).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-medium-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-medium/tree/abdf7c39ab9d0397620ccaea8974cc764cd0953e
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y referencia tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks: BENCHMARKS.md (referenciado en la model card del repositorio)
- Licencia: LICENSE y NOTICE dentro del repositorio de Hugging Face
