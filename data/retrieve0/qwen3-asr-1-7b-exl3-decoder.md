# Retrieve0/Qwen3-ASR-1.7B-EXL3-Decoder

## Resumen

Qwen3-ASR-1.7B-EXL3-Decoder es un conjunto de pesos cuantizados en formato EXL3 del decodificador de texto del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B, desarrollado originalmente por el equipo Qwen. El autor de esta conversion es el usuario Retrieve0, que publica cuatro variantes de cuantizacion (3 y 4 bits por peso, con dos esquemas de calibracion distintos) destinadas a ejecutarse junto a un codificador TensorRT compatible dentro del proyecto Qwen3-ASR-TensorRT.

El modelo base es un sistema ASR de aproximadamente 1.700 millones de parametros que combina un codificador de audio con un decodificador de lenguaje de la familia Qwen3. Esta publicacion no contiene el modelo completo, sino unicamente los pesos del decodificador cuantizados, por lo que no es utilizable de forma autonoma: requiere el codificador TensorRT del mismo autor y el runtime ExLlamaV3 1.6.6 o superior.

La relevancia de esta ficha radica en el objetivo de la conversion: acelerar la inferencia ASR en GPUs NVIDIA manteniendo una tasa de error de palabra (WER) competitiva. Segun los datos del autor, las variantes EXL3 son entre 1,9 y 2,1 veces mas rapidas que una cuantizacion GGUF Q4_K equivalente y entre 4,2 y 4,6 veces mas rapidas que el backend oficial de Transformers, con una penalizacion de WER muy reducida en el conjunto LibriSpeech test-clean.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer del modelo Qwen3-ASR (codificador de audio separado, no incluido); cuantizacion EXL3 |
| Parametros totales | Aproximadamente 1.700 millones (modelo base Qwen3-ASR-1.7B); el decodificador cuantizado ocupa 1,30-1,46 GiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 3 bpw y 4 bpw, con calibracion por defecto de ExLlamaV3 y calibracion especifica con LibriSpeech train-clean-100 |
| Idiomas soportados | No disponibles en la informacion; el modelo base Qwen3-ASR admite multiples idiomas (la CLI muestra `--language Chinese` como ejemplo), pero no se detalla la lista |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` en formato EXL3 (tensores cuantizados mas escalas, normalizacion y tensores auxiliares en coma flotante) |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-1.7B es un sistema ASR compuesto por un codificador de audio y un decodificador de texto basado en la arquitectura Qwen3. Esta publicacion contiene exclusivamente el decodificador, cuantizado con ExLlamaV3 en modo EXL3, que combina tensores de pesos cuantizados con tensores de escala, normalizacion y auxiliares en coma flotante. El codificador de audio se distribuye por separado como TensorRT encoder y se integra con el decodificador a traves del repositorio Qwen3-ASR-TensorRT.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. Respecto a la cuantizacion, el autor distingue dos esquemas de calibracion: las variantes "legacy" usan los datos de calibracion por defecto de ExLlamaV3 (250 filas de 2.048 tokens), mientras que las variantes `train-clean-100` se calibraron con 200 filas empaquetadas de 2.048 tokens construidas a partir de 1.603 peticiones de audio y transcripciones emparejadas del subconjunto LibriSpeech train-clean-100, sin usar muestras de test-clean. El autor aclara explicitamente que la calibracion modifica las estadisticas de cuantizacion y no constituye un ajuste fino.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en combinacion con el codificador TensorRT correspondiente.
- Cuantizacion optimizada para inferencia en GPU NVIDIA con ExLlamaV3, con dos niveles de bitrate (3 y 4 bpw) para ajustar el equilibrio entre precision y velocidad.
- Dos perfiles de calibracion: las variantes legacy, recomendadas para audio general y ASR en chino, y las variantes `train-clean-100`, ajustadas a habla leida en ingles estilo LibriSpeech.
- Soporte multilingue heredado del modelo base Qwen3-ASR (la CLI permite especificar el idioma, por ejemplo `--language Chinese`), aunque la lista completa de idiomas no se detalla en la informacion disponible.
- Integracion con una API HTTP mediante el comando `serve` del runtime Qwen3-ASR-TensorRT.
- Ejecucion en Windows (probado y soportado) y previsiblemente en Linux con paquetes CUDA, TensorRT, PyTorch y ExLlamaV3 compatibles.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion por lotes de audios en ingles: las variantes `train-clean-100` estan calibradas para habla leida y alcanzan un WER de 1,9108 % en LibriSpeech test-clean, lo que las hace adecuadas para procesar corpus de audio de forma masiva con buena fidelidad.
- Servicio de transcripcion de baja latencia: con una latencia mediana de 192-205 ms por utterance en test-clean, el modelo encaja en aplicaciones interactivas como subtitulado en directo o asistentes de voz donde el tiempo de respuesta es critico.
- Despliegue en GPUs de consumo: al ocupar el decodificador cuantizado solo 1,30-1,46 GiB, es viable ejecutarlo en tarjetas con VRAM moderada, siempre que se sume el coste del codificador TensorRT y del runtime.
- Procesamiento de audio general y ASR en chino: para estos escenarios el autor recomienda las variantes legacy de 3 y 4 bpw, que no estan sesgadas hacia el habla leida en ingles.
- Integracion en pipelines de transcripcion con API HTTP: el comando `serve` permite exponer el modelo como servicio y consumirlo desde otras aplicaciones, por ejemplo para generar actas de reuniones o indexar contenido audiovisual.
- Comparacion de estrategias de cuantizacion: las cuatro variantes publicadas permiten evaluar el compromiso entre WER y latencia (3 frente a 4 bpw, calibracion legacy frente a train-clean-100) antes de fijar una configuracion en produccion.
- Aceleracion de cargas ASR existentes: frente al backend oficial de Transformers (863,52 ms de latencia mediana), las variantes EXL3 ofrecen una mejora de 4,2-4,6 veces en velocidad, util para reducir costes de inferencia en servicios ya desplegados.

## Benchmarks y rendimiento

Los datos proceden de la model card y se midieron sobre las 2.620 utterances de LibriSpeech test-clean. Cada variante se ejecuto una sola vez, por lo que los tiempos no son medias de ejecuciones repetidas.

| Configuracion | WER (%) | Latencia mediana (ms) |
|---|---:|---:|
| EXL3 4 bpw calibrado (train-clean-100) | 1,9108 | 205,11 |
| EXL3 4 bpw legacy | 1,9390 | 204,36 |
| EXL3 3 bpw legacy | 2,0256 | 189,06 |
| EXL3 3 bpw calibrado (train-clean-100) | 2,1178 | 192,18 |
| Backend oficial qwen-asr (Transformers) | 1,8863 | 863,52 |
| GGUF Q4_K | No disponible (el autor indica que EXL3 es 1,9-2,1 veces mas rapido) | No disponible |

## Requisitos de hardware

- GPU NVIDIA con CUDA; el autor no especifica un minimo de VRAM, pero el decodificador cuantizado ocupa 1,30 GiB (3 bpw) o 1,46 GiB (4 bpw), a lo que hay que sumar el codificador TensorRT y el runtime.
- Entorno de referencia: ExLlamaV3 1.6.6, PyTorch 2.10.0, CUDA 12.8 y Python 3.10-3.13.
- Windows esta probado y soportado; Linux deberia funcionar con paquetes CUDA, TensorRT, PyTorch y ExLlamaV3 compatibles.
- No se detallan modelos concretos de GPU recomendados (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Opciones de despliegue: runtime Qwen3-ASR-TensorRT con backend `tensorrt-exllama`, tanto en modo transcripcion por linea de comandos como en modo servidor HTTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia mediana observada de 189-205 ms por utterance en test-clean con las variantes EXL3; no se proporcionan datos de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (LibriSpeech test-clean) | Latencia mediana | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Qwen3-ASR-1.7B EXL3 4 bpw (esta ficha) | ~1,7 B (decodificador) | No disponible | 1,9108 % | 205,11 ms | Apache-2.0 | EXL3 safetensors |
| Qwen3-ASR-1.7B backend oficial Transformers | ~1,7 B | No disponible | 1,8863 % | 863,52 ms | Apache-2.0 | Transformers |
| Qwen3-ASR-1.7B GGUF Q4_K | ~1,7 B | No disponible | No disponible | No disponible (1,9-2,1 veces mas lento que EXL3) | Apache-2.0 | GGUF |

No se dispone de datos sobre otros modelos ASR comparables (Whisper, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo el decodificador cuantizado; no es un modelo autonomo y requiere el codificador TensorRT y el runtime Qwen3-ASR-TensorRT.
- Dependencia estricta de ExLlamaV3 1.6.6 y de versiones compatibles de PyTorch y CUDA; cambios de version pueden romper la carga de los pesos.
- Las variantes `train-clean-100` estan ajustadas a habla leida en ingles estilo LibriSpeech; para audio general y ASR en chino el autor recomienda las variantes legacy.
- La calibracion con train-clean-100 no mejoro el compromiso de la variante de 3 bpw (WER de 2,1178 % frente a 2,0256 % del legacy), por lo que la eleccion de variante debe validarse en el dominio de uso.
- Los benchmarks se ejecutaron una sola vez y no son medias de ejecuciones repetidas; la latencia puede variar segun hardware y carga.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto o idioma mas alla de lo indicado.
- La licencia Apache-2.0 permite uso comercial, pero exige mantener la atribucion y licencia del modelo base Qwen3-ASR, ademas de citar Qwen3-ASR, ExLlamaV3 y el proyecto de runtime.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Retrieve0/Qwen3-ASR-1.7B-EXL3-Decoder
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Codificador TensorRT: https://huggingface.co/Retrieve0/Qwen3-ASR-1.7B-TensorRT-Encoder
- Repositorio del runtime: https://github.com/lost0427/Qwen3-ASR-TensorRT
- Variante 3 bpw calibrada: https://huggingface.co/Retrieve0/Qwen3-ASR-1.7B-EXL3-Decoder/tree/main/decoder-exl3-3bpw-train-clean-100
- Variante 4 bpw calibrada: https://huggingface.co/Retrieve0/Qwen3-ASR-1.7B-EXL3-Decoder/tree/main/decoder-exl3-4bpw-train-clean-100
