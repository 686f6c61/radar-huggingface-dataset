# tahamajs/qwen-2.5-0.5b-lola-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-lola-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor ha sustituido 18 de las 24 capas de atención del decodificador por el operador `lola_attention` (`LoLAAttention`: low-rank linear attention con caché dispersa) de la librería NeuralOps, manteniendo las 6 capas restantes con la atención GQA nativa de Qwen2. El resultado es un modelo híbrido 3:1 de 481,69 millones de parámetros y 24 capas, con embeddings posicionales rotatorios (RoPE) y soporte de GQA.

Forma parte del programa "Attention Surgery Zoo" de Hoosha AI, un banco de pruebas controlado para comparar arquitecturas de atención sobre una misma base. Tras el transplante, el autor aplica una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), partiendo de una perplejidad cero-shot de 342 001,00 y llegando a 78,79 en la partición de validación, frente a los 15,38 del modelo profesor.

Su relevancia es fundamentalmente metodológica: permite evaluar empíricamente si una atención subcuadrática de bajo rango puede sustituir a la atención softmax completa en un LM causal compacto, y documenta el coste real (en perplejidad y presupuesto de destilación) de hacerlo. No es un checkpoint pensado para producción, sino como referencia reproducible dentro de un zoo de arquitecturas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (Qwen2 base) con 18/24 capas usando `LoLAAttention` (low-rank linear attention con caché dispersa) y 6/24 capas con GQA softmax nativa; ratio de cirugía `hybrid_3_1` |
| Parametros totales | 481.690.240 (metadatos del Hub); el modelo base Qwen2.5-0.5B se cita en la model card con 494M |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible de forma explícita; la evaluación de destilación y perplejidad se realiza a longitud de secuencia 512 |
| Tipos de cuantizacion | No disponible (el repo empaqueta pesos completos FP16 de 918,81 MB más un adaptador) |
| Idiomas soportados | Entrenado/evaluado en inglés (`language: en`); el campo de idiomas del Hub figura como no disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` (librería `neuralops`); pesos completos FP16 más adaptador; tamaño del repositorio 1,0 GB |

Detalles adicionales de arquitectura declarados en la model card:

| Parametro | Valor |
|---|---|
| Capas totales | 24 |
| Dimensión del modelo ($D$) | 896 |
| Cabeceras de consulta ($H_q$) | 14 |
| Cabeceras KV ($H_{kv}$) | 2 (GQA) |
| Dimensión por cabecera ($d_h$) | 64 |
| RoPE theta | 1 000 000 |
| Capas transplantadas | Índices 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22 |
| Capas nativas GQA (anclas) | Índices 3, 7, 11, 15, 19, 23 |
| Despacho de kernel | CUDA / Triton / PyTorch (3 niveles) |
| Modelo base | `Qwen/Qwen2.5-0.5B` |

## Arquitectura y entrenamiento

El punto de partida es `Qwen/Qwen2.5-0.5B`, un decodificador transformer causal con 24 bloques, GQA con 14 cabeceras de consulta y 2 de clave-valor, RoPE con theta de 1 000 000 y atención softmax estándar. Sobre esa base, NeuralOps aplica una "cirugía de atención" determinista con ratio `hybrid_3_1`: en 18 de las 24 capas (el 75 %) se reemplaza el bloque de atención por `LoLAAttention` envuelto en `QwenAttentionAdapter`, y en las 6 restantes (25 %) se conserva la GQA softmax preentrenada para mantener el enrutamiento contextual global y las cabeceras de inducción y recuperación. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` exactos del profesor, sin proyecciones de salida duplicadas y con expansión de cabeceras KV de 2 a 14, evitando el colapso por proyecciones no inicializadas.

`LoLAAttention` combina atención lineal de bajo rango con un subsistema de caché dispersa de tres niveles (reciente, dispersa y de bajo rango). Un detalle técnico relevante: las cachés solo se activan durante la decodificación autorregresiva (cuando `N_q == 1`); en prefill y entrenamiento se omiten para preservar la máscara causal y evitar desajustes de dimensiones.

El entrenamiento posterior es una destilación de representaciones ocultas en dos etapas, ejecutada con la arquitectura de caché offline de representaciones de NeuralOps sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM de profesor en GPU. La etapa 1 congela el tronco (embeddings, MLPs y `lm_head`) y entrena solo los módulos `self_attn` y las normalizaciones de capa, con un presupuesto del 30 % (123 pasos), pesos maestros en FP32, AMP FP16 con `GradScaler`, AdamW con `lr=2.0e-4` y `weight_decay` (el valor de `weight_decay` no queda recogido en la información disponible). Los detalles de la etapa 2 no están disponibles en la model card tal como se ha proporcionado.

## Capacidades

- Generación de texto causal autorregresiva en inglés, con soporte de conversación (`pipeline_tag: text-generation`, etiquetas `conversational` y `text-generation`).
- Atención lineal subcuadrática en el 75 % de las capas, pensada para reducir el coste asintótico de la atención en decodificación larga.
- Soporte de GQA y RoPE, heredados del modelo base.
- Decodificación con caché de tres niveles (reciente, dispersa y de bajo rango) activada únicamente cuando el número de tokens de consulta es 1.
- Función principal en el repositorio: servir como variante de referencia en un banco de pruebas comparativo de arquitecturas de atención, no como asistente generalista.
- Capacidades de razonamiento, código, matemáticas, visión, audio, tool calling, function calling o modo de razonamiento extendido: no disponibles / no declaradas en la información proporcionada.
- Multilingüismo: no disponible; la model card declara únicamente inglés.

## Casos de uso

- Evaluación comparativa de arquitecturas de atención: el checkpoint se integra en el Attention Zoo Leaderboard para contrastar `lola_attention` frente a otras sustituciones sobre el mismo Qwen2.5-0.5B, con métricas homogéneas (perplejidad en WikiText-2) y protocolo de destilación idéntico.
- Investigación sobre cirugía de atención y ratios híbridos: permite reproducir el efecto de sustituir 18/24 capas frente a configuraciones alternativas y medir cuánto rendimiento se pierde o se recupera con destilación de representaciones.
- Docencia y divulgación técnica: sirve como ejemplo reproducible y de pequeño tamaño de cómo se implementa atención lineal de bajo rango con caché dispersa en un LM causal real, con el código fuente publicado en `neuralops/layers/adaptive/lola_attention.py`.
- Validación de pipelines de destilación offline: el autor documenta el uso de la caché offline de representaciones con 0 MB de VRAM de profesor; el checkpoint funciona como caso de prueba de ese flujo sobre hardware de consumo (RTX 3090 de 24 GB).
- Experimentación en entornos de pocos recursos: con ~0,48 B parámetros y pesos FP16 de 918,81 MB, cabe en GPUs de consumo y permite iterar rápidamente sobre variantes sin infraestructura de clúster.
- Estudio de estabilidad numérica tras transplantes quirúrgicos: el salto de perplejidad de 15,38 (profesor) a 342 001,00 (cero-shot post-cirugía) y su recuperación al 99,98 % tras destilación lo convierten en un caso de referencia para analizar inicialización de proyecciones y colapso de representaciones.
- Generación de texto en inglés para pruebas de integración: el modelo conserva el pipeline `text-generation` y puede ejecutarse en pruebas de humo de servidores de inferencia, aunque con calidad sustancialmente inferior a la del modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados, `verified: false`) en la model card y en el model-index:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia con GQA softmax exacta |
| Perplejidad del estudiante cero-shot tras la cirugía | 342 001,00 | Inmediatamente después del transplante de 18/24 capas |
| Perplejidad del estudiante tras destilación en dos etapas | 78,79 | Métrica declarada en el model-index ("WikiText-2 Post-KD Perplexity") |
| Delta absoluto de perplejidad | -341 922,20 | Variación lograda mediante destilación |
| Reducción relativa de perplejidad | 99,98 % | Recuperación respecto al pico cero-shot |

Condiciones de medida declaradas: WikiText-2 (`wikitext-2-raw-v1`), partición de validación, longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, sobre NVIDIA GeForce RTX 3090 de 24 GB, tarea Causal Language Modeling. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,0 GB y pesa 918,81 MB en FP16, por lo que la inferencia en FP16 requiere aproximadamente 1,0-1,5 GB de VRAM contando cachés de activación a 512 tokens; con cuantización no disponible, no se pueden dar cifras para int8/int4.
- GPU recomendadas: el autor documenta entrenamiento y evaluación en NVIDIA GeForce RTX 3090 (24 GB) con 0 MB de VRAM de profesor en GPU. Para inferencia, cualquier GPU con 2 GB o más de VRAM es suficiente según el tamaño; en el cluster no se han publicado configuraciones adicionales.
- Cabe en GPU de consumo: sí, incluida la RTX 3090 citada por el autor y modelos de gama baja con 4 GB o más de VRAM en FP16 (estimación basada en el tamaño de pesos, no verificada por el autor).
- Opciones de despliegue: la librería de referencia es `neuralops`, con despacho de kernel CUDA / Triton / PyTorch en tres niveles. No se ha documentado soporte para vLLM, llama.cpp, Ollama o TGI, y al tratarse de una arquitectura con operador personalizado (`LoLAAttention`) no se debe asumir compatibilidad directa con runtimes estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-lola-attention-wikitext2` | 481,69 M | No disponible (evaluado a 512) | 78,79 (post-destilación) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (modelo base/profesor) | 494 M | 32 768 | 15,38 (según la model card del derivado) | Apache 2.0 | Hugging Face, amplio soporte en llama.cpp, vLLM, Ollama |
| Otras variantes de la Attention Zoo (p. ej. futuros checkpoints `lola_attention` o alternativas) | No disponible | No disponible | No disponible | MIT en los checkpoints del zoo | Leaderboard `Hooshaai/Attention-Zoo-Leaderboard` |

No se dispone en la información proporcionada de resultados de modelos de la misma categoría (0,5 B de parámetros) fuera del ecosistema Qwen2.5 evaluados en el mismo protocolo, por lo que la comparación cuantitativa se limita al profesor y al modelo derivado.

## Limitaciones y advertencias

- Degradación de calidad notable: la perplejidad post-destilación (78,79) es más de cinco veces la del profesor (15,38), por lo que este checkpoint no debe usarse como sustituto del Qwen2.5-0.5B original en tareas reales.
- Inestabilidad inicial tras la cirugía: la perplejidad cero-shot de 342 001,00 muestra que el transplante sin destilación produce colapso; cualquier uso debe emplear los pesos ya destilados y empaquetados, no una reconstrucción manual.
- Licencia: el modelo derivado es MIT, pero el modelo base Qwen2.5-0.5B se distribuye bajo Apache 2.0; conviene verificar el cumplimiento de las condiciones de atribución del base model en despliegues comerciales.
- Idioma: solo inglés declarado; no hay datos sobre rendimiento multilingüe. No se recomienda su uso en español sin evaluación previa.
- Sesgos y alucinación: no se han publicado análisis de sesgos; al ser un modelo de 0,5 B destilado con pérdida de calidad frente al profesor, el riesgo de alucinación es presumiblemente elevado, aunque no hay datos cuantitativos disponibles.
- Compatibilidad de despliegue limitada: depende de `neuralops` y de un operador de atención personalizado que solo activa sus cachés con `N_q == 1`; los runtimes de inferencia convencionales no están soportados de forma declarada.
- Métricas no verificadas: el único resultado del model-index figura con `verified: false` y es un dato declarado por el autor sobre una única partición de WikiText-2, sin benchmarks de tareas descendentes (razonamiento, código, matemáticas).
- Detalles de entrenamiento incompletos: la etapa 2 de la destilación y el valor exacto de `weight_decay` no aparecen en la información disponible, lo que dificulta la reproducción exacta.
- Longitud de contexto: no se documenta soporte de contexto; las evaluaciones se hicieron a 512 tokens y no se debe asumir el contexto de 32 768 del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-lola-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Leaderboard del Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de resultados brutos: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `LoLAAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/lola_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
