# tahamajs/qwen-2.5-0.5b-kda-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-kda-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs, vinculado a Hoosha AI) ha sustituido quirúrgicamente 18 de las 24 capas de atención del transformer original por un módulo de atención lineal recurrente denominado Kernelized Decay Attention (KDA), perteneciente al registro `ATTENTION_REGISTRY` del proyecto NeuralOps. El resultado es un modelo híbrido 3:1 que combina capas KDA subcuadráticas con 6 capas de atención cuadrática completa conservadas como anclas.

El interés del modelo es fundamentalmente metodológico: demuestra que es posible transplantar mecanismos de atención alternativos sobre un modelo preentrenado y recuperar capacidad predictiva mediante destilación de conocimiento en dos etapas, pasando de una perplejidad de 22.158,08 inmediatamente después de la cirugía a 235,23 tras 382 pasos de optimización (180,4 segundos de entrenamiento en una sola GPU). Con 495.138.958 parámetros y un contexto heredado de la arquitectura Qwen2.5, sirve como banco de pruebas para investigar atención subcuadrática, no como un modelo listo para producción.

La relevancia actual radica en que los mecanismos de atención lineal y recurrentes (KDA, Mamba, RWKV, GLA) son una línea activa para reducir el coste cuadrático de la atención en contextos largos; este checkpoint ofrece una receta reproducible de sustitución y destilación sobre un modelo pequeño y de licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 con atención híbrida: 18/24 capas con KDA (atención lineal recurrente con decaimiento aprendible) y 6/24 capas con atención cuadrática completa (patrón `hybrid_3_1`, anclas en índices 3, 7, 11, 15, 19, 23) |
| Parametros totales | 495.138.958 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible (el repo publica pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` 944,45 MB; `attention_weights.safetensors` 86,24 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (hidden_size 896, 14 cabezas de consulta, 2 cabezas KV, head_dim 64, GQA 14:2) y aplica una "cirugía" de atención mediante `QwenAttentionAdapter`, que expande automáticamente las cabezas KV 7x cuando es necesario y respeta el contrato de `o_proj` único. El módulo KDA implementa una recurrencia lineal: S_t = γ · S_{t-1} + φ(k_t)ᵀ · v_t, Z_t = γ · Z_{t-1} + φ(k_t)ᵀ, y_t = (φ(q_t) · S_t) / (φ(q_t) · Z_t + ε), con γ = sigmoid(β) como decaimiento aprendible por cabeza y φ(x) = ELU(x) + 1. Soporta causalidad, bidireccionalidad, cross-attention y GQA nativo; no usa RoPE.

El entrenamiento es una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`). La etapa 1 (alineamiento con backbone congelado, `lm_head` puenteado, pérdida MSE + coseno por capa con peso 0,25) duró 116 pasos (54,1 s); la etapa 2 (destilación de representaciones multicapa, peso 0,50) duró 266 pasos (125,9 s). En total, 382 pasos en 180,4 s con `seq_len=512`, `grad_accum=4`, `topk=64`, autocast FP16 con parámetros maestros en FP32 y un pico de VRAM de 17.309 MB. La perplejidad causal pasó de 22.158,08 (línea base cero-shot tras la cirugía) a 235,23 (delta de -21.922,85).

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Atención lineal recurrente (KDA) en 18 de 24 capas, con decaimiento aprendible por cabeza.
- Soporte nativo de GQA (14 cabezas de consulta, 2 de clave/valor) y de cross-attention a nivel de módulo.
- Capacidad bidireccional a nivel de módulo KDA (aunque el checkpoint se publica para generación causal).
- Integración con la librería `neuralops` mediante `load_surgeried_model` y con `transformers` mediante `apply_qwen_attention_surgery`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en atención subcuadrática: banco de pruebas para medir el impacto de sustituir atención cuadrática por KDA en un modelo preentrenado, comparando perplejidad antes y después de la destilación.
- Reproducción de la receta de cirugía y destilación: el checkpoint y los scripts asociados permiten replicar el pipeline `hybrid_3_1` sobre otros modelos Qwen para validar la metodología en un entorno controlado.
- Evaluación de mecanismos de decaimiento aprendible: útil para estudiar cómo evoluciona γ = sigmoid(β) por cabeza y su efecto en la retención de información a largo plazo.
- Prototipado de inferencia eficiente en GPU de consumo: con 495M parámetros y pesos en FP16 (~1 GB), cabe en GPUs como RTX 3060/4060 para experimentos de latencia y memoria frente a la atención cuadrática original.
- Docencia y divulgación: ejemplo didáctico de intervención quirúrgica sobre un transformer y de destilación de conocimiento en dos etapas con métricas detalladas.
- Benchmarking de perplejidad en WikiText-2: referencia para comparar implementaciones de atención lineal frente a la línea base Qwen2.5-0.5B en la misma tarea.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| WikiText-2 Validation Perplexity | 235,23 | `Salesforce/wikitext`, `wikitext-2-raw-v1`, split validation; no verificado |
| Pre-KD Causal PPL (Stage 0) | 22.158,08 | Línea base cero-shot tras la cirugía |
| Delta de perplejidad | -21.922,85 | Recuperación tras la destilación |
| Pasos totales / tiempo | 382 pasos / 180,4 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico en entrenamiento | 17.309 MB | FP16 autocast con parámetros maestros FP32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB en FP16 (495M parámetros), ~2 GB con overhead de activaciones y KV cache para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 o superiores; también en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `apply_qwen_attention_surgery` o `neuralops.hub.load_surgeried_model`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-kda-attention-wikitext2` | 495M | No disponible | 235,23 | MIT | Hugging Face (69 descargas) |
| `Qwen/Qwen2.5-0.5B` (base) | 494M | No disponible | No disponible | Apache 2.0 (según el modelo base) | Hugging Face |
| Otros checkpoints de NeuralOps Attention Zoo | No disponible | No disponible | No disponible | MIT (según repo) | Hugging Face / GitHub |

No se dispone de datos comparativos de perplejidad para el modelo base ni para alternativas equivalentes en la información proporcionada; la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Perplejidad de 235,23 en WikiText-2: es un valor alto para un modelo de 0,5B, lo que indica que la cirugía y la destilación no recuperan completamente el rendimiento del Qwen2.5-0.5B original; el modelo no está pensado para uso en producción.
- Entrenado únicamente sobre WikiText-2 en inglés: el dominio y el idioma están muy restringidos; el rendimiento fuera de ese corpus no está caracterizado.
- Solo soporta inglés (`en`); no hay evidencia de capacidades multilingües.
- Riesgo de alucinación elevado por la baja calidad de la perplejidad y el entrenamiento limitado.
- La atención KDA es un mecanismo experimental; el soporte en ecosistemas de inferencia (vLLM, llama.cpp, TGI) no está documentado, lo que limita su despliegue.
- El modelo requiere aplicar la cirugía de atención antes de cargar los pesos (`apply_qwen_attention_surgery` o `load_surgeried_model`); no es un checkpoint estándar de `transformers`.
- Licencia MIT permisiva para uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según el repositorio de Qwen); conviene verificar la compatibilidad en producción.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index.
- No se documentan sesgos específicos, pero al derivar de Qwen2.5-0.5B y entrenarse en WikiText-2, hereda los sesgos del corpus y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-kda-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de benchmarks (referenciado en la model card, URL truncada): https://huggingface.co/Hooshaai/neuralops-results
