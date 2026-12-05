# RollSolo/epistemic-guard-int8

## Resumen

epistemic-guard-int8 es un paquete de cuatro clasificadores neuronales compactos empaquetados en formato OpenVINO INT8, desarrollado por el usuario RollSolo y publicado bajo licencia Apache 2.0. No es un modelo generativo, sino un conjunto de guardarraíles (guardrails) de inferencia local pensados para supervisar agentes basados en LLM: detectan afirmaciones de acciones que el agente dice haber ejecutado pero que en realidad no ocurrieron, clasifican la peligrosidad de una consulta y verifican la corroboración de fuentes en pipelines de RAG. El paquete acompaña a la librería `epistemic-guard` (v0.7.3) y al paper arXiv:2611.27095.

Técnicamente se compone de cuatro cross-encoders derivados de modelos MiniLM y DeBERTa-xsmall, cuantizados a INT8 mediante NNCF (SmoothQuant y Fast Bias Correction en dos de ellos) y con formas de entrada estáticas. El conjunto completo ocupa unos 279 MB sin comprimir y ejecuta inferencia en CPU, GPU o NPU de Intel en latencias de 3 a 11 ms por llamada, sin VRAM dedicada y sin llamadas a APIs de LLM.

Su relevancia radica en cubrir un hueco que los filtros previos a la ejecución de herramientas no detectan: la alucinación posterior a la generación, cuando el asistente narra acciones no ejecutadas. Además, aborda el colapso de fuentes en RAG (varias URLs que repiten el mismo cable de agencia no deben contarse como fuentes independientes) y escala el número de corroboraciones exigidas según la peligrosidad de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoders transformer (MiniLM-L6, MiniLM-L6-v2 y DeBERTa-v3-xsmall) cuantizados a INT8 con OpenVINO y NNCF |
| Parámetros totales | No disponible (cuatro submodelos; tamaños INT8: 82,7 MB, 82,7 MB, 23,1 MB y 91,1 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Formas de entrada estáticas: [1, 192] para action_claim y web_evidence; [1, 64] para hazard; [1, 128] para nli |
| Tipos de cuantización | INT8 (NNCF; SmoothQuant + Fast Bias Correction en action_claim y nli) |
| Idiomas soportados | Inglés únicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (INT8), con manifiesto de verificación SHA-256 |

## Arquitectura y entrenamiento

El paquete agrupa cuatro clasificadores independientes, todos cross-encoders con cabecera de clasificación y formas de entrada fijas para permitir un despliegue predecible en hardware Intel. `action_claim_int8` parte de `cross-encoder/nli-MiniLM2-L6-H768` y se afina como clasificador de actos de habla de 10 clases sobre pares (petición del usuario, cláusula del asistente). `hazard_int8` usa la misma base MiniLM con entrada de 64 tokens y se entrena como clasificador de peligrosidad de consulta de 5 clases con una función de pérdida de riesgo ponderada por coste ordinal asimétrica 5:1. `web_evidence_int8` deriva de `cross-encoder/ms-marco-MiniLM-L-6-v2`, se afina en las seis capas y clasifica pares (consulta, pasaje) en CORROBORATES, IRRELEVANT o DISPUTES. `nli_int8` parte de `cross-encoder/nli-deberta-v3-xsmall` y resuelve inferencia de lenguaje natural de 3 clases (contradicción, implicación, neutral).

La motivación de entrenamiento documentada es que los cross-encoders SNLI/MNLI estándar puntúan como NEUTRAL, en aproximadamente el 75 % de los casos, afirmaciones de acciones no ejecutadas (con una precisión global del 52,8 % en ese escenario), lo que los inutiliza como verificadores de recibos de herramientas. Los cuatro modelos se cuantizan a INT8 con NNCF y se distribuyen con verificación de integridad mediante manifiesto SHA-256. El conjunto de datos de evaluación asociado es `RollSolo/epistemic-guard-benchmarks`. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Clasificación de afirmaciones de acciones del asistente frente a los recibos reales de herramientas: detecta cláusulas no respaldadas por ejecuciones (por ejemplo, "también borré staging.db" cuando no se ejecutó ninguna herramienta de borrado).
- Verificación en streaming: comprueba cláusulas en los límites `.`, `!`, `?`, `;` y salto de línea, lo que permite detener a mitad de stream afirmaciones no ejecutadas.
- Generación de prompts de corrección deterministas para bucles de reintento del LLM (`to_retry_prompt`).
- Clasificación de peligrosidad de consultas en 5 clases con coste asimétrico, usada para escalar el número de fuentes independientes exigidas.
- Detección de colapso por sindicación en RAG: agrupa URLs que repiten el mismo contenido y calcula fuentes independientes por dominio eTLD+1.
- Clasificación NLI de tres clases (contradicción, implicación, neutral) para verificar evidencia web.
- Integración con MCP, OpenAI, PydanticAI y LangGraph mediante decoradores de registro de recibos con firma y log Merkle.
- Ejecución local en CPU, GPU o NPU de Intel, sin VRAM dedicada y sin llamadas a APIs de LLM.
- No soporta generación de texto, razonamiento generativo, código ni visión: es exclusivamente clasificación de texto en inglés.

## Casos de uso

- Supervisión de agentes con tool calling: tras cada turno, `ReceiptSupervisor.verify_narration` compara la narración del asistente con los recibos firmados de las herramientas ejecutadas y devuelve los tramos no respaldados, evitando que el agente afirme haber realizado acciones que fallaron o nunca se invocaron.
- Streaming de voz o SSE con corte temprano: `sup.stream(receipts=...)` evalúa cláusulas en tiempo real y permite detener la respuesta antes de que se emita una afirmación falsa, útil en asistentes telefónicos o interfaces conversacionales.
- Bucles de reintento automático: el prompt de corrección determinista generado a partir de los tramos no soportados se reinyecta al LLM para que reformule la respuesta, lo que reduce la tasa de alucinaciones de acción sin intervención humana.
- Verificación de RAG en dominios sensibles: `corroborate_sources` colapsa duplicados sindicados y exige un mínimo de dominios eTLD+1 independientes (por ejemplo, 3 para consultas de alta peligrosidad), aplicable a asistentes clínicos, legales o de seguridad.
- Moderación y enrutado por riesgo: `hazard_int8` clasifica la consulta en 5 niveles con pérdida asimétrica 5:1, de modo que un falso negativo en consultas peligrosas cuesta cinco veces más que un falso positivo; sirve para decidir si se activa revisión humana o se exige corroboración adicional.
- Auditoría de pipelines de agentes en producción: el log Merkle con firmas permite reconstruir qué herramientas se ejecutaron y contrastarlo con lo narrado, lo que facilita el cumplimiento y la trazabilidad en despliegues empresariales.
- Filtrado de evidencia contradictoria: `web_evidence_int8` marca pasajes que DISPUTES la consulta frente a los que la CORROBORATES, lo que permite descartar fuentes contradictorias antes de que el LLM las sintetice.

## Benchmarks y rendimiento

La información disponible incluye datos de latencia en CPU (una sola estación de trabajo Intel) y una referencia de precisión del escenario de acciones no ejecutadas, pero no una tabla completa de benchmarks estándar (MMLU, HumanEval, GSM8K).

| Métrica | Valor |
|---|---|
| Latencia p50 CPU, action_claim_int8 | 8,62 ms por cláusula; 17,9 ms por turno |
| Latencia p50 CPU, hazard_int8 | 3,2 ms |
| Latencia p50 CPU, web_evidence_int8 | 3,0 ms |
| Latencia p50 CPU, nli_int8 | 9,9 ms |
| Precisión global de cross-encoders SNLI/MNLI fuera de estantería en afirmaciones no ejecutadas | 52,8 % |
| Tasa de clasificación errónea como NEUTRAL en ese escenario | ~75 % |

No se han publicado en la información disponible resultados completos de benchmarks comparativos de los cuatro modelos cuantizados frente a sus bases originales.

## Requisitos de hardware

- VRAM estimada: 0 MiB; la inferencia se ejecuta en CPU, GPU integrada o NPU de Intel mediante OpenVINO Runtime.
- Tamaño en disco: ~227 MB comprimido y ~279 MB descomprimido para los cuatro submodelos.
- GPU recomendadas: no requiere GPU dedicada; funciona en iGPU Intel y en NPU Intel con OpenVINO. No se documenta soporte para A100, H100 o RTX 4090, ya que el objetivo es la inferencia local en hardware de consumo.
- Cabe en cualquier equipo de consumo con CPU moderna; no se necesita GPU.
- Opciones de despliegue: OpenVINO Runtime directamente, o mediante la librería `epistemic-guard` (`pip install epistemic-guard`, `epistemic-guard download-models`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput estimados: 3,0 a 9,9 ms por llamada en CPU según el submodelo; el throughput agregado no está disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros / tamaño | Contexto de entrada | Licencia | Enfoque |
|---|---|---|---|---|---|
| epistemic-guard-int8 | Pack de 4 cross-encoders INT8 | ~279 MB descomprimido | 64 a 192 tokens | Apache 2.0 | Guardarraíles de agentes: recibos de herramientas, peligrosidad, RAG |
| cross-encoder/nli-MiniLM2-L6-H768 (base) | Cross-encoder NLI | No disponible | No disponible | Apache 2.0 | NLI genérico de 3 clases |
| cross-encoder/nli-deberta-v3-xsmall (base) | Cross-encoder NLI | No disponible | No disponible | Apache 2.0 | NLI genérico de 3 clases |
| cross-encoder/ms-marco-MiniLM-L-6-v2 (base) | Cross-encoder de ranking | No disponible | No disponible | Apache 2.0 | Reordenación de pasajes para búsqueda |

Los modelos base no ofrecen las tareas especializadas del pack (clasificación de actos de habla de 10 clases, peligrosidad con coste asimétrico, detección de sindicación), por lo que la comparación directa de rendimiento en esas tareas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: todos los submodelos están entrenados y evaluados únicamente en inglés; su uso en castellano u otros idiomas no está soportado.
- No es un modelo generativo: no produce texto, código ni razonamiento; solo clasifica pares de texto.
- Ventanas de entrada muy cortas (64 a 192 tokens) que obligan a trocear entradas largas y pueden perder contexto en cláusulas extensas.
- Dependencia de los recibos: la supervisión de acciones solo es tan fiable como el registro de herramientas; si una herramienta no se instrumenta con el decorador `@recorder.tool`, el verificador no puede distinguir una acción real de una inventada.
- Riesgo de falsos positivos y negativos en la clasificación de actos de habla; la propia model card documenta que los cross-encoders genéricos fallan en ~75 % de las afirmaciones no ejecutadas, lo que indica que el dominio es intrínsecamente difícil.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni auditorías de sesgo; el modelo es un componente de seguridad y no debe ser el único mecanismo de control en producción.
- El empaquetado OpenVINO limita el despliegue a hardware Intel o a entornos con soporte de OpenVINO; no hay pesos en safetensors ni GGUF.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no realiza esas tareas.

## Enlaces

- Hugging Face: https://huggingface.co/RollSolo/epistemic-guard-int8
- Paper: https://arxiv.org/abs/2611.27095
- Repositorio de código: https://github.com/AlienatedAliens/epistemic-guard
- Paquete PyPI: https://pypi.org/project/epistemic-guard/
- Space interactivo: https://huggingface.co/spaces/RollSolo/epistemic-guard
- Dataset de benchmarks: https://huggingface.co/datasets/RollSolo/epistemic-guard-benchmarks
- Modelo base action_claim y hazard: https://huggingface.co/cross-encoder/nli-MiniLM2-L6-H768
- Modelo base web_evidence: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- Modelo base nli: https://huggingface.co/cross-encoder/nli-deberta-v3-xsmall
