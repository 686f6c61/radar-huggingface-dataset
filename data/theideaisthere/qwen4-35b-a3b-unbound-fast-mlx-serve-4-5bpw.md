# theideaisthere/Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.5bpw

## Resumen

Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.5bpw es un empaquetado cuantizado del modelo Qwen4-35B-A3B-Unbound, publicado por el usuario theideaisthere. Se trata de una conversión a formato MLX (Apple Silicon) mediante la herramienta iQ-MLX, con calibración por matriz de importancia (imatrix) a 4 bits por peso (4,5 bpw efectivos) sobre la masa cuantizada. El modelo base es un transformer de mezcla de expertos (MoE) de 40 capas, con 256 expertos enrutados y enrutamiento top-8, que incorpora atención lineal de tipo gated-delta en 30 capas y atención completa con indexador QSA en las 10 restantes. El checkpoint resultante ocupa 46 GB en disco y carga aproximadamente 22,95 GB en memoria.

La relevancia de este empaquetado concreto radica en dos decisiones técnicas: la imatrix se recopiló sobre los propios pesos BF16 del checkpoint, con un corpus que incluye un 24,9 % de tokens de código (100.383 de 403.371), y se le aplicó el delta de razonamiento conciso "Lucebox Fast" sobre los pesos del modelo base. Esto lo distingue de otros empaquetados iQ-MLX de Qwen4 publicados previamente. El modelo conserva la cabeza de borrador MTP completa de 70 tensores, lo que habilita decodificación especulativa.

El modelo está pensado para despliegue en hardware Apple Silicon mediante la librería mlx-serve (versión 26.11.4 o superior), con capacidades multimodales de imagen-texto a texto. La licencia es Apache 2.0 y el modelo base incorpora una ablación direccional de rango 3 más 11 adaptadores fusionados, lo que lo convierte en una variante "uncensored" del Qwen4 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `qwen4_moe`, 40 capas, atención híbrida (gated-delta lineal en 30 capas, atención completa con indexador QSA en 10) |
| Parametros totales | 36.342.803.091 (~36,3 B) |
| Parametros activos | No disponible (top-8 de 256 expertos enrutados, sin cifra exacta publicada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits g8 en expertos enrutados; 8 bits g16 en hyper-connections; 8 bits en componentes no-expertos, embeddings, lmhead y expertos MTP; visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con sidecar `ngram_table.bin` |

## Arquitectura y entrenamiento

El modelo es un MoE de 40 capas con dimensión oculta 2048, 256 expertos enrutados y enrutamiento top-8. La arquitectura combina dos mecanismos de atención: un camino de atención lineal gated-delta (GDN) en 30 capas y atención completa con indexador QSA en las 10 restantes. Incorpora además hyper-connections (tensores `input_mix_weight_*`), un sidecar de n-gramas (`ngram_table.bin`, 23,04 GB, mapeado en memoria en lugar de residente) y una cabeza de borrador MTP (multi-token prediction) de 70 tensores para decodificación especulativa. El modelo base incorpora una ablación direccional de rango 3 más 11 adaptadores fusionados, que dan lugar a la variante "Unbound".

El proceso de cuantización es el elemento diferenciador. La imatrix se recopiló con `qwen4_imatrix_collect.py` sobre los pesos BF16 del propio checkpoint, con 725 entradas y 403.371 tokens de calibración: 100.193 de agente, 100.383 de código, 102.004 de prosa y 100.791 de matemáticas, con retención de cada décimo documento como holdout. La cuantización usa `weighted_affine_quant`, que resuelve el par `(scale, bias)` de cada grupo por mínimos cuadrados ponderados por la activación cuadrática media por canal de entrada, refinando alternativamente códigos y parámetros. De los 1.379 tensores del pack, 625 se cuantizan y 754 permanecen en BF16 (421 en el tronco y 333 en la torre de visión). El delta "Lucebox Fast" se extrajo del GGUF Q8_0 de Lucebox, se reconvirtió del layout `qwen4exp` de llama.cpp al layout HF, se restó contra el Qwen4-35B-A3B BF16 original y se sumó al BF16 del modelo Unbound con un único redondeo a BF16; 690 de los 996 tensores afectados son distintos de cero.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text), con torre de visión de 333 tensores en BF16.
- Capacidad de código, reforzada por la composición del corpus de calibración (24,9 % de tokens de código).
- Razonamiento matemático (slice de matemáticas en el corpus de calibración).
- Razonamiento conciso mediante el delta "Lucebox Fast", orientado a reducir la verbosidad del razonamiento.
- Decodificación especulativa mediante cabeza MTP de 70 tensores.
- Comportamiento "uncensored" heredado de la ablación direccional del modelo base.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: el corpus de calibración incluye un slice de agente, pero no se documenta una capacidad de agente formal.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el pack está diseñado para mlx-serve sobre hardware Apple; con 22,95 GB de carga en memoria encaja en equipos con memoria unificada de 32 GB o superior, lo que permite ejecutar un MoE de 36 B en un portátil o Mac Studio.
- Asistencia de código en local: la calibración con un 24,9 % de tokens de código ajusta la cuantización de los expertos enrutados a las activaciones típicas de código y tráfico de tool-calls, lo que reduce el error de cuantización en ese dominio frente a packs calibrados solo con prosa.
- Razonamiento con salida concisa: el delta "Lucebox Fast" está orientado a recortar la verbosidad del razonamiento, adecuado para aplicaciones donde el coste por token de salida importa, como agentes embebidos o asistentes en tiempo real.
- Procesamiento de documentos con imagen: la torre de visión en BF16 permite tareas de image-text-to-text como extracción de datos de capturas, tablas o formularios sin degradación por cuantización en el encoder visual.
- Generación aumentada por recuperación con contexto largo: el sidecar de n-gramas mapeado en memoria (23,04 GB) y la cabeza MTP sugieren optimización para decodificación rápida en flujos de RAG, aunque la longitud de contexto no está publicada.
- Experimentación en investigación sobre cuantización: el pack documenta de forma exhaustiva la receta (imatrix, alloc, política por componente), lo que lo convierte en una referencia reproducible para estudiar el impacto de la composición del corpus de calibración en MoE cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta métricas del proceso de cuantización: 403.371 tokens de calibración, 725 entradas de imatrix, 32,9 minutos de recopilación, 256/256 expertos alcanzados en 37 de las 40 capas (las capas 9, 11 y 13 alcanzan 255, 254 y 255 expertos respectivamente), y un tamaño en disco de 45,99 GB con 22,95 GB de carga en memoria.

## Requisitos de hardware

- VRAM/memoria estimada: 22,95 GB de carga en memoria según la model card (23 shards de tronco de 22,06 GB, `model-vision.safetensors` de 0,89 GB); el sidecar `ngram_table.bin` de 23,04 GB se mapea en memoria y no es residente.
- Hardware objetivo: Apple Silicon exclusivamente, dado que el formato es MLX y la librería es mlx-serve. No es compatible con CUDA.
- Memoria unificada recomendada: al menos 32 GB para acomodar los 22,95 GB de carga más overhead del runtime; 64 GB o más si se quiere margen para el sidecar mapeado y contexto largo.
- GPU recomendadas: no aplica en el sentido convencional; el equivalente son chips Apple M-series (M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max) con memoria unificada suficiente.
- Cabe en hardware de consumo: sí, en equipos Apple con 32 GB o más de memoria unificada.
- Opciones de despliegue: mlx-serve ≥ 26.11.4 (comando `mlx-serve --model theideaisthere/Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.5bpw --serve`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.5bpw (este) | 36,3 B (MoE top-8/256) | no disponible | 4,5 bpw iQ-MLX con imatrix y delta Fast | Apache 2.0 | Apple Silicon (MLX) |
| theideaisthere/Qwen4-35B-A3B-Unbound-MLX-Serve-4.5bpw | 36,3 B (MoE top-8/256) | no disponible | 4,5 bpw iQ-MLX con imatrix, sin delta Fast | Apache 2.0 | Apple Silicon (MLX) |
| nokeepai/Qwen4-35B-A3B-Unbound (base BF16) | 36,3 B (MoE top-8/256) | no disponible | BF16 | Apache 2.0 | Multiplataforma |
| Qwen/Qwen4-35B-A3B (stock BF16) | 36,3 B (MoE top-8/256) | no disponible | BF16 | Apache 2.0 | Multiplataforma |

La diferencia frente al pack MLX previo del mismo autor es únicamente el delta "Lucebox Fast" sobre los pesos BF16 de origen; la receta de cuantización, imatrix, alloc, tokenizer y torre de visión son idénticos. Frente al modelo base y al stock, este pack reduce el peso de 113,65 GB (BF16 fusionado) a 45,99 GB en disco, a costa de cuantizar los expertos enrutados a 4 bits.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: el formato MLX y la dependencia de mlx-serve ≥ 26.11.4 impiden su uso en CUDA, ROCm o CPU convencional.
- Modelo "uncensored": la ablación direccional del modelo base elimina salvaguardas; no es adecuado para aplicaciones orientadas al público sin capas de moderación externas.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la cuantización a 4 bits en los expertos enrutados puede amplificarlo en dominios poco representados en el corpus de calibración.
- La imatrix se calibró con un corpus específico (agente, código, prosa, matemáticas); el rendimiento en otros dominios (por ejemplo, lenguas distintas del inglés o del chino) no está documentado.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingüe.
- Longitud de contexto no publicada: planificar el despliegue sin asumir una ventana concreta.
- El sidecar de n-gramas de 23,04 GB debe estar presente en disco aunque se mapee en memoria; el repo completo ocupa 46 GB.
- El delta "Lucebox Fast" se extrajo de un GGUF Q8_0 de terceros y se reconvirtió de layout; aunque el proceso está documentado, introduce una dependencia de la fidelidad de esa conversión.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base (nokeepai) y del stock (Qwen) deben verificarse por separado.

## Enlaces

- [Hugging Face: theideaisthere/Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.5bpw](https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.5bpw)
- [Modelo base: nokeepai/Qwen4-35B-A3B-Unbound](https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound)
- [Pack MLX previo sin delta Fast: theideaisthere/Qwen4-35B-A3B-Unbound-MLX-Serve-4.5bpw](https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Unbound-MLX-Serve-4.5bpw)
- [Delta Fast: theideaisthere/Qwen4-35B-A3B-Fast-Delta](https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Fast-Delta)
- [Origen del delta: Lucebox/LuceQwen4-35B-Fast-GGUF](https://huggingface.co/Lucebox/LuceQwen4-35B-Fast-GGUF)
