# nirmimite/role-verifier-offer-small

## Resumen

`role-verifier-offer-small` es un cross-encoder de 142 millones de parametros, derivado de `cross-encoder/nli-deberta-v3-small` (revision `fa28048`), publicado por el usuario `nirmimite` como release de investigacion. Su tarea es verificar si un fragmento marcado dentro de un documento corresponde al rol descrito en lenguaje natural. Se entrena especificamente para un esquema fijo de 13 campos de cartas de oferta laboral, con pares confundibles como empleador frente a agencia de contratacion, responsable de contratacion frente a firmante, fecha de aceptacion frente a fecha limite del documento, o bonus de incorporacion frente a ayuda de mudanza.

El modelo se disena como segunda etapa de un pipeline de extraccion de informacion: un proposer de candidatos tipados (GLiNER2.5 en el pipeline de referencia) genera todas las ocurrencias candidatas del mismo tipo y el verifier puntua cada una, eligiendo la mejor y devolviendo "sin coincidencia" cuando la puntuacion no supera un umbral calibrado (0,97 en la configuracion de referencia). La propuesta es relevante porque aborda el problema de la abstencion: modelos NER o LLM sin ajuste tienden a asignar un valor a campos ausentes, mientras que este verificador reduce drasticamente los falsos positivos en campos ausentes (0,080 frente a 0,185-0,390 de LLM locales).

El entrenamiento se hizo exclusivamente con datos sinteticos (40.000 pares de 960 cartas generadas), y el propio autor documenta que no transfiere a cartas reales de filings SEC: en ese conjunto su F1 cae a 0,375 frente a 0,759 de `qwen3.5:9b`. Es, por tanto, una pieza de investigacion mas que un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en DeBERTa-v2 (DeBERTa-v3-small) |
| Parametros totales | 141.896.450 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length usado en el pipeline de referencia, truncation="longest_first") |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | cross-encoder/nli-deberta-v3-small (revision fa28048) |
| Pipeline | text-classification |
| Tamano del repo | 0,6 GB |
| Dataset de entrenamiento | nirmimite/role-contrast-offer-letters |
| Salida | 2 logits (label 1 = el candidato tiene el rol descrito) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de dos entradas sobre DeBERTa-v2 en su variante small: recibe como primer texto la descripcion del campo en lenguaje natural (por ejemplo, "la agencia de contratacion externa que capto o coloco al candidato para este puesto") y como segundo texto unos 400 caracteres de contexto del documento con el candidato marcado entre comillas angulares. La salida son dos logits; la probabilidad de la clase 1 indica que el candidato desempena el rol descrito.

El entrenamiento uso 40.000 pares (9.135 positivos) extraidos de 960 cartas de oferta sinteticas generadas con el generador G1. Los datos se organizan en familias de contraste con variantes base, intercambio y ausencia, lo que ensena al modelo a discriminar entre campos de aspecto similar. Para cada campo se usaron siete descripciones de entrenamiento disjuntas de las descripciones de evaluacion (la pareja entrenamiento/evaluacion mas cercana tiene similitud Jaccard de 0,67). Hiperparametros: 2 epocas, learning rate 3e-5, batch 16, semilla 0, entrenado en un Apple M5 Pro con MPS en 1.643 segundos. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion binaria de pares (descripcion de rol, contexto con candidato marcado) mediante cross-encoder.
- Verificacion de roles dentro de un esquema fijo de 13 campos de cartas de oferta laboral.
- Discriminacion de pares confundibles: empleador frente a agencia de contratacion, responsable de contratacion frente a firmante, aceptacion frente a fecha limite del documento, bonus de incorporacion frente a ayuda de mudanza.
- Abstencion calibrada: devuelve "sin coincidencia" cuando la mejor puntuacion queda por debajo del umbral (0,97 en el pipeline de referencia).
- Seleccion de la ocurrencia correcta cuando un valor aparece repetido en la carta: 1.854 de 1.854 casos en el conjunto de test sintetico.
- Integracion con proposers de candidatos tipados (GLiNER2.5) para construir pipelines de extraccion de informacion.
- Solo ingles; no soporta tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Extraccion de campos en cartas de oferta sinteticas o generadas: el modelo puntua cada ocurrencia candidata producida por un proposer NER y selecciona la mejor, con abstencion cuando el campo no existe. Es su escenario de diseno y donde obtiene F1 de 0,905 en test sintetico del generador G2.
- Reduccion de falsos positivos en campos ausentes: en pipelines donde un NER o un LLM sin ajuste asigna valores a campos que no estan en el documento, este verificador baja la tasa de falsos positivos en ausentes de 0,185-0,390 (LLM locales) a 0,080.
- Desambiguacion de entidades de tipo similar en documentos legales o de RRHH: la arquitectura de contraste permite distinguir "empresa empleadora" de "agencia de contratacion" cuando ambas aparecen en el mismo parrafo.
- Filtrado de candidatos en pipelines de extraccion estructurada: como segunda etapa tras un proposer, reduce el numero de candidatos que llegan a un LLM o a una validacion humana.
- Componente de evaluacion en investigacion sobre abstencion: sirve como baseline de verificador pequeno y rapido (0,74 s de mediana por carta en CPU) frente a LLM generativos.
- Prototipado de extraccion de informacion en entornos con CPU: al ser un modelo de 142M, puede ejecutarse en CPU con latencia p95 de 3,63 s por carta (4 hilos), sin necesidad de GPU.

## Benchmarks y rendimiento

Resultados medidos localmente sobre test sintetico del generador G2, con umbral congelado en datos de calibracion:

| Pipeline | Recall | Peor de 7 descripciones | Falsos positivos en campos ausentes | F1 |
|---|---|---|---|---|
| GLiNER2.5-base (baseline) | 0,867 | 0,846 | 0,661 | 0,842 |
| GLiFormer 0.4B v1.5 (baseline) | 0,771 | 0,689 | 0,502 | 0,795 |
| Candidatos GLiNER tipados + este verificador | 0,862 | 0,781 | 0,080 | 0,905 |
| Qwen3-0.6B ajustado con los mismos datos (generativo) | 0,963 | 0,948 | 0,013 | 0,972 |

Comparativa con LLM locales sobre el mismo test:

| Sistema | Recall | Peor descripcion | FP en ausentes | F1 | p50 / p95 s por carta |
|---|---|---|---|---|---|
| Candidatos tipados + este verificador (CPU) | 0,862 | 0,781 | 0,080 | 0,905 | 0,74 / 3,63 |
| qwen3.5:9b, extraccion de carta completa (Ollama, GPU) | 0,960 | 0,937 | 0,185 | 0,953 | 8,27 / 10,38 |
| gemma4:e4b, extraccion de carta completa | 0,929 | 0,891 | 0,390 | 0,909 | 3,58 / 4,30 |
| ministral-3:8b, eligiendo entre los mismos candidatos | 0,813 | 0,782 | 0,186 | 0,846 | 7,09 / 20,60 |

Cartas de oferta reales de filings SEC (20 cartas EX-10 de 8-K, 2017 o posteriores, etiquetas redactadas por Claude y revisadas por el autor, sin segundo anotador):

| Sistema | Recall | FP en ausentes | F1 |
|---|---|---|---|
| Verificador 142M (candidatos tipados, t=0,97) | 0,314 | 0,060 | 0,375 |
| Qwen3-0.6B ajustado | 0,440 | 0,179 | 0,484 |
| GLiNER2.5-base | 0,497 | 0,762 | 0,424 |
| qwen3.5:9b, extraccion de carta completa | 0,766 | 0,071 | 0,759 |
| gemma4:e4b, extraccion de carta completa | 0,771 | 0,155 | 0,750 |
| qwen3.5:4b, extraccion de carta completa | 0,720 | 0,071 | 0,730 |
| ministral-3:8b, extraccion de carta completa | 0,691 | 0,095 | 0,680 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 141,9 millones de parametros en fp32 el peso ronda los 0,57 GB, y en fp16 unos 0,28 GB, pero no se documentan requisitos oficiales.
- GPU recomendadas: no se especifican; el entrenamiento se hizo en Apple M5 Pro (MPS) y la inferencia de referencia se ejecuto en CPU.
- Cabe en GPU de consumo: si, por tamano de pesos (0,6 GB de repo), aunque no hay mediciones publicadas en GPU de consumo.
- Opciones de despliegue: `transformers` con `AutoTokenizer` y `AutoModelForSequenceClassification` (ejemplo en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 0,74 s y p95 de 3,63 s por carta en CPU con 4 hilos usando el proposer tipado; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en test sintetico G2 | F1 en cartas SEC reales | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| role-verifier-offer-small | 141,9M | 256 tokens (pipeline) | 0,905 | 0,375 | Apache-2.0 | Hugging Face |
| Qwen3-0.6B ajustado (nirmimite/role-gen-qwen3-0.6b-offer) | ~0,6B | no disponible | 0,972 | 0,484 | no disponible | Hugging Face |
| GLiNER2.5-base | no disponible | no disponible | 0,842 | 0,424 | no disponible | no disponible |
| GLiFormer 0.4B v1.5 | ~0,4B | no disponible | 0,795 | no disponible | no disponible | no disponible |
| qwen3.5:9b (extraccion de carta completa) | ~9B | no disponible | 0,953 | 0,759 | no disponible | Ollama |

## Limitaciones y advertencias

- No transfiere a campos no vistos: al dejar un par de campos fuera del entrenamiento, el recall de ese par cae a aproximadamente 0,2.
- Degrada con estilos de redaccion nuevos: en un conjunto piloto de estilo distinto el recall fue 0,46, con tasa de falsos positivos de 0,019.
- No transfiere a otros tipos de documento: en fechas de contratos CUAD el recall fue 0,33.
- Entrenado solo con datos sinteticos: aunque la model card menciona una evaluacion posterior en cartas reales de filings SEC, el propio autor senala que no transfiere de sintetico a real (F1 0,375 frente a 0,759 de qwen3.5:9b).
- Depende de un proposer externo de candidatos (GLiNER2.5 en el pipeline de referencia) y de un umbral calibrado (0,97); el rendimiento fuera de esa configuracion no esta documentado.
- Solo ingles y solo el esquema fijo de 13 campos de cartas de oferta.
- Licencia Apache-2.0 permite uso comercial, pero el estado de "research release" y las limitaciones de transferencia desaconsejan su uso en produccion sin validacion en datos propios.
- Las etiquetas del conjunto de cartas SEC fueron redactadas por un LLM y revisadas por un solo anotador, sin segundo anotador, lo que limita la fiabilidad de esas metricas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nirmimite/role-verifier-offer-small
- Modelo base: https://huggingface.co/cross-encoder/nli-deberta-v3-small
- Baseline generativo ajustado: https://huggingface.co/nirmimite/role-gen-qwen3-0.6b-offer
- Repositorio del pipeline de referencia (nlu-regex): https://github.com/asadani/nlu-regex
- Dataset de entrenamiento: https://huggingface.co/datasets/nirmimite/role-contrast-offer-letters
