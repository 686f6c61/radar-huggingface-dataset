# RedHatAI/Kimi-K3.1-Pro-DSpark

## Resumen

Kimi K3.1 Pro DSpark es un modelo borrador (draft model) para decodificacion especulativa, disenado para acelerar la inferencia del modelo objetivo Kimi K3.1 Pro de Moonshot AI. Lo desarrolla el equipo Red Hat AI Speculators en colaboracion con el proyecto vLLM, y se publica bajo el identificador RedHatAI/Kimi-K3.1-Pro-DSpark. No es un modelo de lenguaje autonomo: no genera texto por si mismo ni puede invocarse de forma independiente, sino que propone tokens candidatos que el modelo objetivo verifica en paralelo.

El modelo implementa la tecnica DSpark (un esquema de decodificacion especulativa con bloque de borrador y cabeza de confianza) sobre una arquitectura transformer densa de 5 capas y 2.479.976.577 parametros en BF16. Cada capa usa atencion de query agrupada (GQA) con ventana deslizante de 2.048 tokens, 96 cabezas de query y 16 de KV. Consume los hidden states de cinco capas del modelo objetivo (76, 80, 84, 88 y 92) y propone bloques de 7 tokens por pasada, compartiendo embedding y LM head con el verificador.

Su relevancia practica es directa: la decodificacion especulativa es hoy el mecanismo estandar para reducir la latencia en despliegues de LLM de gran tamano. Este checkpoint sustituye a la version preview y ofrece tasas de aceptacion medidas sobre un conjunto amplio de benchmarks (GSM8K, HumanEval, MBPP, MATH-500, SPEED-Bench, MT-Bench, SWE-bench Pro y AIME 2026), con una longitud de aceptacion agrupada de 3.864 tokens por paso de verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 5 capas (draft model para decodificacion especulativa DSpark) |
| Parametros totales | 2.479.976.577 (2.5B) en BF16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens; cada capa de borrador atiende a los ultimos 2.048 |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo es un borrador denso de 5 capas con atencion GQA (96 cabezas de query, 16 de KV, dimension de cabeza 64), tamano oculto 7168 y FFN de 14336. Cada capa aplica una ventana deslizante de 2.048 tokens, de modo que el coste de atencion y la cache KV del borrador permanecen constantes a medida que crece el contexto, lo que mantiene el drafting eficiente hasta el millon de tokens del modelo objetivo. La entrada son los hidden states de las capas 76, 80, 84, 88 y 92 de Kimi K3.1 Pro. El modelo incorpora una cabeza Markov de rango 512 y una cabeza de confianza, y comparte embedding y LM head con el verificador. Propone bloques de 7 tokens por pasada (block_size 7, atencion causal).

El entrenamiento se realiza con la libreria Speculators del proyecto vLLM, con tipo de speculator `dspark`, funcion de perdida combinada (`ce` 0.1 y `tv` 1.8), optimizador Muon con learning rate 0.003 y weight decay 0.0, scheduler coseno con warmup del 5 % y 3 epocas. La secuencia total de entrenamiento es de 32.768 tokens con hasta 8.192 anclas, muestreo desde ancla y decaimiento exponencial por posicion (`dflash_decay_gamma` 4.0). El checkpoint sustituye a Kimi-K3.1-Pro-DSpark-preview.

## Capacidades

- Decodificacion especulativa: propone bloques de 7 tokens candidatos por pasada de forward para que el modelo objetivo los verifique.
- Cabeza de confianza: estima la probabilidad de aceptacion de cada token propuesto, integrada con la cabeza Markov.
- Ventana deslizante fija: mantiene coste de atencion y cache KV constante independientemente de la longitud de contexto.
- Soporte de contexto largo: disenado para operar con la ventana de 1M tokens de Kimi K3.1 Pro.
- Integracion con vLLM: se sirve mediante `--speculative-config` con metodo `dspark`, muestreo probabilistico y rechazo por bloque.
- Metricas por peticion: soporta `--per-request-spec-decode-metrics` para monitorizar la aceptacion en produccion.
- No genera texto de forma autonoma: carece de capacidad de generacion, razonamiento o tool calling por si mismo; hereda el comportamiento del modelo verificador.

## Casos de uso

- Aceleracion de inferencia en produccion con Kimi K3.1 Pro: se despliega junto al modelo objetivo en vLLM para reducir la latencia por token generado, aprovechando la longitud de aceptacion de 3.864 tokens por paso de verificacion en la evaluacion agrupada.
- Servicio de chat interactivo de baja latencia: la aceptacion en MT-Bench (3.393) y en categorias conversacionales de SPEED-Bench permite respuestas mas rapidas en asistentes multi-turno.
- Generacion de codigo en pipelines de CI/CD: con aceptacion de 4.660 en HumanEval y 4.376 en MBPP, es adecuado para tareas de autocompletado y generacion de tests donde el codigo es altamente predecible.
- Razonamiento matematico y STEM: la aceptacion de 5.566 en GSM8K y 4.445 en MATH-500 lo hace util en entornos de resolucion de problemas paso a paso con modelos verificadores grandes.
- Procesamiento de contexto largo: gracias a la ventana deslizante fija, mantiene el drafting eficiente en tareas de RAG y resumen de documentos extensos (aceptacion 4.289 en RAG y 4.176 en summarization de SPEED-Bench).
- Agentes de codigo sobre repositorios: con 3.302 de aceptacion en SWE-bench Pro, acelera bucles de edicion y parcheo en agentes que operan sobre bases de codigo.
- Despliegue multilingue: la aceptacion de 4.090 en la categoria multilingual de SPEED-Bench respalda su uso en servicios con trafico en varios idiomas.

## Benchmarks y rendimiento

Longitud de aceptacion por benchmark (1 + tokens aceptados / borradores; incluye el token bonus), con temperatura 1.0 y top_p 0.95:

| Benchmark | Prompts | Max tokens | Longitud de aceptacion |
|---|---:|---:|---:|
| GSM8K | 1.319 | 1.024 | 5.566 |
| HumanEval | 164 | 1.024 | 4.660 |
| MBPP | 974 | 1.024 | 4.376 |
| MATH-500 | 500 | 2.048 | 4.445 |
| SPEED-Bench low entropy | 302 | 1.536 | 3.619 |
| SPEED-Bench coding | 80 | 4.096 | 4.159 |
| MT-Bench | 80 | 1.024 | 3.393 |
| SWE-bench Pro | 642 | 2.048 | 3.302 |
| AIME 2026 | 30 | 4.096 | 3.429 |
| Agrupado | — | — | 3.864 |

Aceptacion por posicion (porcentaje de pasos de verificacion), agrupada: posicion 1 79 %, posicion 2 61 %, posicion 3 46 %, posicion 4 35 %, posicion 5 27 %, posicion 6 21 %, posicion 7 17 %.

Aceptacion en SPEED-Bench por categoria (880 conversaciones, 1.138 llamadas, max 4.096 tokens):

| Categoria | Longitud de aceptacion | Aceptacion de borrador |
|---|---:|---:|
| Coding | 4.0957 | 44,22 % |
| Humanities | 3.0354 | 29,08 % |
| Math | 3.2025 | 31,46 % |
| QA | 3.4800 | 35,43 % |
| RAG | 4.2890 | 46,99 % |
| Reasoning | 3.5954 | 37,08 % |
| STEM | 3.1874 | 31,25 % |
| Writing | 2.8243 | 26,06 % |
| Multilingual | 4.0903 | 44,15 % |
| Summarization | 4.1758 | 45,37 % |
| Roleplay | 3.0310 | 29,01 % |
| Agrupado | 3.2690 | 32,41 % |

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 5 GB en BF16 (repo de 5,0 GB), independiente de la longitud de contexto gracias a la ventana deslizante de 2.048 tokens por capa.
- El borrador no se ejecuta solo: requiere el modelo objetivo Kimi K3.1 Pro, que en la configuracion de referencia se sirve con `--tensor-parallel-size 8`.
- GPU recomendadas para el conjunto: 8 GPU de clase datacenter (A100/H100) para el modelo objetivo; el borrador anade una carga marginal sobre esa configuracion.
- No cabe en GPU de consumo como un modelo autonomo: el requisito dominante es el verificador, no el borrador.
- Despliegue: vLLM con `--speculative-config` (metodo `dspark`), `--load-format fastsafetensors`, `--trust-remote-code` y `--reasoning-parser kimi_k3`. La configuracion de referencia usa `--max-model-len 65536`, `--max-num-seqs 128`, `--max-num-batched-tokens 8192` y `--gpu-memory-utilization 0.90`.
- Latencia y throughput: no disponibles como cifras absolutas; el beneficio se mide por la longitud de aceptacion (3.864 agrupada), que determina cuantos tokens se generan por paso de verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Kimi-K3.1-Pro-DSpark (este) | 2,5B | 1.048.576 (ventana 2.048) | Draft DSpark | no disponible | Hugging Face |
| Kimi-K3.1-Pro-DSpark-preview | no disponible | no disponible | Draft DSpark (sustituido) | no disponible | Hugging Face (Inferact) |
| Otros borradores de decodificacion especulativa | no disponible | no disponible | Draft (EAGLE, Medusa, etc.) | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento de alternativas comparables, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el verificador Kimi K3.1 Pro no produce salida util; no debe desplegarse como modelo de chat independiente.
- La calidad de la salida depende enteramente del modelo objetivo; el borrador solo afecta a la velocidad.
- La tasa de aceptacion decae con la posicion del bloque (del 79 % en la posicion 1 al 17 % en la 7), por lo que el beneficio es mayor en texto predecible (codigo, matematicas) que en escritura creativa o roleplay (aceptacion 2.824 y 3.031 respectivamente).
- Licencia no disponible: es imprescindible verificar las condiciones de uso comercial antes de un despliegue en produccion, incluida la licencia del modelo verificador.
- Requiere `trust_remote_code` y codigo personalizado, lo que implica revisar el codigo remoto antes de ejecutarlo.
- La configuracion de referencia desactiva la cache de prefijos (`--no-enable-prefix-caching`) y la verificacion adaptativa (`enable_adaptive_verification: false`); otros ajustes pueden alterar las tasas de aceptacion reportadas.
- No se dispone de informacion sobre sesgos, alucinacion o cobertura idiomatica propia, ya que estas propiedades las determina el modelo objetivo.
- Los resultados de benchmarks corresponden a conjuntos y prompts concretos con temperatura 1.0 y top_p 0.95; no son extrapolables a otras distribuciones de trafico.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Kimi-K3.1-Pro-DSpark
- Checkpoint anterior (preview): https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark-preview
- Libreria Speculators (vLLM): https://github.com/vllm-project/speculators
- Documentacion de Speculators: https://docs.vllm.ai/projects/speculators/en/latest/user_guide/tutorials/train/
- Modelo objetivo: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
