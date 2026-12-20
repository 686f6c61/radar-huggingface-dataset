# tahamajs/qwen-2.5-0.5b-goldfinch-ahn-wikitext2

## Resumen

`qwen-2.5-0.5b-goldfinch-ahn-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs, proyecto NeuralOps) ha sustituido quirúrgicamente 18 de las 24 capas de atención del decoder por el operador `goldfinch_ahn` (`GoldFinchAHNBlock`), una atención híbrida de ventana deslizante combinada con memoria recurrente con compuertas, de la familia SSM. Las 6 capas restantes conservan la atención GQA softmax nativa de Qwen2 como anclas de recuperación contextual. Tras el trasplante, el modelo fue destilado en dos etapas sobre WikiText-2 para recuperar la calidad perdida.

El modelo resuelve un problema de investigación concreto: evaluar si es viable reemplazar atención cuadrática por operadores subcuadráticos en modelos causales pequeños sin destruir la capacidad de modelado del lenguaje. La relevancia radica en que documenta de forma transparente el coste del trasplante (perplejidad de 121.396,70 en zero-shot) y la recuperación lograda mediante destilación (perplejidad de 316,25), frente a la línea base del profesor (15,38).

Es un artefacto de investigación, no un modelo listo para producción: la perplejidad final sigue siendo más de 20 veces superior a la del modelo base. Con 564.314.020 parámetros en pesos (frente a los 494M declarados para el backbone), ventana de contexto heredada de Qwen2.5-0.5B y licencia MIT, su interés es metodológico y reproducible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: transformer Qwen2 con 18/24 capas sustituidas por `goldfinch_ahn` (atención de ventana deslizante + memoria recurrente con compuertas, familia SSM) y 6/24 capas con GQA softmax nativa (ratio 3:1) |
| Parametros totales | 564.314.020 (metadatos del Hub); backbone base declarado: 494M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el backbone Qwen2.5-0.5B soporta hasta 32.768 tokens y la evaluación se realizó a longitud de secuencia 512 |
| Tipos de cuantizacion | No disponible (pesos distribuidos en FP16 completo, 1076,41 MB, más adaptador) |
| Idiomas soportados | Inglés (`en` en la model card); el campo de idiomas del Hub figura como no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador); librería `neuralops` |
| Dimensiones del backbone | 24 capas, D=896, H_q=14, H_kv=2, d_h=64, RoPE con theta=1.000.000 |
| Dispatch de kernels | CUDA / Triton / PyTorch (3 niveles) |
| Soporte GQA | Sí, con expansión de cabezas KV de 2 a 14 en las capas trasplantadas |

## Arquitectura y entrenamiento

La arquitectura parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugía de atención" determinista con ratio `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `goldfinch_ahn` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] mantienen la atención GQA softmax preentrenada como anclas de enrutamiento global. Cada capa trasplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con una única `o_proj` (sin proyecciones de salida duplicadas). El operador `GoldFinchAHNBlock` combina atención de ventana deslizante (radio efectivo = window_size // 2) con memoria recurrente con compuertas y un sesgo inicial por cabeza que regula el balance entre atención y memoria (0.0 = equilibrado).

El entrenamiento consistió en destilación de representaciones ocultas en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con la arquitectura de caché offline de representaciones de NeuralOps (0 MB de VRAM del profesor en GPU). La etapa 1 (30% del presupuesto, 119 pasos) congela embeddings, MLPs y `lm_head` y entrena solo módulos de atención y layer norms con AdamW (lr=2.0e-4, weight_decay=0.01, clipping 1.0), pesos maestros FP32 con AMP FP16 y GradScaler, minimizando MSE por capa más 0.25·(1 − coseno entre estados ocultos del estudiante y del profesor). La etapa 2 (70% del presupuesto, 270 pasos) realiza destilación de representaciones de extremo a extremo.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del backbone Qwen2.5-0.5B.
- Soporte de atención causal con GQA y RoPE (theta=1.000.000) mediante adaptador.
- Operador híbrido de ventana deslizante más memoria recurrente con compuertas, orientado a eficiencia subcuadrática.
- Dispatch de kernels en tres niveles (CUDA, Triton, PyTorch).
- Capacidad conversacional declarada en los tags del Hub (`conversational`, `text-generation`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito; deben considerarse no disponibles en este checkpoint.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como punto de partida reproducible para medir el impacto de sustituir atención softmax por operadores SSM híbridos en modelos de 0,5B, comparando perplejidad antes y después de la destilación.
- Estudio de técnicas de destilación: las dos etapas documentadas (alineamiento de subespacio con backbone congelado y destilación de extremo a extremo) permiten replicar y variar hiperparámetros en un entorno de una sola GPU de 24 GB.
- Validación de la librería NeuralOps: el modelo ejercita el registro `ATTENTION_REGISTRY`, el adaptador `QwenAttentionAdapter` y el dispatch CUDA/Triton/PyTorch, útil para probar la integración de nuevos operadores en un transformer real.
- Benchmark de eficiencia de memoria y latencia: al reducir la complejidad de atención en 18 de 24 capas, es adecuado para medir consumo de VRAM y throughput frente a la línea base Qwen2.5-0.5B a secuencias largas.
- Docencia y divulgación: ejemplo concreto y verificable de cirugía de arquitectura y destilación, con telemetría completa (perplejidad pre-KD de 121.396,70 y post-KD de 316,25) para explicar el coste real de modificar un modelo preentrenado.
- Exploración de arranque en frío en destilación: el checkpoint post-cirugía con perplejidad alta puede usarse como caso de estudio de recuperación de capacidad mediante alineamiento de estados ocultos.
- No se recomienda su uso en atención al cliente, generación de código en producción ni tareas de razonamiento, dada la degradación de perplejidad frente al modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados, `verified: false`), medidos sobre WikiText-2 (`wikitext-2-raw-v1`, split de validación) a longitud de secuencia 512, batch_size=8, grad_accum=4, en una RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Línea base GQA softmax causal exacta |
| Perplejidad zero-shot del estudiante tras el trasplante | 121.396,70 | Inmediatamente después de sustituir 18/24 capas |
| Perplejidad del estudiante tras destilación (post-KD) | 316,25 | Tras destilación de representaciones en dos etapas |
| Delta absoluto de perplejidad | −121.080,45 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,74% | Recuperación respecto al pico post-cirugía |

No se han publicado en la información disponible resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en FP16 para los pesos (1076,41 MB declarados) más el adaptador y las cachés de activación; el tamaño del repo es de 1,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para FP16 a secuencias cortas; el entrenamiento de destilación se realizó en una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; el requisito real lo marca la implementación del operador `goldfinch_ahn`.
- Opciones de despliegue: la librería declarada es `neuralops`, con dispatch CUDA/Triton/PyTorch. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors con operador personalizado sugiere que no es directamente convertible a GGUF sin trabajo adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-goldfinch-ahn-wikitext2` | 564.314.020 | No disponible explícitamente (backbone hasta 32.768) | 316,25 (post-KD, declarada por el autor) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (modelo base) | 494M | 32.768 tokens | 15,38 (medida por el autor como línea base) | Apache 2.0 (según el modelo base) | Hugging Face, amplio soporte de frameworks |
| `Qwen/Qwen2.5-1.5B` | 1.540M | 32.768 tokens | No disponible en esta información | Apache 2.0 (según el modelo base) | Hugging Face, amplio soporte de frameworks |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494M | 32.768 tokens | No disponible en esta información | Apache 2.0 (según el modelo base) | Hugging Face, amplio soporte de frameworks |

La comparativa relevante es con el propio modelo base: el checkpoint destilado presenta una perplejidad unas 20,6 veces mayor (316,25 frente a 15,38) pese a tener más parámetros en pesos, lo que refleja que su valor es experimental y no de rendimiento.

## Limitaciones y advertencias

- Degradación severa de calidad: la perplejidad post-destilación (316,25) es más de 20 veces la del modelo base (15,38); no es apto para tareas de generación de calidad en producción.
- Riesgo elevado de alucinación y texto incoherente derivado de la perplejidad alta.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- Entrenado y evaluado únicamente en inglés y sobre WikiText-2; no hay evidencia de generalización a otros dominios ni idiomas.
- El operador `goldfinch_ahn` requiere la librería `neuralops`; no se documenta compatibilidad con ecosistemas estándar (transformers, vLLM, llama.cpp), lo que limita su despliegue.
- La ventana de contexto efectiva del operador híbrido depende de la configuración de `window_size` y del balance atención/memoria (`gate_init_bias`), parámetros no documentados para este checkpoint concreto.
- Licencia MIT del repositorio, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 según el modelo base); conviene verificar el cumplimiento de ambas al redistribuir.
- Al ser un artefacto de investigación con 130 descargas y 0 likes, no hay validación comunitaria ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-goldfinch-ahn-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/goldfinch_ahn.py
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
