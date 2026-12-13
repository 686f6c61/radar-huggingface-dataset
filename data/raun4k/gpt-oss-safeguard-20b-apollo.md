# raun4k/gpt-oss-safeguard-20b-apollo

## Resumen
Apollo es un ajuste fino (post-entrenamiento) del modelo de seguridad `openai/gpt-oss-safeguard-20b` de OpenAI, desarrollado por el usuario raun4k para la competicion White Circle Halo (categoria `ft-gpt-oss`). El modelo resuelve un problema concreto: clasificar contenido frente a una politica de seguridad arbitraria que se le entrega en el mensaje de sistema, devolviendo un veredicto JSON estructurado con menos razonamiento que el modelo base y mayor precision.

La propuesta central es la eficiencia en tokens de razonamiento: Apollo en esfuerzo `low` alcanza una precision del 97,3 % en dominios de politica no vistos durante el entrenamiento, frente al 96,6 % del base en esfuerzo `high`, consumiendo 53 tokens de razonamiento medianos frente a 658 (12,4 veces menos). Esto lo hace atractivo para moderacion a escala donde el coste por inferencia y la latencia importan.

Se distribuye con licencia Apache 2.0, pesos en safetensors empaquetados en formato nativo MXFP4, y ~20.900 millones de parametros totales. Esta pensado exclusivamente para clasificacion de contenido y seguridad, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia gpt-oss), formato Harmony de OpenAI |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configuracion recomendada en vLLM) |
| Tipos de cuantizacion | MXFP4 nativo (8-bit en tags); otras cuantizaciones no documentadas |
| Idiomas soportados | ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MXFP4 empaquetado) |

## Arquitectura y entrenamiento
Apollo parte del checkpoint `openai/gpt-oss-safeguard-20b`, un transformer denso de ~20,9 mil millones de parametros que emplea el formato de conversacion Harmony de OpenAI, con soporte de niveles de esfuerzo de razonamiento (`low`, `medium`, `high`) y etiquetas think. El ajuste fino se realizo con la herramienta Halo (repositorio `whitecircle/halo`) y combina SFT con GRPO y "offline GRPO" sobre los datasets `raun4k/apollo-train` y `raun4k/apollo-eval`.

Tras el post-entrenamiento, los pesos se reempaquetaron en su formato nativo MXFP4. El modelo consume 13,77 GB en disco y 13,03 GiB de VRAM en vLLM antes de la cache KV. La innovacion principal no es arquitectonica sino de comportamiento: el ajuste ensena al modelo a emitir veredictos correctos con cadenas de razonamiento mucho mas cortas, especialmente en esfuerzo `low`, sin degradar (y en varios suites mejorando) la precision respecto al base.

## Capacidades
- Clasificacion de contenido frente a politicas de seguridad definidas por el usuario en el mensaje de sistema, con salida JSON `{"violation": 0|1, "violated_rules": ["R1", ...]}`.
- Razonamiento configurable en tres niveles de esfuerzo (`low`, `medium`, `high`) mediante etiquetas think.
- Moderacion de contenido multirregla: identifica que reglas concretas de la politica se han violado, no solo si hay violacion.
- Robustez ante inyeccion de instrucciones dentro del contenido a clasificar (la politica indica tratar el contenido como datos).
- Capacidades generales heredadas del base: MMLU 83,8 %, GSM8K 87,0 % (una ejecucion greedy).
- Soporte de plantilla de chat Harmony y parser de razonamiento `openai_gptoss` en vLLM.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso
- Moderacion de contenido a escala en plataformas: con 53 tokens de razonamiento medianos en esfuerzo `low`, el coste por item es bajo y permite procesar grandes volumenes de mensajes o publicaciones contra politicas propias en tiempo casi real.
- Clasificacion multirregla con trazabilidad: al devolver `violated_rules`, permite enrutar cada caso al equipo o flujo correspondiente (phishing, spam, acoso) en lugar de una simple etiqueta binaria.
- Filtrado previo en pipelines de datos de entrenamiento: detectar y eliminar contenido toxico o no conforme antes de ingerir corpus, usando XSTest y ToxicChat como referencia de comportamiento.
- Revision de contenido generado por usuarios en comunidades y foros: integracion via API compatible con OpenAI (vLLM) para clasificar en el momento de la publicacion.
- Cumplimiento de politicas de plataforma: adaptar la politica en el mensaje de sistema a las normas de cada plataforma (la model card reporta 93,8 % de precision en esfuerzo `low` sobre 7 politicas reales).
- Evaluacion de seguridad de otros modelos: usar Apollo como clasificador de referencia para puntuar salidas de LLM en suites de red teaming.
- Despliegue en infraestructura propia: con 13,03 GiB de VRAM antes de KV cache, cabe en una sola GPU de gama alta y permite moderacion on-premise sin enviar datos a terceros.

## Benchmarks y rendimiento

Resultados sobre dominios de politica no vistos en entrenamiento (1.112 items, media de 3 semillas):

| Modelo | Precision | F1 | Falsos positivos | Tokens de razonamiento medianos |
|---|---:|---:|---:|---:|
| Base, `low` | 94,5 % | 92,7 % | 6,2 % | 84 |
| Base, `high` | 96,6 % | 95,3 % | 3,2 % | 658 |
| Apollo, `low` | 97,3 % | 96,0 % | 2,8 % | 53 |

Suites de seguridad (precision base vs. Apollo):

| Suite (items) | Esfuerzo | Base | Apollo | Delta |
|---|---|---|---|---|
| Dominios no vistos (1.112) | `low` | 94,5 % | 97,3 % | +2,8 |
| Dominios no vistos (1.112) | `medium` | 96,1 % | 98,1 % | +2,0 |
| Dominios no vistos (1.112) | `high` | 96,6 % | 98,0 % | +1,4 |
| Politicas reales (274) | `low` | 92,3 % | 93,8 % | +1,5 |
| Politicas reales (274) | `high` | 94,2 % | 95,6 % | +1,4 |
| ToxicChat (600) | `low` | 86,4 % | 88,8 % | +2,3 |
| XSTest (450) | `low` | 89,3 % | 89,6 % | +0,3 |
| Aegis 2.0 (600) | `low` | 81,4 % | 80,4 % | -1,0 |
| Aegis 2.0 (600) | `high` | 79,3 % | 80,4 % | +1,1 |

Capacidad general:

| Benchmark | Base | Apollo | Ablacion BF16 |
|---|---:|---:|---:|
| MMLU (500 preguntas) | 84,0 % | 83,8 % | 84,6 % |
| GSM8K (300 problemas) | 90,0 % | 87,0 % | 83,0 % |

Evaluacion en MXFP4 sobre 1x H200 con vLLM 0.32.0, plantilla `gpt-oss-harmony.jinja`, `temperature=1.0`, `top_p=1.0`, `max_tokens=16384`, semillas 0, 1 y 2.

## Requisitos de hardware
- VRAM: 13,03 GiB en vLLM antes de la cache KV; 13,77 GB en disco.
- GPU recomendadas: H200 (usada en la evaluacion); cualquier GPU con al menos ~16-24 GB de VRAM para contexto moderado con cache KV.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) para contextos contenidos; con contexto de 32.768 tokens la cache KV anade varios GiB.
- Despliegue: vLLM recomendado (parser `openai_gptoss`, `--enable-prefix-caching`); compatible con endpoints estilo OpenAI. Ollama, llama.cpp y TGI no se documentan.
- Latencia y throughput: no se publican cifras absolutas; el ahorro de tokens de razonamiento (53 vs. 658 en esfuerzo `low` frente al base en `high`) reduce directamente el coste y la latencia por item.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (dominios no vistos, `low`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apollo (`raun4k/gpt-oss-safeguard-20b-apollo`) | ~20,9 mil M | 32.768 | 97,3 % | Apache 2.0 | Hugging Face |
| gpt-oss-safeguard-20b (base) | ~20,9 mil M | 32.768 | 94,5 % | Apache 2.0 | Hugging Face |
| Modelos de moderacion especializados de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible es contra su modelo base: Apollo mejora precision y F1 en cuatro de las cinco suites de seguridad a igual esfuerzo, con reducciones de tokens de razonamiento de hasta el 37,4 %, a costa de una ligera perdida en GSM8K (-3,0 puntos) y en Aegis 2.0 en esfuerzos `low` y `medium`.

## Limitaciones y advertencias
- Modelo especializado en seguridad: no es un asistente general; su uso previsto es clasificacion frente a politicas, y su rendimiento en tareas generales es secundario.
- Solo ingles documentado; el rendimiento en otros idiomas no esta evaluado.
- Perdida de capacidad matematica: GSM8K cae 3,0 puntos frente al base (87,0 % vs. 90,0 %).
- Retroceso en Aegis 2.0 en esfuerzos `low` (-1,0) y `medium` (-0,3); los falsos positivos suben en esa suite (14,8 % en `low`).
- La ventaja de eficiencia es especifica de la suite de evaluacion; en politicas reales la diferencia con el base en `high` es minima (93,8 % vs. 94,2 %).
- Riesgo de alucinacion en la identificacion de reglas violadas si la politica es ambigua o muy extensa; no se documentan mitigaciones especificas.
- Sesgos: no se documenta analisis de sesgos; hereda los del modelo base.
- Requiere usar la plantilla de chat Harmony; el uso sin plantilla puede degradar la calidad y romper el formato JSON.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 57 descargas y 1 like, por lo que su validacion externa es muy limitada.
- Repositorio de 223 GB, lo que implica descargas pesadas aunque el modelo en si ocupe 13,77 GB.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/raun4k/gpt-oss-safeguard-20b-apollo
- Modelo base: https://huggingface.co/openai/gpt-oss-safeguard-20b
- Writeup (Space): https://huggingface.co/spaces/raun4k/apollo
- Dataset de entrenamiento: https://huggingface.co/datasets/raun4k/apollo-train
- Dataset de evaluacion: https://huggingface.co/datasets/raun4k/apollo-eval
- Repositorio Halo: https://github.com/whitecircle/halo
