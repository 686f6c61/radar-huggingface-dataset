# tahamajs/qwen-2.5-0.5b-performer-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-performer-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs, vinculado a Hoosha AI) ha sustituido quirúrgicamente los bloques de atención del decodificador por una implementación de atención subcuadrática `performer_attention` (Performer, FAVOR+) procedente del registro `ATTENTION_REGISTRY` de NeuralOps. El objetivo no es ofrecer un modelo de producción, sino servir de banco de pruebas para estudiar cómo afecta la sustitución de atención cuadrática por atención lineal aproximada en un transformer causal pequeño y cómo se recupera la calidad mediante destilación de conocimiento.

El modelo conserva la arquitectura base de Qwen2.5-0.5B (transformer decoder-only, 0,5 mil millones de parámetros, GQA con 14 cabezas de consulta y 2 de clave/valor, `head_dim=64`, `hidden_size=896`) y aplica un patrón híbrido `hybrid_3_1`: 18 de las 24 capas usan `performer_attention` y 6 capas ancla mantienen atención cuadrática completa en los índices 3, 7, 11, 15, 19 y 23. Tras dos etapas de destilación de conocimiento sobre WikiText-2, la perplejidad de validación pasa de 2549,43 (post-cirugía, sin entrenar) a 102,92.

Su relevancia es metodológica: documenta de forma reproducible el coste inmediato de reemplazar atención cuadrática por aproximaciones lineales y la eficacia de la destilación por capas para recuperar representaciones, un procedimiento útil para investigadores que exploran alternativas de atención eficiente en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con atencion híbrida `performer_attention` (FAVOR+) en 18/24 capas y atencion cuadratica en 6 capas ancla |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso `seq_len=512`; el contexto nativo de Qwen2.5-0.5B no se declara en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, 124,03 MB; solo pesos de atencion, requiere el modelo base) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B: un transformer decoder-only con 24 capas, 14 cabezas de consulta y 2 cabezas KV (GQA), `head_dim=64` y `hidden_size=896`. Sobre esa base se aplica una cirugía de atención con patrón `hybrid_3_1` mediante `QwenAttentionAdapter`, que mapea las proyecciones de `Qwen2Attention` con expansión automática de cabezas KV (14:2) y respeta el contrato de proyección de salida única (`o_proj`). El módulo `PerformerAttention` implementa Fast Attention via Positive Orthogonal Random Features (FAVOR+), soporta modo causal autoregresivo, bidireccional, cross-attention y GQA nativo; no usa RoPE de forma nativa según la tabla de capacidades del módulo.

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre `Salesforce/wikitext` (`wikitext-2-raw-v1`). La etapa 1 (alineación con backbone congelado) ejecutó 102 pasos en 54,4 s con `lm_head` desactivado y pérdida MSE y coseno por capas (peso 0,25). La etapa 2 (destilación de representaciones multicapa) ejecutó 234 pasos en 125,5 s con MSE y coseno por capas (peso 0,50). En total, 336 pasos en 180,3 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 13 892 MB en FP16 autocast y parámetros maestros en FP32. La perplejidad causal previa a la destilación era 2549,43 y la final 102,92 (delta de -2446,51).

## Capacidades

- Generación de texto causal autoregresiva en inglés.
- Atención causal soportada por el módulo `performer_attention` (FAVOR+), con aproximación lineal al coste cuadrático.
- Soporte de GQA nativo en el módulo de atención (14 cabezas de consulta, 2 KV).
- Capacidad de cross-attention y atención bidireccional a nivel de módulo, aunque el checkpoint se distribuye para generación causal.
- Razonamiento, código, matemáticas y tool calling: heredados potencialmente del modelo base Qwen2.5-0.5B, pero no verificados ni documentados en esta ficha tras la cirugía y la destilación.
- Multilingüismo: limitado a inglés según la etiqueta de idioma declarada.
- No se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Investigación en atención eficiente: el checkpoint permite medir el impacto real de sustituir atención cuadrática por FAVOR+ en un transformer pequeño, comparando perplejidad antes y después de la destilación con el modelo base.
- Reproducción de experimentos de cirugía de atención: el código de carga y el patrón `hybrid_3_1` documentados permiten replicar la sustitución de capas y estudiar configuraciones alternativas (por ejemplo, cambiar el número de capas ancla).
- Benchmarking de destilación de conocimiento: las métricas de las dos etapas (pasos, tiempo, pérdida) sirven como referencia para evaluar técnicas de alineación de representaciones por capas en modelos de menos de 1 000 millones de parámetros.
- Prototipado educativo: modelo pequeño (0,5 B) y licencia MIT que facilitan demostraciones de atención subcuadrática en entornos con recursos limitados.
- Evaluación de latencia y memoria: útil para comparar el consumo de memoria y el throughput de atención lineal frente a atención cuadrática en GPUs de consumo, aunque no se publican cifras de inferencia.
- Generación de texto de baja exigencia en inglés: tareas de completado o continuación de texto donde la perplejidad de 102,92 en WikiText-2 sea aceptable, siempre que se acepte la degradación frente al modelo base.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Causal Language Modeling | `Salesforce/wikitext` (`wikitext-2-raw-v1`, validation) | Perplejidad | 102,92 | No |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,5 B de parámetros en FP16 el peso ronda 1 GB, más overhead de activaciones y caché KV. El pico de VRAM durante el entrenamiento fue de 13 892 MB (FP16 autocast con maestros FP32).
- GPU recomendadas: no disponibles en la ficha; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM debería poder ejecutar el modelo en FP16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no hay mediciones publicadas.
- Opciones de despliegue: la carga documentada usa `transformers` + `safetensors` con el script `apply_qwen_attention_surgery`, o la API `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; dado que el checkpoint solo contiene pesos de atención y requiere cirugía previa, estos motores no funcionarían sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-performer-attention-wikitext2` | 0,5 B | No disponible | 102,92 | MIT | Hugging Face (checkpoint de atención) |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5 B | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face |
| Alternativas de atención eficiente en modelos pequeños | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con otros modelos de atención subcuadrática.

## Limitaciones y advertencias

- El checkpoint contiene únicamente `attention_weights.safetensors` (124,03 MB); no es un modelo autónomo y requiere cargar `Qwen/Qwen2.5-0.5B` y aplicar la cirugía de atención antes de cargar los pesos.
- La perplejidad de 102,92 en WikiText-2 es sustancialmente peor que la de un modelo de 0,5 B bien entrenado en inglés; el checkpoint está pensado para experimentación, no para producción.
- El entrenamiento se limitó a WikiText-2 con `seq_len=512`, por lo que el rendimiento fuera de ese dominio y con secuencias más largas no está validado.
- Idioma limitado a inglés; no hay evaluación multilingüe.
- La atención FAVOR+ es una aproximación; puede introducir errores en tareas que requieren recuperación exacta de información en contexto largo.
- No se documentan evaluaciones de sesgo, alucinación ni seguridad.
- La licencia MIT permite uso comercial, pero la calidad del modelo y la dependencia de scripts externos (`NeuralOps`) deben tenerse en cuenta antes de desplegarlo.
- No se declara compatibilidad con motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita su integración en pipelines de producción.
- El autor declara la métrica de perplejidad como no verificada (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-performer-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
