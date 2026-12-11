# ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw

## Resumen

Qwen4-35B-A3B-EXL3-5.05bpw es una cuantizacion de alta fidelidad del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario ProCreations. Utiliza el formato EXL3 (ExLlamaV3) a 5,05 bits por peso, con el objetivo de reducir el peso en VRAM del modelo original en BF16 (72,7 GB) hasta unos 25,4 GB manteniendo una divergencia KL muy baja respecto al modelo de referencia. Es relevante para quienes quieren desplegar un modelo MoE de gran tamano en hardware mas modesto sin renunciar a la calidad del BF16 original.

El modelo base es un transformer MoE con 30 capas Gated DeltaNet y 10 capas Qwen Sparse Attention, 256 expertos enrutados con top-8, hyper-conexiones de 4 flujos y una tabla de embeddings n-grama PLE de 128 dimensiones. La cuantizacion emplea tecnicas avanzadas como hessianos Fisher/KL del lado de salida (YAQA), calibracion multi-dominio con trazas auto-destiladas en BF16 y proteccion de precision en capas criticas.

Esta ficha cubre especificaciones, receta de cuantizacion, evaluacion real con kernels y requisitos de hardware, basandose exclusivamente en la informacion publicada en la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, 256 expertos enrutados top-8, 4-stream hyper-connections, tabla PLE n-grama 128-D |
| Parametros totales | 12.681.027.200 (pesos safetensors del checkpoint cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | No disponible (el nombre indica A3B, es decir, ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | No disponible (la evaluacion incluye long context 8K; el ejemplo de uso configura `max_num_tokens=65536`) |
| Tipos de cuantizacion | EXL3 a 5,05 bpw; `head_bits=8` para `lm_head`; tabla PLE n-grama pre-cuantizada a 8 bits (`rfn=0.00434`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion lineal (Gated DeltaNet) con capas de atencion dispersa (Qwen Sparse Attention) en una arquitectura MoE con 256 expertos enrutados y top-8, ademas de hyper-conexiones de 4 flujos y una tabla de embeddings n-grama PLE de 128 dimensiones que se mantiene fuera de la VRAM (en disco o RAM del host). Esta cuantizacion no reentrena el modelo: aplica una receta de cuantizacion post-entrenamiento sobre los pesos BF16.

La receta de cuantizacion incluye: hessianos Kronecker Fisher/KL del lado de salida (260 tensores, calculados con `yaqa_hessians.py` con `-s out -r 96 -n 2`) para que la asignacion de bits y la optimizacion de trellis minimicen la divergencia KL de salida en lugar del MSE de pesos; calibracion multi-dominio con 300 secuencias empaquetadas de 2048 tokens (~614K tokens), combinando ~40% de trazas auto-destiladas en BF16 de razonamiento y codigo con ~60% de corpus disjuntos de codigo agentico, ingenieria de software, razonamiento matematico e instrucciones; y proteccion de precision en `lm_head` (8 bits), columna GDN/QSA, routers, expertos compartidos y hyper-conexiones. El modulo MTP cuantizado se actualizo el 2026-12-09 con los pesos MTP de Qwen del 2026-12-07 (`-mb 6 -hq 2`), mejorando la aceptacion de drafts del 61,5% al 80,4% con `num_draft_tokens=3` (verificado sobre la variante 4.5bpw).

## Capacidades

- Generacion de texto y razonamiento general, segun los dominios de calibracion y evaluacion (agentic coding, coding, math reasoning, instruction following, long context 8K).
- Generacion de codigo, incluido codigo agentico y Python ejecutable (la suite de evaluacion incluye 12 prompts de Python ejecutable).
- Razonamiento matematico con respuestas de enteros exactos (12 prompts de matemáticas de enteros exactos en la suite).
- Seguimiento de instrucciones (8 prompts de general/IF en la suite de evaluacion).
- Capacidad de contexto largo, evaluada hasta 8K tokens en la tabla de benchmarks; el ejemplo de uso configura `max_num_tokens=65536`.
- Decodificacion especulativa mediante modulo MTP cuantizado (draft acceptance del 80,4% con 3 tokens draft en la variante 4.5bpw).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque el dominio "agentic coding" aparece en la calibracion y evaluacion.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Generacion de codigo en produccion: el checkpoint conserva una KLD de 0,01202 en el dominio de coding respecto al BF16, por lo que puede integrarse en pipelines de generacion y revision de codigo donde se requiera fidelidad alta al modelo original con menos VRAM.
- Agentes de codificacion autonoma: la calibracion incluye un 60% de corpus agentico y la evaluacion mide KLD en agentic coding (0,01125), lo que lo hace adecuado para tareas de edicion multi-archivo y razonamiento sobre repositorios.
- Razonamiento matematico asistido: con KLD de 0,00959 en math reasoning y capacidad de respuestas enteras exactas, sirve para tutoria, verificacion de calculos y generacion de problemas resueltos.
- Asistentes con contexto largo: la evaluacion incluye long context 8K (KLD 0,00758) y el ejemplo de uso soporta hasta 65.536 tokens en cache, util para analisis de documentos extensos o conversaciones multi-turno largas.
- Despliegue en estaciones de trabajo con GPU consumer de gama alta: los pesos ocupan 25,4 GB en VRAM, lo que permite ejecutarlo en una unica GPU de 24-32 GB si se aloja la tabla PLE (20,8 GB) en RAM del host o disco.
- Servicio de inferencia con decodificacion especulativa: el modulo MTP cuantizado permite acelerar la generacion con draft acceptance alto, adecuado para APIs de baja latencia.
- Experimentacion e investigacion en cuantizacion: la receta documentada (YAQA, calibracion multi-dominio, proteccion de precision) sirve como referencia para estudiar el impacto de la cuantizacion en modelos MoE hibridos.

## Benchmarks y rendimiento

Evaluacion con kernels reales sobre 5 dominios de divergencia KL estrictamente reservados y una suite de 48 prompts verificables (16 agentic coding, 12 Python ejecutable, 12 matematicas de enteros exactos, 8 general/IF). Los tamanos se dividen en pesos (VRAM) y tabla PLE n-grama (RAM/disco).

| Checkpoint | Pesos (VRAM) | PLE n-grama (RAM/disco) | KLD agentic | KLD coding | KLD math | KLD general | KLD longctx 8K | KLD medio 4 dom. | Precision 48 prompts | Longitud tokens vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (BF16 ref) | 72,7 GB (67,7 GiB) | 41,0 GB (38,2 GiB) | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42% (29/48) | 1,000x |
| Qwen4-35B-A3B-FP8 (oficial) | 39,7 GB (37,0 GiB) | 20,5 GB (19,1 GiB) | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33% (28/48) | 1,048x |
| RadixArk NVFP4 | 26,4 GB (24,6 GiB) | 20,5 GB (19,1 GiB) | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33% (28/48) | 1,042x |
| EXL3 3.05bpw | 17,3 GB (16,1 GiB) | 15,7 GB (14,6 GiB) | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33% (28/48) | 1,010x |
| EXL3 4.5bpw | 23,3 GB (21,7 GiB) | 15,7 GB (14,6 GiB) | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58% (31/48) | 1,087x |
| **EXL3 5.05bpw (este)** | **25,4 GB (23,6 GiB)** | **20,8 GB (19,4 GiB)** | **0,01125** | **0,01202** | **0,00959** | **0,04637** | **0,00758** | **0,01981** | **56,25% (27/48)** | **1,026x** |
| EXL3 6.05bpw | 29,4 GB (27,4 GiB) | 20,8 GB (19,4 GiB) | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33% (28/48) | 1,051x |

Observaciones: la variante 5.05bpw obtiene la mejor KLD media de 4 dominios (0,01981) entre las cuantizaciones comparadas, superando ligeramente a la 4.5bpw (0,02174) y a la 6.05bpw (0,01766 en 4 dominios, aunque con mejor KLD en general); en precision de la suite de 48 prompts queda por debajo del BF16 (56,25% vs 60,42%) y de la 4.5bpw (64,58%). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 25,38 GB (23,64 GiB) para los pesos del modelo en GPU. La tabla PLE n-grama de 128 dimensiones ocupa 20,80 GB (19,37 GiB) adicionales en disco o RAM del host, fuera de la VRAM.
- Tamano total en disco: 46,18 GB.
- GPU recomendadas: no especificadas en la informacion; por el tamano de pesos, una GPU con 24 GB o mas de VRAM es el minimo practico, y 32 GB o mas deja margen para cache KV y contexto.
- GPU consumer: cabe en tarjetas de 24 GB (por ejemplo, RTX 4090) si se aloja la tabla PLE en RAM del host; en tarjetas de 16 GB no cabe con esta cuantizacion.
- Opciones de despliegue: ExLlamaV3 (formato nativo EXL3), con soporte del modulo MTP para decodificacion especulativa. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas en la informacion.
- Latencia y throughput: no disponibles; la model card reporta aceptacion de drafts del 80,4% con 3 tokens draft en la variante 4.5bpw, pero no cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD medio 4 dom. | Precision 48 prompts | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B-A3B (segun nombre) | No disponible | 0,00000 (referencia) | 60,42% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (oficial) | 35B-A3B | No disponible | 0,02188 | 58,33% | Apache 2.0 | Hugging Face |
| RadixArk NVFP4 | 35B-A3B | No disponible | 0,04120 | 58,33% | No disponible | Hugging Face |
| EXL3 4.5bpw (ProCreations) | 35B-A3B | No disponible | 0,02174 | 64,58% | Apache 2.0 | Hugging Face |
| **EXL3 5.05bpw (este)** | 35B-A3B | No disponible | **0,01981** | 56,25% | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se dispone de datos de modelos de otros autores con los que comparar directamente.

## Limitaciones y advertencias

- Riesgo de degradacion por cuantizacion: la KLD media de 4 dominios es 0,01981 frente a 0 en BF16; la precision en la suite de 48 prompts baja del 60,42% al 56,25%, por lo que no es equivalente al modelo original en tareas verificables.
- La precision de la suite de 48 prompts (56,25%) es inferior a la de la variante 4.5bpw (64,58%) y a la 6.05bpw (58,33%), lo que sugiere que el punto 5.05bpw no domina en todas las metricas.
- La tabla PLE n-grama debe residir en RAM o disco (20,8 GB); si el host no dispone de memoria suficiente, el rendimiento puede degradarse o el modelo puede no cargar.
- Sesgos conocidos: no disponibles en la informacion.
- Riesgo de alucinacion: no cuantificado en la informacion; aplica el riesgo inherente al modelo base.
- Limitaciones de idioma: no disponibles; la calibracion y evaluacion se centran en ingles tecnico (codigo, matematicas, instrucciones).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B y el cumplimiento de sus terminos.
- El formato EXL3 requiere ExLlamaV3; no es directamente compatible con otros motores de inferencia sin conversion.
- El modulo MTP se actualizo con pesos de fecha 2026-12-07; versiones anteriores del modulo pueden tener menor aceptacion de drafts.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante EXL3 3.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Variante EXL3 4.5bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Variante EXL3 6.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
- Paper, blog o repositorio de ExLlamaV3: no disponible en la informacion
- Demo: no disponible en la informacion
