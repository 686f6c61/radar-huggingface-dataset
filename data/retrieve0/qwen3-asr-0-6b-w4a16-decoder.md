# Retrieve0/Qwen3-ASR-0.6B-W4A16-Decoder

## Resumen

Qwen3-ASR-0.6B-W4A16-Decoder es una versión cuantizada del decodificador de texto del modelo de reconocimiento automático del habla Qwen3-ASR-0.6B, publicado por el usuario Retrieve0 sobre el modelo base Qwen/Qwen3-ASR-0.6B-hf de Alibaba Qwen. No se trata de un checkpoint autónomo: contiene únicamente los pesos del decodificador de texto en INT4 weight-only (W4A16), pensados para ejecutarse junto a un encoder TensorRT compatible dentro del proyecto Qwen3-ASR-TensorRT. El objetivo es reducir la latencia de decodificación manteniendo la precisión del modelo original en BF16.

La relevancia de esta ficha es práctica: demuestra que una cuantización INT4 con calibración AWQ aplicada solo al decodificador puede acelerar la transcripción en más de diez veces respecto a Transformers BF16 (72,2 ms frente a 787,1 ms de latencia mediana) con un coste de precisión mínimo (2,397% de WER frente a 2,321% en LibriSpeech test-clean). El modelo base tiene 782 millones de parámetros totales y una ventana de contexto gestionada mediante KV cache configurable (hasta 4096 slots, unos 5,2 minutos de audio).

La arquitectura subyacente es la de Qwen3-ASR: un encoder de audio seguido de un decodificador transformer de texto. Este repositorio solo cubre el decodificador y exige el encoder TensorRT publicado por separado. La licencia es Apache 2.0 y el formato de pesos es safetensors en FP16 con escalas plegadas, que el runtime empaqueta a INT4 en tiempo de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (texto) para ASR, integrado con encoder TensorRT; cuantizacion W4A16 con calibracion AWQ |
| Parametros totales | 782.426.112 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | KV cache configurable: 4096 slots por defecto (unos 5,2 minutos de audio); prompt maximo de 512 tokens en build (unos 39 s de audio); encoder limitado a 3600 frames mel (36 s) |
| Tipos de cuantizacion | INT4 weight-only empaquetado (dos valores por byte), escala FP16 por grupo de 32, simetrica sin zero points; variante preempaquetada INT4 disponible por separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (FP16 con escalas plegadas); empaquetado a INT4 en tiempo de carga por el runtime |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-0.6B combina un encoder de audio con un decodificador transformer de texto de 782 millones de parámetros. Este repositorio contiene exclusivamente el decodificador, cuantizado en INT4 weight-only. La cuantización sigue el esquema AWQ: se elige una escala por canal de entrada mediante búsqueda en rejilla sobre el exponente AWQ y después un factor de recorte por grupo que minimiza el error de salida de la capa. Las escalas se pliegan en las normalizaciones y proyecciones adyacentes, de modo que prefill y decode quedan consistentes sin escalado en tiempo de ejecución.

La calibración utilizó 128 utterances de LibriSpeech train-clean-100, sin muestras de test-clean. El decodificador ejecuta el paso de decode con kernels INT4 escritos a mano y el paso de prefill con un motor TensorRT FP16. El autor recomienda no cuantizar el prefill porque degrada la precisión sin ganar velocidad, y mantener la proyección de salida dentro del motor de prefill (quitarla ahorra 296 MB pero empeora 4 ediciones en test-clean sin reducir el tiempo de prefill de 9,4 ms). No se documentan en la información disponible detalles sobre el volumen de tokens de entrenamiento del modelo base ni sobre etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en combinación con el encoder TensorRT correspondiente.
- Decodificación de texto autorregresiva con kernels INT4 optimizados para el paso de decode.
- Gestión de KV cache dinámica con asignación en pasos de 256 slots según la duración del audio.
- Soporte de prompts de hasta 512 tokens en build (unos 39 segundos de audio) y audio de hasta 3600 frames mel en el encoder (36 segundos), ampliable con `qwen3-asr build --max-frames`.
- Integración con los comandos `transcribe`, `benchmark` y `serve` del proyecto Qwen3-ASR-TensorRT.
- No soporta tool calling, agentes, visión, audio adicional ni modo thinking: es un decodificador ASR especializado.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Transcripción en tiempo casi real en hardware de consumo: con 72,2 ms de latencia mediana en una RTX 4060 Laptop, el modelo permite subtitulado o dictado con retardo inferior a 100 ms por utterance en un portátil con GPU.
- Servicio de transcripción de alto rendimiento: el comando `serve` del proyecto permite desplegar un endpoint con backend `tensorrt-w4a16`, adecuado para procesar lotes de audio corto con throughput muy superior al de Transformers BF16.
- Procesamiento por lotes de corpus de audio: la reducción de 787,1 ms a 72,2 ms por utterance abarata el coste de transcribir grandes volúmenes de grabaciones en un solo equipo.
- Integración en pipelines de accesibilidad: generación de subtítulos para vídeos o reuniones con audio de hasta 36 segundos por segmento, ampliable ajustando `--max-frames`.
- Evaluación comparativa de backends de cuantización: el repositorio publica métricas de WER y latencia frente a EXL3 y GGUF, lo que lo hace útil como referencia para decidir el backend de un sistema ASR.
- Despliegue en entornos Windows: el autor confirma soporte probado en Windows, lo que facilita su uso en estaciones de trabajo no Linux con GPU NVIDIA.
- Prototipado de asistentes de voz: la baja latencia de decode permite encadenar transcripción y respuesta en un bucle conversacional sin que la ASR domine la latencia total.

## Benchmarks y rendimiento

Datos publicados por el autor sobre las 2.620 utterances de LibriSpeech test-clean, decodificación greedy, en una RTX 4060 Laptop:

| Backend | WER de corpus | Latencia mediana |
|---|---:|---:|
| Transformers BF16 oficial (`qwen-asr`) | 2,321% | 787,1 ms |
| EXL3 4 bpw, calibrado con train-clean-100 | 2,362% | 99,8 ms |
| EXL3 4 bpw, legacy | 2,383% | 99,5 ms |
| W4A16 AWQ, group 32 (este modelo) | 2,397% | 72,2 ms |
| GGUF INT4 + Q4_K | 2,982% | 299,2 ms |

El decodificador es 1,38 veces más rápido que ambos decodificadores EXL3 4 bpw. Su WER queda 0,014 puntos por encima del legacy y 0,035 por encima del calibrado; según el autor, una diferencia de 20 ediciones en este corpus equivale a unos 0,02 puntos, por lo que los tres se sitúan en el mismo nivel. Tiempo de prefill: 9,4 ms.

## Requisitos de hardware

- GPU NVIDIA con CUDA y TensorRT 11.4; el autor ha probado Windows y espera compatibilidad en Linux con paquetes CUDA, TensorRT y PyTorch adecuados.
- VRAM estimada: el repo pesa 1,6 GB; el checkpoint FP16 ocupa 1,47 GB y la variante preempaquetada INT4 0,61 GB. El motor de prefill FP16 ocupa 1,14 GB (0,85 GB sin la proyección de salida). La KV cache va de 84 MB (768 slots) a 448 MB (4096 slots).
- Cabe holgadamente en GPUs de consumo: el autor reporta ejecución en una RTX 4060 Laptop. También es apta para RTX 4090, A100 o H100, aunque el cuello de botella en esas GPUs será distinto.
- Opciones de despliegue: exclusivamente el runtime del proyecto Qwen3-ASR-TensorRT (comandos `transcribe`, `benchmark`, `serve`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers` como modelo cuantizado; cargarlo con `transformers` reproduce el modelo base.
- Latencia: 72,2 ms de mediana por utterance en test-clean con RTX 4060 Laptop; prefill de 9,4 ms. Throughput no publicado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER test-clean | Latencia mediana | Licencia | Runtime |
|---|---|---:|---:|---:|---|---|
| W4A16 AWQ group 32 (este) | 782 M | KV cache hasta 4096 slots | 2,397% | 72,2 ms | Apache 2.0 | TensorRT propio |
| EXL3 4 bpw calibrado | 782 M | No disponible | 2,362% | 99,8 ms | Apache 2.0 | ExLlamaV3 |
| GGUF INT4 + Q4_K | 782 M | No disponible | 2,982% | 299,2 ms | Apache 2.0 | llama.cpp |
| Transformers BF16 oficial | 782 M | No disponible | 2,321% | 787,1 ms | Apache 2.0 | Transformers |

Los cuatro son variantes del mismo modelo base Qwen3-ASR-0.6B; la comparativa mide el efecto del backend de cuantización, no diferencias entre arquitecturas.

## Limitaciones y advertencias

- No es un checkpoint autónomo: requiere el encoder TensorRT de Retrieve0 y el repositorio Qwen3-ASR-TensorRT. Sin ellos no produce transcripciones.
- No es compatible con AutoAWQ, GPTQ ni ExLlamaV3; `transformers` y vLLM no pueden cargarlo como modelo cuantizado.
- El prompt máximo por defecto es de 512 tokens (unos 39 segundos de audio) y el encoder admite hasta 3600 frames mel (36 segundos); audios más largos requieren recompilar con límites mayores o segmentar.
- La KV cache por defecto (4096 slots) cubre unos 5,2 minutos de audio; superar ese límite exige ajustar `--max-cache`.
- La calibración usó solo 128 utterances de LibriSpeech train-clean-100, en inglés y dominio de lectura; el comportamiento en otros idiomas, acentos o audio ruidoso no está documentado.
- Riesgo de alucinación y de errores en nombres propios, cifras y términos técnicos inherente a los modelos ASR; no se han publicado evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-ASR-0.6B-hf.
- El proyecto está asociado a un autor individual (Retrieve0) con 0 descargas y 0 likes en el momento de la consulta; la madurez y el mantenimiento del runtime no están garantizados.
- La cuantización del prefill está desaconsejada por el propio autor por pérdida de precisión sin ganancia de velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Retrieve0/Qwen3-ASR-0.6B-W4A16-Decoder
- Variante preempaquetada INT4: https://huggingface.co/Retrieve0/Qwen3-ASR-0.6B-W4A16-Decoder-INT4
- Encoder TensorRT compatible: https://huggingface.co/Retrieve0/Qwen3-ASR-0.6B-TensorRT-Encoder
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Repositorio del runtime: https://github.com/lost0427/Qwen3-ASR-TensorRT
