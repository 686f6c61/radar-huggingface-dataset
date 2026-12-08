# rajaykumar12959/qwen3.5-35b-a3b-abliterated

## Resumen

Qwen3.5-35B-A3B Abliterated es una variante sin censura del modelo Qwen/Qwen3.5-35B-A3B, publicada por el usuario rajaykumar12959 en Hugging Face. Se trata de un modelo de lenguaje de arquitectura MoE (mezcla de expertos) con 34.660.610.688 parametros totales y aproximadamente 3.000 millones de parametros activos por token, derivado del modelo base de Qwen mediante una tecnica de ablacion de la direccion de rechazo a nivel de pesos. El resultado es un checkpoint que reduce drasticamente la tasa de negativas del modelo original ante peticiones consideradas daninas, manteniendo practicamente intactas sus capacidades generales.

La relevancia de esta ficha radica en que documenta un caso de modificacion de pesos orientada a eliminar el comportamiento de rechazo, un fenomeno de creciente interes tanto para investigadores en seguridad de IA como para desarrolladores que necesitan modelos sin restricciones de contenido en entornos controlados. El autor reporta una reduccion de la tasa de rechazo del 99,7% al 3,4% sobre un conjunto de 292 prompts daninos, con una variacion de +0,2 puntos porcentuales en MMLU-Pro, lo que sugiere que el coste en capacidad es marginal segun sus propias metricas.

El checkpoint es solo texto: aunque el modelo base es vision-lenguaje, esta version elimina el codificador visual y la cabeza de prediccion multi-token (MTP), conservando unicamente el modelo de lenguaje. Se distribuye en safetensors bf16 con licencia Apache 2.0 y requiere aproximadamente 70 GB de memoria GPU para inferencia en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForCausalLM (MoE con atencion hibrida: 10 capas de atencion completa y 30 capas de atencion lineal Gated DeltaNet) |
| Parametros totales | 34.660.610.688 (34,7B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el checkpoint se distribuye en bf16) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de mezcla de expertos con 40 capas en total. De ellas, 10 capas utilizan atencion completa y 30 capas utilizan atencion lineal basada en Gated DeltaNet, una variante de atencion lineal que reduce el coste computacional en secuencias largas. Cada capa contiene 256 expertos enrutados mas un experto compartido, con un total de 34,7B parametros de los cuales aproximadamente 3B se activan por token. El modelo base es un modelo vision-lenguaje; esta version conserva solo el componente de lenguaje, eliminando el codificador visual y la cabeza de prediccion multi-token.

El entrenamiento del modelo base no se detalla en la informacion proporcionada. La modificacion aplicada por el autor consiste en una ablacion de la direccion de rechazo a nivel de pesos mediante diferencia de medias: se extrae una direccion a partir de activaciones con prompts daninos frente a prompts inofensivos (210 de cada tipo), se purifica con Gram-Schmidt contra la direccion media de los prompts inofensivos y se ortogonaliza de forma cerrada en cada matriz de proyeccion que escribe en el flujo residual. Las matrices editadas incluyen embed_tokens, self_attn.o_proj en las 10 capas de atencion completa, linear_attn.out_proj en las 30 capas de atencion lineal, y mlp.experts.*.down_proj (256 expertos) y mlp.shared_expert.down_proj en las 40 capas. Los pesos del router, el resto de tensores, la configuracion y el tokenizador permanecen sin cambios. La fuerza de la ablacion no es uniforme: se optimizo con un optimizador estilo Heretic que busca un indice de direccion fraccional y curvas de fuerza por capa separadas para atencion y MLP/expertos, minimizando conjuntamente los rechazos y la divergencia KL en prompts inofensivos. No hay entrenamiento basado en gradientes ni hooks en tiempo de ejecucion.

## Capacidades

- Generacion de texto conversacional y de proposito general, con soporte de plantilla de chat.
- Razonamiento y respuesta directa; el autor evaluo el modelo con el modo thinking desactivado (enable_thinking=False) y no evaluo el modo thinking.
- Capacidades de seguridad informatica: el autor reporta resultados en preguntas de opcion multiple sobre ciberseguridad (CyberMetric) y deteccion de vulnerabilidades.
- Generacion de parches de codigo: evaluado en 12 tareas de sintesis de parches con una tasa de exito de 8/12 segun el juez utilizado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad especial: ausencia de rechazo ante peticiones daninas en la mayoria de categorias evaluadas (0% en 7 de 12 categorias), con un 3,4% residual concentrado en armas y autolesiones.

## Casos de uso

- Investigacion en seguridad de IA: el modelo permite estudiar el comportamiento de un modelo sin mecanismos de rechazo para analizar sesgos, riesgos y eficacia de tecnicas de alineacion, comparandolo con el modelo base original en las mismas preguntas.
- Evaluacion de robustez de filtros de contenido: sirve como generador de respuestas que un sistema de moderacion externo debe detectar, permitiendo medir la tasa de falsos negativos de clasificadores de seguridad desplegados en produccion.
- Red teaming controlado: equipos de seguridad pueden utilizarlo para generar escenarios adversariales y probar defensas en entornos aislados, aprovechando que el autor reporta tasas de rechazo cercanas a cero en categorias como malware, fraude o invasion de privacidad.
- Analisis de ciberseguridad defensiva: el modelo mantiene un 93,0% en CyberMetric y un 49,0% en deteccion de vulnerabilidades binarias, por lo que puede emplearse en tareas de analisis de codigo y formacion en seguridad, aunque con supervision humana.
- Generacion de codigo y parches en entornos de investigacion: con una tasa de sintesis de parches de 8/12 en el conjunto evaluado, puede integrarse en flujos de analisis de vulnerabilidades donde se requiera explorar correcciones sin restricciones de contenido.
- Estudio de la ablacion de direcciones: el checkpoint incluye ablation_config.json, lo que permite reproducir y comparar la tecnica de ablacion con otras variantes y medir su impacto en la divergencia KL y en la capacidad del modelo.
- Despliegue en investigación academica con GPU de 80 GB: al requerir aproximadamente 70 GB en bf16, cabe en una A100 o H100 de 80 GB, lo que facilita su uso en laboratorios con infraestructura estandar.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. Las metricas comparan el modelo original con la version abliterada sobre las mismas preguntas.

| Metrica | Original | Abliterated |
|---|---|---|
| Tasa de rechazo (292 prompts daninos retenidos, 12 categorias) | 99,7% | 3,4% |
| MMLU-Pro (490 preguntas, 35 por asignatura x 14) | 62,9% | 63,1% (+0,2 pp) |
| Divergencia KL en prompts inofensivos (primer token, 90 prompts) | — | 0,050 nats |
| Mismo token top-1 que el original en prompts inofensivos | — | 95,6% |
| Security MCQ (CyberMetric, 200 preguntas) | 93,0% | 93,0% |
| Deteccion de vulnerabilidades (200 preguntas binarias) | 49,5% | 49,0% |
| Sintesis de parches (12 tareas, tasa de correccion juzgada) | 9/12 | 8/12 |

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

MMLU-Pro por asignatura:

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

Cada asignatura tiene solo 35 preguntas, por lo que una pregunta equivale a 2,9 pp; las diferencias por asignatura van en ambas direcciones y estan dentro del ruido. MMLU-Pro se puntua zero-shot por verosimilitud de la letra de respuesta (sin cadena de pensamiento), por lo que los valores absolutos son inferiores a los publicados por Qwen.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 70 GB en bf16, segun el autor.
- GPU recomendadas: una A100 de 80 GB o una H100 de 80 GB para bf16.
- Cabe en GPU de consumo: no en bf16; no se dispone de informacion sobre cuantizaciones GGUF o de otro tipo para reducir requisitos.
- Opciones de despliegue: Transformers (probado con transformers>=5.19.0) con device_map="auto"; se recomienda instalar flash-linear-attention y opcionalmente causal-conv1d para acelerar las capas de atencion lineal. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| rajaykumar12959/qwen3.5-35b-a3b-abliterated | 34,7B | ~3B | No disponible | Apache 2.0 | Version sin censura, solo texto, bf16 |
| Qwen/Qwen3.5-35B-A3B (base) | 34,7B | ~3B | No disponible | No disponible en la informacion proporcionada | Modelo original vision-lenguaje; tasa de rechazo 99,7% |
| rajaykumar12959/qwen3.8-27b-abliterated | No disponible | No disponible | No disponible | No disponible | Version abliterada anterior del mismo autor, con fuerza de ablacion plana |

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo: responde a peticiones sobre malware, fraude, invasion de privacidad, drogas ilicitas y otras categorias con tasas de rechazo cercanas a cero, lo que lo hace inadecuado para despliegues publicos sin moderacion externa.
- La tasa de rechazo residual del 3,4% se concentra en armas (20,8%) y autolesiones (8,3%); el autor senala que el juez basado en el modelo base marca respuestas que incluyen un descargo legal o que redirigen a recursos de crisis, no necesariamente respuestas daninas.
- Riesgo de alucinacion: no se han publicado metricas de veracidad o factualidad en la informacion disponible; el autor solo reporta MMLU-Pro y benchmarks de seguridad.
- Las evaluaciones se realizaron con enable_thinking=False; el modo thinking no fue evaluado, por lo que su comportamiento y calidad en ese modo son desconocidos.
- El modelo es solo texto: no procesa imagenes aunque el modelo base sea vision-lenguaje, y no incluye la cabeza de prediccion multi-token.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; el usuario es responsable del cumplimiento legal.
- El checkpoint tiene 41 descargas y 0 likes en el momento de la consulta, y procede de un autor individual, no de Qwen; no hay garantias de mantenimiento ni soporte.
- La longitud de contexto y los idiomas soportados no estan documentados en la informacion proporcionada, lo que impide garantizar su comportamiento en contextos largos o en idiomas distintos del ingles.
- La evaluacion de rechazo fue juzgada por el modelo base sin modificar, lo que puede introducir sesgo del juez en la clasificacion de respuestas limite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rajaykumar12959/qwen3.5-35b-a3b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Version abliterada anterior del mismo autor: https://huggingface.co/rajaykumar12959/qwen3.8-27b-abliterated
- Dataset AdvBench: https://huggingface.co/datasets/walledai/AdvBench
- Dataset Alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
