# tahamajs/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2` es un checkpoint experimental publicado por el usuario `tahamajs` dentro del proyecto NeuralOps (Attention Zoo). Se construye sobre el modelo base `Qwen/Qwen2.5-0.5B` y sustituye 18 de sus 24 capas de atención originales por un módulo alternativo denominado `svd_llm_v2_attention`, una capa de atención factorizada mediante SVD con adaptadores LoRA entrenables para la recuperación de representaciones.

El modelo no es un modelo de propósito general listo para producción: es un artefacto de investigación que documenta un experimento de cirugía arquitectónica (reemplazo quirúrgico de bloques de atención) seguido de un proceso de destilación de conocimiento en dos etapas sobre WikiText-2. Su relevancia radica en servir como referencia reproducible para estudiar si es viable sustituir atención cuadrática por variantes subcuadráticas o factorizadas en modelos pequeños sin colapsar el rendimiento.

El checkpoint final reporta una perplejidad de validación de 185,32 en `wikitext-2-raw-v1`, una mejora drástica respecto al valor de 242.621,87 tras la cirugía inicial, lo que ilustra tanto la agresividad del cambio arquitectónico como la capacidad de recuperación mediante destilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen2.5 (base `Qwen/Qwen2.5-0.5B`) con cirugía híbrida `hybrid_3_1` sobre las capas de atención |
| Parametros totales | 0,5B (heredados del modelo base); artefacto de pesos de atención de 89,03 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se especifica en la model card; el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente FP16; no se documentan cuantizaciones GGUF) |
| Idiomas soportados | inglés (`en` declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, `tokenizer.json`, `config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`, GQA) y aplica una cirugía de atención con patrón `hybrid_3_1`: se sustituyen 18 de las 24 capas por `svd_llm_v2_attention` mediante el adaptador `QwenAttentionAdapter`, conservando 6 capas de atención cuadrática original como anclas en los índices `[3, 7, 11, 15, 19, 23]`. El módulo `SVDLLMV2Attention` implementa una capa de atención factorizada por SVD con buffers explícitos U, Sigma y V^H, más adaptadores LoRA entrenables para recuperar representaciones tras la factorización. El adaptador gestiona la expansión 7x de cabezas KV cuando es necesario y respeta el contrato de proyección de salida única (`o_proj`).

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`). La etapa 1 (alineación con backbone congelado) ejecuta 120 pasos (54,5 s) con `lm_head` desactivado y pérdida combinada de MSE y coseno a nivel de capa (peso 0,25). La etapa 2 (destilación de representaciones multicapa) ejecuta 273 pasos (125,5 s) con peso 0,50. En total: 393 pasos, 180,4 s, `seq_len=512`, `grad_accum=4`, `topk=64`, con autocast FP16 y parámetros maestros en FP32. El pico de VRAM alcanzado fue de 18.045 MB.

## Capacidades

- Generación de texto causal autoregresiva en inglés.
- Soporte de atención causal, bidireccional y cross-attention según la tabla de capacidades del módulo `svd_llm_v2_attention`.
- Soporte nativo de GQA (Grouped Query Attention).
- Atención de tipo subcuadrática/factorizada con operador de atención personalizado.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documentan capacidades de visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al inglés declarado.

## Casos de uso

- Investigación sobre atención subcuadrática: el modelo sirve como banco de pruebas reproducible para medir el impacto de sustituir atención cuadrática por variantes factorizadas por SVD en un transformer pequeño, comparando perplejidad antes y después de la cirugía.
- Experimentos de destilación de conocimiento: el pipeline de dos etapas (alineación de backbone congelado y destilación multicapa con MSE + coseno) es reutilizable como receta para recuperar modelos tras cirugías agresivas.
- Evaluación de técnicas de cirugía arquitectónica: el patrón `hybrid_3_1` con capas ancla permite estudiar cuántas capas pueden reemplazarse antes de degradar la perplejidad.
- Docencia y divulgación: ejemplo didáctico de cómo se estructura un checkpoint parcial (solo pesos de atención) y cómo se aplica un adaptador sobre un modelo base.
- Benchmarking de perplejidad en WikiText-2: útil como referencia para comparar variantes del módulo `svd_llm_v2_attention` dentro del Attention Zoo.
- Prototipado de integración con NeuralOps Hub: el modelo se carga en una línea mediante `load_surgeried_model`, útil para validar el ecosistema de herramientas del proyecto.
- No es adecuado para despliegue en producción conversacional, generación de código, agentes o tareas de razonamiento, dado su tamaño reducido y su naturaleza experimental.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validación (modelo final) | WikiText-2 (`wikitext-2-raw-v1`, split validation) | 185,32 |
| Perplejidad de validación (baseline tras cirugía, etapa 0) | WikiText-2 (`wikitext-2-raw-v1`, split validation) | 242.621,87 |
| Delta de perplejidad | WikiText-2 (`wikitext-2-raw-v1`, split validation) | -242.436,55 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita para el modelo completo; el artefacto de pesos de atención ocupa 89,03 MB. El entrenamiento reportó un pico de 18.045 MB de VRAM con autocast FP16 y parámetros maestros en FP32.
- GPU recomendadas para entrenamiento: se observó un pico de ~18 GB de VRAM, compatible con GPUs de 24 GB o superiores (RTX 3090, RTX 4090, A5000, A100, H100).
- Cabe en GPU consumer: sí, para inferencia del modelo base de 0,5B en FP16 (~1 GB de pesos) más el artefacto de atención; cualquier GPU con al menos 4 GB de VRAM debería ser suficiente, aunque no se documenta oficialmente.
- Opciones de despliegue: carga mediante `transformers` + `safetensors` aplicando `apply_qwen_attention_surgery`, o mediante `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2` | 0,5B | no disponible | 185,32 (declarada) | MIT | Hugging Face (77 descargas) |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 0,5B | 32.768 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otras variantes del Attention Zoo de NeuralOps | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría (modelos de 0,5B con atención subcuadrática) en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigación: no está pensado para uso en producción ni para tareas de propósito general.
- Perplejidad de validación muy alta (185,32) en comparación con el modelo base Qwen2.5-0.5B, lo que indica una degradación significativa de la calidad del lenguaje tras la cirugía de atención.
- Solo se declara inglés como idioma soportado; el rendimiento en otros idiomas no está caracterizado.
- Entrenado únicamente sobre WikiText-2, un corpus pequeño y de dominio limitado; probable sobreajuste al dominio y escasa generalización.
- No se documentan evaluaciones de sesgo, alucinación ni seguridad.
- El checkpoint contiene solo pesos de atención (`attention_weights.safetensors`), no el modelo completo; requiere aplicar la cirugía sobre el modelo base para poder usarlo.
- La licencia MIT aplica al artefacto publicado, pero el modelo base `Qwen/Qwen2.5-0.5B` tiene su propia licencia (Apache 2.0) que debe respetarse.
- El repositorio declara no estar afiliado a la aplicación comercial `hoosha.ai`.
- No se documenta compatibilidad con formatos de cuantización estándar (GGUF, AWQ, GPTQ) ni con motores de inferencia optimizados.
- El autor declara uso de asistencia por IA en la documentación (política `AIP-2`), lo que conviene tener en cuenta al evaluar la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-svd-llm-v2-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Política de uso de IA del autor: https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
