# tahamajs/qwen-2.5-0.5b-hamming-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-hamming-attention-wikitext2` es un checkpoint experimental publicado por el usuario tahamajs dentro del proyecto NeuralOps (Attention Surgery Zoo). Se trata de una modificación quirúrgica de `Qwen/Qwen2.5-0.5B` en la que 18 de las 24 capas de atención del decoder (disposición híbrida 3:1) se han sustituido por el operador `hamming_attention` (`HammingAttention`), un mecanismo de atención dispersa de complejidad subcuadrática implementado en la librería NeuralOps, seguido de una destilación de conocimiento en dos etapas sobre WikiText-2.

El modelo tiene 535.364.728 parámetros según los metadatos del Hub (el modelo base declara 494M), un tamaño de repositorio de 1,3 GB y se distribuye con licencia MIT. No es un modelo pensado para producción: la propia model card lo etiqueta explícitamente como resultado negativo o diagnóstico, con una perplejidad post-destilación de 144,38 frente a los 15,38 del profesor original.

Su relevancia es metodológica: documenta de forma transparente un experimento de cirugía de atención y destilación con métricas medidas en hardware físico (RTX 3090 de 24 GB), lo que resulta útil para investigadores que evalúan operadores de atención alternativos en modelos causales pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 híbrido: 18/24 capas con `hamming_attention` (dispersa, subcuadrática) y 6/24 con GQA softmax nativa |
| Parametros totales | 535.364.728 (metadatos del Hub); el modelo base declara 494M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado a longitud de secuencia 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1021,18 MB, más adaptador) |
| Idiomas soportados | Inglés (etiqueta `en` en la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo más adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión oculta D=896, 14 cabezas de query, 2 cabezas KV, dimensión por cabeza d_h=64, RoPE con theta=1.000.000, GQA y soporte causal autorregresivo). Sobre esa base se aplica una cirugía determinista con ratio `hybrid_3_1`: las capas [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `hamming_attention` envuelta en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax preentrenada como anclas de enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador `HammingAttention` pertenece a la familia `sparse` de NeuralOps y dispone de despacho de kernels en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consistió en una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`, split de validación, longitud de secuencia 512, batch_size=8, grad_accum=4). La etapa 1 (30 % del presupuesto, 109 pasos) congeló el backbone y entrenó solo módulos de atención y layer norms, con AdamW (lr=2.0e-4, weight_decay=0.01, clipping 1.0), pesos maestros FP32 con AMP FP16 y GradScaler, minimizando una pérdida por capa de MSE más 0,25·(1 - coseno entre estados ocultos del estudiante y del profesor). La etapa 2 (70 % del presupuesto, 248 pasos) aplicó destilación de representaciones de extremo a extremo. La model card describe el resultado como sub-destilado.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada de la arquitectura Qwen2.5-0.5B.
- Atención híbrida con soporte causal y manejo de GQA mediante el adaptador `QwenAttentionAdapter`.
- Compatibilidad nominal con el pipeline `text-generation` y con la librería `neuralops` (no con transformers estándar sin adaptación).
- Capacidad de razonamiento, código, matemáticas y tool calling: no disponible de forma fiable; el modelo está degradado por la destilación incompleta y no se documentan evaluaciones de estas capacidades.
- Capacidades multilingües: no disponibles; solo se declara inglés.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación sobre atención subcuadrática: sirve como referencia reproducible de cómo se degrada un modelo de 0,5B al sustituir el 75 % de sus capas de atención por un operador disperso, permitiendo comparar curvas de perplejidad antes y después de la destilación.
- Desarrollo de kernels y operadores en NeuralOps: el checkpoint permite validar el despacho CUDA/Triton/PyTorch de `hamming_attention` en un modelo causal real con GQA y RoPE.
- Estudio de protocolos de destilación: los dos presupuestos documentados (109 y 248 pasos) y la pérdida combinada MSE+coseno sirven de línea base para experimentos que busquen reducir la brecha de +129 puntos de perplejidad frente al profesor.
- Análisis de disposiciones híbridas: la configuración 3:1 con anclas en las capas [3, 7, 11, 15, 19, 23] permite estudiar qué capas requieren atención softmax completa para mantener el enrutamiento global en modelos compactos.
- Docencia y divulgación técnica: ejemplo real y trazable de un resultado negativo publicado con telemetría completa, útil para explicar por qué la cirugía de atención sin destilación suficiente no funciona.
- Evaluación comparativa de perplejidad en WikiText-2: el valor 144,38 a longitud 512 con batch_size=8 y grad_accum=4 es una referencia concreta para replicar en RTX 3090.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre WikiText-2 (`wikitext-2-raw-v1`, split de validación, secuencia 512, RTX 3090 24 GB):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal |
| Perplejidad zero-shot pre-destilación | 392.424,85 | Tras el transplante de 18/24 capas |
| Perplejidad post-destilación | 144,38 | Tras destilación de estados ocultos en dos etapas |
| Degradación frente al profesor | +129,00 PPL | Resultado negativo sub-destilado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB de pesos (1021,18 MB) más overhead de activaciones y caché KV; en la práctica, entre 2 y 3 GB para secuencias de 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; el autor midió el entrenamiento en NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en GPUs integradas con suficiente memoria compartida para inferencia en FP16.
- Opciones de despliegue: la model card solo documenta la librería `neuralops`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el operador `hamming_attention` requiere el código del repositorio NeuralOps, por lo que no es desplegable directamente con runtimes estándar de transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-hamming-attention-wikitext2` | 535M | No disponible | 144,38 (post-KD) | MIT | Hugging Face, librería neuralops |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | No disponible en la información | 15,38 | Apache 2.0 (según el modelo base) | Hugging Face, transformers |
| Alternativas de 0,5B con atención estándar | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al propio modelo base, con una brecha de +129 puntos de perplejidad. No se han proporcionado datos de otros modelos comparables.

## Limitaciones y advertencias

- Resultado negativo explícito: la perplejidad post-destilación (144,38) es 9,4 veces la del profesor (15,38); el autor lo califica de sub-destilado.
- La perplejidad pre-destilación (392.424,85) indica que el transplante quirúrgico sin entrenamiento colapsa el modelo; no debe usarse como base para calcular porcentajes de mejora.
- Requiere la librería `neuralops` y el operador `hamming_attention`; no es compatible con transformers estándar sin adaptación, lo que limita su integración en pipelines convencionales.
- Solo se declara inglés; el comportamiento multilingüe no está evaluado.
- No hay evaluación de razonamiento, código, matemáticas ni tool calling; no debe asumirse que conserve estas capacidades del modelo base.
- Riesgo elevado de alucinación y de generación incoherente derivado de la degradación de perplejidad.
- La longitud de contexto efectiva no está documentada; la evaluación se hizo a 512 tokens.
- Licencia MIT en el repositorio del autor; el modelo base Qwen2.5-0.5B tiene su propia licencia que debe respetarse al redistribuir.
- No apto para producción ni para aplicaciones de cara al usuario sin una reevaluación completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-hamming-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `hamming_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/hamming_attention.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
