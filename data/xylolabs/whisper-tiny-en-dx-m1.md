# Xylolabs/whisper-tiny.en-DX-M1

## Resumen

whisper-tiny.en-DX-M1 es una versión cuantizada a INT8 del modelo de reconocimiento automático del habla `openai/whisper-tiny.en`, empaquetada en grafos DXNN para la NPU DEEPX DX-M1 y ejecutable mediante el runtime `dx-open-runtime`. Lo publica Xylolabs con el objetivo de llevar la transcripción de voz a hardware de borde (edge) con aceleración NPU, reduciendo el consumo y la latencia frente a la inferencia en CPU o GPU.

El modelo mantiene la arquitectura Whisper original (transformer encoder-decoder) pero distribuye el cómputo: la NPU ejecuta el encoder, las proyecciones del decoder y la cabeza de vocabulario, mientras que el host se encarga del cálculo de log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El repositorio ocupa 0,1 GB y el modelo emplea unos 119,7 MB de memoria en dispositivo repartidos en 37 grafos.

Es relevante porque demuestra una integración funcional de Whisper en una NPU dedicada de bajo coste, con un factor de tiempo real de 0,0171 sobre un clip de 11 segundos y una degradación de WER muy contenida (8,01 % frente a 7,69 % en FP32). Está orientado exclusivamente a inglés y a transcripción de audio de hasta 30 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny), cuantizado a INT8 en grafos DXNN |
| Parametros totales | No disponible (modelo base whisper-tiny.en, ~39 M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Audio de hasta 30 s (ventana estándar de Whisper) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (37 grafos) para NPU DX-M1; runtime C++20 `dx-open-runtime` |

## Arquitectura y entrenamiento

El modelo deriva de `openai/whisper-tiny.en` (commit `87c7102498dc`), un transformer encoder-decoder entrenado por OpenAI para reconocimiento automático del habla en inglés. La cuantización a INT8 se realiza sobre los pesos y se compila en 37 grafos DXNN ejecutables en la NPU DEEPX DX-M1. La partición del cómputo es híbrida: la NPU asume el encoder, todas las proyecciones del decoder y la cabeza de vocabulario; el host ejecuta el preprocesado log-mel, las LayerNorm, la atención del decoder y la decodificación greedy.

No se dispone de información sobre el proceso de cuantización (calibración, método exacto, datos empleados) ni sobre datos de entrenamiento adicionales más allá del modelo base original. El runtime se distribuye como código C++20 con una copia de `dx-open-runtime` en `src/rt/`, y se menciona un runner en Rust como trabajo futuro.

## Capacidades

- Reconocimiento automático del habla en inglés (transcripción sin marcas de tiempo en el prompt por defecto).
- Procesamiento de audio mono a 16 kHz de hasta 30 segundos por ventana.
- Ejecución acelerada en NPU DEEPX DX-M1 mediante grafos DXNN y el driver `dxm1-open`.
- Inferencia de baja latencia (0,189 s para un clip de 11,065 s, RTF 0,0171).
- Salida en IDs de tokens que se decodifican con el tokenizer de `openai/whisper-tiny.en`.
- No soporta tool calling, agentes, visión, audio multimodal ni razonamiento multi-paso: es un modelo específico de ASR.

## Casos de uso

- Transcripción en dispositivos de borde: el modelo se ejecuta en una tarjeta DX-M1 M.2 (PCIe Gen3 x4) con 119,7 MB de memoria en dispositivo, adecuado para cajas industriales, kioscos o equipos embebidos con NPU dedicada.
- Subtitulado y dictado en tiempo real: con un RTF de 0,0171 sobre clips de 11 s, permite transcripción continua por ventanas de hasta 30 s con latencia muy baja en hardware de bajo consumo.
- Procesado de audio en local sin nube: al ejecutarse íntegramente en host + NPU local, evita enviar grabaciones a servicios externos, útil en entornos con requisitos de privacidad.
- Integración en pipelines de voz para asistentes domésticos o industriales: la salida en IDs de tokens se decodifica con el tokenizer estándar de Whisper, facilitando el encadenamiento con módulos posteriores (NLU, comandos).
- Evaluación y prototipado de despliegues NPU: el repositorio incluye runner C++ y scripts de compilación, útil para medir latencia, throughput y WER antes de integrar Whisper en un producto final.
- Investigación sobre cuantización INT8 en NPU: la comparación publicada (WER 8,01 % frente a 7,69 % en FP32 en 100 clips de LibriSpeech test-clean) sirve como referencia reproducible para estudiar el impacto de la cuantización en ASR.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver `dxm1-open 3.2.2`, mediana de 10 ejecuciones sobre el clip `6930-75918-0004` de LibriSpeech test-clean (11,065 s) y WER de corpus sobre 100 clips adicionales (2.186 palabras):

| Metrica | Valor |
|---|---|
| Tiempo de transcripcion (clip de 11,065 s) | 0,189 s (RTF 0,0171) |
| Tiempo del encoder | 0,088 s |
| Memoria en dispositivo | 119,7 MB (37 grafos) |
| Tokens en el clip de benchmark | Igual que PyTorch FP32 |
| WER en 100 clips test-clean | 8,01 % (PyTorch FP32: 7,69 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo es específico de ASR.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4, firmware 2.7.6) con driver `dxm1-open 3.2.2` cargado en un host Linux.
- Memoria en dispositivo: 119,7 MB para los 37 grafos DXNN.
- Host: se ha medido con un Ryzen 5 9600X; el modo `WHISPER_MODE=fast` reserva unos 24 MiB de memoria de host para DMA, por lo que `ulimit -l` debe permitir más de esa cantidad.
- No cabe en GPU consumer ni se distribuye en formatos GGUF/safetensors para llama.cpp, Ollama, vLLM o TGI: el despliegue es exclusivamente mediante el runner C++20 y `dx-open-runtime` sobre la NPU DX-M1.
- Latencia medida: 0,189 s para un clip de 11,065 s (encoder 0,088 s); throughput no disponible más allá del RTF indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny.en-DX-M1 | ~39 M (base), INT8 | Audio hasta 30 s | WER 8,01 % (100 clips test-clean) | Apache 2.0 | Hugging Face, runtime dx-open-runtime para NPU DX-M1 |
| openai/whisper-tiny.en (FP32) | ~39 M | Audio hasta 30 s | WER 7,69 % (100 clips test-clean) | Apache 2.0 | Hugging Face, PyTorch/Transformers |
| whisper.cpp (tiny.en, cuantizado) | ~39 M | Audio hasta 30 s | No disponible en la información proporcionada | MIT (whisper.cpp) / Apache 2.0 (pesos) | Repositorio whisper.cpp, CPU/GPU consumer |

La comparación con whisper.cpp y con las cifras publicadas por DEEPX se detalla en el archivo `BENCHMARKS.md` del repositorio, no incluido en la información disponible.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas (el modelo base es `.en`).
- Ventana de audio limitada a 30 segundos por inferencia; audios más largos requieren segmentación externa.
- El WER empeora ligeramente respecto a FP32 (8,01 % frente a 7,69 %), efecto esperable de la cuantización INT8.
- Dependencia fuerte de hardware: requiere NPU DEEPX DX-M1, driver `dxm1-open` y firmware concretos; no es portable a GPU o CPU sin recompilar o recurrir al modelo base.
- El runner C++ es una copia del runtime con el que se midió; el runner en Rust está planificado pero no disponible.
- Riesgo de alucinación típico de Whisper en audio con ruido, silencios largos o habla no inglesa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso `NOTICE` y la atribución a `openai/whisper-tiny.en`.
- No se han publicado datos sobre sesgos específicos ni sobre el proceso de calibración de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-tiny.en-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-tiny.en/tree/87c7102498dcde7456f24cfd30239ca606ed9063
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-runtime/blob/main/driver/README.md
- Repositorio de assets y utilidades: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (referenciado en la model card): BENCHMARKS.md dentro del repositorio del modelo
- Licencia: LICENSE y NOTICE dentro del repositorio del modelo
