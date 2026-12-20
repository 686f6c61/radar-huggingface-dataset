# tahamajs/qwen-2.5-0.5b-alibi-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-alibi-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se ha realizado una "cirugía de atención": 18 de las 24 capas del decoder han sido reemplazadas por el operador `ALiBiAttention` de la librería NeuralOps, mientras que las 6 capas restantes conservan la atención softmax GQA original de Qwen2. El resultado es una topología híbrida 3:1 que busca combinar la eficiencia de la atención con sesgo lineal (ALiBi) con la capacidad de recuperación de las cabezas de inducción nativas.

Tras el transplante, el modelo fue sometido a una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), partiendo de una perplejidad cero-shot de 1.347.292,33 y alcanzando 95,07 en el split de validación. La perplejidad del profesor original (`Qwen/Qwen2.5-0.5B`) es 15,38, por lo que la brecha de calidad sigue siendo considerable.

El modelo es relevante como artefacto de investigación sobre atención subcuadrática y extrapolación de longitud en modelos compactos, no como un modelo listo para producción. Se distribuye con licencia MIT, en formato safetensors FP16 (1021,18 MB) más un adaptador, y requiere la librería `neuralops` para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido: 18/24 capas con `ALiBiAttention` (atención con sesgos lineales) y 6/24 capas con GQA softmax nativa de Qwen2 |
| Parametros totales | 535.364.224 (metadatos del Hub); la model card cita 494M para el base `Qwen/Qwen2.5-0.5B` |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el base Qwen2.5-0.5B soporta hasta 32.768 tokens; la evaluación se hizo a longitud 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en` en la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | MIT |
| Formato de pesos | Safetensors FP16 (1021,18 MB) + adaptador; repo de 1,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión oculta D=896, 14 cabezas de query, 2 cabezas KV, dimensión por cabeza 64). La cirugía sustituye la atención softmax por `ALiBiAttention` en los índices de capa `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]`, manteniendo la GQA nativa en `[3, 7, 11, 15, 19, 23]` como anclas de recuperación contextual. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y sin duplicar la proyección de salida. El operador ALiBi añade un sesgo aditivo por cabeza `bias[h, i, j] = -slope_h * (i - j)` en modo causal, sin embeddings posicionales, y delega el manejo de RoPE (theta = 1.000.000) a un adaptador.

La destilación se ejecutó en una RTX 3090 de 24 GB con caché offline de representaciones (0 MB de VRAM del profesor). La etapa 1 (30% del presupuesto, 116 pasos) congela embeddings, MLPs y `lm_head`, entrenando solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0) y una pérdida por capa de MSE más 0.25 veces (1 - coseno). La etapa 2 (70% del presupuesto, 267 pasos) aplica destilación end-to-end de representaciones con el peso coseno elevado a 0.50 y lr=6.0e-5. El kernel de atención tiene despacho en tres niveles: CUDA, Triton y PyTorch.

## Capacidades

- Generación de texto causal autoregresiva en inglés, heredada del base Qwen2.5-0.5B.
- Atención con sesgo lineal (ALiBi) en 18 de 24 capas, orientada a extrapolación de longitud y coste subcuadrático.
- Soporte de GQA en las capas transplantadas (expansión de 2 a 14 cabezas KV).
- Capacidad conversacional declarada en los tags del Hub (`conversational`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- El modelo está pensado como checkpoint de investigación sobre atención; no se declaran capacidades adicionales más allá de las del base.

## Casos de uso

- Investigación sobre atención subcuadrática: permite comparar empíricamente el efecto de sustituir atención softmax por ALiBi en un modelo compacto, usando la perplejidad en WikiText-2 como métrica de referencia frente al profesor (95,07 frente a 15,38).
- Estudio de extrapolación de longitud: al eliminar embeddings posicionales y usar sesgos lineales, el checkpoint sirve para experimentos controlados sobre degradación de perplejidad a longitudes superiores a las de entrenamiento.
- Banco de pruebas de técnicas de destilación: la telemetría publicada (perplejidad cero-shot de 1.347.292,33 antes de destilar y 95,07 después) lo convierte en un caso reproducible para validar protocolos de destilación de representaciones ocultas.
- Evaluación de topologías híbridas: la proporción 3:1 entre capas ALiBi y capas GQA nativas permite estudiar el compromiso entre eficiencia y capacidad de recuperación de cabezas de inducción.
- Integración en pipelines de la librería NeuralOps: sirve como ejemplo funcional de `QwenAttentionAdapter` y del despacho de kernels CUDA/Triton/PyTorch en producción experimental.
- Docencia y divulgación: útil para ilustrar en un modelo de 0,5B cómo una intervención quirúrgica sobre la atención colapsa la perplejidad y cómo la destilación recupera parte del rendimiento.
- No se recomienda su uso en atención al cliente, generación de código en producción ni tareas que requieran calidad cercana al base, dada la brecha de perplejidad de casi 6,2 veces respecto al profesor.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados por el Hub). Evaluación en WikiText-2 (`wikitext-2-raw-v1`), split de validación, longitud de secuencia 512, batch_size 8, grad_accum 4, sobre RTX 3090 de 24 GB.

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad cero-shot del estudiante tras la cirugía | 1.347.292,33 | Inmediatamente después del transplante de 18/24 capas |
| Perplejidad del estudiante tras destilación | 95,07 | Tras destilación en dos etapas de representaciones ocultas |
| Delta absoluto de perplejidad | -1.347.197,26 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,99% | Recuperación desde el pico cero-shot |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB solo de pesos (1021,18 MB), más overhead de activaciones y caché KV; el repo completo ocupa 1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; el autor usó una NVIDIA GeForce RTX 3090 (24 GB) para la destilación.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650 Super, RTX 3050, RTX 4060, RTX 4090, etc.), siempre que se instale la librería `neuralops` con soporte CUDA/Triton.
- Opciones de despliegue: la librería `neuralops` es el único backend documentado; no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-alibi-wikitext2` | 535M (494M base) | No disponible (evaluado a 512) | 95,07 (validación, seq 512) | MIT | Hugging Face, requiere `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | Hasta 32.768 tokens | 15,38 (validación, seq 512) | Apache 2.0 (según el repo original) | Hugging Face, transformers |
| `Qwen/Qwen2.5-1.5B` | 1.540M | Hasta 32.768 tokens | No disponible en esta ficha | Apache 2.0 (según el repo original) | Hugging Face, transformers |
| `meta-llama/Llama-3.2-1B` | 1.240M | 128.000 tokens | No disponible en esta ficha | Llama 3.2 Community License | Hugging Face, transformers |

La comparativa se limita a parámetros, contexto y licencia porque no se han publicado resultados de perplejidad comparables para las alternativas en la información disponible. El checkpoint destilado queda muy por detrás del profesor en calidad de modelado del lenguaje (95,07 frente a 15,38), lo que refleja el coste de la cirugía de atención.

## Limitaciones y advertencias

- Brecha de calidad frente al profesor: la perplejidad en WikiText-2 es 95,07 frente a 15,38, es decir, unas 6,2 veces peor; no es un sustituto directo de `Qwen/Qwen2.5-0.5B`.
- Riesgo de alucinación elevado: con esa perplejidad, la generación libre puede producir texto incoherente o incorrecto con frecuencia.
- Sesgos: no se documentan análisis de sesgo; al derivar de Qwen2.5-0.5B y entrenarse solo con WikiText-2, hereda los sesgos del corpus y del modelo base.
- Idioma: la model card declara únicamente inglés; no hay evidencia de capacidades multilingües tras la destilación.
- Contexto: aunque ALiBi está orientada a extrapolación de longitud, no se han publicado evaluaciones por encima de 512 tokens; no debe asumirse el contexto de 32.768 tokens del base.
- Dependencia de software: requiere la librería `neuralops` y su adaptador `QwenAttentionAdapter`; no es cargable con `transformers` estándar ni con backends convencionales.
- Licencia MIT: permisiva para uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según el repositorio original) que conviene revisar antes de redistribuir.
- Estado experimental: 182 descargas y 0 likes en el Hub; los resultados de benchmarks están marcados como no verificados (`verified: false`).
- Uso en producción desaconsejado: el autor lo presenta como artefacto de investigación sobre atención y destilación, no como modelo listo para despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-alibi-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de ALiBiAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/alibi.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
