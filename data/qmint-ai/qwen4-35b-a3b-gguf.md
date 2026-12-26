# qmint-ai/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una cuantización GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por qmint-ai (actualizada el 26 de diciembre de 2026). El modelo base es un transformer MoE multimodal (pipeline image-text-to-text) con 56.376.690.560 parámetros totales según los metadatos del Hub, y la cuantización está pensada para ejecutarse íntegramente en GPU en 17,27 GiB mediante una combinación de tronco MoE a 3 bits y tabla PLE (per-layer embedding, denominada "Engram" en Unsloth) a 1 o 2 bits.

El interés técnico de esta publicación radica en dos innovaciones documentadas por el autor: el equilibrado de ganancia en SwiGLU (Signal-Gain Balancing) aplicado a las 8 capas tempranas IQ3_S, que elimina sobreimpulsos de escala cúbicos de entre el +7,2 % y el +8,1 % sin coste en tamaño ni latencia, y la cuantización nativa a 1 y 2 bits de la tabla PLE (`per_layer_token_embd.weight`, forma `[128, 160003584]`, aproximadamente 160M × 128) partiendo de Q8_0 sin pérdidas y usando los tipos nativos Q1_0 y Q2_0 de llama.cpp, sin parches en tiempo de ejecución.

Con licencia Apache 2.0 y tres compilaciones diferenciadas por el ancho de bits de la tabla PLE (1, 2 y 4 bits), la ficha está orientada a desarrolladores que necesiten ejecutar un MoE multimodal de decenas de miles de millones de parámetros en GPUs de consumo de 24-32 GB con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con tabla PLE / Engram; detalles completos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el autor reporta resultados de NIAH a 32K, sin especificar la ventana máxima oficial) |
| Tipos de cuantizacion | Tronco MoE: IQ3_S (equilibrado Signal-Gain en blk.0..7) e IQ3_XXS/IQ3_S en blk.8..39; embeddings IQ4_NL; expertos compartidos y output Q5_K; PLE: Q1_0 (1,125 bpw), Q2_0-opt (2,25 bpw) e IQ4_NL (4,5 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en 2 shards estándar (Shard-1 de 14,59 GiB, 911 tensores; Shard-2 = PLE) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidades de visión (pipeline `image-text-to-text`). La cuantización divide los pesos en dos shards: el Shard-1 contiene el tronco MoE de 3 bits (14,59 GiB, 3,49 bpw, 911 tensores), con 120 tensores de expertos enrutados repartidos entre capas IQ3_S e IQ3_XXS, embeddings `token_embd` en IQ4_NL y expertos compartidos y `output.weight` en Q5_K. El Shard-2 contiene la tabla PLE (`per_layer_token_embd.weight`), cuya anchura de bits es configurable.

La innovación principal es el Signal-Gain Balancing: en las 8 capas tempranas IQ3_S (`blk.0..7`, 24 tensores) se elimina un sobreimpulso de escala cúbico de SwiGLU de entre +7,2 % y +8,1 %, sin añadir bytes ni latencia, mientras que las capas más profundas (IQ3_XXS/IQ3_S) se dejan sin recortar para preservar la ganancia de señal (ρ_sig = ρ̄ cos θ ≈ 1). La segunda innovación es la cuantización nativa de la PLE a 1 y 2 bits directamente desde Q8_0 sin pérdidas (`fromQ8`), usando el tipo Q1_0 de 128 pesos (18 B/128 = 1,125 bpw, 2,68 GiB) y un Q2_0 optimizado por MSE firmado de 64 pesos (18 B/64 = 2,25 bpw, 5,36 GiB, con un MSE de bloque gaussiano 4,18 veces menor que el Q2_0 original), compatible con llama.cpp estándar sin parches. Los datos de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO) no están disponibles.

## Capacidades

- Generación de texto conversacional e inferencia multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento y matemáticas: el autor reporta un 47,08 % de AIME fair avg@4 (56,67 % maj@4).
- Generación de código: 91,5 % en HumanEval+ con la variante de PLE a 4 bits.
- Recuerdo factual de libro cerrado: 80,0 % en TriviaQA con PLE a 4 bits y 78,3 % con PLE a 2 bits.
- Manejo de contexto largo: 10/10 en NIAH a 32K.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y llama.cpp estándar.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo de razonamiento explícito.

## Casos de uso

- Despliegue local en GPU de consumo: la variante QM-IQ3_S-1bitPLE ocupa 17,27 GiB, lo que permite cargar el modelo completo en una GPU de 24 GB con llama.cpp estándar, adecuado para prototipos y asistentes personales sin infraestructura de servidor.
- Asistentes con capacidad de memoria factual: la variante de PLE a 2 bits (19,95 GiB) mantiene un equilibrio entre uso de RAM y recuerdo de hechos (78,3 % en TriviaQA), útil para generación aumentada sobre bases de conocimiento amplias sin recuperación externa.
- Generación de código en entornos offline: la variante de PLE a 4 bits alcanza el 91,5 % en HumanEval+, por lo que puede usarse como copiloto local en máquinas de 32 GB o más sin enviar código a servicios externos.
- Procesamiento de documentos con imágenes: al ser un modelo image-text-to-text, puede extraer información de capturas, facturas o gráficos en flujos de automatización documental ejecutados en local.
- Evaluación y benchmarking de cuantizaciones: los tres shards de PLE (ple-shards/) permiten a usuarios de Unsloth sustituir únicamente la tabla PLE y reducir 5,36-8,05 GiB el tamaño total, útil para experimentar con relaciones calidad/tamaño.
- Atención de contexto largo en local: los resultados 10/10 en NIAH a 32K apoyan casos de resumen de documentos extensos o análisis de registros largos en entornos sin API.
- Investigación sobre cuantización extrema de MoE: los métodos Signal-Gain y Native PLE documentados con preprints (Zenodo) y código en GitHub sirven como referencia reproducible para experimentos de compresión a 1-3 bits.

## Benchmarks y rendimiento

| Metrica | QM-IQ3_S-1bitPLE | QM-IQ3_S-2bitPLE | QM-IQ3_S-4bitPLE |
|---|---:|---:|---:|
| Tamano | 17,27 GiB (18,5 GB) | 19,95 GiB (21,4 GB) | 25,32 GiB (27,2 GB) |
| Prefill / decode (RTX 5090) | 8.884 / 219 t/s | decode 201 t/s | no disponible |
| Decode (M5 Pro) | 60 t/s | 64 t/s | no disponible |
| HumanEval+ | no disponible | no disponible | 91,5 % |
| TriviaQA | no disponible | 78,3 % | 80,0 % |
| AIME fair avg@4 / maj@4 | no disponible | no disponible | 47,08 % / 56,67 % |
| 4-Bench | no disponible | no disponible | 951/1.112 (85,52 %) |
| Media macro de 5 benchmarks | no disponible | no disponible | 76,70 % |
| NIAH 32K | no disponible | no disponible | 10/10 |

Comparaciones reportadas por el autor con 4-bit PLE: el 4-Bench (951/1.112) supone +9 sobre Unsloth UD-IQ2_M y +17 sobre el MoE de 3 bits original. La variante 1-bit PLE es 4,52 GiB más pequeña que Unsloth UD-IQ2_XXS (con PLE a 4 bits).

## Requisitos de hardware

- VRAM para inferencia: 17,27 GiB (1-bit PLE), 19,95 GiB (2-bit PLE), 25,32 GiB (4-bit PLE); el repositorio completo ocupa 52,4 GB en el Hub y aproximadamente 71,4 GiB si se clona entero.
- GPUs recomendadas: RTX 5090 (datos de rendimiento reportados), GPUs de 24, 32 y 32+ GB según la variante; Apple M5 Pro con 60-64 t/s de decode.
- Compatible con GPUs de consumo: sí, las variantes de 1 y 2 bits caben en 24 GB; la de 4 bits requiere 32 GB o más.
- Opciones de despliegue: llama.cpp estándar (sin parches), compatible con endpoints; los shards de PLE sueltos usan `.gguf_file` para que los loaders GUI no los carguen por error.
- Latencia y throughput: 8.884 t/s de prefill y 219 t/s de decode con la variante 1-bit en RTX 5090; 201 t/s (2-bit, 5090); 60-64 t/s en M5 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QM-IQ3_S-4bitPLE (este) | 56,4B totales | no disponible (NIAH 32K) | 91,5 % HumanEval+, 80,0 % TriviaQA, 951/1.112 4-Bench, 25,32 GiB | Apache 2.0 | GGUF en HF |
| Unsloth UD-IQ2_XXS / UD-IQ2_M | Base equivalente | no disponible | +9 puntos menos en 4-Bench que la variante 4-bit; PLE a 4 bits, 4,52 GiB más pesado que la variante 1-bit | Apache 2.0 (base) | GGUF en HF |
| MoE de 3 bits original (stock) | Base equivalente | no disponible | +17 puntos menos en 4-Bench que la variante 4-bit | Apache 2.0 (base) | GGUF en HF |
| ISTA-DASLab (table ngram Q8_0) | Base equivalente | no disponible | Tabla PLE a 20,27 GiB en Q8_0, frente a 2,68 GiB con Q1_0 | no disponible | HF |

Solo se dispone de los datos de comparación que el autor incluye en la model card; no se han proporcionado métricas detalladas de las alternativas.

## Limitaciones y advertencias

- Riesgo de degradación por cuantización agresiva: las variantes de PLE a 1 y 2 bits reducen el recuerdo factual y el rendimiento en código comparadas con la de 4 bits (trinquete de HumanEval+ y TriviaQA sin datos en las variantes pequeñas).
- Sesgos del modelo base: no documentados en la información disponible.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad que lo cuantifiquen.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Ventana de contexto: el autor reporta NIAH a 32K pero no especifica el máximo oficial del modelo base.
- Licencia Apache 2.0 en el artefacto GGUF: permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- No hay datos de tool calling, agentes ni RLHF; no asumir capacidades de function calling en producción.
- Los shards de PLE sueltos no están pensados para carga directa en runners GUI.
- Datos incompletos en la ficha (contexto, parámetros activos, idiomas) por falta de documentación del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qmint-ai/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog del autor: https://qmint.ai/blog/qwen4-35b-a3b-qmint.html
- Preprint Signal-Gain (Zenodo): https://doi.org/10.5281/zenodo.25321242
- Preprint Native PLE (Zenodo): https://doi.org/10.5281/zenodo.25284115
- Código Signal-Gain (GitHub): https://github.com/qmint-ai/kld-swiglu-reasoning
- Código PLE Quantization (GitHub): https://github.com/qmint-ai/ple-quantization
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
