# ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw

## Resumen

Qwen4-35B-A3B-EXL3-4.5bpw es una cuantizacion de alta fidelidad del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario ProCreations. Utiliza el formato EXL3 (ExLlamaV3) a 4.5 bits por peso, con el objetivo de reducir el espacio en VRAM de 72,7 GB (BF16) a 23,3 GB sin degradar de forma significativa la calidad de salida. El modelo base es un transformer de tipo Mixture of Experts (MoE) con arquitectura hibrida que combina capas Gated DeltaNet y Qwen Sparse Attention.

La cuantizacion emplea una receta avanzada basada en Hessianos Fisher/KL del lado de la salida (YAQA), calibracion multi-dominio con destilacion propia desde BF16 y proteccion de precision en componentes criticos como lm_head, routers, expertos compartidos y hyper-conexiones. Ademas, incluye una tabla de embeddings n-gram PLE de 128 dimensiones pre-cuantizada a 6 bits que se mantiene fuera de la VRAM (en disco o RAM de host).

Es relevante porque demuestra que es posible ejecutar un modelo MoE de gran tamano con calidad cercana a BF16 en hardware de consumo o GPUs de gama media, manteniendo un equilibrio favorable entre VRAM ocupada y divergencia KL respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Gated DeltaNet + Qwen Sparse Attention) |
| Parametros totales | 11.624.062.592 (segun safetensors; el nombre comercial indica 35B-A3B) |
| Parametros activos | 3B (top-8 de 256 expertos enrutados) |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de uso (max_num_tokens=65536); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | EXL3 4.5 bpw (pesos), tabla PLE n-gram a 6 bits, lm_head a 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 30 capas Gated DeltaNet y 10 capas Qwen Sparse Attention, 256 expertos enrutados con activacion top-8, hyper-conexiones de 4 flujos y una tabla de embeddings PLE n-gram de 128 dimensiones. La cuantizacion EXL3 ha sido realizada con ExLlamaV3 en su rama `dev`, que incorpora soporte nativo para `Qwen4MoeForConditionalGeneration`.

La receta de cuantizacion incluye tres innovaciones destacables: (1) Hessianos Fisher/KL del lado de la salida calculados con `yaqa_hessians.py` (260 tensores, `-s out -r 96 -n 2`), que optimizan la divergencia KL de salida en lugar del error cuadratico medio de los pesos; (2) calibracion multi-dominio con 300 secuencias empaquetadas de 2048 tokens (~614K tokens), compuestas por un 40% de trazas de razonamiento y codigo autodestiladas desde BF16 y un 60% de corpus disjuntos de codigo agentico, ingenieria de software, razonamiento matematico e instrucciones; y (3) proteccion de precision en lm_head (8 bits), columna GDN/QSA, routers, expertos compartidos y hyper-conexiones.

## Capacidades

- Generacion de texto y razonamiento general con modo de instrucciones.
- Razonamiento matematico y resolucion de problemas de enteros exactos.
- Generacion de codigo Python ejecutable y codigo agentico multi-paso.
- Soporte de tool calling y function calling (heredado del modelo base).
- Capacidades agenticas y razonamiento multi-paso (evaluado en el dominio `agentic_coding`).
- Manejo de contexto largo (evaluado especificamente en la ventana de 8K tokens).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tabla PLE n-gram de 128 dimensiones para enriquecimiento de representaciones.

## Casos de uso

- Asistente de codigo en produccion: el modelo puede generar funciones Python ejecutables y codigo agentico, integrándose en pipelines de CI/CD o entornos de desarrollo con tool calling, ocupando solo 23,3 GB de VRAM.
- Razonamiento matematico automatizado: adecuado para resolver problemas de enteros exactos y matematicas de nivel competitivo, con una divergencia KL de 0,01043 frente a BF16 en el dominio de math_reasoning.
- Agentes autonomos multi-paso: su evaluacion especifica en agentic_coding y su soporte de tool calling lo hacen apto para orquestacion de tareas con multiples llamadas a herramientas.
- Despliegue en GPU de consumo: con 23,3 GB de pesos, puede ejecutarse en GPUs como RTX 4090 (24 GB) si se gestiona la tabla PLE en RAM de host, permitiendo inferencia local de un MoE de gran tamano.
- Procesamiento de contexto largo: la evaluacion en ventana de 8K y el soporte de hasta 65.536 tokens en cache lo habilitan para analisis de documentos extensos y conversaciones multi-turno largas.
- Generacion de instrucciones y texto general: con una divergencia KL de 0,05079 en general_if, es util para tareas de seguimiento de instrucciones en produccion donde se prioriza el ahorro de VRAM.
- Servicio de inferencia de bajo coste: al reducir la VRAM de 72,7 GB a 23,3 GB, permite servir el modelo en una sola GPU de gama media-alta en lugar de requerir multiples A100/H100.

## Benchmarks y rendimiento

Evaluacion sobre 5 dominios de divergencia KL retenidos y una suite de 48 prompts verificables (16 agentic coding, 12 Python ejecutable, 12 matematicas de enteros exactos, 8 general/IF):

| Checkpoint | Pesos (VRAM) | PLE n-gram (RAM/Disco) | Agentic KLD | Coding KLD | Math KLD | General KLD | LongCtx 8K KLD | Media 4-dom KLD | Precision 48 prompts | Long. tokens vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (BF16 ref) | 72,7 GB | 41,0 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42% (29/48) | 1,000x |
| Qwen4-35B-A3B-FP8 (oficial) | 39,7 GB | 20,5 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33% (28/48) | 1,048x |
| RadixArk NVFP4 | 26,4 GB | 20,5 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33% (28/48) | 1,042x |
| EXL3 3.05bpw | 17,3 GB | 15,7 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33% (28/48) | 1,010x |
| **EXL3 4.5bpw (este)** | **23,3 GB** | **15,7 GB** | **0,01220** | **0,01355** | **0,01043** | **0,05079** | **0,00881** | **0,02174** | **64,58% (31/48)** | **1,087x** |
| EXL3 5.05bpw | 25,4 GB | 20,8 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25% (27/48) | 1,026x |
| EXL3 6.05bpw | 29,4 GB | 20,8 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33% (28/48) | 1,051x |

La variante 4.5bpw obtiene la mayor precision en la suite de 48 prompts (64,58%), superando incluso al BF16 de referencia (60,42%), lo que sugiere que la calibracion con destilacion propia puede compensar parte de la perdida de cuantizacion en tareas verificables.

## Requisitos de hardware

- VRAM para pesos: 23,27 GB (21,67 GiB) en GPU.
- Tabla PLE n-gram: 15,68 GB (14,60 GiB) que se mantiene en disco o RAM de host, fuera de VRAM.
- Espacio total en disco: 38,95 GB.
- GPU recomendadas: RTX 4090 (24 GB) al limite para pesos; A100 40/80 GB, H100, L40S o RTX 6000 Ada para mayor holgura y contexto largo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) siempre que la tabla PLE resida en RAM de host; requiere al menos ~16 GB de RAM de sistema adicionales.
- Opciones de despliegue: ExLlamaV3 (framework nativo, con soporte de `Qwen4MoeForConditionalGeneration`). Otros backends como vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Contexto en cache: el ejemplo oficial configura `max_num_tokens=65536`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Pesos (VRAM) | Contexto | Media KLD (4-dom) | Precision 48 prompts | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| **Qwen4-35B-A3B EXL3 4.5bpw** | 35B totales / 3B activos | 23,3 GB | hasta 65.536 tokens (cache) | 0,02174 | 64,58% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B FP8 (oficial) | 35B totales / 3B activos | 39,7 GB | no disponible | 0,02188 | 58,33% | Apache 2.0 | Hugging Face |
| RadixArk Qwen4-35B-A3B NVFP4 | 35B totales / 3B activos | 26,4 GB | no disponible | 0,04120 | 58,33% | no disponible | Hugging Face |
| Qwen4-35B-A3B EXL3 6.05bpw | 35B totales / 3B activos | 29,4 GB | hasta 65.536 tokens (cache) | 0,01766 | 58,33% | Apache 2.0 | Hugging Face |

Frente a FP8 oficial, la variante EXL3 4.5bpw ocupa un 41% menos de VRAM con una divergencia KL media comparable (0,02174 vs 0,02188) y mayor precision en la suite verificable. Frente a NVFP4, mejora la divergencia KL media a la mitad (0,02174 vs 0,04120) con menor VRAM. Frente a la variante 6.05bpw, sacrifica algo de fidelidad KL (0,02174 vs 0,01766) a cambio de 6,1 GB menos de VRAM.

## Limitaciones y advertencias

- La tabla PLE n-gram de 15,68 GB debe residir en disco o RAM de host; un sistema con poca RAM puede sufrir cuellos de botella de E/S.
- La longitud de tokens generada es un 8,7% mayor que en BF16 (1,087x), lo que puede aumentar costes de inferencia en produccion.
- Divergencia KL en el dominio general_if relativamente alta (0,05079) frente a otros dominios, lo que puede afectar a tareas de instrucciones generales.
- La evaluacion se limita a 48 prompts y 5 dominios; no hay datos publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equivalente al modelo base.
- Requiere ExLlamaV3 en su rama `dev`; otros backends de inferencia no estan confirmados.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificar ligeramente este comportamiento en dominios fuera de la calibracion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante EXL3 3.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Variante EXL3 5.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Variante EXL3 6.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
- Repositorio de ExLlamaV3: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
