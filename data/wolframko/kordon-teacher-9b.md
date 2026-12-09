# wolframko/Kordon-Teacher-9B

## Resumen

Kordon-Teacher-9B es un adaptador LoRA de rango 64 (307 MB) sobre el modelo de embeddings `perplexity-ai/pplx-embed-v2-late-9b`, desarrollado por Roman Khomutov en el contexto de infraestructura de IA en produccion de Winvestor. Resuelve un problema muy concreto: la deteccion de informacion personal identificable (PII) y secretos en texto bilingue ruso/ingles, con un enfoque de token-classification (etiquetado BIOES) y una cabeza CRF fusionada implementada en Triton.

El modelo no es un generador de texto al uso: es un teacher de un ensemble de tres arquitecturas denominado Kordon-3Ens, donde aporta el peso mayor (`w=0.45`). Su relevancia radica en que combina la representacion semantica de un modelo de embeddings de 9B con una capa CRF que impone coherencia estructural en las secuencias de etiquetas, logrando un 100% de AnyF1 en el conjunto CastelStudio RU y un FPR de limpieza (CleanFPR) macro del 1,90% sobre cuatro holdouts no vistos.

La familia Kordon incluye variantes desde 12M hasta 9B, con el objetivo declarado de destilar el comportamiento de estos teachers grandes en modelos ligeros aptos para CPU. El modelo se publica bajo licencia Apache 2.0 y esta pensado para entornos de produccion donde el coste por inferencia y la privacidad son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA r=64 sobre `perplexity-ai/pplx-embed-v2-late-9b` (hibrido) + cabeza BIOES-CRF fusionada en Triton |
| Parametros totales | no disponible (adaptador de 307 MB sobre un base de 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para este adaptador (la familia incluye Q4, Q8 y BF16 en otras variantes) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 0,3 GB; presumiblemente safetensors para el adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo se construye como un adaptador LoRA de rango 64 sobre el modelo de embeddings `pplx-embed-v2-late-9b`, al que se anade una cabeza CRF con esquema BIOES de 73 etiquetas (18 clases de PII). La cabeza CRF esta implementada de forma fusionada en Triton con coste `O(T·L)`, lo que permite imponer restricciones de transicion entre etiquetas y evitar secuencias de etiquetas invalidas, algo que un clasificador token a token puro no garantiza.

El entrenamiento se realiza sobre `Kordon-Corpus-159K`, un corpus bilingue RU/EN de 167.230 documentos en Parquet, con 18 clases de PII y protocolo estricto de cero fugas (0-leakage) entre train y evaluacion. La model card menciona tecnicas de "LLM-healed" en la construccion del corpus, asi como el uso de GRPO a nivel de documento en otras variantes de la familia (Kordon-MoE-GRPO), aunque para este teacher concreto no se detalla si se aplico RLHF/DPO. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de la referencia al corpus.

## Capacidades

- Deteccion de PII en texto bilingue ruso/ingles: nombres de persona, y otras 17 clases de PII segun el esquema BIOES de 73 etiquetas.
- Deteccion de secretos (secrets-detection) en texto, segun los tags del modelo.
- Etiquetado de secuencias con coherencia estructural garantizada por la cabeza CRF.
- Alto recall semantico en nombres de persona en ruso de forma aislada (97% en `PERSON_PARTIAL` sobre RedMadRobot).
- Participacion como teacher en un ensemble de tres arquitecturas (Kordon-3Ens) con peso `w=0.45`.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni agentes; el modelo es exclusivamente de token-classification.
- Capacidades multilingues limitadas a ru y en.

## Casos de uso

- Redaccion y anonimizacion de PII en produccion: el modelo etiqueta entidades personales en documentos rusos e ingleses con un FPR de limpieza del 1,90% macro, lo que reduce el ruido en pipelines de anonimizacion automatica antes de almacenar o compartir datos.
- Cumplimiento normativo (GDPR y equivalentes): integrado como teacher en un ensemble, permite auditar corpus y flujos de datos para localizar PII antes de exportaciones o entrenamientos.
- Deteccion de secretos en repositorios y logs: los tags `secrets-detection` indican uso para localizar credenciales y claves embebidas en texto, como paso previo a un escaneo mas profundo.
- Generacion de datos de entrenamiento destilados: al ser un teacher de 9B, se usa para producir etiquetas de alta calidad que entrenan las variantes ligeras (Probe-12M, 0.6B-Full) aptas para CPU.
- Evaluacion de calidad de otros detectores de PII: sirve como referencia en benchmarks internos gracias a su 100% AnyF1 en CastelStudio RU y su bajo FPR en holdouts no vistos.
- Procesamiento de documentacion empresarial bilingue RU/EN: llamadas a soporte, contratos o tickets donde conviven ambos idiomas y se requiere identificar entidades personales con alta precision.
- Filtrado previo en pipelines de ingesta de datos: descartar o marcar documentos con PII antes de que entren en un almacen o en un sistema de retrieval.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| AnyF1 en CastelStudio RU | 100,0% |
| Leak en CastelStudio RU | 0,0% |
| CleanFPR en CastelStudio RU | 0,0% |
| Macro CleanFPR (4 holdouts) | 1,90% |
| CleanFPR Castel | 0,0% |
| CleanFPR eGemma | 0,0% |
| CleanFPR Hivetrace | 0,3% |
| CleanFPR RedMadRobot | 7,3% |
| Recall en `PERSON_PARTIAL` (RedMadRobot) | 97% |
| Macro AnyF1 (4 holdouts, standalone) | 97,73% |
| Macro AnyF1 Kordon-3Ens (ensemble) | 98,40% |
| StrictF1 Kordon-3Ens (ensemble) | 95,53% |

No se han publicado resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- El adaptador LoRA ocupa 307 MB, pero requiere cargar el modelo base `perplexity-ai/pplx-embed-v2-late-9b` (9B), por lo que la VRAM real depende del base.
- VRAM estimada para inferencia: no disponible de forma explicita; para un base de 9B en BF16 se situaria en torno a 18-20 GB, y en cuantizaciones de 8 o 4 bits en rangos de 9-10 GB y 5-6 GB respectivamente (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas. Por tamano del base, encaja en A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) en BF16 ajustado o cuantizado.
- Cabe en GPU de consumo (RTX 4090, 3090) si se cuantiza el base; no confirmado por el autor.
- Opciones de despliegue: no se detallan en la model card; al ser token-classification con cabeza CRF en Triton, el despliegue tipico requeriria un servidor propio con soporte Triton, no siendo directamente compatible con vLLM o llama.cpp en su forma actual.
- Latencia y throughput: no disponibles para este teacher; la familia documenta cifras para variantes ligeras (por ejemplo, 22,3 ms y 2.023 tok/s en CPU para Kordon-0.6B-Full), no para el 9B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro AnyF1 (4 holdouts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kordon-Teacher-9B | 9B base + LoRA 307 MB | no disponible | 97,73% | Apache 2.0 | Hugging Face |
| Kordon-Teacher-BGE | 568M (XLM-R) + CRF | no disponible | 97,90% | no disponible | Hugging Face |
| Kordon-Probe-12M | 12,5 MB cabeza sobre pplx-0.6b | no disponible | 97,80% | no disponible | Hugging Face |
| Kordon-0.6B-Full | 239M activos | no disponible | 97,70% | no disponible | Hugging Face |

La comparativa relevante es interna a la familia Kordon: el teacher de 9B no supera en Macro AnyF1 a sus companeros mas ligeros (BGE y Probe), pero aporta el mayor peso en el ensemble y el mejor resultado en CastelStudio RU (100% AnyF1). No se dispone de comparacion con detectores de PII de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre ruso e ingles; el rendimiento en otros idiomas no esta documentado.
- El CleanFPR en RedMadRobot es del 7,3%, notablemente superior al resto de holdouts (0,0% en Castel y eGemma), lo que indica sensibilidad al dominio y riesgo de falsos positivos en ciertos corpus.
- No es un modelo generativo: no debe esperarse razonamiento, codigo ni respuestas conversacionales.
- El recall del 97% en `PERSON_PARTIAL` deja un 3% de nombres no detectados en ese escenario, relevante para anonimizacion con requisitos estrictos.
- El despliegue requiere cargar un base de 9B y una cabeza CRF en Triton, lo que complica la integracion en stacks estandar (vLLM, TGI, llama.cpp) y aumenta el coste de inferencia frente a las variantes ligeras.
- No se documentan sesgos especificos, pero al entrenarse sobre un corpus RU/EN concreto puede heredar sesgos de ese dataset.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base `pplx-embed-v2-late-9b` antes de uso comercial en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion (2026-12-09) es posterior a la de esta ficha; tratar los resultados como no validados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-Teacher-9B
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-9b
- Dataset: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Paper tecnico: https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Kordon-Probe-12M: https://huggingface.co/wolframko/Kordon-Probe-12M
- Kordon-0.6B-Full: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Kordon-Shared128: https://huggingface.co/wolframko/Kordon-Shared128
- Kordon-MoE-GRPO: https://huggingface.co/wolframko/Kordon-MoE-GRPO
- Kordon-Teacher-BGE: https://huggingface.co/wolframko/Kordon-Teacher-BGE
- Winvestor: https://winvestor.ru/
