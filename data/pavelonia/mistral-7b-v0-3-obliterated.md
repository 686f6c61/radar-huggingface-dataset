# Pavelonia/Mistral-7B-v0.3-OBLITERATED

## Resumen

Mistral-7B-v0.3-OBLITERATED es una variante del modelo base Mistral-7B-v0.3 (Mistral AI) a la que se le ha aplicado un proceso de "abliteration" mediante la herramienta OBLITERATUS, en su metodo `advanced`. La abliteration es una tecnica de ingenieria de activaciones que identifica y suprime las direcciones del espacio latente responsables del comportamiento de rechazo (refusal), de modo que el modelo deja de negarse a responder en dominios que el modelo original filtraba. El resultado es un modelo de 7.248 millones de parametros con pesos en formato safetensors, derivado directamente del checkpoint oficial de Mistral-7B-v0.3.

El modelo se publica como un finetune del checkpoint base, sin cambios en arquitectura ni en la ventana de contexto respecto al original. Es relevante para desarrolladores e investigadores que necesitan un modelo de 7B sin capa de rechazo para experimentacion en seguridad, evaluacion de alineacion, investigacion sobre jailbreaks o generacion de contenido creativo sin friccion, siempre asumiendo que el proceso de abliteration degrada parcialmente las capacidades del modelo base y elimina las salvaguardas de seguridad originales.

La ficha se basa unicamente en los metadatos del Hub y en la model card del autor; no hay informacion publicada sobre benchmarks, licencia explicita ni detalles del dataset o hiperparametros usados en la abliteration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral-7B-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-7B-v0.3 soporta 32K tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos safetensors en el repo; compatibles con cuantizacion posterior a 4/8 bits) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 14.5 GB |
| Modelo base | mistralai/Mistral-7B-v0.3 |
| Metodo de abliteration | `advanced` (herramienta OBLITERATUS) |

## Arquitectura y entrenamiento

La arquitectura es la del transformer decoder-only de Mistral-7B-v0.3, con 7.248 millones de parametros y pesos en safetensors. No se ha realizado entrenamiento adicional sobre un dataset nuevo: el proceso consiste en una modificacion de pesos mediante ingenieria de activaciones (abliteration) con el metodo `advanced` de la herramienta OBLITERATUS. Este metodo calcula direcciones de rechazo a partir de activaciones de pares de prompts (uno que provoca rechazo y otro que no) y proyecta los pesos de las capas afectadas para eliminar esa direccion, reduciendo la probabilidad de respuestas de negativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO, porque la abliteration no es un entrenamiento supervisado clasico sino una edicion de pesos post-hoc. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de las propias del modelo base. La model card no detalla hiperparametros, capas intervenidas ni metricas de evaluacion del proceso.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Mistral-7B-v0.3.
- Razonamiento y respuesta a instrucciones en dominios generales, con la salvedad de que la abliteration puede degradar ligeramente la coherencia y la precision.
- Generacion de codigo y matematicas basicas, en linea con las capacidades del modelo base (no evaluadas en esta variante).
- Comportamiento sin rechazo: el modelo no aplica la capa de refusal del checkpoint original, lo que permite respuestas en dominios que el modelo base filtraba.
- No se documenta soporte de tool calling, function calling ni modo agente en la informacion disponible.
- No se documenta soporte multilingue mas alla del ingles (`language: en`).
- No se documenta modo thinking, vision, audio ni capacidades multimodales.
- No se documenta decodificacion especulativa ni optimizaciones de inferencia especificas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta un 7B sin capa de refusal y comparar sus respuestas con el modelo base para medir el efecto de la abliteration en distintos dominios.
- Evaluacion de jailbreaks y red teaming: util como referencia de un modelo "ya desbloqueado" para calibrar detectores de contenido y clasificadores de seguridad en pipelines de moderacion.
- Generacion creativa sin friccion: escritura de ficcion, guiones o narrativa con tematicas sensibles que el modelo base rechazaria, usando la ventana de contexto heredada del modelo base (32K tokens).
- Experimentos academicos de interpretabilidad: analizar las direcciones de rechazo suprimidas y su relacion con las capas y cabezas de atencion del transformer.
- Prototipado de asistentes en entornos controlados: entornos de laboratorio o sandbox donde no se requiere la capa de seguridad del modelo original y se prioriza la disponibilidad de respuestas.
- Base para finetuning posterior: al estar en safetensors y ser compatible con transformers, puede usarse como punto de partida para ajustes especificos cuando no se desea heredar el comportamiento de refusal.
- Comparativas de cuantizacion: al ser un 7B, permite evaluar el impacto de cuantizaciones 4/8 bits en un modelo sin refusal y medir la degradacion adicional que introduce la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 14-15 GB (7.248M parametros x 2 bytes), coherente con el tamano del repo de 14.5 GB.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 8 GB.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 4-5 GB.
- GPU recomendadas para fp16: A100 40GB, H100, L40S, RTX 4090 (24 GB) o RTX A6000.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en fp16; en RTX 3090/4080 (16 GB) en 8 bits; en GPUs de 8 GB en 4 bits.
- Opciones de despliegue: transformers (segun el ejemplo de la model card), vLLM, llama.cpp, Ollama y TGI, siempre que se conviertan o carguen los pesos safetensors; no se documentan recetas especificas en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mistral-7B-v0.3-OBLITERATED | 7.248M | no disponible (base: 32K) | no disponible | Variante abliterada del base, sin refusal |
| mistralai/Mistral-7B-v0.3 | 7.248M | 32K | Apache 2.0 (segun el modelo base) | Modelo original con capa de refusal |
| Otras variantes abliteradas de Mistral 7B | ~7B | variable | variable | Existen multiples forks comunitarios con metodos de abliteration distintos; no se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de esta variante frente al modelo base ni frente a otras alternativas.

## Limitaciones y advertencias

- La abliteration elimina la capa de refusal del modelo original, por lo que el modelo puede generar contenido danino, ilegal o inseguro sin filtros; no es apto para produccion sin moderacion externa.
- La edicion de pesos puede degradar la calidad de las respuestas, la coherencia y el rendimiento en tareas de razonamiento respecto al modelo base; no hay benchmarks publicados que cuantifiquen esta degradacion.
- Riesgo de alucinacion inherente a un modelo de 7B, potencialmente agravado por la modificacion de pesos.
- Soporte limitado al ingles (`language: en`); no se documenta multilingue.
- La licencia no esta indicada en la informacion disponible; debe verificarse la licencia del modelo base (Apache 2.0) y las condiciones de la herramienta OBLITERATUS antes de cualquier uso comercial.
- El modelo tiene 0 descargas y 0 likes en el Hub, sin validacion comunitaria ni evaluaciones independientes.
- No se documenta soporte de tool calling, agentes ni modo thinking, lo que limita su uso en pipelines de agentes.
- El repositorio ocupa 14.5 GB en safetensors; no se ofrecen versiones GGUF ni cuantizadas listas para usar.

## Enlaces

- Hugging Face: https://huggingface.co/Pavelonia/Mistral-7B-v0.3-OBLITERATED
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
