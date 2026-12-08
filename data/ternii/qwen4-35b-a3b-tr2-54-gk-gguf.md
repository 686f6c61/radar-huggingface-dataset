# Ternii/Qwen4-35B-A3B-TR2.54-GK-GGUF

## Resumen

Qwen4-35B-A3B TR2.54-GK es una cuantización ternaria del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Ternii (Wai Chung) bajo licencia Apache-2.0. Se distribuye en formato GGUF y emplea el esquema propietario TR Quantisation, que representa los pesos con una media de 2,54 trits por peso sobre los 55,1B pesos traducidos, combinando tensores de 2 y 3 trits. El objetivo es reducir el espacio en disco y el ancho de banda de memoria manteniendo una fidelidad alta respecto al modelo original en BF16.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 55.518.065.792 parámetros totales en safetensors, de los cuales una parte corresponde a una tabla de embeddings n-gram de 20,5B pesos que Qwen4 incorpora. El archivo GGUF ocupa 31,10 GB, frente a los 36,01 GB de una cuantización estándar Q4_K_M del mismo modelo. Es relevante ahora porque demuestra que la cuantización ternaria puede acercarse a la calidad de un 4-bit estándar con un tamaño menor, aunque a costa de requerir un runtime parcheado.

La limitación principal es operativa: los tipos de tensor `TQ9_128` y `TQ27_128` no existen en llama.cpp upstream, por lo que LM Studio, Ollama y las compilaciones estándar de llama.cpp no pueden cargar el archivo. Solo funciona con la serie de parches publicada por el autor sobre llama.cpp, con binarios listos para macOS arm64 (Metal) y Linux arm64 (CPU y CUDA para DGX Spark). Es un modelo solo de texto, sin codificador de visión ni cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B), con mezcladores hyper-connection |
| Parametros totales | 55.518.065.792 (incluye tabla de embeddings n-gram de 20,5B) |
| Parametros activos | 3B (según el nombre A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TR Quantisation ternaria: media de 2,54 trits/peso global, 2,27 trits/peso en el subconjunto no-embedding; mezcla de 2 y 3 trits, Q8_0 para hyper-connection mixers, 16/32 bits para routers, norms y tensores pequeños |
| Idiomas soportados | en (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (solo GGUF; no hay checkpoint vLLM ni modelo Ollama) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 55,5B parámetros totales y aproximadamente 3B activos por token, según indica el sufijo A3B. Incluye una tabla de embeddings n-gram de 20,5B pesos que se almacena a 3 trits y se lee fila a fila desde el archivo durante la inferencia, lo que supone unos 14 GB del total del GGUF. Los mezcladores hyper-connection propios de Qwen4 se guardan en Q8_0.

Esta versión no implica reentrenamiento: se construye a partir de los pesos BF16 de Qwen mediante cuantización post-entrenamiento con el esquema TR Quantisation. Los códigos se calibran con GPTQ (sufijo -G) y los escalares por grupo se ajustan a los datos de calibración (sufijo K). Respecto a la versión anterior TR2.53-G, la cabeza de salida está calibrada y más tensores no-expertos usan 3 trits, lo que reduce la divergencia respecto al original. Los datasets citados en la model card son nvidia/OpenCodeInstruct, EleutherAI/hendrycks_math, openai/gsm8k, OpenAssistant/oasst2 y CohereLabs/aya_dataset.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline text-generation.
- Razonamiento matemático: evaluado en GSM8K y MGSM (media de 11 idiomas).
- Generación y corrección de código: evaluado en HumanEval+ y MBPP+.
- Seguimiento de instrucciones: evaluado en IFEval.
- Capacidades multilingües parciales: la model card reporta evaluaciones en MGSM con 11 idiomas y pruebas de fidelidad en telugu y bengalí, aunque el campo language del repo declara solo en.
- No incluye visión ni cabeza MTP.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en DGX Spark con CUDA: el modelo decodifica a 64,3 tokens/s en un único usuario y procesa prompts de 512 y 2.048 tokens a 2.344 y 2.310 tokens/s respectivamente, lo que permite servir asistentes conversacionales en hardware de borde con aceleración GPU.
- Estación de trabajo macOS con Apple Silicon: en un MacBook Pro M5 Max alcanza 100,0 tokens/s de decodificación y 1.802/1.527 tokens/s de prompt, adecuado para prototipado local de agentes de texto sin depender de la nube.
- Evaluación de matemáticas y código en pipelines de investigación: con GSM8K en 91,05 y HumanEval+ en 89,63 sobre DGX Spark, sirve para experimentar con modelos MoE de 3B activos en tareas de razonamiento sin el coste de un BF16 completo.
- Generación de código asistida en entornos con memoria limitada: el archivo de 31,10 GB cabe en configuraciones de 32 GB o más y permite integrar el modelo en flujos de autocompletado o revisión de código vía llama-server.
- Investigación sobre cuantización ternaria: el modelo es un caso de estudio reproducible para comparar KLD, perplejidad y acuerdo de top token frente a Q4_K_M y BF16, con métricas publicadas y harness detallado.
- Procesamiento multilingüe controlado: aunque la ficha declara solo inglés, las pruebas en telugu y bengalí (KLD 0,142) permiten explorar degradación en idiomas no calibrados antes de desplegar en producción.
- Servicio de texto en Linux arm64 sin GPU dedicada: los binarios r12 incluyen CPU para Linux arm64, lo que permite ejecutar el modelo en servidores ARM con suficiente RAM.

## Benchmarks y rendimiento

| Metrica | TR2.54-GK (este) | TR2.53-G | Q4_K_M (ggml-org) |
|---|---|---|---|
| Tamano de archivo | 31,10 GB | 30,94 GB | 36,01 GB |
| KLD medio vs BF16 llama.cpp (menor es mejor) | 0,132 | 0,168 | 0,071 |
| Mismo top token que el original | 85,3 % | 83,4 % | 89,2 % |
| Ratio de perplejidad vs original | x1,033 | x1,071 | x1,015 |
| KLD en telugu/bengali vs transformers BF16 | 0,142 | 0,185 | no medido |
| GSM8K (DGX Spark, CUDA) | 91,05 | 91,89 | 91,13 |
| IFEval (DGX Spark, CUDA) | 80,04 | 79,11 | 78,93 |
| HumanEval+ (DGX Spark, CUDA) | 89,63 | 87,80 | 89,63 |
| MBPP+ (DGX Spark, CUDA) | 77,25 | 75,13 | 76,72 |
| MGSM, media de 11 idiomas | 83,93 | 83,78 | 84,95 |
| Decodificacion monousuario, DGX Spark (tokens/s) | 64,3 | 65,0 | 64,4 |
| Prompt 512 / 2.048 tokens, DGX Spark (tokens/s) | 2.344 / 2.310 | 2.323 / 2.310 | 2.259 / 2.449 |
| Decodificacion / prompt 512 / prompt 2.048, MacBook Pro M5 Max (tokens/s) | 100,0 / 1.802 / 1.527 | 101,1 / 1.787 / 1.539 | no medido en esta sesion |

Las métricas de KLD, top token y perplejidad se obtuvieron con 40 x 2.048 tokens de WikiText-2 frente a una conversión BF16 del original en llama.cpp, en texto inglés fuera del dominio de calibración. Frente a la referencia BF16 de transformers, el KLD es 0,133 para este archivo y 0,169 para TR2.53-G. Las filas de Q4_K_M proceden de la model card de TR2.53-G con el mismo harness.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa 31,10 GB; se necesita al menos esa cantidad de memoria unificada o de sistema para cargarlo completo, más overhead del runtime.
- GPU recomendadas: DGX Spark (CUDA, Linux arm64) es el entorno medido y recomendado por el autor; Apple Silicon con Metal (MacBook Pro M5 Max) también está soportado.
- Cabe en GPU de consumo: no se han publicado mediciones para RTX 4090, RTX 5090 u otras GPU consumer; la model card solo cubre DGX Spark y MacBook Pro M5 Max.
- Opciones de despliegue: exclusivamente llama.cpp parcheado por el autor (serie sobre ggml-org/llama.cpp @ff5a233), con binarios llama.cpp-tr-b11721-r12 para macOS arm64 (Metal) y Linux arm64 (CPU y CUDA). No funciona en LM Studio, Ollama ni compilaciones estándar de llama.cpp. No hay checkpoint vLLM.
- Latencia y throughput: 64,3 tokens/s de decodificación en DGX Spark y 100,0 tokens/s en MacBook Pro M5 Max; procesamiento de prompt de 2.344/2.310 tokens/s (DGX Spark) y 1.802/1.527 tokens/s (MacBook Pro M5 Max) para 512/2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD vs BF16 | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B TR2.54-GK (este) | 55,5B totales / 3B activos | no disponible | 0,132 | 91,05 | Apache-2.0 | GGUF con llama.cpp parcheado |
| Qwen4-35B-A3B TR2.53-G | 55,5B totales / 3B activos | no disponible | 0,168 | 91,89 | Apache-2.0 | GGUF con llama.cpp parcheado; instalador para Mac y modo expert-cache de 16-24 GB |
| Qwen4-35B-A3B Q4_K_M (ggml-org) | 55,5B totales / 3B activos | no disponible | 0,071 | 91,13 | Apache-2.0 | GGUF estándar; compatible con LM Studio, Ollama y llama.cpp upstream |

## Limitaciones y advertencias

- Requiere un runtime parcheado: los tipos `TQ9_128` y `TQ27_128` no existen en llama.cpp upstream, por lo que las compilaciones estándar, LM Studio y Ollama no pueden cargar el archivo.
- Solo se distribuye en GGUF; no hay checkpoint para vLLM ni modelo en Ollama.
- Es un modelo solo de texto: no incluye codificador de visión ni cabeza MTP.
- El campo language del repo declara únicamente inglés; las capacidades multilingües no están garantizadas y la model card solo reporta pruebas de fidelidad en telugu y bengalí, no evaluaciones de calidad en esos idiomas.
- La fidelidad al original es inferior a la de Q4_K_M: KLD 0,132 frente a 0,071, acuerdo de top token 85,3 % frente a 89,2 % y ratio de perplejidad x1,033 frente a x1,015.
- El consumo de memoria y el modo expert-cache de 16-24 GB no se midieron para este archivo; el autor remite a TR2.53-G para Macs por debajo de 32 GB.
- No se han publicado mediciones en GPU consumer (RTX 4090, etc.), por lo que el rendimiento en ese hardware es desconocido.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser una cuantización del modelo base, hereda los del original, que no se detallan en la model card.
- La licencia Apache-2.0 del archivo es la misma que la del modelo base Qwen4-35B-A3B, pero conviene verificar los términos del modelo original antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ternii/Qwen4-35B-A3B-TR2.54-GK-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión anterior TR2.53-G: https://huggingface.co/Ternii/Qwen4-35B-A3B-TR2.53-G-GGUF
- Cuantización Qwen3.8-Flash-Next (180B): https://huggingface.co/Ternii/Qwen3.8-Flash-Next-TR2.31-G-GGUF
- Cuantización Qwen3.6-35B-A3B TR2.27-GK: https://huggingface.co/Ternii/Qwen3.6-35B-A3B-TR2.27-GK-GGUF
- Runtime parcheado (repositorio): https://github.com/ternii-ai/tritq-vllm/tree/main/runtime/llama.cpp
- Binarios llama.cpp-tr-b11721-r12: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r12
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
