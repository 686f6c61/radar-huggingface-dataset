# tahamajs/qwen-2.5-0.5b-preconditioned-gdn-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-preconditioned-gdn-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder por el módulo `preconditioned_gdn_attention` (Gated DeltaNet con precondicionamiento de curvatura) del registro `ATTENTION_REGISTRY` de NeuralOps. El objetivo es validar una arquitectura de atención subcuadrática híbrida (patrón `hybrid_3_1`, con 6 capas cuadráticas intactas como anclas) dentro de un transformer Qwen2.5 preentrenado, mediante destilación de conocimiento en dos etapas sobre WikiText-2.

El modelo es un artefacto de investigación sobre atención eficiente, no un modelo de propósito general listo para producción. Su perplexity declarada en validación de `wikitext-2-raw-v1` es de 64.264,64, un valor muy alejado del rango habitual de un Qwen2.5-0.5B bien ajustado, lo que indica que la cirugía y el proceso de destilación (6 pasos totales, 181 segundos) no han recuperado la calidad del modelo base.

Es relevante ahora porque documenta de forma reproducible una metodología de sustitución modular de atención (adaptador `QwenAttentionAdapter`, contrato de `o_proj` única, expansión GQA 14:2) y publica telemetría completa del proceso, útil para investigadores que exploran alternativas subcuadráticas a la atención cuadrática estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 con atención híbrida: 18/24 capas con `preconditioned_gdn_attention` (Gated DeltaNet precondicionado) y 6/24 capas de atención cuadrática completa en índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible (heredados de Qwen2.5-0.5B; el repo solo publica pesos de atención de 132,36 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó `seq_len=512`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo de uso carga en FP16) |
| Idiomas soportados | Inglés (`en` en la model card) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, 132,36 MB); requiere el modelo base Qwen2.5-0.5B para funcionar |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (hidden_size 896, 14 cabezas de query, 2 cabezas KV, head_dim 64) y aplica una "cirugía" de atención con patrón `hybrid_3_1`: se reemplazan 18 de las 24 capas de atención por `PreconditionedGDNAttention`, una variante de Gated DeltaNet que aplica precondicionamiento de covarianza empírica / curvatura diagonal (`P_t = (diag(s_t) + lambda * I)^{-1/2}`) antes de la actualización de estado. El módulo soporta causalidad, bidireccionalidad, cross-attention y GQA nativo, pero no RoPE (`supports_rope: N/A`). El adaptador `QwenAttentionAdapter` gestiona las proyecciones Qwen2 con expansión automática 7x de cabezas KV y un contrato de `o_proj` única.

El entrenamiento consistió en destilación de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`): etapa 1 de alineación con backbone congelado (2 pasos, 60,4 s, MSE y coseno por capa con peso 0,25, `lm_head` omitido) y etapa 2 de destilación multi-capa de representaciones (4 pasos, 120,3 s, peso 0,50). En total, 6 pasos de optimización en 181,0 s con `seq_len=512`, `grad_accum=4`, `topk=64` y un pico de VRAM de 12.358 MB en FP16 con autocast y parámetros maestros en FP32. La perplexity de validación no cambió respecto al baseline post-cirugía (delta +0,00), lo que sugiere que la destilación no produjo recuperación medible.

## Capacidades

- Generación de texto causal autorregresiva (pipeline `text-generation`), heredada de la interfaz de Qwen2.5-0.5B.
- Atención subcuadrática con estado recurrente (Gated DeltaNet precondicionado) en 18 de las 24 capas, con 6 capas cuadráticas como anclas.
- Soporte nativo de GQA (14 cabezas query, 2 KV) y de cross-attention y modo bidireccional a nivel de módulo.
- Capacidades conversacionales declaradas en los tags (`conversational`), aunque la calidad efectiva está comprometida por la perplexity reportada.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como referencia reproducible para estudiar el impacto de sustituir atención cuadrática por Gated DeltaNet precondicionado en un transformer preentrenado, comparando curvas de perplexity antes y después de la cirugía.
- Validación de adaptadores de atención: el `QwenAttentionAdapter` con expansión GQA 14:2 y contrato de `o_proj` única puede reutilizarse para transplantar otros módulos del `ATTENTION_REGISTRY` sobre Qwen2.5-0.5B sin reescribir el modelo.
- Benchmarking de eficiencia de memoria y latencia: al reducir el coste de atención en 18 de 24 capas, es útil para medir el ahorro de memoria y tiempo en secuencias largas frente al Qwen2.5-0.5B original, aunque la calidad generativa sea degradada.
- Docencia y divulgación técnica: la telemetría detallada (pasos, tiempos, VRAM, pesos por artefacto) permite explicar un pipeline completo de destilación de conocimiento por capas con números concretos.
- Pruebas de integración con la librería NeuralOps: el ejemplo `load_surgeried_model` permite verificar el flujo de carga de pesos quirúrgicos desde el Hub en un entorno de desarrollo.
- Estudio de recuperación tras cirugía: con delta de perplexity de +0,00 y solo 6 pasos, sirve como caso base para diseñar experimentos con más pasos o datasets mayores y medir cuánto se recupera la calidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Perplexity (Causal Language Modeling) | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | 64.264,64 |

Telemetría del proceso de destilación declarada por el autor:

| Etapa | Valor |
|---|---|
| Perplexity pre-KD (Stage 0) | 64.264,64 |
| Perplexity post-KD | 64.264,64 |
| Delta de perplexity | +0,00 |
| Pasos totales / tiempo | 6 pasos / 181,0 s |
| Pico de VRAM | 12.358 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el entrenamiento usó un pico de 12.358 MB en FP16 con autocast y parámetros maestros en FP32, por lo que la inferencia en FP16 del modelo completo (Qwen2.5-0.5B más pesos de atención) debería situarse muy por debajo de esa cifra.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo base (0,5B parámetros), cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores en FP16.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en FP16, aunque no hay mediciones publicadas.
- Opciones de despliegue: la model card documenta dos vías: carga manual con `transformers` + `apply_qwen_attention_surgery` + `safetensors`, y la API `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexity WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`preconditioned_gdn_attention`) | ~0,5B (base) | No disponible | 64.264,64 (declarada, no verificada) | MIT | Hugging Face, 421 descargas |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | 32.768 tokens (según model card oficial de Qwen2.5) | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Alternativas de atención subcuadrática sobre modelos pequeños | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base no es posible con los datos proporcionados: la model card no incluye la perplexity de `Qwen/Qwen2.5-0.5B` en WikiText-2, solo la del checkpoint cirugizado.

## Limitaciones y advertencias

- La perplexity de validación de 64.264,64 es extremadamente alta y sugiere una degradación severa de la calidad del lenguaje; no es apto para uso en producción sin un reentrenamiento sustancial.
- El proceso de destilación constó de solo 6 pasos y no produjo mejora medible (delta +0,00), por lo que la alineación con el modelo base es dudosa.
- El módulo de atención no soporta RoPE (`supports_rope: N/A`), lo que puede afectar la extrapolación de contexto respecto al Qwen2.5-0.5B original.
- El entrenamiento se realizó con `seq_len=512`; no hay evidencia de comportamiento correcto en contextos más largos.
- Solo se publican los pesos de atención (132,36 MB); es obligatorio descargar el modelo base Qwen2.5-0.5B y aplicar la cirugía para poder ejecutarlo.
- Idioma limitado al inglés según la model card.
- Licencia MIT en el repo, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según la información oficial de Qwen); conviene verificar la compatibilidad antes de uso comercial.
- Los resultados de benchmarks están marcados como `verified: false` en el `model-index`.
- Riesgo de alucinación y sesgos: no evaluados ni documentados por el autor; dado el estado del checkpoint, se asume un riesgo elevado.
- La model card incluye un aviso de política de uso de IA (TM-AIP v1.1) que conviene revisar antes de reutilizar el trabajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-preconditioned-gdn-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Política de uso de IA del autor: https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
