# tompoper/cflow

## Resumen

cflow (arch2_4_combined) es un transformer decoder-only de arquitectura personalizada desarrollado por el autor independiente tompoper dentro del proyecto cflow, un motor de inferencia en streaming escrito en Rust y orientado a CPU. El modelo combina en cada capa un FFN denso y un bloque MoE disperso con inyeccion retardada de residuales, un diseno pensado para que el grafo de dependencias entre capas permita pipelining vertical en CPU y reduzca el ancho de banda de memoria en la ruta critica.

El repositorio aloja `model.cflow` (17,39 GB), que corresponde al checkpoint arch2_4_8k_16l: 16 capas, hidden de 8192 y aproximadamente 31B parametros totales con top-2-de-8 expertos, es decir, unos 20B parametros activos por token, cuantizado a Q4. La model card distingue este checkpoint del punto de escala menor de 4 capas y 8,34B parametros (arch2_4_8k_4l), que se uso para validar calidad y localidad de cache y que no se aloja en el repositorio.

La relevancia del modelo es experimental: no compite en calidad con modelos frontera, sino que demuestra que co-disenar arquitectura y runtime permite obtener 5,94 tok/s en CPU con un modelo de ~31B, frente a 4,75 tok/s de Ollama con Qwen2.5-32B denso en el mismo hardware. Esta asociado al paper arXiv:2608.23841 y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only pre-norm con FFN denso en paralelo y MoE disperso por capa, inyeccion retardada de residuales (dense delay 1, expert delay 2) |
| Parametros totales | ~31B (checkpoint alojado, 16 capas); 8,34B en el punto de escala de 4 capas; 114M en el cribado |
| Parametros activos | ~20B por token (MoE top-2-de-8) |
| Longitud de contexto | 2.048 tokens (modelo alojado); 512 en el cribado de 114M |
| Tipos de cuantizacion | Q4 (checkpoint alojado); no se documentan otros formatos |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `model.cflow` (formato propio del runtime cflow); no disponible en safetensors ni GGUF |
| Hidden dim | 8.192 (16 capas); 512 (114M) |
| Capas | 16 (alojado); 4 (8,34B); 6 (114M) |
| Cabezas de atencion | 128, head dim 64 (multi-head, sin GQA) |
| FFN denso oculto | 32.768 (16 capas); 2.048 (114M) |
| FFN de experto oculto | 4.096 (16 capas); 512 (114M) |
| Expertos / top-k | 8 / 2 |
| Vocabulario | 50.257 (GPT-2 BPE) |
| Normalizacion | RMSNorm (eps=1e-6) en entrada de atencion, entrada de FFN y pre-lm_head |
| Activacion | GeGLU en FFN denso y en expertos |
| RoPE | Base 10000, half-interleave |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con pre-norm y atencion multi-head estandar (proyecciones Q/K/V/O sin bias, RoPE base 10000 con half-interleave, mascara causal y KV cache). La innovacion esta en el bloque FFN: cada capa contiene un FFN denso GeGLU y un MoE con router lineal, seleccion top-k y softmax sobre los expertos elegidos, sin perdida auxiliar de balanceo. El FFN denso lee de un residual retardado una capa, mientras que los expertos se enrutan sobre el residual actual pero se inyectan dos capas mas tarde (DelayedSum). Esto genera un DAG de dependencias en el que las lecturas de pesos densos y de expertos de la capa N pueden solaparse con el computo de la capa N-1, lo que segun el autor reduce el ancho de banda de memoria de la ruta critica de 9,00 a 4,50 MB/token, un factor 2,00x.

El entrenamiento se documenta en tres escalas. El cribado de 114M se entreno sobre TinyStories (431M tokens de train, 24M de test), con tokenizer GPT-2 BPE, secuencias de 512, AdamW (betas 0,9/0,95, eps 1e-8, weight decay 0,1), learning rate 3e-4 con warmup lineal de 200 pasos y decaimiento coseno hasta 1e-5, clipping de norma global 1,0, batch de 8, 10.000 pasos, precision float32 y una RTX 3060 de 12 GB. El punto de escala de 8,34B (4 capas) se entreno sobre los mismos splits de TinyStories con AdamW de 8 bits (bitsandbytes) y learning rate 1e-4 con warmup lineal de 500 pasos; la model card se trunca en ese punto. No se documentan datos de RLHF, DPO ni el volumen de tokens de preentrenamiento a gran escala, aunque el tag de dataset incluye HuggingFaceFW/fineweb-edu.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de 2.048 tokens.
- Razonamiento basico y coherencia narrativa a nivel de frases cortas, validado en TinyStories (perplejidad 4,52 en el punto de 4 capas).
- Soporte de decodificacion en CPU con pipelining vertical y cuantizacion Q4 mediante el runtime cflow en Rust.
- Aprovechamiento de instrucciones AVX-512 en CPU (Ice Lake y posteriores).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: solo ingles.
- No se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion en arquitecturas pipeline-native: el modelo sirve como banco de pruebas reproducible para estudiar el solapamiento de lecturas de pesos y computo en CPU, con un DAG de dependencias documentado y un runtime de referencia en Rust.
- Inferencia en CPU sin GPU: con 17,39 GB en Q4 y 5,94 tok/s en un Xeon Ice Lake de 32 hilos, es viable para entornos con CPU dedicada y sin acelerador, como servidores de staging o laboratorios.
- Generacion de texto narrativo corto en ingles: el entrenamiento sobre TinyStories lo hace adecuado para historias simples y frases coherentes, no para texto tecnico o de dominio general.
- Evaluacion comparativa de motores de inferencia: permite medir throughput y ancho de banda efectivo frente a llama.cpp u Ollama en el mismo hardware, con cifras publicadas y reproducibles.
- Docencia sobre MoE y residuales retardados: la implementacion por capa esta descrita paso a paso, lo que facilita explicar enrutamiento top-k, GeGLU y RMSNorm sobre un caso real.
- Prototipado de decodificacion especulativa y tecnicas de streaming: el motor cflow y el formato de pesos propio permiten experimentar con estrategias de prefetch y planificacion de capas.
- Pruebas de regresion de calidad a pequena escala: el punto de 114M, entrenable en una RTX 3060, permite validar cambios de arquitectura antes de escalar.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| Perplejidad de test (114M, TinyStories, 10K pasos) | 6,50 |
| Top-1 accuracy (114M, TinyStories, 10K pasos) | 56,8 % |
| Perplejidad de validacion (8,34B / 4 capas, TinyStories, 10K pasos) | 4,52 |
| Top-1 accuracy (8,34B / 4 capas, TinyStories, 10K pasos) | 61,4 % |
| Throughput de decodificacion en CPU (~31B / 16 capas, Q4, 32 hilos) | 5,94 tok/s |
| Ancho de banda de memoria efectivo | 61 GB/s (30 % del pico de 204,8 GB/s) |
| Reduccion de ancho de banda por pipelining | 2,00x (9,00 a 4,50 MB/token) |

Comparativa de decodificacion en CPU publicada por el autor (AWS r6i.8xlarge, Xeon Ice Lake, 256 GB DDR4):

| Motor | Modelo | Cuantizacion | tok/s |
|---|---|---|---|
| cflow | arch2_4_8k_16l (~31B MoE, ~20B activos) | Q4 | 5,94 |
| Ollama (llama.cpp) | Qwen2.5-32B (32B denso) | Q4 GGUF | 4,75 |
| vLLM CPU | Qwen2.5-32B-Instruct (32B denso) | GPTQ-Int4 | 1,65 |

El propio autor advierte que los modelos comparados no son equivalentes en calidad ni en arquitectura: la cifra mide lo que logra una arquitectura co-disenada con su runtime, no un resultado igualado en calidad.

## Requisitos de hardware

- VRAM: no aplica para el checkpoint alojado, disenado para CPU; en Q4 ocupa 17,39 GB de memoria del sistema.
- Memoria RAM recomendada: 32 GB o mas para margen sobre los 17,39 GB de pesos mas el KV cache y el overhead del runtime.
- GPU recomendadas: ninguna especifica; el autor entrena el cribado de 114M en una RTX 3060 de 12 GB, pero el checkpoint de ~31B no se ha validado en GPU.
- Cabe en GPU de consumo: no de forma directa en Q4 sin cuantizacion adicional; el formato `model.cflow` no es compatible con llama.cpp ni con Ollama.
- Despliegue: exclusivamente mediante el runtime cflow (Rust), con soporte de AVX-512; no hay soporte documentado en vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: 5,94 tok/s en Xeon Ice Lake de 32 hilos; el rendimiento en otros procesadores no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en CPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cflow (arch2_4_8k_16l) | ~31B totales, ~20B activos | 2.048 | 5,94 tok/s (Q4, 32 hilos) | MIT | Pesos en HF, runtime propio |
| Qwen2.5-32B | 32B densos | 32.768 (Qwen2.5-32B) | 4,75 tok/s (Q4 GGUF, Ollama) | Apache 2.0 | Pesos en HF, GGUF, amplio ecosistema |
| Qwen2.5-32B-Instruct | 32B densos | 32.768 | 1,65 tok/s (GPTQ-Int4, vLLM CPU) | Apache 2.0 | Pesos en HF, integracion en vLLM |

La comparacion es solo de rendimiento en CPU: cflow no publica resultados en benchmarks de conocimiento general (MMLU, HumanEval, GSM8K) que permitan contrastar calidad con Qwen2.5-32B. En contexto y ecosistema, Qwen2.5-32B es muy superior; en throughput en CPU con su propio runtime, cflow lidera la tabla del autor.

## Limitaciones y advertencias

- Modelo de investigacion: entrenado sobre TinyStories y, segun los tags, fineweb-edu, pero sin datos publicados de preentrenamiento a gran escala; la calidad general fuera de texto narrativo simple es muy limitada.
- Solo ingles; no hay soporte multilingue documentado.
- Contexto de 2.048 tokens, muy inferior al de modelos contemporaneos de tamano similar.
- Riesgo alto de alucinacion y de incoherencia en dominios tecnicos, factuales o de codigo.
- Los benchmarks de calidad (perplejidad 4,52 y top-1 61,4 %) corresponden al checkpoint de 4 capas y 8,34B, no al de 16 capas alojado; no hay metricas de calidad publicadas para el modelo de ~31B.
- Las cifras de rendimiento son declaradas por el autor y no estan verificadas de forma independiente.
- La comparativa con Qwen2.5-32B no iguala calidad ni arquitectura, como admite el propio autor.
- Dependencia total del runtime cflow en Rust: sin soporte en llama.cpp, Ollama, vLLM o TGI, lo que limita la portabilidad y el despliegue en produccion.
- Requiere CPU con AVX-512 para el rendimiento declarado; en procesadores sin esa extension el throughput puede degradarse.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar el estado del proyecto antes de integrarlo.
- Sesgos: no se documenta ninguna evaluacion de sesgos, toxicidad o seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/tompoper/cflow
- Paper: https://arxiv.org/abs/2608.23841
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
