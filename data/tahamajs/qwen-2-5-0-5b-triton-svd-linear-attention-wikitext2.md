# tahamajs/qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder por el modulo `triton_svd_linear_attention` del registro `ATTENTION_REGISTRY` de NeuralOps. El objetivo es evaluar atención subcuadrática (atención lineal acelerada con Triton y proyecciones SVD de bajo rango) sobre un transformer preentrenado, midiendo la degradación y la recuperación tras destilación de conocimiento en dos etapas sobre WikiText-2.

El modelo lo publica el autor `tahamajs` (colectivo de investigación open source Hoosha AI) y no es un modelo de propósito general: es un artefacto de investigación sobre topologías de atención híbridas. La relevancia radica en que documenta de forma reproducible el coste de reemplazar atención cuadrática por atención lineal en un modelo de 0,5B y la eficacia de la destilación por capas para recuperar perplejidad (de 174088,24 a 86,79 en validación de WikiText-2).

El checkpoint se distribuye solo con los pesos de atención (`attention_weights.safetensors`, 57,16 MB) y requiere aplicar la cirugía de atención sobre el modelo base Qwen2.5-0.5B antes de cargarlos, usando la librería `neuralops`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 con atencion hibrida: 18/24 capas con `triton_svd_linear_attention` y 6/24 capas con atencion cuadratica completa (indices 3, 7, 11, 15, 19, 23); patron `hybrid_3_1` |
| Parametros totales | 0,5B (heredados del modelo base Qwen2.5-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la destilacion uso `seq_len=512`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 57,16 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con 24 capas, `hidden_size=896`, 14 cabezas de query, 2 cabezas KV (`head_dim=64`) y GQA. Sobre esa base se aplica una cirugia de atención con el patron `hybrid_3_1`: se trasplantan 18 de las 24 capas al modulo `TritonSVDLinearAttention`, que implementa atención lineal con proyecciones SVD de bajo rango aceleradas con Triton, soporte causal, bidireccional y cross-attention. Las 6 capas restantes conservan atención cuadrática completa como anclas. El adaptador `QwenAttentionAdapter` gestiona la expansión de cabezas KV (7x donde es necesario) y el contrato de `o_proj` único. El modulo declara soporte nativo de GQA como "No" y RoPE como "N/A".

Tras la cirugia, el modelo colapsa: la perplejidad causal zero-shot en `wikitext-2-raw-v1` (split de validación) es de 174088,24. Se aplica entonces una destilación de conocimiento en dos etapas desde el modelo base: la etapa 1 (alineamiento con backbone congelado, 108 pasos, 54,4 s) omite `lm_head` y usa MSE y coseno por capa sobre estados ocultos con peso 0,25; la etapa 2 (destilación multi-capa de representaciones, 344 pasos, 125,7 s) repite el esquema con peso 0,50. En total, 452 pasos en 180,3 s con `seq_len=512`, `grad_accum=4` y `topk=64`. El resultado es una perplejidad final de 86,79, con un delta de -174001,45. El pico de VRAM durante el entrenamiento fue de 11680 MB en FP16 con autocast y parametros maestros en FP32.

## Capacidades

- Generacion de texto autoregresiva causal (pipeline `text-generation`).
- Atencion lineal subcuadratica en 18 de las 24 capas, con proyecciones SVD de bajo rango y kernels Triton.
- Soporte de atencion causal, bidireccional y cross-attention en el modulo de atencion sustituido.
- Capacidad de generacion en ingles (unico idioma declarado).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio, modo de razonamiento ni etiquetas think.
- El modelo no esta pensado como asistente conversacional afinado; las capacidades de chat del Qwen2.5-0.5B original no se garantizan tras la cirugia y la destilacion.

## Casos de uso

- Investigacion en atencion subcuadratica: banco de pruebas reproducible para medir el impacto de sustituir atencion cuadratica por atencion lineal en un transformer preentrenado de 0,5B, con metricas de perplejidad antes y despues de la destilacion.
- Validacion de kernels Triton: el checkpoint permite comparar el rendimiento y la correccion numerica de `TritonSVDLinearAttention` frente a la atencion Qwen2 original en un modelo real, no sintetico.
- Estudio de destilacion por capas: los datos de telemetria (dos etapas, pesos de MSE y coseno, pasos y tiempos) sirven para reproducir y comparar estrategias de recuperacion tras cirugia de arquitectura.
- Desarrollo de la libreria NeuralOps: ejemplo de integracion de `load_surgeried_model` y del registro `ATTENTION_REGISTRY` para cargar checkpoints con pesos de atencion parciales.
- Experimentos de eficiencia en contextos largos: al reducir el coste de atencion en 18 capas, el modelo es un candidato para probar escalado de longitud de secuencia en GPUs modestas, aunque la longitud de contexto soportada no esta documentada.
- Docencia y divulgacion: caso practico de como una modificacion arquitectonica degrada drasticamente un modelo (perplejidad de 174088,24) y como la destilacion de representaciones recupera parte del rendimiento.

## Benchmarks y rendimiento

| Metrica | Dataset | Split | Valor | Verificado |
|---|---|---|---|---|
| Perplejidad (causal LM) | Salesforce/wikitext (`wikitext-2-raw-v1`) | validation | 86,79 | No (declarado por el autor) |

Datos adicionales de telemetria del autor:

| Metrica | Valor |
|---|---|
| Perplejidad pre-destilacion (etapa 0) | 174088,24 |
| Perplejidad post-destilacion | 86,79 |
| Delta de perplejidad | -174001,45 |
| Pasos totales de optimizacion | 452 |
| Tiempo total de optimizacion | 180,3 s |
| Pico de VRAM en entrenamiento | 11680 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 0,5B parametros, por lo que en FP16 ronda 1 GB de pesos mas overhead de activaciones y KV cache. El pico de 11680 MB corresponde al entrenamiento con destilacion, no a inferencia.
- GPU recomendadas: no disponible. Cualquier GPU con al menos 2-3 GB de VRAM deberia poder cargar el modelo en FP16, pero no hay datos oficiales.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna (GTX 1660, RTX 3060, RTX 4090, etc.), aunque no esta documentado.
- Opciones de despliegue: la model card solo documenta la carga mediante la libreria `neuralops` (`load_surgeried_model`) o mediante `transformers` mas `apply_qwen_attention_surgery` y carga manual de `attention_weights.safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; estos motores probablemente no soporten el modulo de atencion personalizado sin adaptaciones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2` | 0,5B | no disponible | 86,79 (validacion) | MIT | Hugging Face |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 0,5B | 32768 tokens (segun documentacion publica de Qwen2.5) | no disponible en la informacion proporcionada | Apache 2.0 (segun documentacion publica de Qwen2.5) | Hugging Face |
| Alternativas de atencion lineal/subcuadratica de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el modelo base no es posible con los datos proporcionados: la model card no incluye la perplejidad del Qwen2.5-0.5B original en WikiText-2, por lo que no se puede cuantificar cuanto rendimiento se pierde con la cirugia y la destilacion.

## Limitaciones y advertencias

- Artefacto de investigacion: no es un modelo listo para produccion; requiere aplicar una cirugia de atencion y cargar pesos parciales con codigo externo (`neuralops` y scripts de `qwen_zoo_train_mix`).
- Solo se distribuyen los pesos de atencion (57,16 MB); el resto de pesos se toman del modelo base Qwen2.5-0.5B, por lo que la licencia del modelo base (Apache 2.0 en Qwen2.5) puede aplicar en la practica ademas de la MIT declarada.
- Perplejidad de 86,79 en WikiText-2, un valor alto para un modelo de 0,5B, lo que indica degradacion significativa respecto al modelo original; no se ha publicado la cifra de referencia del base.
- Entrenado y evaluado solo en ingles; no hay datos de rendimiento multilingue.
- La destilacion se hizo con `seq_len=512` sobre WikiText-2; el comportamiento en contextos largos no esta validado ni documentado.
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento; no debe asumirse que conserve las capacidades conversacionales del Qwen2.5-0.5B original.
- El modulo de atencion declara `supports_gqa: No` y `supports_rope: N/A`, lo que puede afectar a la compatibilidad con el ecosistema de inferencia optimizada (vLLM, TensorRT-LLM, etc.).
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un modelo pequeno destilado sobre un corpus limitado (WikiText-2), es esperable un conocimiento factual muy limitado.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) y proceden del propio autor.
- El checkpoint fue creado y actualizado en fechas de 2026 segun los metadatos, lo que conviene tener en cuenta al citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-triton-svd-linear-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Politica de uso de IA del autor: https://tahamajlesi.me/ai-policy/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
