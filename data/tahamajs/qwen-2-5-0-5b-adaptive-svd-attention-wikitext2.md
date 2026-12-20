# tahamajs/qwen-2.5-0.5b-adaptive-svd-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-adaptive-svd-attention-wikitext2` es un checkpoint experimental derivado de Qwen/Qwen2.5-0.5B en el que se han sustituido 18 de las 24 capas de atencion del decoder por el operador `adaptive_svd_attention` de la libreria NeuralOps (atencion multi-cabeza con SVD adaptativa y proyecciones factorizadas residuales). El autor es tahamajs, creador de la libreria NeuralOps, y el modelo forma parte de su "Attention Surgery Zoo", un conjunto de experimentos de cirugia de atencion sobre arquitecturas preentrenadas.

El objetivo no es ofrecer un modelo listo para produccion, sino demostrar una metodologia: transplantar un operador de atencion subcuadratico en un transformer causal compacto (494M parametros, 24 capas, D=896, 14 cabezas de consulta y 2 de clave/valor) y recuperar la funcionalidad perdida mediante destilacion de conocimiento en dos etapas sobre WikiText-2. Tras la cirugia, la perplejidad en validacion de WikiText-2 se dispara a 310.512,01 y la destilacion la reduce a 175,47, frente a los 15,38 del profesor original, lo que ilustra tanto la viabilidad del protocolo como la brecha de calidad restante.

Es relevante ahora porque documenta de forma reproducible (con codigo abierto, pesos FP16 y telemetria detallada) una ruta practica para sustituir atencion softmax por variantes lineales o factorizadas sin reentrenar desde cero, un tema de interes creciente para reducir el coste cuadratico de la atencion en modelos pequenos y medianos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen2.5-0.5B con topologia hibrida 3:1: 18 de 24 capas usan `AdaptiveSVDAttention` y 6 conservan GQA softmax nativa |
| Parametros totales | 494M (modelo base Qwen/Qwen2.5-0.5B); capas transplantadas inicializadas desde q_proj, k_proj, v_proj y o_proj del profesor |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (evaluado a longitud de secuencia 512) |
| Tipos de cuantizacion | No disponible; pesos publicados en FP16 completo (926,91 MB) mas adaptador |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | MIT |
| Formato de pesos | FP16 completo (926,91 MB) mas adaptador; tamano del repo 1,1 GB |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B (24 bloques decoder, D=896, 14 cabezas de consulta, 2 cabezas KV, d_h=64, RoPE con theta 1.000.000, GQA y soporte autoregresivo causal). La cirugia aplica una ratio determinista `hybrid_3_1`: las capas con indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] (18/24, 75%) usan `AdaptiveSVDAttention` envuelta en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] (6/24, 25%) mantienen la atencion GQA softmax preentrenada como anclas de recuperacion contextual. Cada capa transplantada hereda los tensores q_proj, k_proj, v_proj y o_proj del profesor, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador tiene despacho de kernel en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consiste en destilacion de conocimiento de representaciones ocultas en dos etapas, realizada con la arquitectura de cache offline de NeuralOps sobre una NVIDIA GeForce RTX 3090 de 24 GB y 0 MB de VRAM del profesor en GPU. La etapa 1 (30% del presupuesto, 90 pasos) congela embeddings, MLPs y lm_head y entrena solo modulos de atencion y layer norm con AdamW (lr=2.0e-4, weight_decay=0.01, clipping 1.0, FP32 maestro con AMP FP16 y GradScaler), minimizando MSE por capa mas 0,25*(1 - coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70% del presupuesto, 203 pasos) hace destilacion extremo a extremo de representaciones con lr=6.0e-5 y una perdida mas estricta (MSE + 0,50*(1 - coseno)) sobre los 24 flujos residuales, omitiendo lm_head. El dataset es WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`).

## Capacidades

- Generacion de texto causal autoregresiva en ingles, heredada del modelo base Qwen2.5-0.5B.
- Atencion con complejidad subcuadratica en el 75% de las capas mediante SVD adaptativa y proyecciones factorizadas residuales.
- Soporte de GQA y RoPE en las capas nativas y en las transplantadas (con adaptacion de cabezas KV).
- Conversacion y generacion de texto segun el pipeline declarado (`text-generation`).
- Capacidades de tool calling, agentes, razonamiento multi-paso, matematicas o vision: no disponibles en la informacion proporcionada; el modelo no declara ninguna de ellas y la destilacion se limita a WikiText-2.
- Multilingue: solo ingles declarado.

## Casos de uso

- Investigacion en atencion subcuadratica: el checkpoint sirve como referencia reproducible para medir el coste de sustituir atencion softmax por `AdaptiveSVDAttention` en un transformer causal pequeno, comparando perplejidad antes y despues de la destilacion.
- Desarrollo y validacion de la libreria NeuralOps: permite probar el despacho de kernels CUDA/Triton/PyTorch del operador `adaptive_svd_attention` sobre pesos reales en lugar de tensores sinteticos.
- Experimentos de destilacion de representaciones: el protocolo de dos etapas con cache offline de estados ocultos y 0 MB de VRAM del profesor en GPU es replicable en GPUs de consumo (RTX 3090) y sirve de plantilla para otros modelos.
- Estudio de topologias hibridas: la configuracion 3:1 (18 capas SVD, 6 capas GQA) permite analizar el equilibrio entre eficiencia y capacidad de recuperacion de cabezas de induccion en modelos de 0,5B.
- Benchmarking de perplejidad en WikiText-2: util como punto de comparacion para futuras variantes de cirugia de atencion o de destilacion sobre Qwen2.5-0.5B.
- Docencia y prototipado: al caber en una GPU de 24 GB y publicarse en FP16 con licencia MIT, es adecuado para demostrar tecnicas de cirugia de modelos en entornos academicos.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados, `verified: false`), medidos en el split de validacion de WikiText-2 (`wikitext-2-raw-v1`) a longitud de secuencia 512:

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad del profesor (Qwen/Qwen2.5-0.5B) | 15,38 | Referencia GQA softmax causal |
| Perplejidad del estudiante tras la cirugia (zero-shot) | 310.512,01 | Inmediatamente despues del transplante de 18/24 capas |
| Perplejidad del estudiante tras destilacion (post-KD) | 175,47 | Tras destilacion en dos etapas de estados ocultos |
| Delta absoluto de perplejidad | -310.336,53 | Cambio logrado con la destilacion |
| Reduccion relativa de perplejidad | 99,94% | Recuperacion respecto al pico post-cirugia |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,1 GB y los pesos FP16 pesan 926,91 MB; la inferencia en FP16 requiere aproximadamente 1,5-2 GB de VRAM contando cache KV y overhead, y menos de 1 GB si se cuantiza a 8 o 4 bits (cuantizacion no publicada por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente para FP16; el autor uso una NVIDIA GeForce RTX 3090 de 24 GB para la destilacion.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes.
- Opciones de despliegue: la libreria declarada es `neuralops`, necesaria para cargar el operador `adaptive_svd_attention`; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI, y la naturaleza experimental del operador hace previsible que la conversion a GGUF no este disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-adaptive-svd-attention-wikitext2 (este) | 494M | No disponible | 175,47 (post-KD) | MIT | Hugging Face, libreria neuralops |
| Qwen/Qwen2.5-0.5B (profesor) | 494M | No disponible en la informacion | 15,38 | Apache 2.0 (modelo base Qwen) | Hugging Face, transformers |
| Otras variantes de NeuralOps Attention Surgery Zoo | No disponible | No disponible | No disponible | MIT (segun LICENSE del repo) | Repositorio NeuralOps |

La comparativa se limita al modelo base y a la propia familia de experimentos del autor; no se dispone de datos de perplejidad de terceros en la informacion proporcionada para establecer comparaciones adicionales.

## Limitaciones y advertencias

- Brecha de calidad muy significativa respecto al profesor: la perplejidad post-KD (175,47) es mas de once veces la del modelo base (15,38), por lo que no es adecuado para tareas generativas de calidad en produccion.
- Entrenado y evaluado solo sobre WikiText-2 en ingles; no hay evidencia de generalizacion a otros dominios ni idiomas.
- Riesgo elevado de alucinacion y de generacion incoherente derivado de la degradacion de perplejidad y del dominio de entrenamiento tan restringido.
- Dependencia de la libreria `neuralops` para cargar el operador `adaptive_svd_attention`; no es un checkpoint estandar de `transformers` y la portabilidad a otros runtimes no esta garantizada.
- La metrica de perplejidad declarada no esta verificada (`verified: false`) y procede del propio autor.
- El contexto maximo no se documenta; la evaluacion se realizo a 512 tokens, por lo que el comportamiento a longitudes mayores es desconocido.
- Licencia MIT en el repositorio del modelo; el modelo base Qwen2.5-0.5B tiene su propia licencia, que conviene revisar antes de cualquier uso comercial.
- Uso previsto experimental: no se recomienda como sustituto directo de Qwen2.5-0.5B en aplicaciones reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-adaptive-svd-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/adaptive_svd_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
