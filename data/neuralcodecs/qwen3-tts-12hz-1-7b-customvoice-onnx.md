# NeuralCodecs/Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX es la exportación a ONNX Runtime del modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B-CustomVoice, desarrollado originalmente por el equipo Qwen de Alibaba y empaquetado para inferencia multiplataforma por NeuralCodecs. El modelo convierte texto en audio a 24 kHz con voces predefinidas y está pensado para integrarse en aplicaciones que necesitan TTS local sin depender de frameworks de Python, como servicios .NET, aplicaciones de escritorio o pipelines embebidos.

La exportación incluye tres variantes: `cuda_fp16` para GPU (pesos fp16 con flujos residuales en fp32), `cpu_fp32` para CPU con precisión completa y `cpu_int8` con pesos `MatMulNBits` de 8 bits en el talker. El repositorio ocupa 13,6 GB e incluye grafos separados para el talker, el code predictor y los embeddings de texto, código y residual, además de un codec neuronal alojado en un repositorio independiente.

Es relevante porque ofrece una ruta de despliegue ONNX Runtime verificada numéricamente frente a PyTorch (coseno de logits de 1,00000 en `cuda_fp16` y `cpu_fp32`) con licencia Apache 2.0, lo que facilita su uso comercial y su integración en entornos donde PyTorch no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con GroupQueryAttention (talker) más code predictor autorregresivo y códec neuronal; exportación ONNX Runtime |
| Parametros totales | 1,7B (según nomenclatura del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Limitada por `max_position_embeddings` del `talker_config` (valor concreto no disponible); `max_batch` de exportación igual a 64 |
| Tipos de cuantizacion | fp16 (CUDA), fp32 (CPU), int8 con `MatMulNBits` (CPU) |
| Idiomas soportados | Chino, inglés, alemán, italiano, portugués, español, japonés, coreano, francés, ruso, dialecto de Pekín y dialecto de Sichuan |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `talker.onnx`, `code_predictor.onnx`, `text_embed.onnx`, `codec_embed.onnx`, `residual_embed.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de TTS en dos etapas: un talker transformer autorregresivo que predice el primer código de cada frame de audio y un code predictor que genera los 15 códigos residuales restantes, alimentando después un códec neuronal que reconstruye la forma de onda a 24 kHz. El talker usa GroupQueryAttention con 8 cabezas KV de dimensión 128 y caché KV con capacidad máxima fijada por `max_position_embeddings`. La exportación separa prefill y decode en un único grafo, permitiendo reutilizar buffers de caché y, en CUDA, capturar grafos para acelerar los pasos de decodificación.

El code predictor incorpora muestreo configurable por fila (temperatura, top-k, top-p y números aleatorios pregenerados), lo que permite generar varias locuciones en paralelo con ajustes independientes. La verificación incluida compara la salida ONNX con generación greedy en PyTorch fp32: el primer código del talker coincide al 100 % en las tres variantes, los logits del talker alcanzan coseno 1,00000 en `cuda_fp16` y `cpu_fp32` y 0,99978 en `cpu_int8`, y los códigos del predictor coinciden entre el 96,11 % y el 100 % según variante y modo de muestreo. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz a partir de texto con nueve voces integradas: `serena`, `vivian`, `uncle_fu`, `ryan`, `aiden`, `ono_anna`, `sohee`, `eric` y `dylan`.
- Generación de audio mono float32 a 24 kHz.
- Soporte multilingüe en doce variantes lingüísticas, incluidos dos dialectos chinos.
- Inferencia por lotes con hasta 64 filas (`max_batch` de la exportación) y prompts de distinta longitud mediante prefill individual por fila.
- Muestreo configurable por fila en el code predictor: temperatura, top-k, top-p y control explícito de números aleatorios para reproducibilidad.
- Ejecución en CUDA (fp16) y CPU (fp32 e int8), con posibilidad de reutilizar grafos CUDA capturados en los pasos de decode.
- Integración desde C# mediante la librería NeuralCodecs 0.5.0 sobre ONNX Runtime 1.32.0.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Locución de artículos y contenidos editoriales: el modelo genera audio a 24 kHz con voces predefinidas, adecuado para convertir boletines o entradas de blog en versiones podcast sin servicios externos.
- Asistentes de voz en aplicaciones .NET: la librería NeuralCodecs permite cargar la variante `cuda_fp16` o `cpu_int8` desde C# y generar respuestas habladas dentro de una aplicación de escritorio o servicio ASP.NET.
- Sistemas de anuncios y avisos en tiempo real: la variante `cpu_int8` mantiene fidelidad de códigos del 100 % frente a PyTorch en las pruebas publicadas, lo que la hace apta para entornos sin GPU que necesitan latencia contenida.
- Doblaje y localización de contenidos: con soporte para español, inglés, francés, alemán, italiano, portugués, ruso, japonés, coreano y chino, se puede reutilizar la misma infraestructura para distintas audiencias.
- Generación por lotes de audiolibros o material formativo: el soporte de `max_batch` de 64 y prompts de distinta longitud permite procesar varios fragmentos en una sola pasada.
- Pruebas de accesibilidad y prototipado: al ser ONNX Runtime con licencia Apache 2.0, se puede desplegar en CI/CD para validar interfaces de voz sin licencias adicionales.
- Integración en dispositivos con CPU únicamente: la variante `cpu_fp32` reproduce exactamente la generación greedy de PyTorch (100 % de coincidencia), útil cuando la fidelidad es prioritaria sobre el rendimiento.

## Benchmarks y rendimiento

La model card incluye una verificación numérica frente a generación greedy en PyTorch fp32 (teacher forcing sobre prompts no usados en calibración):

| Variante | Primer código del talker | Coseno de logits del talker | Códigos greedy del predictor | Códigos muestreados del predictor |
|---|---|---|---|---|
| `cuda_fp16` | 100 % | 1,00000 | 96,82 % | 96,11 % |
| `cpu_fp32` | 100 % | 1,00000 | 100 % | 100 % |
| `cpu_int8` | 100 % | 0,99978 | 100 % | 100 % |

Los grafos de embeddings coinciden con PyTorch con coseno 1,000000. El habla generada por las tres variantes transcribe con una tasa de error de palabra inferior al 15 %. En `cpu_int8`, el primer código del talker difiere cuando los dos logits más altos están próximos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 13,6 GB y la variante `cuda_fp16` requiere cargar pesos fp16 más caché KV fp16, por lo que se recomienda una GPU con al menos 8-12 GB de VRAM para inferencia cómoda (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas; `cuda_fp16` requiere CUDA 13 y cuDNN 9, lo que encaja con GPUs NVIDIA modernas (A100, H100, RTX 40xx y posteriores).
- CPU: las variantes `cpu_fp32` y `cpu_int8` están pensadas para ejecución sin GPU; `cpu_int8` reduce el peso del talker a 8 bits.
- Despliegue: ONNX Runtime 1.32.0; librería NeuralCodecs 0.5.0 para C#. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona que los pasos de decode pueden reutilizar grafos CUDA capturados cuando los buffers son fijos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX | 1,7B | No disponible (limitado por `max_position_embeddings`) | 12 variantes | Apache 2.0 | ONNX |
| Qwen3-TTS-12Hz-1.7B-CustomVoice (original) | 1,7B | No disponible | 12 variantes | Apache 2.0 | PyTorch |
| Alternativas TTS de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar la exportación ONNX con su modelo base en PyTorch; no se han proporcionado datos de otros modelos TTS comparables en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo admite las nueve voces integradas; no se documenta clonación de voz en esta variante CustomVoice.
- El primer código del talker en `cpu_int8` puede diferir del resultado de PyTorch cuando los dos logits más altos están próximos, lo que puede introducir variaciones audibles en casos límite.
- La tasa de error de palabra del habla generada se sitúa por debajo del 15 % en las pruebas del autor, lo que implica que no es una transcripción perfecta y puede requerir revisión en aplicaciones críticas.
- La caché KV está limitada por `max_position_embeddings` del talker; prompts muy largos pueden truncarse o requerir gestión manual de buffers.
- La variante `cuda_fp16` exige CUDA 13 y cuDNN 9, lo que restringe su uso a entornos con esas versiones.
- No se documentan sesgos lingüísticos o culturales específicos; al ser un modelo multilingüe entrenado por Qwen, es razonable esperar un rendimiento desigual entre idiomas, aunque no se aportan métricas por idioma.
- Riesgo de alucinación acústica o prosodia incorrecta en textos ambiguos, siglas o dominios muy especializados; no se han publicado evaluaciones específicas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen y del códec asociado antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeuralCodecs/Qwen3-TTS-12Hz-1.7B-CustomVoice-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Códec ONNX: https://huggingface.co/NeuralCodecs/Qwen3-TTS-12Hz-Codec-ONNX
- Repositorio NeuralCodecs (C#): https://github.com/DillionLowry/NeuralCodecs
