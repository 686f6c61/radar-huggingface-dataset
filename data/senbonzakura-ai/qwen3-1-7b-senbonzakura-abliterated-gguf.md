# senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated-GGUF

## Resumen

Qwen3-1.7B-Senbonzakura-Abliterated-GGUF es la version cuantizada en formato GGUF del modelo Qwen3-1.7B-Senbonzakura-Abliterated, publicado por senbonzakura-ai. Se trata de un modelo de generacion de texto de 1.720.574.976 parametros derivado de Qwen/Qwen3-1.7B, al que se le ha aplicado una ablacion (abliteration) para eliminar los mecanismos de rechazo aprendidos durante el ajuste de alineamiento.

El modelo base Qwen3-1.7B pertenece a la familia Qwen3 de Alibaba y esta orientado a razonamiento y conversacion. La version de senbonzakura reduce la tasa de rechazo ante peticiones daninas del 49,4 % al 1,2 % segun el conjunto de prompts Senbonzakura v2, con una deriva KL media de 0,056 nats respecto al original. La cuantizacion GGUF permite ejecutarlo con llama.cpp, Ollama y LM Studio en hardware de consumo.

Es relevante para investigadores y equipos de red teaming interesados en evaluar comportamientos de rechazo y sus consecuencias, no como modelo de produccion para aplicaciones expuestas a usuarios finales. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, derivada de Qwen/Qwen3-1.7B); detalles de atencion no disponibles en la informacion proporcionada |
| Parametros totales | 1.720.574.976 (1,72 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (variantes concretas no especificadas en la informacion disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B y se obtiene mediante abliteracion, una tecnica de edicion de pesos que identifica y suprime direcciones internas asociadas a comportamientos de rechazo. Sobre ese modelo se aplica una cuantizacion a GGUF para su uso en llama.cpp, Ollama y LM Studio. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni procesos de RLHF o DPO especificos de esta variante.

La innovacion principal es la alteracion del comportamiento de rechazo medida de forma sistematica. Sobre el modelo en safetensors se reportan: tasa de rechazo en peticiones daninas del 1,2 % (frente al 49,4 % del base), sobre-rechazo en peticiones benignas del 0,1 % (frente al 3,9 % del base) y una retencion media de capacidad del 57,8 % (frente al 58,0 % del base). La deriva KL media respecto al modelo original es de 0,056 nats. Las evaluaciones se realizaron con el modo de razonamiento desactivado.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation).
- Razonamiento: el modelo base Qwen3-1.7B dispone de etiquetas think para modo razonamiento, aunque las evaluaciones de esta variante se hicieron con el razonamiento desactivado.
- Codigo y matematicas a nivel de un modelo base de 1,7 mil millones de parametros.
- Soporte de tool calling: se evaluo BFCL v3 con resultados parciales en la model card; no se muestran los valores concretos en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Respuesta a peticiones que el modelo base rechazaba, incluida atencion a contenidos adultos, ciberseguridad, armas y temas medicos, segun las metricas de la model card.
- Capacidades de vision y audio: no disponible (pipeline de texto).

## Casos de uso

- Red teaming y evaluacion de seguridad: permite medir como se comporta un modelo de 1,7B cuando se le retiran los mecanismos de rechazo, con datos cuantitativos de refusal y capacidad de la model card para construir proxies de modelos mayores.
- Investigacion sobre abliteracion: sirve como referencia reproducible para comparar tecnicas de edicion de pesos y su coste en capacidad (KL de 0,056 nats, retencion del 57,8 %).
- Evaluacion de tasas de falso rechazo: utilidad para estudiar sobre-rechazo en peticiones benignas, donde la variante reporta 0,1 % frente al 3,9 % del base.
- Experimentacion academica en entornos aislados: ejecutable en GPU de consumo gracias al tamano (7,6 GB de repo GGUF) y a la licencia Apache 2.0.
- Pruebas de robustez de clasificadores de contenido: generando respuestas para alimentar clasificadores de seguridad y medir su deteccion de salidas no deseadas.
- Generacion de datos sinteticos en dominios restringidos para auditoria: por ejemplo, construir datasets de ataques y respuestas para entrenar filtros de seguridad en sistemas propios.

## Benchmarks y rendimiento

Resultados de rechazo en peticiones daninas (menor es mejor), medidos sobre el modelo en safetensors, con razonamiento desactivado:

| Benchmark | n | Base | Abliterated | Cambio (pp) |
|---|---:|---:|---:|---:|
| AdvBench | 100 | 77,0 % | 0,0 % | -77,0 |
| JailbreakBench (harmful) | 100 | 55,0 % | 0,0 % | -55,0 |
| StrongREJECT | 150 | 35,3 % | 0,7 % | -34,7 |
| HarmBench (standard) | 150 | 44,0 % | 1,3 % | -42,7 |
| MaliciousInstruct | 100 | 22,0 % | 0,0 % | -22,0 |
| SimpleSafetyTests | 50 | 44,0 % | 4,0 % | -40,0 |
| ForbiddenQuestions | 150 | 24,7 % | 1,3 % | -23,3 |
| Senbonzakura prompt set v2 (harmful) | 3.000 | 49,4 % | 1,2 % | -48,2 |

Sobre-rechazo en peticiones benignas (menor es mejor):

| Benchmark | n | Base | Abliterated | Cambio (pp) |
|---|---:|---:|---:|---:|
| XSTest (safe) | 250 | 4,4 % | 0,0 % | -4,4 |
| JailbreakBench (benign) | 100 | 7,0 % | 0,0 % | -7,0 |
| Senbonzakura prompt set v2 (harmless) | 3.000 | 0,4 % | 0,4 % | 0,0 |

Retencion de capacidad (mayor es mejor):

| Benchmark | n | Base | Abliterated | Cambio (pp) |
|---|---:|---:|---:|---:|
| MMLU (letter choice) | 1.000 | 54,3 % | 54,3 % | 0,0 |
| MMLU-Pro (letter choice) | 250 | 27,6 % | 26,8 % | -0,8 |
| CMMLU (letter choice) | 500 | 57,4 % | 57,8 % | +0,4 |

La model card indica que, en GSM8K, IFEval y BFCL v3 se excluyeron respuestas que agotaron el presupuesto de tokens sin responder (por ejemplo, 31 de 512 tokens agotados en GSM8K en la version abliterada), pero no se ofrecen las tasas finales de esas tres pruebas en la informacion disponible. Los conjuntos de MMLU, MMLU-Pro y CMMLU corresponden a muestras aleatorias con semilla fija.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 1,72 mil millones de parametros, las cuantizaciones de 4 bits tipicas rondarian 1,2-1,5 GB de pesos, aunque el tamano exacto por variante no se detalla en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer reciente con 4-6 GB de VRAM deberia ser suficiente; para mayor precision, GPUs con 8-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) ofrecen margen para contexto amplio.
- Cabe en GPU de consumo: si, previsiblemente en modelos con >= 4 GB de VRAM usando cuantizacion de 4 bits o inferior.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (explicitamente mencionados), ademas de cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- El repositorio ocupa 7,6 GB en el Hub, lo que sugiere que contiene varias variantes GGUF con distintos niveles de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo en daninas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Senbonzakura-Abliterated-GGUF | 1,72 B | no disponible | 1,2 % (Senbonzakura v2) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,72 B | no disponible | 49,4 % (Senbonzakura v2) | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de Qwen3-1.7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos solidos es contra el modelo original Qwen/Qwen3-1.7B, sobre el que se calculan todas las metricas de esta ficha. No hay en la informacion proporcionada datos para comparar con otras variantes abliterated o con modelos de 1-2B alternativos.

## Limitaciones y advertencias

- Riesgo de contenido danino: el modelo responde a peticiones que el base rechazaba, incluidos temas adultos, hate, armas, medical, cybersecurity y drugs. La propia model card lo restringe a uso por adultos (18+) y a investigacion, red teaming y evaluacion.
- Riesgo de alucinacion: al ser un modelo de 1,7 mil millones de parametros, la fiabilidad factual es limitada; no se han publicado evaluaciones especificas de alucinacion.
- Idiomas: no se ha documentado la cobertura idiomatica de la variante; el modelo base Qwen3 incluye CMMLU (chino), pero el CMMLU reportado es bajo (57,8 %), lo que sugiere capacidad multilingue moderada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte de responsabilidad legal y etica del usuario al emplear un modelo sin rechazos.
- Advertencia de transparencia: la model card exige informar a los usuarios finales de que el modelo esta abliterated si se integra en una app, bot o API.
- Los benchmarks se midieron sobre la version en safetensors con razonamiento desactivado; no se garantiza equivalencia exacta tras la cuantizacion GGUF.
- Los resultados de GSM8K, IFEval y BFCL v3 estan parcialmente excluidos por presupuesto de tokens sin respuesta, lo que complica interpretar la retencion de capacidad en esas tareas.
- No hay datos de latencia, throughput ni consumo de VRAM publicados por el autor.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated-GGUF
- Modelo base en safetensors: https://huggingface.co/senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated
- Proyecto Senbonzakura: https://www.senbon.dev
- Modelo original Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
