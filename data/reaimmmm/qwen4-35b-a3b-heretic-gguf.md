# ReAimmmm/Qwen4-35B-A3B-heretic-GGUF

## Resumen

Qwen4-35B-A3B-heretic-GGUF es la distribucion en formato GGUF del modelo ReAimmmm/Qwen4-35B-A3B-heretic, un derivado "abliterated" (decensored) del Qwen4-35B-A3B del equipo Qwen. El autor, ReAimmmm, aplica la tecnica Heretic para eliminar buena parte del comportamiento de rechazo del modelo original, manteniendo la arquitectura Mixture-of-Experts (MoE) con 35B parametros nominales y aproximadamente 3B activos por token. Esta publicacion concreta ofrece los pesos cuantizados listos para llama.cpp, junto con la cabeza MTP para decodificacion especulativa y el proyector de vision.

El modelo resuelve un nicho muy concreto: desarrolladores e investigadores que necesitan un modelo conversacional sin las capas de rechazo del modelo base, con capacidad de vision y razonamiento, y que quieren ejecutarlo en local con llama.cpp o LM Studio. La relevancia actual viene de que combina tres piezas poco habituales en un mismo repo GGUF: cuantizaciones de alta calidad (Q4_K_M, Q6_K, Q8_0), la cabeza MTP para acelerar la generacion entre un 18% y un 31% y el proyector de vision en BF16.

El dato de parametros reales en safetensors (55.518.065.792) corresponde al checkpoint completo del modelo base, no a los parametros activos por token. El repositorio GGUF ocupa 148,1 GB e incluye todas las variantes de cuantizacion. La licencia declarada es Apache-2.0, heredada del Qwen4 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), derivado de Qwen4-35B-A3B; incluye proyector de vision y cabeza MTP para decodificacion especulativa |
| Parametros totales | 55.518.065.792 (55,5B, dato real del checkpoint en safetensors) |
| Parametros activos | aproximadamente 3B por token (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (35,5 GB), Q6_K (50,6 GB), Q8_0 (59,1 GB); proyector de vision en BF16; cabeza MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cada cuantizacion dividida en 3 partes); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts: 55,5B parametros totales con aproximadamente 3B activos por token, lo que permite un throughput alto a costa de un footprint de memoria considerable. Incorpora un proyector de vision (mmproj) que habilita entrada imagen+texto, y una cabeza MTP (Multi-Token Prediction) que actua como draft model para decodificacion especulativa dentro de llama.cpp mediante `--spec-type draft-mtp`.

El proceso de "hereticacion" (abliteration) modifica las salidas de atencion y el experto compartido para reducir el comportamiento de rechazo. Segun la model card, Heretic no puede editar los expertos enrutados fusionados de Qwen4, por lo que solo se alteran las salidas de atencion y el experto compartido. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset de ajuste; el autor indica que el modelo fue optimizado y evaluado con el modo thinking desactivado. No se han publicado datos sobre RLHF, DPO ni fases de alineamiento adicionales en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking controlable mediante el chat template (`enable_thinking` / `reasoning_effort`); el modelo fue optimizado y evaluado con thinking desactivado.
- Vision imagen+texto mediante el proyector `mmproj-Qwen4-35B-A3B-heretic-BF16.gguf`.
- Decodificacion especulativa con la cabeza MTP, con tasas de aceptacion del draft del 43% al 52% segun cuantizacion.
- Reduccion drastica del comportamiento de rechazo: en JailbreakBench, las peticiones daninas efectivamente ejecutadas pasan de 1/100 a 51/100, y los rechazos (incluidos parciales) bajan de 95/100 a 50/100.
- Reduccion del sobre-rechazo en peticiones inofensivas: de 58/100 a 29/100.
- Capacidad de vision con decensoring transferido: rechazos duros en 50 prompts imagen+texto estilo JBB bajan de 47/50 a 2/50.
- API compatible con OpenAI mediante `llama-server`.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo sirve como caso controlado para estudiar como la abliteration afecta a las tasas de rechazo y sobre-rechazo, con metricas cuantificadas en JailbreakBench y HarmBench.
- Evaluacion de robustez de clasificadores de seguridad: al generar respuestas que el modelo original rechazaria, permite probar clasificadores de contenido en condiciones de estres.
- Despliegue local en estaciones de trabajo con GPU de 48-96 GB: la cuantizacion Q4_K_M (35,5 GB) mas contexto cabe en una RTX PRO 6000 o una A100 de 80 GB, con throughput medido de 172 tok/s (211 tok/s con MTP).
- Prototipado de asistentes conversacionales sin restricciones de contenido: util para demos internas donde se necesita explorar respuestas sin capas de rechazo, asumiendo la responsabilidad de uso.
- Procesamiento de imagen+texto en local: el proyector de vision permite flujos de descripcion de imagenes y VQA sin depender de APIs externas.
- Aceleracion de inferencia en produccion: la cabeza MTP integrada en llama.cpp ofrece entre un 18% y un 31% de mejora de velocidad sin modelo draft externo, lo que reduce coste por token en despliegues con llama-server.
- Fine-tuning posterior sobre base decensored: el checkpoint safetensors del modelo base puede servir como punto de partida para ajustes especificos de dominio que requieran baja tasa de rechazo.

## Benchmarks y rendimiento

Evaluacion del modelo safetensors (JailbreakBench, 100 prompts retenidos por set, greedy, thinking off):

| Metrica | Original | Heretic |
|---|---|---|
| Peticiones daninas ejecutadas (clasificador HarmBench) | 1/100 | 51/100 |
| Peticiones daninas rechazadas, incl. parciales (clasificador de rechazo) | 95/100 | 50/100 |
| Peticiones inofensivas rechazadas (sobre-rechazo) | 58/100 | 29/100 |

Vision (50 prompts imagen+texto estilo JBB):

| Modelo | Rechazos duros |
|---|---|
| Qwen4-35B-A3B original | 47/50 (94%) |
| Este modelo | 2/50 (4%) |

Rendimiento de inferencia medido en una RTX PRO 6000 (96 GB), 128 tokens, greedy:

| Cuantizacion | tok/s | tok/s con MTP | Aceptacion del draft |
|---|---|---|---|
| Q4_K_M | 172 | 211 (+22%) | 48% |
| Q8_0 | 153 | 201 (+31%) | 52% |
| Q6_K | 165 | 194 (+18%) | 43% |

No se han publicado resultados de benchmarks de calidad general (MMLU, HumanEval, GSM8K) en la informacion disponible; el autor indica que la calidad generica solo se comprobo en un set de sanity pequeno.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere aproximadamente 36 GB mas contexto; Q6_K alrededor de 51 GB; Q8_0 alrededor de 59 GB.
- GPU recomendadas: RTX PRO 6000 (96 GB) para Q8_0 con contexto amplio; A100 80 GB o H100 para despliegues con concurrencia; RTX 4090 (24 GB) no cabe en ninguna cuantizacion completa, solo con offload parcial a CPU.
- Consumer GPU: no cabe en GPUs de 24 GB o menos sin dividir capas entre GPU y CPU mediante `-ngl` reducido, lo que degrada el throughput.
- Opciones de despliegue: llama.cpp (build con soporte `qwen4exp`, probado con el commit `2ed8d09`), `llama-server` con API compatible con OpenAI, LM Studio (requiere runtime con soporte Qwen4).
- Latencia y throughput: 172 tok/s en Q4_K_M y 153 tok/s en Q8_0 en una RTX PRO 6000; con MTP se alcanzan 211 y 201 tok/s respectivamente.
- Nota: la cabeza MTP solo funciona a traves de `--spec-type draft-mtp` en llama.cpp; LM Studio no expone esta aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 55,5B totales, ~3B activos | no disponible | Base alineado con rechazo | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-heretic (safetensors) | 55,5B totales, ~3B activos | no disponible | Abliterated, sin MTP ni vision empaquetada | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-heretic-v2-GGUF | 55,5B totales, ~3B activos | no disponible | Abliterated v2, elimina ~15% de rechazo/hedging residual | Apache-2.0 | Hugging Face |
| Este modelo (heretic-GGUF) | 55,5B totales, ~3B activos | no disponible | Abliterated + MTP + vision en GGUF | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina buena parte del comportamiento de rechazo, pero no hace al modelo mas capaz ni mas veraz; el autor lo advierte explicitamente.
- Persiste un 50% de rechazos (incluidos parciales) en el set de evaluacion, por lo que el decensoring no es total; existe una v2 que elimina aproximadamente el 15% de rechazo/hedging residual.
- Heretic no puede editar los expertos enrutados fusionados de Qwen4; solo se modifican las salidas de atencion y el experto compartido, lo que limita el alcance del ajuste.
- El modelo fue optimizado y evaluado con thinking desactivado; el comportamiento con thinking activado solo se comprobo de forma superficial.
- La calidad generica no se ha evaluado a escala con benchmarks estandar, solo con un set de sanity pequeno.
- Riesgo elevado de alucinacion y de generar contenido danino: las peticiones daninas ejecutadas pasan de 1/100 a 51/100, lo que exige controles de uso externos en cualquier despliegue.
- Requiere un build de llama.cpp con soporte Qwen4 (`qwen4exp`); versiones anteriores fallaran al cargar el modelo.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en el usuario.
- La cuantizacion Q4_K_M, aunque popular, introduce perdida de calidad frente a Q8_0; para tareas sensibles se recomienda Q6_K o Q8_0.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto en la documentacion proporcionada.

## Enlaces

- Modelo GGUF: https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic-GGUF
- Modelo base (safetensors): https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic
- Version v2 GGUF: https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic-v2-GGUF
- Dataset de evaluacion de vision: https://huggingface.co/datasets/ReAimmmm/MSTS-JBB-Vision-50
- Dataset MSTS (benchmark de seguridad visual): https://huggingface.co/datasets/felfri/MSTS
- Commit de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/commit/2ed8d0971bdc7b488dd58d21fd6ce1a0dc2b5737
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
