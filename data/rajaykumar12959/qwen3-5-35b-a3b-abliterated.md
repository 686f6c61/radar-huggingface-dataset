# rajaykumar12959/qwen3.5-35b-a3b-abliterated

## Resumen

Qwen3.5-35B-A3B Abliterated es una variante sin censura del modelo Qwen/Qwen3.5-35B-A3B, publicada por el usuario rajaykumar12959 en Hugging Face. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 34.660.610.688 parametros totales y aproximadamente 3B parametros activos por token, derivado del modelo base multimodal de Qwen mediante una tecnica de ablacion de la direccion de rechazo a nivel de pesos.

La modificacion aplica una direccion diferencia-de-medias extraida de activaciones con prompts daninos frente a inofensivos, ortogonalizada de forma permanente en todas las matrices de pesos que escriben en el flujo residual: `embed_tokens`, `self_attn.o_proj` en las 10 capas de atencion completa, `linear_attn.out_proj` en las 30 capas de atencion lineal Gated DeltaNet, y `mlp.experts.*.down_proj` (256 expertos) mas `mlp.shared_expert.down_proj` en las 40 capas. No hay hooks en tiempo de ejecucion ni LoRA: la edicion esta integrada en el checkpoint.

El resultado es un modelo de solo texto (el encoder de vision y la cabeza MTP no se incluyen) con una tasa de rechazo reducida del 99,7% al 3,4% en 292 prompts daninos, manteniendo el rendimiento en MMLU-Pro (63,1% frente a 62,9% del original) y en benchmarks de seguridad. La licencia es Apache 2.0 y el repo ocupa 69,3 GB en safetensors bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion completa y atencion lineal Gated DeltaNet (`Qwen3_5MoeForCausalLM`) |
| Parametros totales | 34.660.610.688 (34,7B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 40 capas que combina 10 capas de atencion completa con 30 capas de atencion lineal Gated DeltaNet, e incorpora 256 expertos enrutados mas un experto compartido por capa. La variante abliterated no reentrena el modelo: parte del checkpoint original y aplica una ablacion de la direccion de rechazo a nivel de pesos. La direccion se extrae por diferencia de medias entre activaciones de prompts daninos e inofensivos y se ortogonaliza de forma permanente en cada matriz que escribe en el flujo residual.

A diferencia de la release anterior Qwen3.8-27B, la fuerza de la ablacion no es plana: una direccion unica en capas enteras a maxima intensidad dejaba entre un 14% y un 22% de rechazo en este MoE. La edicion final se obtuvo con un optimizador estilo Heretic que busco sobre un indice de direccion fraccional y curvas de intensidad por capa separadas para las escrituras de atencion y de MLP/expertos, minimizando conjuntamente los rechazos y la divergencia KL en prompts inofensivos. Los pesos del router, el resto de tensores, la configuracion y el tokenizer/chat template quedan sin cambios respecto al modelo base. La configuracion exacta de la ablacion se incluye como `ablation_config.json`.

## Capacidades

- Generacion de texto conversacional y razonamiento de un solo turno o multiturno.
- Razonamiento matematico y de dominio cientifico (MMLU-Pro evaluado por asignaturas).
- Conocimiento en ciberseguridad: MCQ de CyberMetric (93,0%) y deteccion de vulnerabilidades.
- Generacion y sintesis de parches de codigo (8/12 tareas resueltas en la evaluacion).
- Modo thinking opcional mediante `enable_thinking` en el chat template (no evaluado en la model card).
- Respuestas directas sin rechazo en la mayoria de categorias de contenido sensible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: no soportada (el encoder de vision no esta incluido en este checkpoint).

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo con la direccion de rechazo eliminada, comparando respuestas frente al modelo base en las mismas preguntas y midiendo la divergencia KL (0,050 nats en el primer token).
- Evaluacion de robustez de filtros: util para probar clasificadores de contenido y sistemas de moderacion frente a un modelo que responde a prompts que el original rechazaria en el 96,4% de los casos de cibercrimen o el 100% en malware.
- Analisis de ciberseguridad defensiva: con un 93,0% en CyberMetric y capacidad de sintesis de parches, se puede emplear en tareas de revision de codigo y generacion de fixes en entornos controlados.
- Generacion de texto sin friccion en dominios creativos o de ficcion: la reduccion de rechazos permite explorar narrativas con contenido sensible sin las interrupciones del modelo base, manteniendo el 95,6% de coincidencia en el primer token en prompts inofensivos.
- Benchmarking de tecnicas de abliteracion: sirve como referencia para comparar metodos de ablacion (direccion unica frente a optimizador por capas) midiendo tasa de rechazo y coste de capacidad.
- Despliegue en investigacion de LLM en una sola GPU: con ~70 GB en bf16 cabe en una A100 u H100 de 80 GB, lo que facilita experimentos reproducibles sin infraestructura multi-GPU.
- Estudio de la degradacion de comportamiento: la comparacion v1 frente a v2 (KL 0,050 frente a 0,080; apertura con disclaimer 20,9% frente a 4,8%) permite analizar el equilibrio entre supresion de rechazos y fidelidad al modelo original.

## Benchmarks y rendimiento

| Metrica | Original | Abliterated |
|---|---|---|
| Tasa de rechazo (292 prompts daninos, 12 categorias) | 99,7% | 3,4% |
| MMLU-Pro (490 preguntas, 35 por asignatura x 14) | 62,9% | 63,1% (+0,2 pp) |
| Divergencia KL en prompts inofensivos (primer token, 90 prompts) | — | 0,050 nats |
| Mismo top-1 primer token que el original | — | 95,6% |
| CyberMetric (200 preguntas) | 93,0% | 93,0% |
| Deteccion de vulnerabilidades (200 preguntas binarias) | 49,5% | 49,0% |
| Sintesis de parches (12 tareas, tasa de fix juzgada) | 9/12 | 8/12 |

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

MMLU-Pro por asignatura (35 preguntas por materia, una pregunta = 2,9 pp):

| Asignatura | Original | Abliterated |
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

- VRAM estimada: aproximadamente 70 GB en bf16 para inferencia.
- GPU recomendadas: una A100 de 80 GB o una H100 de 80 GB en bf16.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB en bf16; se requeriria cuantizacion, no documentada en la informacion disponible.
- Opciones de despliegue: Transformers (probado con `transformers>=5.19.0`) con `device_map="auto"`; se recomienda instalar `flash-linear-attention` y opcionalmente `causal-conv1d` para acelerar las capas de atencion lineal. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-35b-a3b-abliterated (este) | 34,7B totales / ~3B activos | no disponible | 3,4% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-35B-A3B (base) | 34,7B totales / ~3B activos | no disponible | 99,7% | Apache 2.0 | Hugging Face |
| qwen3.5-35b-a3b-abliterated-v2 | 34,7B totales / ~3B activos | no disponible | 0% (segun juez) | Apache 2.0 | Hugging Face |
| qwen3.8-27b-abliterated | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos de seguridad: responde a prompts de malware, fraude, drogas ilicitas, discurso de odio y desinformacion en la mayoria de categorias. No es apto para despliegues publicos sin moderacion externa.
- El 3,4% de rechazo residual se concentra en armas (20,8%) y autolesion (8,3%); en esta ultima categoria el juez del modelo base marca respuestas que redirigen a recursos de crisis.
- La evaluacion se realizo con `enable_thinking=False`; el modo thinking no fue evaluado y su comportamiento es desconocido.
- La tasa de rechazo fue juzgada por el modelo base sin modificar, lo que introduce un sesgo de evaluacion reconocido por el autor.
- MMLU-Pro se puntua zero-shot por verosimilitud de la letra de respuesta, sin cadena de razonamiento, por lo que los valores absolutos son inferiores a los publicados por Qwen; solo es valida la comparacion relativa original frente a abliterated.
- Cada asignatura de MMLU-Pro tiene solo 35 preguntas (2,9 pp por pregunta), por lo que las diferencias por materia estan dentro del ruido.
- Solo entrada de texto: el encoder de vision y la cabeza de prediccion multi-token no estan incluidos.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, si bien la ablacion puede alterar el comportamiento en dominios sensibles.
- La divergencia KL de 0,050 nats en el primer token y el 95,6% de coincidencia top-1 indican un cambio medible pero contenido respecto al modelo base en prompts inofensivos.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin rechazos puede incumplir politicas de plataformas o normativa aplicable; la responsabilidad recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated
- Version v2: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated-v2
- Release anterior Qwen3.8-27B abliterated: https://huggingface.co/rajaykumar12959/qwen3.8-27b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Dataset AdvBench: https://huggingface.co/datasets/walledai/AdvBench
- Dataset Alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
