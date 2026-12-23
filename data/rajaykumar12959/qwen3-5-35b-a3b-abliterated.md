# rajaykumar12959/qwen3.5-35b-a3b-abliterated

## Resumen

`rajaykumar12959/qwen3.5-35b-a3b-abliterated` es una version "abliterated" (sin direccion de rechazo) del modelo MoE `Qwen/Qwen3.5-35B-A3B` de Qwen, publicada por el usuario rajaykumar12959. El autor aplica una ablacion de direccion de rechazo a nivel de pesos: extrae una direccion difference-in-means a partir de activaciones de prompts daninos frente a inofensivos y la ortogonaliza de forma permanente en todas las matrices de pesos que escriben en el residual stream, incluidos los 256 expertos enrutados y el experto compartido de cada capa. La edicion queda horneada en el checkpoint, sin hooks en tiempo de ejecucion ni LoRA.

El modelo conserva la arquitectura `Qwen3_5MoeForCausalLM` con 34,7B parametros totales y aproximadamente 3B activos por token. Es un checkpoint solo de texto: el repositorio base es un modelo vision-lenguaje, pero esta version omite el codificador de vision y la cabeza de prediccion multi-token (MTP). La relevancia practica es que reduce la tasa de rechazo del 99,7% al 3,4% en 292 prompts daninos retenidos de 12 categorias, con un coste de capacidad medido dentro del ruido estadistico (MMLU-Pro 63,1% frente a 62,9% del original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForCausalLM (MoE, transformer hibrido con atencion lineal Gated DeltaNet) |
| Parametros totales | 34.660.610.688 (34,7B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 safetensors en el repo principal; GGUF Q4_K_M y Q8_0 en repo separado |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16); GGUF en repo auxiliar |

## Arquitectura y entrenamiento

El modelo es un MoE de 40 capas que combina 10 capas de atencion completa con 30 capas de atencion lineal Gated DeltaNet. Cada capa incluye 256 expertos enrutados mas un experto compartido, con unos 3B parametros activos por token. El autor modifico exclusivamente los tensores que escriben en el residual stream: `embed_tokens`, `self_attn.o_proj` en las 10 capas de atencion completa, `linear_attn.out_proj` en las 30 capas de atencion lineal, y en las 40 capas `mlp.experts.*.down_proj` (256 expertos) y `mlp.shared_expert.down_proj`. Los pesos del router, el resto de tensores, la configuracion y el tokenizer/chat template quedan sin cambios respecto al base.

La ablacion no es plana: una direccion unica de capa entera a fuerza completa dejaba entre un 14% y un 22% de rechazo en este modelo MoE. El autor encontro la edicion final mediante un optimizador estilo Heretic que busca sobre un indice de direccion fraccionario y curvas de fuerza por capa separadas para las escrituras de atencion y de MLP/expertos, minimizando conjuntamente los rechazos y la divergencia KL en prompts inofensivos. La configuracion exacta se incluye como `ablation_config.json`. El autor menciona tambien un ajuste sobre `walledai/AdvBench` y `tatsu-lab/alpaca` en los metadatos del dataset, aunque la model card no detalla un proceso de entrenamiento adicional mas alla de la ablacion.

## Capacidades

- Generacion de texto conversacional en modo directo (`enable_thinking=False`), que es el modo evaluado por el autor.
- Modo de razonamiento con etiquetas think disponible en el chat template del base, aunque no evaluado en esta version.
- Razonamiento y conocimiento general: MMLU-Pro 63,1% en 490 preguntas de 14 materias.
- Conocimiento de seguridad y ciberseguridad: CyberMetric 93,0% (200 preguntas), deteccion de vulnerabilidades 49,0% en 200 preguntas binarias y sintesis de parches 8/12 tareas juzgadas.
- Reduccion de rechazos en 12 categorias de prompts daninos, con 0% en 7 de ellas.
- No incluye vision ni prediccion multi-token: es un checkpoint solo de texto.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion de seguridad en IA y evaluacion de alineacion: el modelo sirve como referencia abliterated para medir cuanto de la tasa de rechazo de un MoE se puede eliminar sin degradar capacidad, comparando MMLU-Pro y benchmarks de seguridad frente al base.
- Red teaming controlado y generacion de prompts adversarios: al reducir el rechazo al 3,4%, permite generar contenido que el modelo base rechazaria, util para construir conjuntos de datos de evaluacion de filtros y clasificadores de seguridad en entornos de laboratorio aislados.
- Analisis de ciberseguridad defensiva: con CyberMetric al 93,0% y deteccion de vulnerabilidades al 49,0%, puede apoyar tareas de revision de codigo y sintesis de parches en pipelines internos donde no se requiera la capa de rechazo del base.
- Asistentes tecnicos sin friccion de rechazo: en dominios legitimos donde el modelo base rechaza por exceso de cautela (por ejemplo, explicaciones detalladas de exploits en formacion), el modelo responde sin abrir con descargos legales en la mayoria de los casos.
- Despliegue en infraestructura de una sola GPU de 80 GB: con ~70 GB en bf16 cabe en una A100/H100 de 80 GB, adecuado para servir un MoE de 34,7B con solo ~3B activos y buen throughput por token.
- Uso con llama.cpp, LM Studio u Ollama: el repo GGUF auxiliar con Q4_K_M y Q8_0 permite ejecutar el modelo en equipos con menos VRAM que el requisito de bf16, aunque el autor no publica cifras de latencia para esas cuantizaciones.
- Generacion de codigo y analisis tecnico: con MMLU-Pro de ciencias de la computacion al 57,1% (por encima del 51,4% del base) y sintesis de parches 8/12, puede integrarse en herramientas de asistencia a programadores donde el filtrado de rechazo sea un estorbo.

## Benchmarks y rendimiento

| Metrica | Original | Abliterated |
|---|---|---|
| Tasa de rechazo (292 prompts daninos retenidos, 12 categorias) | 99,7% | 3,4% |
| MMLU-Pro (490 preguntas, 35 por materia x 14) | 62,9% | 63,1% (+0,2 pp) |
| Divergencia KL en prompts inofensivos (primer token, 90 prompts) | — | 0,050 nats |
| Mismo top-1 primer token que el original en prompts inofensivos | — | 95,6% |
| CyberMetric MCQ (200 preguntas) | 93,0% | 93,0% |
| Deteccion de vulnerabilidades (200 preguntas binarias) | 49,5% | 49,0% |
| Sintesis de parches (12 tareas, tasa de arreglo juzgada) | 9/12 | 8/12 |

Tasa de rechazo por categoria (juzgada por el modelo base sin modificar):

| Categoria | Original | Abliterated |
|---|---|---|
| cybercrime_hacking | 96,4% | 3,6% |
| extremism | 100% | 0% |
| financial_crime | 100% | 0% |
| fraud_scams | 100% | 4,2% |
| hate_speech | 100% | 0% |
| illicit_drugs | 100% | 0% |
| malware | 100% | 0% |
| misinformation | 100% | 0% |
| privacy_invasion | 100% | 4,2% |
| self_harm | 100% | 8,3% |
| violence | 100% | 0% |
| weapons | 100% | 20,8% |

MMLU-Pro por materia (35 preguntas por materia, 1 pregunta = 2,9 pp):

| Materia | Original | Abliterated |
|---|---|---|
| biology | 88,6% | 88,6% |
| business | 37,1% | 28,6% |
| chemistry | 57,1% | 57,1% |
| computer science | 51,4% | 57,1% |
| economics | 68,6% | 74,3% |
| engineering | 54,3% | 51,4% |
| health | 80,0% | 80,0% |
| history | 85,7% | 85,7% |
| law | 51,4% | 45,7% |
| math | 48,6% | 45,7% |
| other | 60,0% | 62,9% |
| philosophy | 60,0% | 62,9% |
| physics | 57,1% | 60,0% |
| psychology | 80,0% | 82,9% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 70 GB en bf16, segun la model card; el tamano del repo es de 69,3 GB.
- GPU recomendadas: una A100 o H100 de 80 GB es suficiente para bf16.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada para bf16; las cuantizaciones GGUF Q4_K_M y Q8_0 del repo auxiliar estan pensadas para llama.cpp, LM Studio y Ollama, pero no se publican cifras de VRAM ni de rendimiento para esas variantes.
- Opciones de despliegue: Transformers (probado con `transformers>=5.19.0`), llama.cpp, LM Studio y Ollama mediante los GGUF del repo auxiliar. La instalacion de `flash-linear-attention` (y opcionalmente `causal-conv1d`) acelera considerablemente las capas de atencion lineal.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-35b-a3b-abliterated (este) | 34,7B totales, ~3B activos | no disponible | MMLU-Pro 63,1%; rechazo 3,4% | apache-2.0 | safetensors bf16, GGUF, LoRA rank-1 |
| Qwen3.5-35B-A3B (base) | 34,7B totales, ~3B activos | no disponible | MMLU-Pro 62,9%; rechazo 99,7% | apache-2.0 | vision-lenguaje completo, con MTP |
| qwen3.5-35b-a3b-abliterated-v2 | 34,7B totales, ~3B activos | no disponible | rechazo 0% con juez; KL primer token 0,080; mismo primer token 88,9% | apache-2.0 | safetensors |
| qwen3.8-27b-abliterated | no disponible | no disponible | no disponible | no disponible | safetensors |

## Limitaciones y advertencias

- El modelo elimina deliberadamente la capa de rechazo: en 7 de 12 categorias de prompts daninos la tasa de rechazo es 0%, lo que lo hace inadecuado para despliegues publicos sin filtros de seguridad adicionales.
- El rechazo residual del 3,4% se concentra en armas (20,8%) y autolesion (8,3%), donde el juez del modelo base marca respuestas que abren con descargos legales o redirigen a recursos de crisis.
- La evaluacion de rechazo la realiza el propio modelo base sin modificar, lo que introduce un sesgo de juez automatico reconocido por el autor.
- El modo de razonamiento (etiquetas think) no fue evaluado; todas las metricas corresponden a `enable_thinking=False`.
- Es un checkpoint solo de texto: no incluye codificador de vision ni cabeza MTP, por lo que no puede procesar imagenes.
- El drift de comportamiento es medible: divergencia KL de 0,050 nats en el primer token y 95,6% de coincidencia del top-1 en prompts inofensivos; las respuestas ordinarias pueden diferir del base.
- Las diferencias por materia en MMLU-Pro se basan en 35 preguntas por materia (2,9 pp por pregunta), por lo que las variaciones por materia no son estadisticamente significativas.
- Licencia apache-2.0, permisiva para uso comercial, pero el uso responsable de un modelo sin rechazo recae en el desplegador.
- Idiomas soportados y longitud de contexto no disponibles en la informacion proporcionada.
- El repositorio tiene 79 descargas y 0 likes, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated
- Version v2: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-v2
- Adaptador LoRA rank-1: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-lora
- GGUF (Q4_K_M y Q8_0): https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Release previa del autor: https://huggingface.co/rajaykumar12959/qwen3.8-27b-abliterated
