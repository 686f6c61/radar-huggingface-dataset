# nkmyeti-lab/yetipure-knowledge-pack-qwen4-35b-a3b

## Resumen

Yetipure Knowledge Pack Qwen4-35B-A3B es un paquete de conocimiento ligero desarrollado por nkmyeti-lab que permite anadir o sustituir conocimiento en un modelo Qwen4-35B-A3B sin necesidad de reentrenarlo. No es un modelo de lenguaje en si mismo, sino un sistema de recuperacion y correccion de logits que combina un router de similitud de n-gramas de caracteres con `logit_bias` aplicado paso a paso durante la generacion en llama-server sobre GGUF.

La idea central es separar el conocimiento factual no negociable del resto de capas del sistema: personalidad integrada en el modelo base, guias tipo AGENTS.md en el contexto, y hechos verificables en el paquete. A diferencia de las guias en contexto, que se diluyen al crecer y consumen tokens en cada llamada, el paquete actua como un "reflejo" que solo empuja tokens de respuesta cuando una pregunta coincide con un hecho registrado y permanece silencioso en caso contrario. El router y la tabla de hechos son independientes del modelo; por cada modelo solo hay que ajustar la tokenizacion y la fuerza de correccion.

El paquete se distribuye con licencia MIT, soporta ingles y japones, y esta disenado para integrarse tanto en sistemas con LLM como sin LLM (FAQ, normalizacion de terminos, correccion de clasificadores). Su relevancia actual radica en que ofrece una alternativa determinista y auditable a la edicion de conocimiento mediante fine-tuning o RAG, con conteo de aciertos y rechazos y sin falsos positivos observados en las mediciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el paquete es un sistema de router de similitud + `logit_bias` sobre un modelo base Qwen4-35B-A3B, no una arquitectura propia) |
| Parametros totales | No disponible (el modelo base Qwen4-35B-A3B indica 35B en el nombre, pero el paquete no declara parametros propios) |
| Parametros activos | No disponible (el sufijo A3B sugiere un modelo MoE con 3B activos en el base, pero no se confirma en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; el modelo base se evalua en UD-IQ4_XS |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (para el modelo base) y JSON (tabla de conocimiento y adaptadores) |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo. Su arquitectura consta de tres componentes: una tabla de hechos en `pack/knowledge_pack.json` con triples de pregunta canonica (`prompt`), parafrasis (`aliases`) y respuesta (`answer`), mas ejemplos negativos (`negatives`) que no deben coincidir; un router (`PromptIndex` en `src/engramer_proto.py`) que compara la pregunta entrante con las entradas registradas mediante similitud de n-gramas de caracteres y coincidencia exacta de identificadores numericos; y un mecanismo de correccion que, solo cuando el router devuelve una respuesta, aplica `logit_bias` token a token a traves de llama-server.

La innovacion tecnica clave es el uso iterativo de `logit_bias` con `n_predict=1` y `cache_prompt=True`: como `logit_bias` solo afecta al siguiente token, el sistema divide la respuesta en tokens y desplaza el sesgo al siguiente token tras cada generacion. La fuerza recomendada es 10, con 15 como alternativa si se pierden casos. El paquete incluye adaptadores por modelo en `adapters/*.json` donde se ajustan la tokenizacion de la respuesta y la fuerza de correccion. En las mediciones publicadas con 8 hechos sinteticos, 13 parafrasis y 7 casos de rechazo, el sistema alcanza 13/13 en parafrasis a fuerza 15 sobre Qwen4-35B-A3B UD-IQ4_XS y 13/13 a fuerza 10 sobre yetipure-qwen4-35b-a3b-ja-v1 s050, con 7/7 rechazos correctos y generacion identica al modelo base en los rechazos.

## Capacidades

- Recuperacion de hechos por similitud de parafrasis con router de n-gramas de caracteres y coincidencia exacta de identificadores numericos (evita confundir "room 042" con "room 043").
- Correccion determinista de la generacion mediante `logit_bias` token a token sobre GGUF en llama-server.
- Rechazo explicito de preguntas no coincidentes o cercanas a ejemplos negativos, con generacion identica al modelo base (sin falsos positivos observados en las mediciones).
- Funcionamiento con o sin LLM: el router puede usarse en prototipos de CPU y en hosts no-LLM para FAQ, normalizacion de terminos y correccion de clasificadores.
- Conteo auditable de aciertos y rechazos.
- Soporte multilingue limitado a ingles y japones segun la model card.
- No se declaran capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Atencion al cliente con hechos verificables: registrar respuestas canonicas (horarios, politicas, precios) en la tabla y dejar que el router las empuje solo cuando la pregunta coincide, manteniendo la generacion libre del modelo base para el resto de conversaciones.
- Sistemas FAQ sin LLM: usar el router en un prototipo de CPU o en un host no-LLM para devolver respuestas exactas a preguntas frecuentes con rechazo de consultas fuera de dominio.
- Normalizacion de terminos y entidades: registrar alias y respuestas canonicas para unificar variantes de nombres de producto, codigos o identificadores numericos en pipelines de datos.
- Correccion de clasificadores: integrar el paquete en un clasificador existente para forzar etiquetas concretas cuando la entrada coincide con un caso registrado, sin reentrenar el clasificador.
- Asistentes internos con datos sensibles a cambios: editar la tabla JSON para actualizar hechos sin reentrenar el modelo, con control de versiones sobre el conocimiento.
- Evaluacion y auditoria de alucinaciones: usar el conteo de aciertos y rechazos para medir cobertura del conocimiento registrado y detectar preguntas fuera de la tabla que el modelo base responde sin control.
- Prototipado rapido de dominio: combinar el paquete con un modelo Qwen4-35B-A3B cuantizado en GGUF para desplegar un asistente de nicho en ingles o japones con hechos acotados y bajo coste de mantenimiento.

## Benchmarks y rendimiento

Datos publicados en la model card (2026-12-19) con un paquete de 8 hechos sinteticos, 13 parafrasis y 7 casos de rechazo:

| Objetivo | Ruta | Sin correccion | Fuerza 10 | Fuerza 15 | Rechazo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B standard UD-IQ4_XS | llama-server `logit_bias` | 0/13 | 12/13 | 13/13 | 7/7 (generacion identica) |
| yetipure-qwen4-35b-a3b-ja-v1 s050 | llama-server `logit_bias` | 0/13 | 13/13 | 13/13 | 7/7 (generacion identica) |
| Proxy Qwen/Qwen2.5-0.5B | HF Transformers | 0/8 | 7/8 | 8/8 | 7/7 (diferencia de logits 0) |
| Prototipo CPU | Solo router | — | Parafrasis 13/13 | — | 7/7 (28/28 total) |
| 3 hosts no-LLM | FAQ / normalizacion de terminos / correccion de clasificador | — | Self-test 10/10 | — | Pass-through identico |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen4-35B-A3B en GGUF UD-IQ4_XS, cuyo requisito concreto no se detalla.
- GPU recomendadas: no disponibles; la model card solo menciona llama-server con GGUF y un proxy Qwen/Qwen2.5-0.5B en HF Transformers, sin especificar GPU.
- Cabe en GPU de consumo: no disponible; el prototipo CPU con solo router funciona sin GPU para las tareas de recuperacion y rechazo.
- Opciones de despliegue: llama-server (llama.cpp) con `logit_bias`, HF Transformers para el proxy, y hosts no-LLM para el router en modo FAQ, normalizacion o correccion de clasificador.
- Latencia y throughput: no disponibles; la correccion implica generar un token por peticion con `n_predict=1` y `cache_prompt=True`, lo que anade una llamada por token de la respuesta forzada.

## Comparativa con modelos similares

| Modelo / enfoque | Parametros | Contexto | Rendimiento en el benchmark del paquete | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yetipure Knowledge Pack sobre Qwen4-35B-A3B UD-IQ4_XS | No disponible (base 35B-A3B) | No disponible | 13/13 parafrasis a fuerza 15; 7/7 rechazo | MIT | Hugging Face (nkmyeti-lab) |
| Yetipure Knowledge Pack sobre yetipure-qwen4-35b-a3b-ja-v1 s050 | No disponible (base 35B-A3B) | No disponible | 13/13 parafrasis a fuerza 10; 7/7 rechazo | MIT | Hugging Face (nkmyeti-lab) |
| Proxy Qwen/Qwen2.5-0.5B con el mismo paquete | 0,5B | No disponible | 8/8 a fuerza 15; 7/7 rechazo | No disponible en la informacion | Hugging Face (Qwen) |
| Fine-tuning o RAG clasico | Depende del base | Depende del base | No comparable en los datos publicados | Depende del base | No disponible |

No se dispone de comparativas con otros paquetes de conocimiento o mecanismos de edicion de conocimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete solo cubre hechos registrados explicitamente en la tabla; las preguntas fuera de la tabla pasan sin correccion y dependen del modelo base.
- Las respuestas deben ser cortas y concretas (por ejemplo, "barley tea", "042", "the blue drawer"); el texto largo funciona peor porque se empuja la secuencia de tokens de la respuesta.
- La correccion se limita a "empezar la respuesta correctamente"; en produccion hay que anadir manejo de stop y recorte en la aplicacion tras la respuesta forzada.
- La fuerza de correccion es especifica por modelo: 10 es la recomendada, con 15 como alternativa si se pierden casos; hay que ajustar tokenizacion y fuerza en `adapters/*.json`.
- El soporte de idiomas se limita a ingles y japones segun la model card.
- El router usa similitud de n-gramas de caracteres y coincidencia exacta de identificadores numericos; preguntas parafraseadas de forma muy alejada de los alias registrados pueden no coincidir.
- Los resultados publicados proceden de un conjunto sintetico pequeno (8 hechos, 13 parafrasis, 7 rechazos) y no de benchmarks estandar; la generalizacion a dominios reales no esta medida.
- La licencia MIT permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- No se declaran sesgos conocidos ni tasas de alucinacion del modelo base en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nkmyeti-lab/yetipure-knowledge-pack-qwen4-35b-a3b
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
