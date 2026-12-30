# Polyvorn/Vorn-1.1-3B

## Resumen

Vorn-1.1-3B es un modelo de lenguaje de tipo transformer denso con arquitectura "looped" (bucle) desarrollado por Polyvorn, que parte de master-is-six/Nanbeige4.3-3B-Uncensored (a su vez derivado de Nanbeige/Nanbeige4.3-3B). Cuenta con 3,15B parametros no-embedding y 4,17B parametros totales, con 22 capas fisicas ejecutadas en 2 pasadas (44 capas efectivas). Es la primera gran actualizacion en turco y codigo respecto a Vorn-1.0-3B.

Su caracteristica diferencial es la "cirugia de vocabulario T10240": se reciclaron 10.240 slots CJK muertos dentro del vocabulario fijo de 166.144 tokens para convertirlos en el caracter 'Ğ' y 10.239 fusiones BPE incrementales de turco, reduciendo la fertilidad de tokens en turco de 3,155 a 1,903 tok/palabra (-39,67%) sin deriva en ingles o en codigo. Tras ello se aplico pre-entrenamiento continuo bilingue de pesos completos y SFT hibrido con etiquetas think, mas SimPO on-policy en FP32.

Se distribuye unicamente en formato GGUF cuantizado (Q4_K_M, Q5_K_M y Q6_K, entre 2,40 y 3,19 GiB), lo que lo orienta a IA en el borde, portatiles y GPUs de consumo de 4-8 GB de VRAM. Su licencia es Apache-2.0 y esta disponible publicamente en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso "looped" (nanbeige), 22 capas fisicas x 2 pasadas = 44 capas efectivas |
| Parametros totales | 4,17B (4.169.800.704 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M-imatrix, Q5_K_M-imatrix, Q6_K |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con chat_template.jinja embebido) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso con "looping" procedente de Nanbeige: 22 capas fisicas que se ejecutan en dos pasadas, dando 44 capas efectivas con un vocabulario fijo de 166.144 tokens. Sobre la base master-is-six/Nanbeige4.3-3B-Uncensored, Polyvorn aplico una cirugia de vocabulario (T10240) para reconvertir tokens CJK no utiles en tokens turcos, con verificacion de paridad entre SentencePiece y Hugging Face (508/508) y entre Hugging Face y llama-tokenize (86/86) sin deriva de tokenizacion en ingles o codigo.

El entrenamiento se estructuro en tres fases documentadas: (1) un calentamiento de entrada/salida de 200 pasos con el backbone congelado (26,2M tokens, val_bpb de 4,356 a 1,508); (2) pre-entrenamiento continuo bilingue de pesos completos con learning rate diferencial durante 1.350 pasos (177M tokens post-cirugia, equivalentes a ~295M tokens previos), con mezcla de Wikipedia en turco, FineWeb-2 TR, texto paralelo EN-TR, replay de codigo Python/Rust y replay de razonamiento, alcanzando val_bpb 0,8678; y (3) SFT hibrido con etiquetas think (33.589 filas), incluyendo destilacion de modelos abiertos (Mistral-Small-4-119B-2603, Gemma-4-26B-A4B, Muse-Glimmer-1.5-30B), el dataset Marul-SFT-TR, trayectorias de tool calling en XML y replay de codigo/STEM. Sobre ello se aplico SimPO on-policy en FP32 con 213 pares y un ancla NLL, restaurando modos Instant (enable_thinking=False) y Think (enable_thinking=True).

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles.
- Razonamiento en dos modos conmutables: Instant (sin razonamiento visible) y Think (con etiquetas think internas).
- Generacion y edicion de codigo, especialmente Python y Rust (se observan mejoras concretas en HumanEval+ y MBPP+).
- Tool calling y function calling en formato XML, con soporte nativo via chat template Jinja.
- Capacidad de agentes y razonamiento multi-paso, con trayectorias de tool calling incluidas en el entrenamiento.
- Turco natural con registro controlado (sen/siz) y sin fugas de CJK ni bucles de repeticion, segun evaluacion propia.
- Modelo "uncensored" (sin filtraje de contenido en la base), orientado a uso abierto.
- Modo edge: ejecutable en hardware modesto gracias a las cuantizaciones GGUF de 2,40-3,19 GiB.

## Casos de uso

- Asistente en turco para atencion al cliente: el modelo mantiene conversaciones multi-turno con registro consistente (sen/siz) y evita repetir saludos en turnos posteriores gracias a la plantilla Vorn-1.1-3B embebida; adecuado cuando el presupuesto de inferencia es bajo y se requiere fluidez en turco.
- Generacion de codigo Python en pipelines locales o CI/CD: HumanEval+ 84,15% y MBPP+ 80,69% con soporte de tool calling en XML permiten integrarlo como asistente de generacion y correccion de codigo en entornos con GPU de consumo.
- Agentes con llamadas a herramientas: la capacidad de function calling en XML y las trayectorias multi-paso del SFT lo hacen adecuado para prototipos de agentes que invocan APIs y APIs locales.
- Despliegue en borde y moviles: con cuantizaciones de 2,40-3,19 GiB, el modelo encaja en portatiles y telefonos de gama alta mediante llama.cpp, Ollama o LM Studio, lo que permite asistentes offline en turco.
- Traduccion EN-TR y reescritura de calidad: el entrenamiento con texto paralelo EN-TR y la mejora de fertilidad turca lo orientan a tareas de traduccion y generacion natural en turco.
- Razonamiento con "modo pensamiento" para matemáticas y problemas de código: el modo Think con etiquetas think permite usar el modelo como razonador de bajo coste en entornos educativos o de analisis, desactivable cuando se prioriza latencia.
- Generacion de codigo sin filtraje en entornos de investigacion: el caracter "uncensored" de la base lo hace util para investigacion sobre seguridad, redaccion tecnica y evaluacion de sesgos.

## Benchmarks y rendimiento

Datos autoinformados en la model card (no verificados por terceros):

| Benchmark | Vorn-1.0-3B (Q6_K) | Vorn-1.1-3B (Q6_K) | Delta |
|---|---|---|---|
| MBPP+ Python (EvalPlus, 378) | 276/378 (73,0%) | 305/378 (80,7%) | +7,7 pp |
| HumanEval+ Python (EvalPlus, 164) | 138/164 (84,1%) | 138/164 (84,1%) | 0 |
| Fertilidad de tokens en turco | 3,155 tok/palabra | 1,903 tok/palabra | -39,67% |
| dogal80 (juez 35B) Think | 14/80 (17,5%) | 30/80 (37,5%) | 2,1x |
| dogal80 (juez 35B) Instant | 14/80 (17,5%) | 29/80 (36,3%) | 2,1x |
| A/B ciego Instant vs 1.0 | — | 35W / 11L | — |
| A/B ciego Think vs 1.0 | — | 32W / 11L | — |
| val_bpb en turco (held-out) | — | 0,8678 | — |
| Q4_K_M dogal80 Instant | — | 22/80 (27,5%) | — |

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ~2,40 GiB (4-6 GB VRAM), Q5_K_M ~2,78 GiB (6 GB VRAM), Q6_K ~3,19 GiB (6-8 GB VRAM+).
- GPU recomendadas: RTX 3060/4060/4070 (8 GB o mas) para Q6_K; RTX 4090, A100 o H100 sobran para esta escala y permiten mayores contextos y throughput.
- Cabe en GPU de consumo: si, desde GPUs de 4-6 GB con Q4_K_M y 6-8 GB con Q6_K; tambien en Apple Silicon y moviles modernos.
- Opciones de despliegue: llama.cpp (build b13368 o superior obligatoria por la arquitectura nanbeige con num_loops=2), llama-server con --jinja, Ollama, LM Studio. No se documentan despliegues en vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles numericamente; el modelo es de 4,17B parametros con 2 pasadas de bucle, lo que incrementa el coste respecto a un dense equivalente de una pasada.
- Nota de muestreo: el autor recomienda usar DRY repetition (--repeat-penalty 1.0 --dry-multiplier 0.8 --dry-base 1.75 --dry-allowed-length 3) en lugar de repeat_penalty clasico, para no danar sufijos aglutinantes del turco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Benchmark clave | Disponibilidad |
|---|---|---|---|---|---|
| Vorn-1.1-3B | 4,17B totales (3,15B no-embed) | No disponible | Apache-2.0 | HumanEval+ 84,15%; MBPP+ 80,69% | Hugging Face (GGUF) |
| Vorn-1.0-3B | 4,17B (misma base) | No disponible | Apache-2.0 | MBPP+ 73,0%; HumanEval+ 84,1% | Hugging Face |
| Nanbeige4.3-3B | 4,17B (base upstream) | No disponible | Apache-2.0 | No disponible en esta ficha | Hugging Face |
| Nanbeige4.3-3B-Uncensored | 4,17B | No disponible | Apache-2.0 | No disponible en esta ficha | Hugging Face |

Los comparables directos son las versiones previas de la misma familia; no se dispone de datos publicados para otros modelos de codigo en turco de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta etiquetado como "uncensored", por lo que no aplica filtros de seguridad propios; el despliegue en produccion debe acompanarse de moderacion externa.
- Riesgo de alucinacion: no hay datos publicados sobre robustez factual; el entrenamiento con datos generados por destilacion puede propagar errores de los modelos maestros.
- Contexto: no se documenta la longitud de contexto maximo; el autor menciona corte a 2.560 tokens en benchmarks de codigo, lo que sugiere un limite bajo en las evaluaciones.
- Idioma: solo se documentan turco e ingles; el comportamiento en otros idiomas (castellano incluido) no esta evaluado y la cirugia de vocabulario se diseno para turco.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la base hereda condiciones de Nanbeige (Apache-2.0), lo que conviene verificar extremo a extremo antes de productos derivados.
- Compatibilidad: la arquitectura "looped" requiere llama.cpp b13368 o superior; versiones anteriores pueden fallar o producir salida incorrecta.
- Repeticion en turco: el autor advierte que el repeat_penalty clasico degrada los sufijos aglutinantes; debe usarse DRY.
- Los benchmarks son autoinformados por Polyvorn; no se han verificado de forma independiente en la informacion disponible.

## Enlaces

- Modelo: https://huggingface.co/Polyvorn/Vorn-1.1-3B
- README en turco: https://huggingface.co/Polyvorn/Vorn-1.1-3B/README.tr.md
- Version anterior: https://huggingface.co/Polyvorn/Vorn-1.0-3B
- Modelo base (finetune): https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Modelo upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset referenciado: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- Repositorio llama.cpp (build b13368 o superior): no disponible (enlace no incluido en la informacion)
