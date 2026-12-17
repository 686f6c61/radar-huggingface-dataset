# YTan2000/Qwen4.0-35B-A3B-TQ

## Resumen

Qwen4.0-35B-A3B-TQ es una cuantización comunitaria del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario YTan2000 en Hugging Face. Se distribuye en formato GGUF con tipos de tensor propietarios (TQT y FNT-512) diseñados para el motor de inferencia tqLLM, e incorpora de forma embebida la capa MTP (Multi-Token Prediction) del modelo original para decodificación especulativa.

El modelo base es un MoE híbrido de arquitectura Gated DeltaNet más atención completa, con 40 capas, 256 expertos (8 activos más un experto compartido) y una ventana de contexto nativa de 262.144 tokens. La cuantización reduce el peso a 27,19 GB (TQ_XS, ~3,1 bpw) o 31,36 GB (TQT, 4,125 bpw), lo que permite ejecutarlo en GPUs de 16-24 GB con offload parcial de PLE al host.

Su relevancia radica en que demuestra que un MoE de 35B con contexto de 256K puede ejecutarse en hardware de consumo (RTX 3090, V100 16 GB, Apple Silicon) usando decodificación especulativa con el cabezal MTP nativo, con velocidades de decodificación de 100-160 tok/s en tareas de código según las cifras del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido Gated DeltaNet + atención completa (Qwen4, 40 capas) |
| Parametros totales | 35B (según nombre del modelo; el recuento de parámetros no está verificado) |
| Parametros activos | 3B (8 expertos activos + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | TQT (4,125 bpw, type 306) y FNT-512 / TQ_XS (~3,1 bpw); MTP en IQ4 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (standalone, con capa MTP embebida en `blk.40.*`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas Gated DeltaNet (atención lineal) con capas de atención completa, organizadas en 40 capas. Es un MoE con 256 expertos por capa, de los que se activan 8 más un experto compartido, lo que resulta en aproximadamente 3B parámetros activos sobre 35B totales. Incluye una capa de Multi-Token Prediction (`nextn_predict_layers=1`, bloque `blk.40.*`) que actúa como drafter nativo para decodificación especulativa.

La cuantización TQ es obra de YTan2000 e introduce tipos de tensor propietarios: TQT (type 306, 4,125 bpw) y FNT-512 (~3,1 bpw). Según la model card, TQT tiene una KLD de 0,0580 frente a BF16 y TQ_XS de 0,1074. El cabezal MTP se actualizó el 7 de diciembre de 2026 a la versión 1207 de Qwen (commit `e45bb952`), lo que mejora la velocidad de decodificación en código entre un 24 % y un 27 % en GB10 y un 25 % en RTX 5060 Ti, sin alterar la salida greedy. Los pesos principales no cambian entre revisiones. El vocabulario del drafter está podado de 248.320 a 40.960 tokens.

## Capacidades

- Generación de texto conversacional en inglés con modo thinking (según referencias de la model card a "thinking off").
- Razonamiento y generación de código, con mejoras de velocidad específicas en decodificación de código gracias al MTP actualizado.
- Decodificación especulativa nativa mediante el cabezal MTP embebido, con vocabulario de draft de 40.960 tokens.
- Contexto largo verificado hasta 256K tokens mediante atención dispersa cuantizada (`--qsa-from 4096`) en GPUs de 24 GB.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible; el pipeline es text-generation.
- Capacidades multilingües: limitadas a inglés según el campo `language: en`.

## Casos de uso

- Asistente de código en local: el modelo puede generar código en un flujo de decodificación especulativa con el MTP embebido, alcanzando 135-161 tok/s en respuestas de 512-2.048 tokens en GB10 y RTX 5060 Ti, lo que permite integrarlo en editores y pipelines de CI/CD sin depender de APIs externas.
- Procesamiento de documentos largos: con 262.144 tokens de contexto nativo y atención dispersa activada a partir de 4.096 tokens (`--qsa-from 4096`), puede analizar repositorios completos, contratos extensos o libros técnicos en una sola pasada en una RTX 3090 de 24 GB.
- Atención al cliente multi-turno: la ventana de 256K permite mantener historiales de conversación muy largos con contexto de producto y políticas, y el MoE de 3B activos mantiene la latencia baja en hardware de consumo.
- Investigación en cuantización: el repositorio sirve como referencia para estudiar el impacto de TQT y FNT-512 frente a BF16 (KLD 0,0580 y 0,1074 respectivamente) y para reproducir experimentos de decodificación especulativa con MTP.
- Despliegue en Apple Silicon y estaciones de trabajo con GB10: la model card reporta velocidades de 85-135 tok/s en GB10 con TQT, lo que hace viable ejecutar el modelo en portátiles Mac o mini-PCs con memoria unificada.
- Evaluación de motores de inferencia alternativos: útil para comparar tqLLM (v3.0.0/v3.2.0) frente a llama.cpp, Ollama o LM Studio en términos de velocidad y paridad de salida (`--exact on`).
- Prototipado de agentes con contexto largo: aunque el soporte de tool calling no está documentado, el contexto de 256K y la velocidad de decodificación lo hacen adecuado para experimentar con cadenas de razonamiento extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta métricas de fidelidad de cuantización y velocidad de decodificación:

| Métrica | TQ_XS | TQT |
|---|---|---|
| Tamaño | 27,19 GB (25,32 GiB) | 31,36 GB (29,21 GiB) |
| Bits por peso | ~3,1 bpw | 4,125 bpw |
| KLD vs BF16 | 0,1074 | 0,0580 |
| Decodificación en GB10 (código, 2.048 tokens) | no disponible | 106,6 → 135,5 tok/s (MTP antiguo → 1207) |
| Decodificación en GB10 (prosa, 2.048 tokens) | no disponible | 85,3 → 88,8 tok/s |
| Decodificación en RTX 5060 Ti 16 GB (código, 512 tokens) | no disponible | 129,3 → 161,0 tok/s |
| Decodificación en RTX 5060 Ti 16 GB (prosa, 512 tokens) | no disponible | 121,2 → 126,5 tok/s |

Mejoras de velocidad del motor tqLLM v3.0.0 frente a versiones previas: hasta 2,97x en V100, 2,36x en RTX 3090 y 1,40x en RTX 5060 Ti.

## Requisitos de hardware

- VRAM estimada para inferencia: 25,32 GiB (TQ_XS) y 29,21 GiB (TQT) en pesos; con offload parcial de PLE al host caben en GPUs de 16-24 GB.
- GPU recomendadas: RTX 3090 (24 GB), V100 (16 GB), RTX 5060 Ti (16 GB), GB10, Apple Silicon con memoria unificada.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB y RTX 5060 Ti de 16 GB (con offload parcial de PLE en este último caso).
- Opciones de despliegue: exclusivamente tqLLM 2.0.0+ (v3.0.0 o v3.2.0 recomendadas). Los tipos de tensor TQT (type 306) y FNT-512 no son compatibles con llama.cpp estándar, Ollama ni LM Studio. Instalación vía script (`curl -fsSL https://tqllm.com/install.sh | bash`), Docker (`ytan2000/tqllm:latest` o `ghcr.io/turbo-tan/tqllm:latest`) o compilando `tqserve` desde el repositorio.
- Latencia y throughput estimados: 106-135 tok/s en código y 85-89 tok/s en prosa en GB10 con TQT; 129-161 tok/s en código y 121-126 tok/s en prosa en RTX 5060 Ti 16 GB con TQT. Prefill y decode dentro del 2 % entre tqLLM 3.0.0 y 3.2.0.
- Para contexto largo en 24 GB: usar `--qsa-from 4096` para activar atención dispersa cuantizada en capas de atención completa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Rendimiento |
|---|---|---|---|---|---|
| Qwen4.0-35B-A3B-TQ (este) | 35B totales / 3B activos | 262.144 | Apache 2.0 | GGUF + tqLLM | KLD 0,0580 (TQT); 106-161 tok/s en código |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | 262.144 | Apache 2.0 | safetensors (BF16) | Referencia de calidad; requiere hardware de mayor VRAM |
| Unsloth UD-IQ4_XS (mencionado en la card) | 35B totales / 3B activos | 262.144 | Apache 2.0 | GGUF estándar | Compatible con llama.cpp; velocidad no reportada en la información |
| NVFP4 (mencionado en la card) | 35B totales / 3B activos | 262.144 | Apache 2.0 | NVFP4 | Compatible con GPUs NVIDIA Blackwell; velocidad no reportada |

Según el autor, Qwen4-35B-A3B supera a Qwen3.8-27B denso y alcanza a Qwen3.8-Flash-Next con un tercio del tamaño y 1M de contexto (dato de una fuente externa, no verificado en la model card).

## Limitaciones y advertencias

- Los archivos requieren tqLLM 2.0.0+ y no cargan en llama.cpp estándar, Ollama ni LM Studio debido a los tipos de tensor propietarios TQT (type 306) y FNT-512.
- El modelo solo soporta inglés según el campo `language: en`; no se documenta soporte multilingüe.
- La cuantización introduce pérdida de fidelidad: KLD de 0,0580 (TQT) y 0,1074 (TQ_XS) frente a BF16, lo que puede degradar tareas sensibles a la precisión numérica.
- El recuento de parámetros no está verificado por Hugging Face; el tamaño de pesos y la VRAM no deben inferirse del recuento.
- El cabezal MTP se actualizó el 7 de diciembre de 2026; los archivos descargados antes de esa fecha requieren sustituir `Qwen4-35B-A3B-MTP1207-IQ4.gguf` (0,51 GB) para obtener las mejoras de velocidad.
- El contexto largo en 24 GB requiere activar `--qsa-from 4096`, que cambia las capas de atención completa a atención dispersa cuantizada; el impacto en calidad de este modo no está cuantificado en la información disponible.
- El soporte de tool calling, function calling y uso como agente no está documentado en la información proporcionada.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base y el motor tqLLM tienen sus propias condiciones que deben revisarse.
- La cuantización TQ_XS con offload parcial de PLE en GPUs de 16-24 GB puede introducir latencia adicional por transferencias host-GPU no cuantificadas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/YTan2000/Qwen4.0-35B-A3B-TQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor tqLLM: https://tqllm.com
- Repositorio tqLLM: https://github.com/turbo-tan/tqllm
- Release tqLLM v3.0.0: https://github.com/turbo-tan/tqllm/releases/tag/v3.0.0
- Release tqLLM v3.2.0: https://github.com/turbo-tan/tqllm/releases/tag/v3.2.0
- Documentación de modelos y formatos tqLLM: https://tqllm.com (sección Models and formats)
- Perfil del autor: https://huggingface.co/YTan2000
