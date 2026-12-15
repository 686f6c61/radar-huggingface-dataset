# tahamajs/qwen-2.5-0.5b-full-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-full-attention-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` publicado por el autor tahamajs dentro del proyecto NeuralOps Attention Surgery Zoo. El modelo aplica una "cirugía de atención" sobre el transformer original: sustituye 18 de las 24 capas de atención del decoder (ratio híbrido 3:1) por el operador `FullAttention` de la librería NeuralOps, manteniendo las 6 capas restantes (índices 3, 7, 11, 15, 19 y 23) con la atención GQA nativa de Qwen2. Después se somete a una destilación de conocimiento en dos etapas sobre WikiText-2 para recuperar la calidad del modelo profesor.

El interés de este checkpoint es fundamentalmente experimental: sirve como referencia reproducible de cómo una intervención quirúrgica sobre los bloques de atención degrada drásticamente la perplejidad (de 15,38 a 460.802,45 en zero-shot) y hasta qué punto la destilación de representaciones ocultas puede recuperarla (hasta 215,59, una reducción relativa del 99,95 %). No es un modelo pensado para producción, sino una pieza de la "attention zoo" para estudiar topologías híbridas de atención en modelos causales compactos.

El modelo tiene 535.364.224 parámetros según los metadatos del Hub, se distribuye en safetensors con licencia MIT y se etiqueta para generación de texto en inglés. La longitud de contexto no está documentada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal (Qwen2) con cirugía de atención híbrida 3:1: 18/24 capas con operador `FullAttention` (NeuralOps) y 6/24 capas con GQA nativa de Qwen2 |
| Parametros totales | 535.364.224 (metadatos del Hub); la model card cita 494M para el modelo base Qwen2.5-0.5B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; la model card menciona "Full FP16 (1021.18 MB) + Adapter") |
| Idiomas soportados | Inglés (`language: en` en la model card; los metadatos del Hub no listan idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `neuralops`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión oculta D=896, 14 cabezas de query, 2 cabezas KV, dimensión por cabeza d_h=64, RoPE con theta=1.000.000) y aplica una topología `hybrid_3_1`: las capas [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `FullAttention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax preentrenada como anclas de enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador `FullAttention` es atención multi-cabeza escalada estándar (Vaswani et al., 2017) con soporte causal y despacho de kernels en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consistió en una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con caché offline de representaciones (0 MB de VRAM para el profesor). La etapa 1 (30 % del presupuesto, 117 pasos) congela el backbone y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0), pesos maestros FP32 con AMP FP16 y GradScaler, minimizando una pérdida por capa de MSE más 0,25·(1 − coseno entre estados ocultos del estudiante y del profesor). La etapa 2 (70 % del presupuesto, 269 pasos) aplica destilación end-to-end de representaciones con una pérdida de alineación por capa más estricta.

## Capacidades

- Generación de texto autoregresiva causal en inglés.
- Razonamiento de conversación y generación de respuestas multi-turno (pipeline `text-generation`, tag `conversational`).
- Soporte de atención causal con RoPE y GQA en las capas ancla.
- Capacidades heredadas del modelo base Qwen2.5-0.5B (código, matemáticas básicas, tool calling, agentes) no verificadas en este checkpoint tras la cirugía y la destilación.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- No se documenta soporte multilingüe más allá del inglés.

## Casos de uso

- Investigación en topologías de atención híbridas: el checkpoint permite reproducir y comparar el efecto de sustituir capas GQA por operadores `FullAttention` en un modelo causal de 0,5B, usando la perplejidad en WikiText-2 como métrica de control.
- Estudio de destilación de representaciones ocultas: sirve como caso de referencia para medir cuánta calidad se recupera con destilación en dos etapas tras una intervención quirúrgica que degrada la perplejidad en más de cuatro órdenes de magnitud.
- Banco de pruebas para kernels de atención: al integrar el operador `FullAttention` con despacho CUDA/Triton/PyTorch, puede usarse para validar implementaciones de atención en modelos pequeños antes de escalar a tamaños mayores.
- Docencia y divulgación sobre cirugía de modelos: ilustra de forma cuantificada qué ocurre al reemplazar bloques de atención preentrenados y cómo se diseña un protocolo de recuperación.
- Experimentos de ablación de ratio híbrido: la estructura 3:1 (18 capas transplantadas frente a 6 ancla) permite comparar con otras configuraciones del mismo zoo de atención.
- Prototipado de pipelines de generación de texto en inglés con requisitos mínimos de VRAM, siempre que se acepte la calidad reducida del checkpoint (perplejidad 215,59 frente a 15,38 del modelo base).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre WikiText-2 (`wikitext-2-raw-v1`, split de validación, longitud de secuencia 512, batch_size=8, grad_accum=4, RTX 3090 24 GB):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad zero-shot del estudiante tras la cirugía | 460.802,45 | Inmediatamente después del transplante de 18/24 capas |
| Perplejidad tras destilación en dos etapas | 215,59 | Métrica declarada en el model-index |
| Delta absoluto de perplejidad | -460.586,86 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,95 % | Recuperación desde el pico zero-shot |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,0 GB de pesos (la model card indica 1021,18 MB en FP16) más overhead de activaciones y caché KV; el repo ocupa 1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16; el autor realizó la destilación en una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, y previsiblemente en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: la librería declarada es `neuralops`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y la dependencia de los operadores personalizados `FullAttention` y `QwenAttentionAdapter` puede impedir la carga directa en runtimes estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-full-attention-wikitext2` | 535.364.224 | No disponible | 215,59 (autor, no verificado) | MIT | Hugging Face (88 descargas) |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 494M | No disponible en la informacion | 15,38 (referencia del autor) | No disponible en la informacion | Hugging Face |
| Otras variantes del Attention Surgery Zoo | No disponible | No disponible | No disponible | MIT (según el proyecto) | No disponible en la informacion |

## Limitaciones y advertencias

- La perplejidad en WikiText-2 (215,59) es catorce veces peor que la del modelo base (15,38); la calidad de generación es muy inferior a la de `Qwen/Qwen2.5-0.5B` y no es apta para producción sin una evaluación adicional.
- El resultado de perplejidad está declarado por el autor y marcado como no verificado en el model-index.
- La carga del modelo depende de la librería `neuralops` y de operadores personalizados (`FullAttention`, `QwenAttentionAdapter`), lo que limita la portabilidad a runtimes estándar.
- Solo se documenta inglés como idioma; no hay evaluación multilingüe.
- La longitud de contexto no está documentada; no debe asumirse la ventana nativa de Qwen2.5.
- No hay datos sobre sesgos, alucinación o evaluación de seguridad específicos de este checkpoint.
- La licencia MIT permite uso comercial, pero el modelo base y los operadores de terceros pueden tener condiciones adicionales no detalladas en la información disponible.
- El checkpoint está pensado para investigación en cirugía de atención, no como sustituto del modelo base en aplicaciones reales.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-full-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `FullAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/dense/full_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
