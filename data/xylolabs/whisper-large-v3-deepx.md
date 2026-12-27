# Xylolabs/whisper-large-v3-DEEPX

## Resumen

whisper-large-v3-DEEPX es una conversión a INT8 en grafos DXNN de openai/whisper-large-v3, empaquetada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El modelo resuelve el reconocimiento automático de voz (ASR) en entornos de borde con aceleradores NPU de bajo consumo en lugar de GPU, manteniendo la fidelidad del modelo original de OpenAI.

La particularidad de este paquete es el reparto de cómputo: la NPU ejecuta el encoder, las proyecciones del decoder y la cabeza de vocabulario (vocab head), mientras que el host asume el log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El repositorio pesa 2,1 GB y se distribuye con la librería `dxrt` y el runtime C++ `whisper_dx`.

Es relevante ahora porque demuestra que un modelo de 1.550 millones de parámetros de ASR puede desplegarse en hardware de borde basado en NPU con una tasa de error de palabra inferior a la de la referencia en FP32 sobre LibriSpeech test-clean, lo que abre la puerta a transcripción local sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) cuantizado a INT8 |
| Parametros totales | 1.550 millones (heredados de whisper-large-v3; no desglosado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Ventana de audio de 30 s (16 kHz mono); no disponible como contexto en tokens |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | Ingles (`en`); la model card limita explicitamente a ingles sin timestamps |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (237 grafos), repositorio de 2,1 GB; no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3: un encoder de audio que procesa espectrogramas log-mel de 80 canales sobre ventanas de 30 segundos y un decoder autorregresivo transformer que genera tokens de texto. Xylolabs cuantiza los componentes pesados a INT8 y los convierte en 237 grafos DXNN para la NPU DX-M1; el resto del pipeline (log-mel, normalizaciones, atención del decoder y decodificación greedy) se ejecuta en CPU del host mediante `whisper_dx` y `dx-open-runtime`.

No hay entrenamiento adicional ni fine-tuning: el modelo es una conversión de cuantización directa (`base_model_relation: quantized`) de openai/whisper-large-v3 en el commit `06f233fe06e7`. No se detallan datos de entrenamiento, dataset, RLHF/DPO ni innovaciones algorítmicas propias; toda la información de entrenamiento corresponde al modelo base de OpenAI. La innovación técnica reside en el particionado NPU/host y en los benchmarks publicados (RTF 0,4070 en DX-M1 M.2, WER 2,84% frente a 3,06% en PyTorch FP32 sobre 100 clips de test-clean).

## Capacidades

- Reconocimiento automático de voz en inglés a partir de audio de 16 kHz mono de hasta 30 segundos por ventana.
- Transcripción sin timestamps (la model card indica "English without timestamps").
- Decodificación greedy (no se documenta beam search nativo en la build).
- Inferencia acelerada en NPU DEEPX DX-M1 con DMA acotado (~24 MiB en `WHISPER_MODE=fast`).
- Integración mediante runtime C++ (`whisper_dx.cpp`, `dx_open_rt.cpp`) y librería `dxrt`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step, visión, audio de salida ni multilingüismo más allá del inglés.

## Casos de uso

- Transcripción local en dispositivos de borde: el modelo ejecuta el encoder en la NPU DX-M1 con 1.920,2 MB de memoria de dispositivo y permite reconocimiento de voz sin GPU en equipos con PCIe 3.0 x4, con latencia de 4,5 s para un clip de 11 s (RTF 0,407).
- Subtitulación de audio corto sin sellos de tiempo: los clips de hasta 30 s se procesan en una ventana y producen texto plano adecuado para archivos de subtítulos simplificados o transcripciones de diario.
- Automatización de reuniones y notas de voz: el pipeline `whisper_dx run pack speech.f32 out` acepta audio convertido con ffmpeg a f32le mono a 16 kHz, encajando en scripts de transcripción de grabaciones cortas.
- Sistemas embebidos de reconocimiento de comandos o dictado: al liberar la GPU y consumir ~24 MiB de DMA en modo rápido, es apto para cajas industriales o mini-PC con módulo DX-M1 M.2.
- Evaluación de cuantización de ASR: investigadores que comparan precisión INT8 en NPU frente a PyTorch FP32 disponen del benchmark WER 2,84% vs 3,06% sobre 100 clips de LibriSpeech test-clean.
- Integración en asistentes de voz offline: el runtime C++ y el tokenizador de Whisper permiten decodificar `out/ids.txt` a texto y encadenar agentes que solo requieren reconocimiento en inglés.
- Benchmarking de infraestructura de borde: el repositorio publica `timing.json` y `BENCHMARKS.md`, útil para validar módulos DX-M1 antes de producción.

## Benchmarks y rendimiento

Hardware: DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X, `dxm1-open 3.2.2`. Clip de LibriSpeech test-clean `6930-75918-0004` de 11,065 s, mediana de 10 ejecuciones.

| Metrica | Valor |
|---|---|
| Tiempo de clip de 11,065 s | 4,504 s (RTF 0,4070) |
| Tiempo de encoder | 2,682 s |
| Memoria de dispositivo | 1.920,2 MB (237 grafos) |
| Tokens del clip de benchmark | igual que en PyTorch FP32 |
| WER en 100 clips de test-clean | 2,84% (PyTorch FP32: 3,06%) |

## Requisitos de hardware

- NPU DEEPX DX-M1 (formato M.2 con PCIe 3.0 x4) obligatoria para el encoder, proyecciones del decoder y vocab head; requiere firmware 2.7.6 y `dxm1-open` 3.2.2.
- Memoria de dispositivo: 1.920,2 MB repartidos en 237 grafos.
- Memoria DMA: ~24 MiB en `WHISPER_MODE=fast` (sujeto a `ulimit -l`).
- CPU host: Linux con compilación C++20 (`g++ -O3 -std=c++20 -march=native -fopenmp`); ejemplo con Ryzen 5 9600X y `OMP_NUM_THREADS=6`.
- No es un formato estándar de GPU; no aplica VRAM de A100/H100/RTX 4090 ni despliegue con vLLM, llama.cpp, Ollama o TGI.
- Requisitos de software: `ffmpeg` para reesampling a 16 kHz mono f32le, `dxm1-open` y `dx-open-runtime`, y `transformers` para el tokenizador Whisper.
- Latencia y throughput: RTF 0,4070 en el clip de benchmark; encoder 2,682 s.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / hardware | Contexto de audio | Idioma | Licencia | WER / rendimiento |
|---|---|---|---|---|---|---|
| whisper-large-v3-DEEPX | ~1.550 M | INT8 DXNN, NPU DX-M1 | 30 s | Ingles | Apache 2.0 | 2,84% WER en 100 clips test-clean; RTF 0,407 |
| openai/whisper-large-v3 | ~1.550 M | PyTorch FP32, GPU/CPU | 30 s | Multilingue (99 idiomas) | Apache 2.0 | 3,06% WER en el mismo conjunto; referencia |
| whisper-small (OpenAI) | ~244 M | FP16/INT8 GGUF, llama.cpp | 30 s | Multilingue | Apache 2.0 | Precision inferior a large-v3; no comparable directamente |

## Limitaciones y advertencias

- Solo inglés: la model card restringe a `en` y sin timestamps; no se declara soporte multilingüe aunque el base model lo tenga.
- Requiere hardware DEEPX DX-M1 y software propietario (`dxm1-open`); no se ejecuta en GPU convencional ni con runtimes estándar.
- Los clips se limitan a 30 s por ventana; audios largos exigen segmentación externa.
- La decodificación greedily y la ausencia de timestamps reducen la calidad frente al pipeline completo de Whisper (beam search, timestamps).
- La cuantización INT8 puede degradar casos límite; el benchmark publicado solo cubre LibriSpeech test-clean en inglés.
- Riesgo de alucinación típico de Whisper en audio ruidoso, silencioso o con música; no se documentan mitigaciones específicas.
- Licencia Apache 2.0 heredada de openai/whisper-large-v3; consultar `LICENSE` y `NOTICE` para atribuciones.
- Proyecto comunitario no afiliado a DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- El repositorio es reciente (creado el 2026-12-15, 0 descargas y 0 likes): escasa validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-large-v3/tree/06f233fe06e710322aca913c1bc4249a0d71fce1
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/whisper-large-v3-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y referencia GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
