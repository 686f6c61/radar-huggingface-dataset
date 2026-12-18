# Phocinae/Sibirica

## Resumen

Phocinae-Sibirica-v1 es un modelo de decision estructurada en chino desarrollado por Phocinae. No es un modelo generativo: recibe un estado (JSON o texto) junto con un menu de candidatos y devuelve una distribucion de probabilidad sobre cada candidato, con cero tokens de salida. Resuelve el problema de tomar decisiones de un solo paso (eleccion, puntuacion ordinal o compuerta permitir/denegar) en entornos con restricciones de coste, latencia o memoria, donde un LLM generativo resultaria innecesariamente caro.

Con 55,9 millones de parametros en fp32 y una ventana de contexto de 512 tokens, el modelo esta disenado para ejecutarse en CPU o GPU local, con una latencia p50 de 106,5 ms en CPU de 4 hilos. Su relevancia actual radica en su enfoque de "decision tipada" para guardrails y seguridad de agentes: sustituye llamadas a LLM por un clasificador calibrado que devuelve probabilidades por candidato, facilitando la umbralizacion y la revision humana.

La arquitectura combina un transformer MLM bidireccional (d=384, L=26, 6 cabezas, FFN 1.536, vocabulario de 16.000 tokens, RoPE theta=160k, embeddings atados) con una cabeza de decision de 2 capas de transformer encoder y 3 embeddings de tipo de pregunta. El modelo se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MLM bidireccional (d=384, L=26, 6 cabezas, FFN 1.536) + cabeza de decision (2 capas encoder, 3 embeddings de tipo, scorer) |
| Parametros totales | 55.869.697 (52.170.624 backbone + 3.699.073 cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_len=512`; `head_max_len=192` para pregunta + candidatos) |
| Tipos de cuantizacion | No disponible (solo fp32 documentado) |
| Idiomas soportados | Chino (zh); ingles solo como prueba de estres cross-domain, no validado |
| Licencia | Apache-2.0 (codigo, pesos y tokenizer) |
| Formato de pesos | PyTorch (fp32); tokenizer JSON (`tokenizer/sds16k.json`); requiere `custom_code` |

## Arquitectura y entrenamiento

El modelo es un transformer encoder bidireccional con mascara de lenguaje enmascarado (MLM) como objetivo de preentrenamiento, con dimension de modelo 384, 26 capas, 6 cabezas de atencion (head_dim=64), FFN de 1.536 y vocabulario de 16.000 tokens. Utiliza RoPE con theta=160.000 y embeddings atados. Sobre el backbone se anade una cabeza de decision especifica: un encoder de 2 capas de transformer, 3 embeddings de tipo de pregunta (para los modos `choice`, `score` y `noul`) y un scorer que produce una probabilidad por candidato.

Todos los pesos se entrenaron desde cero, sin destilacion ni pesos de terceros. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo no genera texto libre y no realiza planificacion multi-paso ni llamadas a herramientas. Su innovacion principal es el paradigma de decision tipada con invarianza al orden de opciones y calibracion de probabilidades, orientado a reducir costes frente a LLM generativos en tareas de clasificacion y enrutamiento.

## Capacidades

- Decision de un solo paso con tres tipos de tarea: `choice` (elegir entre candidatos), `score` (puntuacion ordinal, por ejemplo 1 a 5) y `noul` (compuerta permitir/denegar).
- Salida de distribucion de probabilidad por candidato y argmax, sin generar tokens de texto (zero output tokens).
- Clasificacion de texto en chino orientada a decisiones estructuradas.
- Invarianza al orden de las opciones (option-order-invariance).
- Calibracion de probabilidades (aunque la model card advierte de sobreconfianza).
- Inferencia local en CPU o GPU, en fp32.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni generacion de texto libre.
- Capacidad multilingue limitada al chino; el ingles se trata solo como prueba de estres y no se valida como capacidad usable.

## Casos de uso

- Guardrails y puertas de seguridad para agentes: el modelo actua como compuerta `noul` (permitir/denegar) sobre acciones propuestas por un agente, devolviendo una probabilidad de bloqueo que puede umbralizarse o enviarse a revision humana. Es adecuado porque evita el coste de un LLM generativo y ofrece una puntuacion calibrada por candidato.
- Enrutamiento de siguiente accion en dialogo de tareas en chino: dado un estado JSON (por ejemplo, pedido y estado de envio) y un menu de acciones candidatas, el modelo elige la siguiente accion (`sg_action` .9649 en la metrica face3q). Encaja en flujos donde la decision es de un paso y el conjunto de opciones es pequeno (2 a 24).
- Puntuacion ordinal de candidatos: evaluacion de adecuacion de un perfil (por ejemplo, anos de experiencia frente a un rol) en una escala 1 a 5, util para triaje previo a revision humana.
- Clasificacion y ordenacion offline por lotes: procesamiento de grandes volumenes de decisiones estructuradas en CPU, aprovechando la latencia de 106,5 ms p50 en CPU de 4 hilos y el bajo consumo de memoria (0,60 GB de repositorio).
- Reduccion de costes en pipelines de LLM: sustituir llamadas a modelos generativos en tareas de clasificacion o enrutamiento donde solo se necesita una etiqueta con probabilidad, manteniendo el LLM para las tareas que requieren generacion.
- Filtrado y moderacion en chino: compuertas de permitir/denegar sobre solicitudes o contenidos, con probabilidades que permiten fijar umbrales y derivar casos dudosos a revision.
- Sistemas on-premise con recursos limitados: despliegue en equipos sin GPU o con GPU de gama baja, donde un modelo de 55,9M de parametros en fp32 cabe en memoria sin problemas.

## Benchmarks y rendimiento

| Metrica | n | Valor | 95% CI | CE(soft) | ECE |
|---|---:|---:|---|---:|---:|
| face3q (media de 3 semillas) | 17.317 | .8874 (s42 .8851 / s43 .8827 / s44 .8944) | — | — | — |
| face3q mejor semilla (s44, cabeza entregada) | 17.317 | .8944 | [.8898, .8990] | .7135 | .0782 |
| sg_gate | 7.317 | .9758 | — | — | — |
| sg_action | 7.317 | .9649 | — | — | — |
| da_nextact | no disponible | .4801 | — | — | — |

La model card indica que la cara en ingles y cross-domain se acerca a la linea de azar. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 55,9M de parametros en fp32 (aproximadamente 224 MB de pesos), por lo que cabe con holgura en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo, RTX 4090) es sobrada. La model card no calibra GPU ociosa y no hace promesas al respecto.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: inferencia local con PyTorch (`infer.py` del repositorio, requiere `custom_code`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 106,5 ms y p95 de 226,0 ms en CPU de 4 hilos; p50 de 67,0 ms en CPU de 10 hilos. No se documenta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | face3q (3 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phocinae-Sibirica-v1 | 55,9M | 512 | .8874 | Apache-2.0 | Publico en Hugging Face (`Phocinae/Sibirica`) |
| Phocinae-Pagophilus-v1 | 148,7M | 2.048 | .8906 | No disponible en la informacion | Publico en Hugging Face (`Phocinae/Pagophilus`) |
| Modelos de clasificacion chinos genericos | No disponible | No disponible | No disponible | No disponible | No disponible |

La alternativa directa es Phocinae-Pagophilus-v1, de la misma familia: mayor tamano (148,7M), contexto de 2.048 tokens y metrica ligeramente superior (.8906 frente a .8874), a cambio de mayor coste de memoria y latencia. No se dispone de comparativas con otros modelos de decision o clasificacion en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en ingles y en dominios cruzados se acerca a la linea de azar; no debe usarse fuera del chino sin revalidacion.
- Las probabilidades son sobreconfiadas (ECE .0782 en la mejor semilla); no deben interpretarse como confianza calibrada sin ajuste.
- La evaluacion es en distribucion (holdout del mismo dominio) e incluye sesgo de seleccion de semilla; el .8944 corresponde a la mejor semilla, no a la media.
- No es un modelo generativo: no responde preguntas abiertas, no resume, no traduce, no escribe codigo ni realiza planificacion multi-paso o llamadas a herramientas.
- Limite de contexto de 512 tokens; el estado que exceda ese limite se trunca por la cola.
- Los candidatos deben estar en el rango de 2 a 24 del entrenamiento; no es adecuado para conjuntos grandes de opciones.
- No debe usarse para decisiones automatizadas de alto riesgo (medico, legal, financiero, seguridad) sin revision humana.
- Antes de aplicarlo a dominios nuevos (tickets, aprobaciones, salud) es obligatorio revalidar con un conjunto etiquetado local.
- Requiere codigo personalizado (`custom_code`) para cargar el modelo; no es un pipeline estandar de transformers sin esa dependencia.
- No se dispone de informacion sobre sesgos especificos mas alla de la advertencia general de dominio y idioma.

## Enlaces

- Hugging Face: https://huggingface.co/Phocinae/Sibirica
- Modelo de la misma familia (Pagophilus): https://huggingface.co/Phocinae/Pagophilus
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentacion del modelo en el repositorio: `MODEL_CARD.md`, `LICENSE`, `NOTICE`, `CREDITS.md` (referenciados en la model card, sin URL directa disponible)
- Evaluacion JevBench (Epoch 2): envio con recibo `3642DFE0`, resultado pendiente de publicacion por el organizador; sin URL disponible
