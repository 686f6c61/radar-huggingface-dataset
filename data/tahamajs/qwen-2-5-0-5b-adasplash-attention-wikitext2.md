# tahamajs/qwen-2.5-0.5b-adasplash-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-adasplash-attention-wikitext2` es un checkpoint experimental publicado por el usuario tahamajs dentro del proyecto NeuralOps ("Attention Surgery Zoo"). Parte del modelo base Qwen/Qwen2.5-0.5B (494 millones de parametros, 24 capas de decodificador, dimension oculta 896, 14 cabezas de consulta y 2 de clave/valor con GQA, RoPE con theta 1.000.000) y sustituye 18 de sus 24 bloques de atencion (75 %, topologia híbrida 3:1) por el operador `adasplash_attention` (AdaSplashAttention), una atencion subcuadratica basada en alpha-entmax con radio local de splash.

Tras la cirugia de atencion, el autor aplica una destilacion de conocimiento en dos etapas sobre representaciones ocultas usando WikiText-2 (`Salesforce/wikitext`, split de validacion), con el objetivo de recuperar la perplejidad perdida por el reemplazo de los bloques nativos. El resultado declarado es una perplejidad post-destilacion de 251,72 frente a una linea base del profesor de 15,38, lo que indica que el modelo sigue muy lejos de la calidad del original.

Su relevancia es fundamentalmente de investigacion: sirve como banco de pruebas reproducible para evaluar si los operadores de atencion subcuadraticos pueden injertarse en modelos causales compactos y cuanto coste de calidad implica. No es un modelo destinado a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2) con atencion hibrida: 18/24 capas `adasplash_attention` + 6/24 capas GQA softmax nativas |
| Parametros totales | 494 millones (heredados de Qwen/Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado a longitud de secuencia 512) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | MIT |
| Formato de pesos | FP16 completo (1021,37 MB) mas adaptador; tamano del repo 1,6 GB |

## Arquitectura y entrenamiento

El modelo conserva la columna vertebral de Qwen2.5-0.5B: 24 bloques de decodificador con dimension oculta D=896, 14 cabezas de consulta, 2 cabezas de clave/valor (GQA) y dimension por cabeza d_h=64, con RoPE configurado a theta=1.000.000. La modificacion consiste en sustituir los bloques de atencion en los indices de capa [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] por `AdaSplashAttention` envuelto en un `QwenAttentionAdapter`, manteniendo intactas las capas [3, 7, 11, 15, 19, 23] como anclas de atencion GQA softmax para preservar el enrutamiento contextual global. Cada capa transplantada hereda los tensores preentrenados `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y una unica proyeccion de salida sin duplicar. El operador AdaSplash combina alpha-entmax con un radio local de splash y ofrece despacho de kernel en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento es una destilacion de conocimiento en dos etapas sobre representaciones ocultas, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con la arquitectura de cacheado offline de representaciones de NeuralOps (0 MB de VRAM del profesor en GPU). La etapa 1 (30 % del presupuesto, 95 pasos) congela embeddings, MLPs y `lm_head` y entrena solo modulos de atencion y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping de gradiente 1.0), pesos maestros en FP32 con AMP FP16 y `GradScaler`, minimizando MSE por capa mas 0,25 veces (1 - coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70 % del presupuesto, 220 pasos) realiza destilacion extremo a extremo de representaciones con la misma perdida pero con peso 0,50 en el termino coseno y lr=6.0e-5, saltando `lm_head`. No se reporta RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva causal en ingles, heredada del modelo base Qwen2.5-0.5B.
- Soporte de atencion causal con GQA y RoPE, compatible con el pipeline `text-generation`.
- Capacidad de ejecucion con operadores de atencion subcuadratica mediante kernels CUDA/Triton/PyTorch.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.
- Capacidades multilingues: no disponibles; la model card declara unicamente ingles.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint permite medir de forma reproducible el impacto de sustituir bloques softmax por AdaSplash en un modelo causal de 0,5B, comparando perplejidad antes y despues de la destilacion.
- Validacion de pipelines de "attention surgery": sirve para probar el flujo de transplantar operadores desde NeuralOps sobre un modelo Hugging Face y verificar que la herencia de pesos `q_proj`/`k_proj`/`v_proj`/`o_proj` funciona sin colapso de proyecciones.
- Benchmark de destilacion de representaciones: al publicar perplejidad pre-KD (470.312,09) y post-KD (251,72), permite evaluar protocolos de destilacion en dos etapas con presupuestos de pasos concretos (95 + 220).
- Pruebas de kernels CUDA/Triton: el despacho en tres niveles de AdaSplash lo hace util para validar correccion numerica y rendimiento de kernels en GPUs consumer como la RTX 3090.
- Estudio de topologias hibridas: la proporcion 3:1 (18 capas subcuadraticas, 6 anclas GQA) permite experimentar con otras proporciones y medir el equilibrio entre eficiencia y recuperacion de cabezas de induccion.
- Docencia y formacion: como ejemplo didactico de cirugia de atencion y destilacion sobre un modelo compacto de 494M de parametros con licencia MIT.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (Qwen/Qwen2.5-0.5B) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad zero-shot del estudiante pre-KD | 470.312,09 | Inmediatamente tras el transplante de 18/24 capas |
| Perplejidad del estudiante post-KD | 251,72 | Tras destilacion en dos etapas de representaciones ocultas |
| Delta absoluto de perplejidad | -470.060,37 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplejidad | 99,95 % | Recuperacion desde el pico post-cirugia |

Todas las metricas se midieron en el split de validacion de WikiText-2 (`wikitext-2-raw-v1`) a longitud de secuencia 512, con batch_size=8 y grad_accum=4, en una NVIDIA GeForce RTX 3090 de 24 GB. Los resultados estan declarados por el autor y no estan verificados (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint se publica en FP16 con 1021,37 MB de pesos, por lo que la inferencia en FP16 requiere aproximadamente 1,5-2 GB de VRAM contando cache KV y overhead; el repo completo ocupa 1,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; el autor uso una NVIDIA GeForce RTX 3090 de 24 GB para la destilacion.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Opciones de despliegue: la libreria declarada es `neuralops`, necesaria para cargar el operador `adasplash_attention` y su adaptador; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el despacho de kernels requiere CUDA o Triton (con fallback PyTorch).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-adasplash-attention-wikitext2 | 494M | No disponible (evaluado a 512) | 251,72 (post-KD) | MIT | Hugging Face, libreria neuralops |
| Qwen/Qwen2.5-0.5B (profesor) | 494M | 32.768 tokens (segun Qwen2.5) | 15,38 (medido por el autor) | Apache 2.0 (segun Qwen) | Hugging Face, transformers |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | No disponible | Apache 2.0 | Hugging Face, transformers |

La comparativa directa con el profesor muestra una brecha de perplejidad de mas de 16 veces (251,72 frente a 15,38), lo que situa al checkpoint muy por debajo del modelo base en calidad de lenguaje. No se dispone de datos de otros modelos con atencion subcuadratica injertada para comparar.

## Limitaciones y advertencias

- La perplejidad post-destilacion (251,72) es mas de 16 veces superior a la del profesor (15,38), lo que indica una degradacion severa de la calidad del lenguaje; no es apto para uso en produccion.
- El autor declara los resultados como no verificados (`verified: false`); no hay evaluacion independiente.
- Solo se evalua en WikiText-2 a longitud 512; no hay datos de contexto largo ni de tareas downstream (MMLU, HumanEval, GSM8K, etc.).
- Idioma limitado a ingles segun los metadatos; no se documenta soporte multilingue.
- Requiere la libreria `neuralops` y kernels CUDA/Triton para el operador `adasplash_attention`; la portabilidad a otros runtimes (llama.cpp, vLLM, TGI) no esta documentada.
- Riesgo de alucinacion elevado por la degradacion de perplejidad; no se han realizado evaluaciones de seguridad ni de sesgos.
- Licencia MIT, permisiva para uso comercial, pero la idoneidad tecnica del checkpoint para produccion es cuestionable.
- El modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 segun Qwen); conviene verificar la compatibilidad al redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-adasplash-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de AdaSplashAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/adasplash_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
