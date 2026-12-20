# tahamajs/qwen-2.5-0.5b-decay-linear-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-decay-linear-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atención del decoder (disposición híbrida 3:1) por el operador `DecayLinearAttention` de la librería NeuralOps, una atención lineal con decaimiento exponencial dependiente de los datos y puerta (*gating*). El objetivo es reducir la complejidad cuadrática de la atención a un régimen subcuadrático manteniendo 6 capas con GQA softmax nativas como anclas de recuperación contextual.

Tras la cirugía, el modelo se sometió a una destilación de conocimiento en dos etapas sobre WikiText-2, partiendo de una perplejidad catastrófica de 535.483,80 y recuperando hasta 374,42. Es un artefacto de investigación sobre arquitecturas de atención eficientes, no un modelo listo para producción: la brecha frente al profesor (15,38 de perplejidad) sigue siendo de más de dos órdenes de magnitud.

El interés actual reside en que sirve como banco de pruebas reproducible para técnicas de *attention surgery* y destilación de representaciones ocultas en modelos pequeños, con licencia MIT y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen2.5-0.5B con topología híbrida 3:1: 18/24 capas con `DecayLinearAttention` (gated) y 6/24 con GQA softmax nativa |
| Parametros totales | 535.590.520 (metadatos del Hub); el modelo base declara 494M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B soporta 32.768 tokens; la evaluación se hizo a longitud de secuencia 512) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo) |
| Idiomas soportados | inglés (`en` en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo, 1021,62 MB, más un adaptador) |

## Arquitectura y entrenamiento

Se parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión oculta D=896, H_q=14 cabezas de consulta, H_kv=2 cabezas KV, d_h=64). La cirugía sustituye las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] por `DecayLinearAttention` envuelta en `QwenAttentionAdapter`, y conserva las capas [3, 7, 11, 15, 19, 23] con atención GQA softmax original para mantener el enrutamiento global y los mecanismos de recuperación. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con una única `o_proj` y expansión de cabezas KV de 2 a 14. El operador soporta causalidad autorregresiva, manejo de GQA y RoPE (theta = 1.000.000) mediante adaptador, con despacho de kernels en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consiste en destilación de representaciones ocultas en dos fases, ejecutada con la arquitectura de caché offline de representaciones de NeuralOps sobre una NVIDIA GeForce RTX 3090 de 24 GB y 0 MB de VRAM de profesor. La etapa 1 (30 % del presupuesto, 47 pasos) congela embeddings, MLPs y `lm_head` y entrena solo `self_attn` y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0), pesos maestros FP32 con AMP FP16 y pérdida MSE por capa más 0.25·(1 − coseno). La etapa 2 (70 % del presupuesto, 111 pasos) aplica destilación extremo a extremo sobre los 24 flujos residuales con lr=6.0e-5 y pérdida MSE + 0.50·(1 − coseno).

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Atención lineal subcuadrática en el 75 % de las capas, con decaimiento exponencial dependiente de los datos.
- Manejo de GQA y RoPE a través del adaptador de Qwen.
- Soporte de modo conversacional según los tags del Hub (`conversational`).
- Capacidad de tool calling, agentes, razonamiento multi-paso, matemáticas, código o visión: no disponible en la información proporcionada (el modelo base Qwen2.5-0.5B tiene algunas de estas capacidades, pero no hay evidencia de que sobrevivan a la cirugía y a la destilación).
- Capacidades multilingües: no disponibles; la model card declara únicamente inglés.

## Casos de uso

- Investigación en atención eficiente: comparar empíricamente el operador `DecayLinearAttention` frente a GQA softmax en un backbone pequeño y controlado, usando WikiText-2 como referencia reproducible.
- Benchmarking de técnicas de *attention surgery*: el checkpoint documenta el punto de partida (PPL 535.483,80 tras el transplante) y el resultado tras destilación (374,42), lo que permite evaluar nuevas estrategias de inicialización o destilación con la misma configuración.
- Estudio de destilación de representaciones ocultas: la pérdida combinada MSE + coseno por capa y el protocolo en dos etapas sirven como línea base para experimentos de alineación de subespacios.
- Pruebas de integración de la librería NeuralOps: validar el despacho de kernels CUDA/Triton/PyTorch y el adaptador `QwenAttentionAdapter` en un modelo real con pesos serializados.
- Análisis de la brecha profesor-alumno: cuantificar cuánta capacidad se pierde al sustituir atención softmax por atención lineal en modelos de 0,5B y qué capas ancla (las 6 GQA conservadas) resultan críticas.
- Docencia y divulgación: ejemplo compacto y de licencia permisiva para ilustrar el compromiso entre complejidad computacional y calidad de modelado del lenguaje.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y la model card, medidos sobre la partición de validación de WikiText-2 (`wikitext-2-raw-v1`) a longitud de secuencia 512, batch_size 8 y grad_accum 4, en una NVIDIA GeForce RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal |
| Perplejidad del alumno antes de destilación | 535.483,80 | Inmediatamente tras el transplante de 18/24 capas |
| Perplejidad del alumno tras destilación | 374,42 | Tras destilación de representaciones en dos etapas |
| Delta absoluto de perplejidad | −535.109,38 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,93 % | Recuperación respecto al pico posterior a la cirugía |

El resultado de 374,42 figura en el `model-index` con `verified: false`. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en FP16 para los pesos (1021,62 MB) más el adaptador y la caché KV; el modelo base tiene 535,6 M de parámetros.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM para FP16; el entrenamiento de destilación se realizó en una RTX 3090 de 24 GB con caché offline de representaciones y 0 MB de VRAM de profesor.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs integradas o CPU con cuantización, aunque no se publican pesos cuantizados.
- Opciones de despliegue: la librería `neuralops` es la vía nativa; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el operador `DecayLinearAttention` requeriría implementación específica en esos motores.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-decay-linear-attention-wikitext2` | 535,6 M | no disponible | 374,42 (validación, seq 512) | MIT | Hugging Face |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | 32.768 tokens | 15,38 (validación, seq 512) | Apache 2.0 (según el modelo base) | Hugging Face |
| Alternativas de atención lineal de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el profesor muestra una degradación de perplejidad de aproximadamente 24× (374,42 frente a 15,38), lo que sitúa al checkpoint fuera de rango de uso práctico para generación de texto de calidad. No se dispone de datos de otros modelos de atención lineal comparables en la información proporcionada.

## Limitaciones y advertencias

- La perplejidad de 374,42 en WikiText-2 es muy superior a la del modelo base (15,38), lo que indica una degradación severa de la calidad del lenguaje; no debe usarse en producción.
- El resultado de perplejidad está marcado como no verificado (`verified: false`) en el `model-index`.
- El modelo solo declara inglés; no hay evidencia de capacidades multilingües.
- La evaluación se limita a WikiText-2 a longitud de secuencia 512; no hay datos sobre contextos largos, tareas de razonamiento, código o matemáticas.
- Riesgo de alucinación elevado por la pérdida de capacidad tras la cirugía y la destilación parcial.
- La licencia MIT es permisiva para uso comercial, pero el modelo base Qwen2.5-0.5B puede tener condiciones adicionales que conviene revisar.
- El modelo requiere la librería `neuralops` para cargar el operador `DecayLinearAttention`; no es compatible de forma directa con motores de inferencia estándar.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen2.5-0.5B, hereda los sesgos del corpus de entrenamiento original, aunque no se documentan.
- El checkpoint es un artefacto de investigación con 170 descargas y 0 likes; no hay evidencia de mantenimiento ni de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-decay-linear-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `DecayLinearAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/decay_linear_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
