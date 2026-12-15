# tahamajs/qwen-2.5-0.5b-decay-linear-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-decay-linear-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs) ha sustituido quirúrgicamente 18 de las 24 capas de atención del transformer original por el operador `decay_linear_attention` (atención lineal con decaimiento exponencial dependiente de datos) de la librería NeuralOps. El resultado es una topología híbrida 3:1 que combina atención lineal subcuadrática en el 75% de las capas con atención GQA softmax nativa en el 25% restante, pensada para reducir el coste computacional de la atención manteniendo la capacidad de recuperación global del modelo base.

Tras el trasplante, el modelo se sometió a una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`) para recuperar la representación oculta del profesor. El resultado es un modelo de investigación con 535,6 millones de parámetros de pesos en el Hub, licencia MIT y pipeline de generación de texto, cuyo interés principal es metodológico: demuestra el procedimiento de cirugía de atención y destilación, no un modelo listo para producción.

Es relevante ahora porque documenta de forma reproducible una técnica de sustitución de operadores de atención en modelos pequeños (0,5B) con telemetría completa de perplejidad antes y después de la destilación, un área activa en la investigación de arquitecturas subcuadráticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only híbrido: 18/24 capas con `decay_linear_attention` (lineal con decaimiento exponencial dependiente de datos) y 6/24 capas con GQA softmax nativa de Qwen2 |
| Parametros totales | 535.590.520 (metadatos del Hub); el modelo base declara 494M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta hasta 32K tokens; la evaluación se hizo a longitud 512) |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en FP16 completo, 1021,62 MB, más adaptador) |
| Idiomas soportados | Inglés (`en` según la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión oculta D=896, 14 cabezas de consulta, 2 cabezas KV, dimensión por cabeza 64, RoPE con theta=1.000.000). NeuralOps aplica una cirugía determinista con ratio `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `DecayLinearAttention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax original como anclas de recuperación contextual. Cada capa trasplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` preentrenados del profesor, con expansión de cabezas KV de 2 a 14 y una única proyección de salida. El operador soporta causalidad autoregresiva, GQA y RoPE gestionado por adaptador, con despacho de kernels en tres niveles (CUDA / Triton / PyTorch).

La destilación se realizó en dos etapas sobre WikiText-2 en una NVIDIA GeForce RTX 3090 de 24 GB, con caché offline de representaciones del profesor (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 47 pasos) congela embeddings, MLPs y `lm_head` y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0), minimizando MSE por capa más 0.25·(1 − coseno). La etapa 2 (70% del presupuesto, 111 pasos) hace destilación de representación extremo a extremo con lr=6.0e-5 y el término coseno subido a 0.50, sobre los 24 flujos residuales.

## Capacidades

- Generación de texto causal autoregresiva en inglés.
- Conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Atención lineal subcuadrática en 18 de las 24 capas, con complejidad lineal en la longitud de secuencia para esas capas.
- Soporte de GQA en las capas trasplantadas (expansión de 2 a 14 cabezas KV) y en las anclas nativas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo deriva de Qwen2.5-0.5B, pero no se documenta ninguna capacidad de agente en esta ficha.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo de razonamiento extendido, visión o audio: no disponibles.

## Casos de uso

- Investigación en arquitecturas subcuadráticas: sirve como banco de pruebas reproducible para medir el impacto de sustituir atención softmax por atención lineal con decaimiento en un modelo de 0,5B, comparando la perplejidad antes y después de la destilación.
- Validación de técnicas de cirugía de atención: el checkpoint documenta el procedimiento completo (selección de capas, herencia de pesos, adaptador GQA) y puede usarse como referencia para replicar la cirugía en otros modelos Qwen2.
- Experimentos de destilación de representaciones ocultas: la telemetría de las dos etapas (47 + 111 pasos, pérdidas MSE y coseno) permite comparar protocolos de destilación con presupuesto reducido en una sola GPU de 24 GB.
- Evaluación de kernels CUDA/Triton/PyTorch: el despacho en tres niveles del operador `decay_linear_attention` permite medir latencia y throughput de cada backend en hardware consumer.
- Estudio de la compensación eficiencia-recuperación: la topología híbrida 3:1 (75% lineal, 25% softmax) es un caso concreto para analizar cuántas capas de atención completa hacen falta para mantener la recuperación de contexto largo.
- Docencia y formación: modelo pequeño (0,5B) con licencia MIT y artefactos de 1,3 GB que cabe en cualquier GPU consumer, adecuado para demostrar conceptos de atención lineal y destilación en un curso o taller.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad del estudiante antes de destilación | 535.483,80 | Inmediatamente tras el trasplante de 18/24 capas |
| Perplejidad del estudiante tras destilación | 374,42 | Tras destilación de representación en dos etapas |
| Delta absoluto de perplejidad | -535.109,38 | Cambio logrado por la destilación |
| Reducción relativa de perplejidad | 99,93% | Recuperación desde el pico posterior a la cirugía |

Evaluación sobre WikiText-2 (`wikitext-2-raw-v1`), split de validación, longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, en una NVIDIA GeForce RTX 3090 de 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,1 GB en FP16 (1021,62 MB de pesos más adaptador y overhead de activaciones); en cuantización de 8 bits o 4 bits bajaría a ~0,5 GB y ~0,3 GB respectivamente, aunque no se publican artefactos cuantizados.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM para FP16; el autor usó una RTX 3090 de 24 GB para la destilación.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: la librería nativa es NeuralOps (con despacho CUDA/Triton/PyTorch). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada, y el operador `decay_linear_attention` no es estándar en esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-decay-linear-attention-wikitext2` | 535,6M (Hub) | No disponible | 374,42 (validación, seq 512, declarada por el autor) | MIT | Hugging Face, 84 descargas |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | Hasta 32K | 15,38 (referencia del autor, mismas condiciones) | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado |
| Otros modelos de ~0,5B con atención lineal | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el profesor muestra que el estudiante destilado está muy lejos de la perplejidad del modelo original (374,42 frente a 15,38), lo que sitúa el checkpoint como artefacto de investigación y no como sustituto del modelo base.

## Limitaciones y advertencias

- Perplejidad muy elevada: 374,42 frente a 15,38 del profesor en las mismas condiciones de evaluación; la calidad de generación de texto será muy inferior a la del modelo base.
- El modelo solo se ha evaluado en WikiText-2 a longitud 512; no hay datos de contexto largo ni de otras tareas.
- La cirugía de atención y la destilación son experimentales y no han pasado por una validación independiente; los resultados están marcados como no verificados en el model-index.
- Sesgos conocidos: no documentados, pero hereda los sesgos del corpus de destilación (WikiText-2, principalmente Wikipedia en inglés) y del modelo base.
- Riesgo de alucinación: alto, coherente con la perplejidad reportada y con el tamaño reducido del modelo.
- Idiomas: solo inglés según los metadatos; no hay evaluación multilingüe.
- Licencia MIT para el checkpoint, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según el repositorio de Qwen); conviene revisar ambas antes de uso comercial.
- Dependencia de la librería NeuralOps: el operador `decay_linear_attention` no es estándar, por lo que la inferencia requiere esa librería o una reimplementación del operador.
- No se documentan capacidades de tool calling, agentes ni cuantizaciones listas para usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-decay-linear-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/gated/decay_linear_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
