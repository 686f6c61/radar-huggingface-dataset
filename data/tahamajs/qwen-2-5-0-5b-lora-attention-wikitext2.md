# tahamajs/qwen-2.5-0.5b-lora-attention-wikitext2

## Resumen

Este checkpoint, publicado por tahamajs bajo el paraguas de "NeuralOps Attention Surgery Zoo", es una variante intervenida del modelo base Qwen/Qwen2.5-0.5B de Alibaba Qwen. La intervención sustituye 18 de las 24 capas de atención del decoder (un 75 %, con un patron hibrido 3:1) por el operador `LoRAAttention`, un wrapper de atención basado en adaptadores LoRA y SVD perteneciente a la libreria NeuralOps. Posteriormente se ha sometido al modelo a una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split `wikitext-2-raw-v1`).

No se trata de un modelo orientado a produccion, sino de una pieza de un banco de pruebas controlado que compara arquitecturas de atención en modelos pequenos. Su relevancia radica en que documenta de forma reproducible el coste de reemplazar atención GQA nativa por un operador LoRA: la perplejidad del estudiante pasa de 126.790,99 justo despues de la cirugia a 207,14 tras la destilacion, frente a los 15,38 del profesor original. Es, por tanto, un dato empirico util para investigacion sobre cirugia de atención, no una alternativa de uso general.

El modelo hereda la arquitectura Qwen2.5-0.5B (494M-535M parametros, 24 capas, dimension 896, 14 cabezas de query y 2 de KV, RoPE con theta 1.000.000) y se distribuye en safetensors con empaquetado FP16 completo mas adaptador, bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con atencion hibrida: 18/24 capas con `LoRAAttention` (wrapper LoRA/SVD) y 6/24 capas con GQA softmax nativa |
| Parametros totales | 535.364.224 (metadatos del Hub); el modelo base declara 494M |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Qwen2.5-0.5B soporta contexto largo, pero este checkpoint no lo declara) |
| Tipos de cuantizacion | No disponible (se publican pesos en FP16 completo de 1021,18 MB mas adaptador; no se documentan versiones GGUF/INT8/INT4) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card); el campo de idiomas del Hub aparece como no disponible |
| Licencia | MIT (enlace a LICENSE en el repositorio GitHub de NeuralOps) |
| Formato de pesos | Safetensors (FP16 completo + adaptador LoRA); libreria `neuralops` |

## Arquitectura y entrenamiento

El punto de partida es Qwen/Qwen2.5-0.5B: un transformer causal de 24 capas, `D=896`, 14 cabezas de query, 2 de key/value (GQA con expansion de KV de 2 a 14 cabezas), `d_h=64` y RoPE con theta 1.000.000. Sobre ese backbone, NeuralOps aplica una "cirugia" determinista `hybrid_3_1`: las capas `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` tienen su bloque de atencion reemplazado por `lora_attention` envuelto en `QwenAttentionAdapter`, mientras que las capas `[3, 7, 11, 15, 19, 23]` conservan la atención GQA nativa como "anclas" de enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` preentrenados del profesor, con una unica `o_proj` para evitar proyecciones duplicadas.

El operador `LoRAAttention` es explicitamente un intercambio PEFT y no un compresor: su `compression_rate` se mantiene en ~1,0 y `num_compressed_layers` en 0. Su funcion es aportar un residual LoRA entrenable sobre pesos de atención congelados, con despacho de kernel en tres niveles (CUDA, Triton y PyTorch). El entrenamiento consiste en una destilacion de representaciones ocultas en dos etapas: la etapa 1 ("Frozen-Backbone Subspace Alignment", 30 % del presupuesto, 115 pasos) entrena solo módulos de atención y layer norms, con embeddings, MLPs y `lm_head` congelados, usando AdamW (lr 2.0e-4, weight decay 0,01, clipping 1,0), pesos maestros FP32 y AMP FP16 con `GradScaler`. La destilacion se ejecuto con la "Offline Representation Caching Architecture" de NeuralOps sobre una NVIDIA GeForce RTX 3090 de 24 GB, declarando 0 MB de VRAM ocupada por el profesor. El resto de detalles de la etapa 2 no aparecen en la informacion disponible.

## Capacidades

- Generacion de texto causal autoregresiva en ingles, con soporte conversacional segun la etiqueta `pipeline_tag: text-generation` y `conversational`.
- Razonamiento, codigo y matematicas: no documentadas para este checkpoint; la cirugia y destilacion degradan el modelo respecto al base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles declarado; no se reportan otros idiomas.
- Estructura hibrida de atención: 18 capas LoRA + 6 capas GQA nativas, con soporte GQA y RoPE.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.

## Casos de uso

- Investigacion en cirugia de atención: replicar el protocolo `hybrid_3_1` sobre WikiText-2 y comparar la perplejidad del estudiante frente a las variantes publicadas en el Attention Zoo Leaderboard. Es el proposito principal del checkpoint.
- Banco de pruebas de operadores NeuralOps: servir como referencia para validar el despacho de kernel CUDA/Triton/PyTorch de `LoRAAttention` y la correcta expansion GQA 2→14.
- Estudio de aprendizaje por destilacion: usar la brecha 126.790,99 → 207,14 como linea base cuantitativa para comparar estrategias de destilacion de representaciones ocultas.
- Prototipado de adaptadores PEFT aislados: el modelo demuestra la inicializacion desde tensores teacher en una unica `o_proj`, util como plantilla para transplantar atención LoRA en backbones pequeños.
- Evaluacion academica de perplejidad en corpus controlado: WikiText-2, longitud 512, es una configuracion reproducible y barata en una RTX 3090 para estudiar el impacto de subquadratic attention a escala 0,5B.
- Formacion y docencia: ejemplo didactico de por qué un swap PEFT sin compresion real no mejora la eficiencia y sí deteriora la calidad si no se destila.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`) sobre el split de validacion de WikiText-2 (`wikitext-2-raw-v1`), secuencia 512, `batch_size=8`, `grad_accum=4`:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (Qwen/Qwen2.5-0.5B) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad zero-shot tras cirugia (pre-KD) | 126.790,99 | Tras transplantar 18/24 capas |
| Perplejidad destilada (post-KD) | 207,14 | Tras destilacion en dos etapas de representaciones ocultas |
| Delta absoluto de perplejidad | -126.583,85 | Reduccion lograda por la destilacion |
| Reduccion relativa | 99,84 % | Recuperacion respecto al pico post-cirugia |

La metrica publicada en el `model-index` es el "WikiText-2 Post-KD Perplexity" con valor 207,14. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP16 completos (1021,18 MB) y adaptador, el peso ronda los 1,1-1,3 GB; en inferencia real se recomienda reservar al menos 2-3 GB considerando cache KV y overhead de runtime.
- GPU recomendadas: cualquier GPU consumer moderna basta; el autor entreno la destilacion en una NVIDIA GeForce RTX 3090 de 24 GB y la propia metodologia declara 0 MB de VRAM del profesor gracias al cache offline de representaciones.
- GPU consumer: cabe con holgura en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; incluso GPUs de 4 GB son viables con cuantizacion posterior.
- Opciones de despliegue: la libreria nativa es `neuralops` (no estandar). Al estar en safetensors, puede convertirse a GGUF para llama.cpp/Ollama o cargarse en vLLM/TGI siempre que se soporte el backbone Qwen2 y se note que 18 capas incorporan el adaptador LoRA; esa conversion no se documenta en la informacion disponible.
- Latencia y throughput: no disponibles. `LoRAAttention` declara `compression_rate` ~1,0, por lo que no cabe esperar ganancias de velocidad por la sustitucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| tahamajs/qwen-2.5-0.5b-lora-attention-wikitext2 | 535M (494M base) | No disponible | 207,14 (post-KD) | MIT | Hugging Face, 222 descargas |
| Qwen/Qwen2.5-0.5B (profesor) | ~494M | No documentado aqui | 15,38 (referencia del autor) | Apache 2.0 (no rollada aqui) | Hugging Face, ampliamente distribuido |
| Otras variantes del Attention Zoo (Hoosha AI) | 494M-535M | No disponible | Publicadas en el leaderboard | MIT segun este repo | Space `Hooshaai/Attention-Zoo-Leaderboard` |

La diferencia de 13,5x en perplejidad frente al profesor (207,14 vs 15,38) deja claro que este checkpoint no es competitivo para uso general; su comparativa natural es dentro del banco de pruebas, no frente a otros modelos de 0,5B.

## Limitaciones y advertencias

- Deterioro severo de calidad: la perplejidad de 207,14 es mas de 13 veces la del modelo base; no debe usarse en aplicaciones reales de generacion de texto.
- El operador `LoRAAttention` no comprime: `compression_rate` ~1,0 y `num_compressed_layers` 0, por lo que no hay ahorro de memoria ni de computo pese a la etiqueta `subquadratic-attention`.
- Riesgo elevado de alucinacion y texto incoherente derivado de la perdida de calidad tras la cirugia.
- Cobertura idiomatica limitada al ingles; sin documentacion de otros idiomas.
- La destilacion se realizo exclusivamente sobre WikiText-2 en validacion, con dominio y distribucion muy acotados; la generalizacion fuera de ese corpus no esta evaluada.
- Metrica no verificada: el propio `model-index` marca `verified: false`; el unico evaluador es el autor.
- Restricciones de licencia: licencia MIT (archivo LICENSE en `github.com/tahamajs/NeuralOps`), lo que permite uso comercial; debe respetarse ademas la licencia del modelo base Qwen/Qwen2.5-0.5B, no detallada en la informacion disponible.
- Dependencia de una libreria minoritaria (`neuralops`); la falta de soporte en runtimes estandar como vLLM o TGI requiere trabajo de conversion no documentado.
- Contexto maximo no declarado: no asumir ventanas largas sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-lora-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Leaderboard del Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de metricas brutas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de LoRAAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/lora_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
