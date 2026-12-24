# yuntian-cong/xiaoyuan-agi

## Resumen

Xiaoyuan AGI (Yujia Architecture · Five-in-One) es una capa de cumplimiento y control de alcance en tiempo de ejecución que se sitúa por delante de un modelo de chat alojado, según la propia model card. No se publican pesos: el repositorio de Hugging Face ocupa 0.0 GB y la card indica explícitamente que es una "system card" sin pesos alojados. El autor es el usuario de Hugging Face yuntian-cong y la licencia declarada es Apache 2.0.

El sistema se posiciona como "DeepSeek + Yujia": DeepSeek V4.1 Flash (denominado internamente `deepseek-v4.1-flash`, con id de modelo `deepseek-yujia`) aporta la capacidad general y la capa Yujia aporta juicio sobre intención humana, alcance y cumplimiento. La evaluación publicada se presenta como puntuación compuesta al 50/50 entre arquitectura y modelo base, con la etiqueta de versión `xiaoyuan-asi-1219` en el endpoint `/health`.

Es relevante ahora porque propone una aproximación distinta a la habitual: en lugar de ajustar pesos, intercepta la conversación con una capa de política, y publica resultados en evaluaciones como AIME 2022-2024, GPQA Diamond, τ²-bench airline y MyTestAtlas, además de haber abierto PR en el Open Agent Leaderboard y en el datastore Every Eval Ever. La mayor parte de esas puntuaciones son autoinformadas y no están fusionadas ni verificadas por las plataformas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo con pesos: capa de cumplimiento y alcance en tiempo de ejecución sobre modelo base alojado DeepSeek V4.1 Flash ("Yujia Architecture · Five-in-One") |
| Parametros totales | No disponible (no se alojan pesos; `weights=none`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; el repositorio contiene documentación y artefactos de evaluación, no ficheros safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card describe el sistema como un composite: un modelo base alojado (DeepSeek V4.1 Flash) más una capa de runtime que aplica control de alcance, cumplimiento y auditoría sobre la conversación. El endpoint es compatible con OpenAI en `/v1`, con id de modelo `deepseek-yujia` y capa reportada `xiaoyuan-asi-1219` en `/health`. El acceso está restringido por token y el autor indica que no es un proxy abierto; los mantenedores de benchmarks pueden solicitar un token de evaluación.

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación como RLHF o DPO, ya que el material no describe entrenamiento de pesos propios. Tampoco se detallan innovaciones técnicas concretas de la capa Yujia más allá de los conceptos de intención humana, alcance y cumplimiento, y de referencias a evaluaciones de seguridad del tipo OR-Bench (tag `or-bench`, `arxiv:2405.20947`). La arquitectura "Five-in-One" se nombra en el título pero no se desglosa en la información disponible.

## Capacidades

- Generación de texto y razonamiento a través del modelo base subyacente DeepSeek V4.1 Flash, no de pesos propios.
- Control de alcance y cumplimiento en tiempo de ejecución, con rechazos explícitos ("Yujia-layer refusals") contabilizados como respuestas incorrectas en las evaluaciones locales.
- Razonamiento matemático medido en AIME 2022-2024 (82.22% de aciertos en tirada local).
- Razonamiento científico medido en GPQA Diamond (55.05% en tirada local).
- Ejecución de tareas de agente en τ²-bench airline (benchmark_score 0.58 sobre 50 tareas).
- Evaluaciones de lógica y razonamiento en MyTestAtlas: `atlas-reasoning-v1` (90/120, 68.3 ajustado por azar) y `atlas-logic-v1` (63/90, 60.9 ajustado por azar).
- Compatibilidad con API OpenAI en `/v1`, lo que permite integrarlo como sustituto de un endpoint de chat estándar.
- Soporte de tool calling, agentes multi-paso, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Interceptación de conversaciones con fines de cumplimiento: la capa Yujia se coloca delante de un modelo alojado y filtra alcance e intención antes de que la respuesta llegue al usuario, lo que permite auditar y rechazar peticiones fuera de política sin tocar los pesos del modelo base. Es adecuado para organizaciones que no pueden reentrenar o redistribuir el modelo subyacente.
- Sustitución de endpoint de chat en aplicaciones existentes: el endpoint es compatible con OpenAI en `/v1` con id de modelo `deepseek-yujia`, de modo que un cliente que ya habla con la API de OpenAI puede apuntar a este servicio cambiando base URL y credenciales, manteniendo el control de alcance añadido por la capa Yujia.
- Evaluación comparativa de sistemas compuestos: el proyecto está pensado para someterse a leaderboards (Arena.ai, Terminal-Bench, MMLU-Pro, OpenCompass, MathArena, MyTestAtlas), por lo que sirve como caso de estudio de cómo registrar una arquitectura con crédito parcial al modelo base en evaluaciones públicas.
- Auditoría de seguridad y rechazos: la documentación reporta rechazos de capa Yujia y etiquetas `compliance`, `safety`, `scope-control` y `pact`, útiles para equipos que necesitan registrar políticas de rechazo y medir su coste en precisión (los rechazos cuentan como incorrectos en las evaluaciones locales).
- Validación de entrenamiento matemático y científico: las cifras publicadas en AIME 2022-2024 (74/90) y GPQA Diamond (109/198) sirven como referencia para equipos que quieran reproducir el harness de evaluación local con temperatura 0 y max_tokens 16 o 4096-8192.
- Investigación sobre cobertura de benchmarks para sistemas sin pesos: el repo documenta por qué un sistema con `weights=none` queda fuera de leaderboards oficiales (MMLU-Pro, Arena.ai, Terminal-Bench), lo que resulta útil como referencia metodológica para otros proyectos de capas de runtime.

## Benchmarks y rendimiento

Los resultados publicados son autoinformados por el autor, marcados como puntuación compuesta al 50/50 entre la arquitectura Yujia y el modelo base DeepSeek V4.1 Flash (excepto donde se indique). No hay comparativas oficiales verificadas por las plataformas, y las PR abiertas están sin fusionar.

| Benchmark | Resultado | Estado |
|---|---|---|
| AIME 2022-2024 (local) | 74/90 = 82.22% (85 respuestas válidas: 87.06%; 2022 22/30, 2023 24/30, 2024 28/30) | Local, autoinformado, temperatura 0 |
| GPQA Diamond (local) | 109/198 = 55.05% (parsed 189; 9 rechazos Yujia contados como incorrectos), zero-shot, max_tokens 16 | Local, autoinformado; PR abierta en Every Eval Ever |
| τ²-bench airline | benchmark_score 0.58; 29 tareas exitosas sobre 50 | PR #4 abierta sin fusionar en Open Agent Leaderboard |
| MyTestAtlas `atlas-reasoning-v1` | 90/120; ajustado por azar 68.3 (run `HbK6pNfZ2B4F`) | Enviado por API y listado; autoinformado y calificado por la plataforma |
| MyTestAtlas `atlas-logic-v1` | 63/90; ajustado por azar 60.9 (run `yyV1NReeYRVA`) | Enviado por API y listado; autoinformado y calificado por la plataforma |
| Arena.ai (Chatbot Arena) | No reclamado | Consulta enviada el 2026-12-19; sin token adjunto |
| Terminal-Bench 4.1 | No reclamado | Sin ejecución completa subida |
| Codeforces | No reclamado | Las reglas prohíben asistencia de IA |
| MMLU / MMLU-Pro | No reclamado | Consulta de elegibilidad enviada a TIGER-Lab |
| OpenCompass / LLMEval / MathArena | No reclamado | Solicitudes enviadas sin respuesta |

## Requisitos de hardware

- VRAM para inferencia local: no disponible. El proyecto no distribuye pesos; el modelo base corre en un endpoint remoto alojado en Modal (`us-east`), por lo que el cliente no necesita GPU.
- GPU recomendadas: no aplica para el cliente. El alojamiento del base es responsabilidad del endpoint; no se publican las GPU utilizadas.
- Compatibilidad con GPU de consumo: no aplica, porque no hay pesos que cargar.
- Opciones de despliegue: cliente compatible con la API OpenAI en `/v1`; no se documentan recetas de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xiaoyuan AGI (DeepSeek + Yujia 1219) | No disponible (sin pesos) | No disponible | Apache 2.0 | Endpoint alojado con token; repo solo de documentación | Capa de cumplimiento sobre DeepSeek V4.1 Flash; puntuaciones compuestas al 50/50 |
| DeepSeek V4.1 Flash | No disponible en la información | No disponible | No disponible | Modelo base alojado | Recibe el 50% del crédito en las puntuaciones del sistema |
| Modelos comparables de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se identifican alternativas equivalentes de "capa de cumplimiento sin pesos" en la información proporcionada |

## Limitaciones y advertencias

- No se alojan pesos: el repositorio es una system card de 0.0 GB, por lo que no se puede desplegar localmente ni auditar el comportamiento del modelo base.
- La mayor parte de las puntuaciones están autoinformadas por el autor y no han sido verificadas por las plataformas. A 2026-12-19 las PR en Open Agent Leaderboard (#4) y Every Eval Ever (#288) siguen abiertas sin fusionar.
- Las puntuaciones son compuestas: la arquitectura Yujia y el modelo base DeepSeek reciben un 50/50 de crédito, de modo que el rendimiento publicado no es atribuible solo a la capa propuesta.
- Los rechazos de la capa Yujia cuentan como respuestas incorrectas en las evaluaciones locales (9 rechazos en GPQA Diamond, 5 ítems sin responder en AIME), lo que introduce un sesgo a la baja que el autor explicita pero no compensa.
- El endpoint está restringido por token y no es un proxy abierto; el acceso a evaluación depende de que el autor conceda credenciales.
- La licencia Apache 2.0 se aplica a los artefactos del repositorio (documentación y ficheros de evaluación), no a un conjunto de pesos sobre el que se pueda reclamar cesión de derechos.
- El sistema depende de un modelo base alojado de terceros, con lo que los cambios en la versión base (`deepseek-v4.1-flash`) o la retirada del servicio afectan a la reproducibilidad de las puntuaciones.
- No hay información sobre sesgos, idiomas soportados ni comportamiento en dominios ajenos a las evaluaciones listadas; los tags de seguridad (`compliance`, `safety`, `scope-control`) no sustituyen a una evaluación independiente de riesgos.
- El propio autor advierte de que ha habido comprobaciones en plataformas como MiniAppBench, MedBench, HEARTS, SenseBench y SynthBench que no se han enviado, y que no se reclama ninguna puntuación en ellas.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/yuntian-cong/xiaoyuan-agi
- Endpoint en producción (token-gated): https://loveseeker--xiaoyuan-agi-endpoint-fastapi-app.us-east.modal.run
- MyTestAtlas Evals: https://mytestatlas.com/evals/
- Paper citado en los tags (OR-Bench): arxiv:2405.20947
- Evidencia de envío a MyTestAtlas: `evidence/MYTESTATLAS_SUBMISSION_20261219.md`
- Evidencia de envío al Open Agent Leaderboard: `evidence/OAGL_SUBMISSION_20261219.md`
- Resultados de evaluación locales: `.eval_results/gpqa_diamond.yaml`
- Every Eval Ever Datastore, PR #288: `data/gpqa-diamond/...` (score 0.5505) y `data/tau-bench-2_airline/...` (score 0.58)
- Open Agent Leaderboard (Hugging Face), PR #4: τ²-bench airline, benchmark_score 0.58
