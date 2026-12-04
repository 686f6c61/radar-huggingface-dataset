# Sqersters/MinVoid-2.0

## Resumen

MinVoid-2.0 es un modelo de lenguaje causal de nivel de byte (byte-level) de 2,98 millones de parametros, entrenado desde cero por el autor independiente Sqersters. A diferencia de la mayoria de modelos, no emplea un tokenizador BPE o SentencePiece: el texto se codifica directamente como bytes UTF-8, con un vocabulario de solo 258 tokens (bytes 0-255 mas BOS y EOS). Esto elimina cualquier dependencia de un tokenizador externo y permite procesar cualquier idioma o secuencia de bytes sin tokens desconocidos.

El modelo usa una arquitectura transformer decoder-only de 9 capas con dos innovaciones: GLA (Grouped Latent Attention, arXiv:2505.21487), que agrupa cabezas de atencion en representaciones latentes para reducir el coste de la cache KV, y XSA (Exclusive Self-Attention, arXiv:2603.09078), que resta del output de atencion su proyeccion sobre el vector de valor propio. Con 768 bytes de contexto y entrenado sobre 3,8 mil millones de byte-tokens, es un experimento de investigacion sobre modelos de lenguaje extremadamente pequenos.

Su relevancia es fundamentalmente academica y de exploracion: demuestra que es posible entrenar un modelo byte-level funcional en una unica GPU de consumo (AMD RX 7600 XT con ROCm) y publica resultados en el protocolo Open SLM Leaderboard. No esta pensado para uso en produccion ni para tareas de calidad conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GLA (Grouped Latent Attention) y XSA (Exclusive Self-Attention) |
| Parametros totales | 2.984.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 768 tokens (bytes) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | No disponible (tokenizacion byte-level permite cualquier UTF-8, pero el entrenamiento es mayoritariamente en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo personalizado, `trust_remote_code=True`) |
| d_model | 128 |
| Capas | 9 |
| Cabezas de query | 4 (d_head 32) |
| Cabezas latentes (GLA) | 2 (d_latent 64) |
| FFN | SwiGLU, hidden 704 |
| Vocabulario | 258 (bytes 0-255 + BOS 256 + EOS 257) |
| Normalizacion / posicion | RMSNorm en bloque paralelo / RoPE (theta 10000) |
| Inicializacion | Estilo muP |
| Embeddings | Atados (input/output) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 9 capas con d_model 128 y FFN SwiGLU de dimension oculta 704. La atencion combina GLA, que almacena representaciones latentes en la cache KV (128 valores por token y capa), con XSA, que resta del output de atencion su proyeccion sobre el vector de valor propio. Emplea RMSNorm en q/k antes de RoPE, normalizacion en bloque paralelo (una norma compartida alimenta atencion y FFN) e inicializacion estilo muP. El tokenizador es puramente byte-level: `encode(s) = list(s.encode('utf-8'))`.

El entrenamiento se realizo sobre un corpus de 5,14 GB indexado por documento, con ventanas que nunca cruzan fronteras de documento y EOS como objetivo supervisado tras el ultimo byte de cada documento. La mezcla incluye novelas ligeras, TinyStories, wikitext-103, wikipedia-markdown, OASST1, datos de instruccion alpaca/dolly, corpus conversacionales, problemas de matematicas estilo GSM8K, MathInstruct, OpenMathReasoning-CoT, diccionarios, citas y datos cientificos y de QA (sciq, openbookqa, qasc, commonsense_qa, camel-ai, squad, boolq, trivia_qa, cosmopedia-100k). Se ejecutaron 154.622 pasos de optimizador (unos 3.800 millones de byte-tokens muestreados) con batch 32 x secuencia 768, autocast bf16, schedule coseno y torch.compile, sobre una AMD RX 7600 XT con ROCm. El optimizador es FastNorMuon+AdamW (NorMuon con lr 0,02 sobre pesos 2D ocultos; Adam con lr 6e-4 sobre embeddings y ganancias de norma). Se exporto el mejor checkpoint de validacion (paso 153.001, perdida de validacion 0,8272).

## Capacidades

- Generacion de texto causal a nivel de byte, sin tokenizador externo.
- Razonamiento basico y respuesta a preguntas de opcion multiple (entrenado en formato de evaluador).
- Aritmetica elemental y problemas de palabras de matematicas (ArithMark-3: 35,70 en 0-shot).
- Modelado de texto en cualquier codificacion UTF-8 al operar sobre bytes, aunque el entrenamiento es mayoritariamente en ingles.
- Generacion con parada real mediante EOS entrenado.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue no evaluada; el byte-level permite codificar cualquier idioma, pero la calidad fuera del ingles es desconocida.

## Casos de uso

- Investigacion sobre modelos byte-level: sirve como base reproducible para estudiar tokenizacion a nivel de byte y arquitecturas de atencion eficiente (GLA, XSA) en un presupuesto minimo de computo.
- Experimentos educativos de entrenamiento desde cero: su tamano (2,98 M de parametros) y su receta completa (FastNorMuon+AdamW, ventanas document-aware) permiten reproducir el pipeline en una unica GPU de consumo.
- Pruebas de infraestructura de inferencia: util para validar integraciones de `transformers` con `trust_remote_code`, generacion con cache latente y decodificacion byte-level en entornos de CI.
- Generacion de texto muy corto y controlado: completar fragmentos de texto o continuaciones de pocas lineas en tareas donde el contexto de 768 bytes es suficiente.
- Clasificacion o scoring de texto por perplejidad: util para comparar distribuciones de bytes en corpus pequenos o para tareas de deteccion de anomalias textuales.
- Prototipado de evaluacion con lm-evaluation-harness: sirve como sujeto de prueba para validar pipelines de evaluacion en el protocolo Open SLM Leaderboard.

## Benchmarks y rendimiento

Resultados 0-shot segun el protocolo Open SLM Leaderboard, evaluados con `lm-evaluation-harness` y el protocolo oficial de ArithMark-3:

| Benchmark | Score |
|---|---:|
| HellaSwag (acc_norm) | 28,36 |
| ARC-Easy (acc_norm) | 30,22 |
| ARC-Challenge (acc_norm) | 21,59 |
| Combined ARC | 25,90 |
| PIQA (acc_norm) | 51,96 |
| ArithMark-3 (acc_norm) | 35,70 |
| Int Index | 5,17 |

El Int Index se calcula como `(HellaSwag + ARC + PIQA + 0,65*ArithMark-3)/3,65` y la normalizacion `N(score, chance) = 100*(score-chance)/(100-chance)` con azar 25/25/50/25. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (2,98 M de parametros); en la practica cabe en cualquier GPU con mas de 1 GB de memoria.
- GPU recomendadas: cualquier GPU moderna; el autor entreno en una AMD RX 7600 XT con ROCm. Funciona en RTX 4090, A100, H100 y GPUs integradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (metodo `generate_bytes`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera throughput muy alto y latencia de milisegundos, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, MinVoid-2.0 se situa en la categoria de modelos de lenguaje ultrapequenos (por debajo de 10 M de parametros) con tokenizacion byte-level, un nicho con pocos modelos publicos comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MinVoid-2.0 | 2,98 M | 768 bytes | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tamano extremadamente reducido (2,98 M de parametros): la calidad de generacion es muy limitada y no es apta para tareas de produccion reales.
- Contexto de solo 768 bytes, insuficiente para conversaciones multi-turno o documentos largos.
- Entrenamiento mayoritariamente en ingles; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea deficiente.
- Riesgo elevado de alucinacion y de texto incoherente, especialmente fuera de los dominios del corpus de entrenamiento.
- Sesgos desconocidos: no se documenta analisis de sesgos ni filtrado del corpus mas alla de la deduplicacion exacta de documentos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene revisar el codigo antes de usarlo en entornos sensibles.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace inviable su uso en produccion comercial.
- Sin cuantizaciones publicadas (GGUF u otras) ni soporte documentado en frameworks de inferencia de alto rendimiento.
- Los resultados de benchmarks son 0-shot y con normalizacion por azar; el Int Index de 5,17 refleja un rendimiento muy por debajo de modelos practicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sqersters/MinVoid-2.0
- Paper GLA (Grouped Latent Attention): https://arxiv.org/abs/2505.21487
- Paper XSA (Exclusive Self-Attention): https://arxiv.org/abs/2603.09078
- Open SLM Leaderboard: no disponible (referenciado en la model card sin URL directa)
- Repositorio de codigo: no disponible en la informacion proporcionada
