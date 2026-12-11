# Ternii/Qwen4-35B-A3B-TR2.54-GK-GGUF

## Resumen

Qwen4-35B-A3B-TR2.54-GK es una cuantización ternaria extrema del modelo Qwen4-35B-A3B de Alibaba (equipo Qwen), publicada por el desarrollador independiente Ternii (Wai Chung) bajo licencia Apache-2.0. El modelo base es un transformer de tipo MoE (mixture of experts) con 55.518.065.792 parámetros totales, de los cuales se activan aproximadamente 3.000 millones por token (la designación "A3B" indica 3B activos). La cuantización reduce el peso en disco a 31,1 GB y emplea una media de 2,54 trits por peso, lo que permite ejecutar un modelo de 55B parámetros en hardware de consumo como un MacBook Air de 16 GB mediante caché de expertos.

La innovación principal es el formato TR Quantisation (trits ternarios, valores -1, 0, +1 por peso), con escalas por grupo calibradas mediante GPTQ (sufijo -G) y ajustadas a datos de calibración (sufijo K). El resultado es una fidelidad superior a la versión anterior TR2.53-G: la divergencia KL media frente a la referencia BF16 baja de 0,168 a 0,132, y el modelo coincide con el token top del original el 85,3 % de las veces. Es relevante ahora porque demuestra que es viable comprimir modelos MoE de gran tamaño a ~2,3 bits por peso manteniendo métricas de razonamiento y código cercanas al original, aunque requiere un fork parcheado de llama.cpp.

La contrapartida es la incompatibilidad con el ecosistema estándar: los tipos de tensor TQ9_128 y TQ27_128 no existen en llama.cpp upstream, por lo que LM Studio, Ollama y las compilaciones estándar no pueden cargar el modelo. Solo funciona con los binarios publicados por el autor (llama.cpp-tr-b11721-r12) para macOS arm64 (Metal) y Linux arm64 (CPU y CUDA).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con hyper-connection mixers y tabla de embeddings n-gram |
| Parámetros totales | 55.518.065.792 (55,1B pesos cuantizados; 34,7B excluyendo la tabla n-gram de 20,5B) |
| Parámetros activos | ~3B (designación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Ternaria TR Quantisation: media de 2,54 trits por peso (2,27 trits en el cuerpo no-embedding); tensores TQ9_128 / TQ27_128; hyper-connections en Q8_0; routers y norms en 16/32 bits |
| Idiomas soportados | en (inglés declarado); evaluación multilingüe MGSM en 11 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (exclusivamente; sin checkpoint vLLM ni modelo Ollama) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora dos componentes distintivos de la familia Qwen4: los hyper-connection mixers (almacenados aquí en Q8_0) y una tabla de embeddings n-gram de 20,5B pesos que se almacena a 3 trits y se lee fila a fila directamente desde el fichero durante la inferencia (unos 14 GB del fichero corresponden a esta tabla). El resto del modelo —expertos, atención, embedding y cabeza de salida— promedia 2,27 trits por peso, el mismo presupuesto que la cuantización Qwen3.6-35B-A3B TR2.27-GK del mismo autor.

No hay reentrenamiento: la cuantización se construye a partir de los pesos BF16 de Qwen (revisión 849378c8) y no deriva de ningún checkpoint de NVIDIA. Las escalas por grupo se calibran con GPTQ y se ajustan a datos de calibración; la cabeza de salida está calibrada y más tensores no-expertos usan 3 trits respecto a TR2.53-G. Los datasets de calibración declarados son nvidia/OpenCodeInstruct, EleutherAI/hendrycks_math, openai/gsm8k, OpenAssistant/oasst2 y CohereLabs/aya_dataset. El runtime es una serie de parches sobre ggml-org/llama.cpp en el commit ff5a233, publicada en el repositorio tritq-vllm del autor. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento de propósito general (pipeline text-generation, tag conversational).
- Razonamiento matemático: evaluado en GSM8K (91,05) y MGSM en 11 idiomas (83,93 de media).
- Generación y evaluación de código: HumanEval+ (89,63) y MBPP+ (77,25), con calibración sobre OpenCodeInstruct.
- Seguimiento de instrucciones: IFEval (80,04).
- Capacidades multilingües parciales: MGSM en 11 idiomas y evaluación de KLD en telugu y bengalí (0,142), aunque la model card solo declara inglés.
- Modelo exclusivamente de texto: sin codificador de visión y sin cabeza MTP (multi-token prediction).
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.
- No se documenta modo thinking ni etiquetas think en la información disponible.

## Casos de uso

- Despliegue en estación de trabajo DGX Spark: con los binarios CUDA del autor se obtienen 64,3 tokens/s de decodificación en un solo usuario y 2.344 tokens/s de prefill a 512 tokens, suficiente para asistentes interactivos de código o documentación en local.
- Inferencia en portátil de gama alta: en un MacBook Pro M5 Max (Metal) alcanza 100,0 tokens/s de decodificación y 1.802 tokens/s de prefill a 512 tokens, lo que permite usar el modelo como asistente de escritura o revisión de código sin conexión a la nube.
- Ejecución en MacBook Air de 16 GB: mediante caché de expertos y memoria cableada de hasta 12,7 GB, decodifica a 33,8 tokens/s (36,3 con drafting n-gram) y procesa prompts de 512 tokens a 439 tokens/s; adecuado para prototipado y pruebas de concepto en hardware de consumo.
- Evaluación de técnicas de cuantización extrema: sirve como referencia reproducible para investigadores que comparan formatos ternarios (TR2.54-GK frente a TR2.53-G y Q4_K_M) con métricas de KLD, perplejidad y coincidencia de token top.
- Razonamiento matemático multilingüe en local: con MGSM de 83,93 de media en 11 idiomas, puede emplearse para resolver problemas aritméticos y de word problems en entornos sin conectividad.
- Generación de código asistida en pipelines internos: HumanEval+ de 89,63 y MBPP+ de 77,25 permiten integrarlo en herramientas de autocompletado o generación de tests siempre que el pipeline acepte el runtime parcheado de llama.cpp.
- Investigación sobre eficiencia de memoria: la tabla n-gram leída desde disco y la caché de expertos ofrecen un caso de estudio práctico sobre cómo gestionar modelos MoE de 55B en 16 GB de RAM.

## Benchmarks y rendimiento

| Métrica | TR2.54-GK (este) | TR2.53-G | Q4_K_M (ggml-org) |
|---|---|---|---|
| Tamaño de fichero | 31,10 GB | 30,94 GB | 36,01 GB |
| KLD media vs BF16 (menor mejor) | 0,132 | 0,168 | 0,071 |
| Coincidencia token top | 85,3 % | 83,4 % | 89,2 % |
| Ratio de perplejidad vs original | ×1,033 | ×1,071 | ×1,015 |
| KLD telugu/bengalí | 0,142 | 0,185 | no medido |
| GSM8K | 91,05 | 91,89 | 91,13 |
| IFEval | 80,04 | 79,11 | 78,93 |
| HumanEval+ | 89,63 | 87,80 | 89,63 |
| MBPP+ | 77,25 | 75,13 | 76,72 |
| MGSM (media 11 idiomas) | 83,93 | 83,78 | 84,95 |
| Decodificación DGX Spark (tok/s) | 64,3 | 65,0 | 64,4 |
| Prefill 512 / 2.048 tok DGX Spark (tok/s) | 2.344 / 2.310 | 2.323 / 2.310 | 2.259 / 2.449 |
| Decodificación / prefill 512 / prefill 2.048 M5 Max (tok/s) | 100,0 / 1.802 / 1.527 | 101,1 / 1.787 / 1.539 | no medido |
| MacBook Air M5 16 GB: decodificación / con drafting / prefill 512 (tok/s) | 33,8 / 36,3 / 439 | 34,2 / 36,6 / 470 | no cabe |

Las métricas de KLD, token top y perplejidad se calculan sobre 40 secuencias de 2.048 tokens de WikiText-2 frente a una conversión BF16 propia del original en llama.cpp; frente a la referencia BF16 de transformers los valores son 0,133 frente a 0,169. La fila de telugu/bengalí usa 64 secuencias de 1.023 tokens no incluidas en la calibración. Los datos de Q4_K_M provienen de la model card de TR2.53-G con el mismo harness.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero GGUF ocupa 31,10 GB; en un MacBook Air de 16 GB se ejecuta con caché de expertos y hasta 12,7 GB de memoria cableada.
- GPU recomendadas: DGX Spark (CUDA, Linux arm64) con decodificación de 64,3 tok/s; Apple Silicon (Metal) con M5 Max a 100,0 tok/s.
- Cabe en GPU de consumo: sí, en MacBook Air M5 de 16 GB (33,8 tok/s de decodificación); no se documenta soporte para RTX 4090 u otras GPU consumer x86.
- Opciones de despliegue: exclusivamente llama.cpp parcheado (binarios llama.cpp-tr-b11721-r12 para macOS arm64 Metal y Linux arm64 CPU/CUDA). No funciona en LM Studio, Ollama ni llama.cpp estándar. No hay checkpoint para vLLM.
- Latencia y throughput: prefill de 2.344 tok/s (512 tokens) y 2.310 tok/s (2.048 tokens) en DGX Spark; 1.802 y 1.527 tok/s respectivamente en M5 Max; 439 tok/s de prefill a 512 tokens en MacBook Air M5 de 16 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Tamaño | KLD vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B TR2.54-GK (este) | 55,5B (MoE, ~3B activos) | GGUF ternario TR | 31,10 GB | 0,132 | Apache-2.0 | llama.cpp parcheado |
| Qwen4-35B-A3B TR2.53-G | 55,5B (MoE, ~3B activos) | GGUF ternario TR | 30,94 GB | 0,168 | Apache-2.0 | llama.cpp parcheado |
| Qwen4-35B-A3B Q4_K_M | 55,5B (MoE, ~3B activos) | GGUF 4-bit | 36,01 GB | 0,071 | Apache-2.0 | LM Studio, Ollama, llama.cpp estándar |
| Qwen3.6-35B-A3B TR2.27-GK | ~35B (MoE) | GGUF ternario TR | no disponible | no disponible | Apache-2.0 | llama.cpp parcheado |

## Limitaciones y advertencias

- Requiere obligatoriamente el fork parcheado de llama.cpp del autor: los tipos TQ9_128 y TQ27_128 no existen en upstream, por lo que LM Studio, Ollama y las builds estándar no pueden cargarlo.
- Solo se distribuye en GGUF; no hay checkpoint para vLLM ni modelo en Ollama.
- Modelo solo de texto: sin codificador de visión y sin cabeza MTP.
- La model card solo declara inglés como idioma soportado; el rendimiento multilingüe se limita a la evaluación MGSM y a las pruebas de KLD en telugu y bengalí.
- Riesgo de alucinación inherente al modelo base y acentuado por la cuantización agresiva a ~2,3 bits por peso en el cuerpo no-embedding.
- La fidelidad al original es inferior a la de una cuantización Q4_K_M estándar (KLD 0,132 frente a 0,071; coincidencia de token top 85,3 % frente a 89,2 %), aunque ocupa 4,9 GB menos.
- La tabla n-gram de 20,5B pesos se lee desde disco fila a fila, lo que puede penalizar en almacenamiento lento.
- No se documentan sesgos específicos ni restricciones adicionales de uso comercial más allá de la licencia Apache-2.0 del modelo base.
- El autor recomienda TR2.53-G para Macs de menos de 32 GB con instalador de una línea y para Ollama; este fichero está pensado para DGX Spark/CUDA o Macs configurados a mano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ternii/Qwen4-35B-A3B-TR2.54-GK-GGUF
- Versión anterior TR2.53-G: https://huggingface.co/Ternii/Qwen4-35B-A3B-TR2.53-G-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización Qwen3.6-35B-A3B TR2.27-GK: https://huggingface.co/Ternii/Qwen3.6-35B-A3B-TR2.27-GK-GGUF
- Cuantización Qwen3.8-Flash-Next (180B): https://huggingface.co/Ternii/Qwen3.8-Flash-Next-TR2.31-G-GGUF
- Repositorio de runtime (parches llama.cpp): https://github.com/ternii-ai/tritq-vllm/tree/main/runtime/llama.cpp
- Binarios precompilados: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r12
