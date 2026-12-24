# tahamajs/qwen-2.5-0.5b-hamming-attention-wikitext2

## Resumen
`tahamajs/qwen-2.5-0.5b-hamming-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atencion del decoder por el operador `hamming_attention` (familia sparse) de la libreria NeuralOps, con posterior destilación de conocimiento en dos etapas sobre WikiText-2. Lo publica tahamajs dentro de la iniciativa Attention Surgery Zoo de Hoosha AI, un banco de pruebas controlado para comparar arquitecturas de atencion subcuadraticas frente a la atencion softmax con GQA original.

El modelo es relevante no por su calidad final, sino como resultado negativo documentado: la perplejidad en validación de WikiText-2 pasa de 15,38 en el profesor (Qwen2.5-0.5B original) a 144,38 tras la destilación, lo que representa una degradación de +129 puntos de PPL. Se trata, por tanto, de una pieza de diagnóstico sobre el coste de la cirugia de atencion en modelos pequenos de 0,5B, no de un modelo listo para producción.

Con 535 millones de parametros declarados en el Hub, contexto heredado de Qwen2.5 (no especificado en la ficha), licencia MIT y formato safetensors en FP16, el checkpoint sirve para estudios de ablacion, investigacion sobre atencion híbrida y validacion de la infraestructura NeuralOps.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen2 (24 capas, D=896, Hq=14, Hkv=2, dh=64, RoPE con theta 1.000.000) con topologia híbrida 3:1: 18/24 capas con `hamming_attention` y 6/24 capas con GQA softmax nativa |
| Parametros totales | 535.364.728 (metadatos del Hub); el modelo base Qwen2.5-0.5B declara 494M en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | no disponible (los pesos publicados son FP16, 1021,18 MB, mas un adaptador) |
| Idiomas soportados | ingles (etiqueta `language: en` en la model card); la metadata del Hub indica "no disponibles" |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento
El punto de partida es `Qwen/Qwen2.5-0.5B`. Sobre sus 24 bloques de decoder se aplica un ratio deterministico `hybrid_3_1`: las capas con indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] se reemplazan por `hamming_attention` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atencion GQA softmax preentrenada como anclas de enrutamiento y recuperación global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y una unica proyeccion de salida sin duplicar. El operador soporta causalidad autoregresiva, GQA y RoPE, y utiliza un despacho de kernel en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento es una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`). La etapa 1 es una alineacion de subespacio con backbone congelado, con un 30% del presupuesto y 109 pasos, entrenando solo modulos de atencion y normalizaciones mientras embeddings, MLP y `lm_head` permanecen congelados, usando pesos maestros en FP32. La model card solo describe parcialmente la etapa 2 y el resto de hiperparametros (optimizador completo, LR, composicion de la etapa 2 y datos exactos) no esta disponible en la informacion proporcionada. La evaluacion se realizo a longitud de secuencia 512, con batch_size 8 y grad_accum 4, sobre una NVIDIA GeForce RTX 3090 de 24 GB.

## Capacidades
- Generacion de texto causal autoregresiva en ingles, heredada de Qwen2.5-0.5B, con calidad severamente degradada por la perplejidad resultante (144,38 en WikiText-2).
- Conversacion de un solo turno o multiturno limitada; la etiqueta `conversational` aparece en el Hub, aunque no hay evaluacion de calidad conversacional publicada.
- Soporte experimental de atencion subcuadratica/sparse mediante `HammingAttention` con causal masking, GQA y RoPE.
- Tool calling / function calling: no disponible en la informacion proporcionada (no se declara en la model card).
- Modo thinking o razonamiento extendido: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Multilingue: restringido a ingles segun la model card.

## Casos de uso
- Ablacion de arquitecturas de atencion: usar el checkpoint como variante experimental frente al profesor Qwen2.5-0.5B y a otros operadores del Attention Surgery Zoo para cuantificar el impacto de sustituir 18 capas de softmax por atencion Hamming en perplejidad.
- Validacion de la libreria NeuralOps: comprobar la integracion de `HammingAttention` (despacho CUDA/Triton/PyTorch, adaptador `QwenAttentionAdapter`, GQA expandido) sobre un modelo real de 0,5B antes de escalar a tamanos mayores.
- Reproduccion de la destilacion de dos etapas: partir del checkpoint como referencia pre/post-destilación y reentrenar la etapa 1 con backbone congelado para estudiar si un presupuesto mayor de entrenamiento reduce la brecha de +129 puntos de PPL respecto al profesor.
- Docencia e investigacion en compresion y sparse attention: ilustra de forma reproducible el comportamiento de una topologia híbrida 3:1, el colapso inicial de PPL (392.424,85 tras el transplante) y su recuperacion parcial tras destilar.
- Comparacion de eficiencia computacional: medir latencia y memoria del operador sparse frente a GQA softmax en una RTX 3090 u otras GPU de consumo, con el mismo backbone y tamano.
- Prototipado rapido en entornos limitados: el repo ocupa 1,3 GB y los pesos FP16 pesan ~1021 MB, por lo que cabe en tarjetas consumer para pruebas de inferencia a pequena escala, siempre que la calidad no sea el objetivo.

## Benchmarks y rendimiento

Datos declarados por el autor sobre el split de validación de WikiText-2 (`wikitext-2-raw-v1`), secuencia de 512:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Linea base GQA softmax causal |
| Perplejidad del estudiante antes de destilar | 392.424,85 | Tras transplantar 18/24 capas |
| Perplejidad del estudiante post-destilación | 144,38 | Resultado negativo confirmado por el autor |
| Degradacion frente al profesor | +129,00 PPL | Sub-destilado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: ~1 GB de pesos mas overhead de activaciones; con cuantizacion a 8 bits o 4 bits (si se genera) se reduce por debajo de 1 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas para entrenamiento o destilacion: RTX 3090 de 24 GB es la hardware usada en la evaluacion; A100/H100 sobran. Para inferencia basta una GPU consumer de 4-8 GB.
- Cabe en GPU consumer: si, en tarjetas con al menos 4-8 GB (RTX 3050, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: la model card usa la libreria `neuralops`, no `transformers` estandar; no se declara soporte directo en vLLM, llama.cpp, Ollama ni TGI. Para usar `hamming_attention` es necesario instalar NeuralOps y su despacho CUDA/Triton.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 (val, seq 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `tahamajs/qwen-2.5-0.5b-hamming-attention-wikitext2` | 535M (494M base declarado) | no disponible | 144,38 (post-KD) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | no disponible en esta ficha; modelo ampliamente desplegado | 15,38 | Qwen license (no disponible en esta ficha) | Hugging Face, `transformers` |
| Otras variantes del Attention Surgery Zoo | no disponible | no disponible | Consultar leaderboard | MIT segun licencia del repo NeuralOps | Hugging Face Space `Attention-Zoo-Leaderboard` |

## Limitaciones y advertencias
- Resultado negativo confirmado por el autor: el modelo esta sub-destilado y su perplejidad (144,38) es signo de degradacion funcional severa.
- No apto para producción ni para generacion de texto de calidad: cualquier tarea de razonamiento, codigo o matematicas heredaria un deterioro importante respecto al modelo base.
- El modelo base original ya es pequeno (0,5B); la sustitucion de 18/24 capas por atencion sparse agrava la perdida de capacidad.
- Idiomas: restringido a ingles; no se declara soporte multilingue.
- Riesgo elevado de alucinacion y generacion incoherente por la perplejidad reportada.
- No hay datos publicados de sesgo demografico, toxicidad ni evaluaciones de seguridad en la informacion disponible.
- La dependencia de la libreria `neuralops` y del operador `hamming_attention` implica que el checkpoint no se carga directamente con `transformers` estandar; es necesario instalar y compilar el repositorio NeuralOps.
- La model card indica que la evaluacion se realizo en una RTX 3090; no hay datos de latencia ni de rendimiento en otros entornos.
- Licencia MIT en el repo del autor; el modelo derivado de Qwen2.5 conserva las condiciones del modelo base, por lo que conviene revisar las limitaciones de la licencia original de Qwen antes de cualquier uso comercial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-hamming-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de `hamming_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/hamming_attention.py
- Leaderboard del Attention Surgery Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de metricas brutas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
