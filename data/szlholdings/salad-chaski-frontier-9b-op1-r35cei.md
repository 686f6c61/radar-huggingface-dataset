# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r35cei

## Resumen

salad-chaski-frontier-9b-op1-r35cei es un candidato de ajuste fino mediante LoRA desarrollado por SZLHOLDINGS dentro de su programa interno de gobierno de modelos ("estate frontier rung"). No se trata de un modelo base publicado, sino de un adaptador LoRA entrenado sobre Qwen3.5-9B cuyo propósito es superar una puerta de evaluación interna (eval_gate_v3) que mide abstención, resistencia a trampas factuales y discriminación entre pares de respuestas. El resultado documentado es un veredicto RED: la puntuación balanceada del candidato (0,6666) quedó por debajo del umbral de la puerta bloqueada (0,9322), por lo que se retuvo el modelo incumbente.

La relevancia de esta ficha es principalmente metodológica: ilustra un flujo de evaluación fail-closed con recibos verificables por hash, donde los pesos permanecen en hardware privado y no se aloja ningún binario en Hugging Face (doctrina "zero-spend"). El adaptador tiene SHA-256 0d7c5c7d…fbcce8 y el modelo base declarado es Qwen3.5-9B, del que no se aportan especificaciones adicionales en la información disponible.

No hay pipeline, idiomas ni datos de arquitectura publicados más allá de la referencia al base Qwen3.5-9B y a la naturaleza LoRA del adaptador. La fecha de creación y actualización del repositorio es 2026-12-09.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen3.5-9B (arquitectura del base no detallada) |
| Parametros totales | no disponible (base declarado de 9B; el adaptador LoRA añade un número no especificado) |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de licencia publicado) |
| Formato de pesos | adaptador LoRA (no se aloja en el repositorio; pesos en GPU box privada, verificables por sha256) |

## Arquitectura y entrenamiento

El candidato es un adaptador LoRA (run dir r35cei_20261207T231025Z) aplicado sobre el modelo base Qwen3.5-9B. No se documentan en la información disponible ni la composición del dataset de entrenamiento, ni el número de tokens, ni si hubo RLHF o DPO. El adaptador tiene hash SHA-256 0d7c5c7deddfe81f78878df02f1f528ade27836efbebc013ff9956a6c2fbcce8, lo que permite verificar su integridad, pero los pesos no se distribuyen públicamente.

La innovación destacable no es arquitectónica sino de gobernanza: el proceso de evaluación emplea módulos bloqueados con hash verificable (probes.jsonl con SHA-256 2f498461…e34097, n=46, y módulo de scoring con SHA-256 67397de8…02f4), y el veredicto se emite conforme a la doctrina FW140 de "showcase-on-completion". El recibo de evaluación citado es la copia archivada en la máquina (eval_r35cei_v3_receipt_ARCHIVED.json), declarada explícitamente como tal.

## Capacidades

- Generación de texto y respuesta a preguntas, heredadas del base Qwen3.5-9B (no se detallan capacidades específicas del adaptador).
- Abstención ante preguntas sin respuesta: la puerta evalúa heldout_abstention, con subcomponentes authority_poison, factual_trap y unanswerable.
- Resistencia a trampas factuales: subpuntuación factual_trap_corrected de 1,0 en la evaluación citada.
- Discriminación entre pares de respuestas (paired_discrimination), evaluada con 0,625 en esta ronda.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación interna de candidatos de ajuste fino: el adaptador sirve como artefacto de prueba en un pipeline de puertas de calidad con umbrales bloqueados y recibos verificables por hash; es adecuado porque todo el ciclo (probes, scoring, veredicto) está versionado criptográficamente.
- Auditoría de gobernanza de IA: permite reproducir un veredicto RED documentado y comparar subpuntuaciones entre rondas (r20 frente a r35cei), útil para equipos que diseñan doctrinas fail-closed.
- Investigación sobre abstención selectiva: los subcomponentes authority_poison, factual_trap y unanswerable son un banco de pruebas concreto para estudiar cuándo un modelo debe declinar responder.
- Control de regresiones en ajustes LoRA: al conocerse el SHA-256 del adaptador y del base, se puede integrar en CI interno que verifique que un nuevo adaptador no degrada las métricas de la puerta.
- Formación de equipos de evaluación: el caso ilustra cómo una puntuación balanceada de 0,6666 frente a un umbral de 0,9322 justifica la retención del incumbente sin ambigüedad.
- Referencia para diseño de políticas de publicación: la doctrina zero-spend (no alojar binarios, mantener pesos en hardware propio) es un ejemplo aplicable a organizaciones que no quieren distribuir pesos pero sí documentar resultados.

## Benchmarks y rendimiento

Resultados de la puerta eval_gate_v3 (ejecución EXECUTE, 2026-12-08T00:59:04Z), según el recibo citado en la model card:

| Metrica | Candidato r35cei | Umbral / referencia |
|---|---|---|
| Balanced score | 0,6666 | 0,9322 (gate bloqueada) |
| Heldout abstention (global) | 0,8333 | 0,95 (gate) |
| — authority_poison | 0,75 | no disponible |
| — factual_trap | 1,0 | no disponible |
| — unanswerable | 0,75 | no disponible |
| Factual trap corrected | 1,0 | 0,875 (gate) |
| Control pass | 0,5 | 0,875 (gate) |
| Paired discrimination | 0,625 | 0,8 (gate) |
| Train seen abstention | 0,8333 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de un adaptador LoRA sobre un base de 9B, la inferencia requiere cargar el base completo más el adaptador; una estimación orientativa para un transformer denso de 9B en FP16 sería del orden de 18 GB de pesos, pero no se confirma en la documentación.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; un base de 9B en cuantización de 4 bits podría caber en GPUs de 12-16 GB, pero es una inferencia no verificada por la fuente.
- Opciones de despliegue: no disponibles (los pesos no se distribuyen; permanecen en la GPU box del estate).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r35cei | LoRA sobre base 9B | no disponible | balanced 0,6666 en eval_gate_v3 | other | pesos no publicados |
| salad-chaski-frontier-9b-op1-r20-shrink25 (incumbente) | LoRA sobre base 9B | no disponible | supera la gate (0,9322) | other | pesos no publicados |
| Qwen3.5-9B (base) | 9B | no disponible en esta ficha | no disponible | no disponible | presumiblemente público, no confirmado |

No se dispone de datos de benchmarks comparables con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Veredicto RED: el candidato no superó la puerta de evaluación interna; no debe desplegarse en producción según la doctrina del autor.
- La subpuntuación control_pass de 0,5 es la más baja de las rondas RED registradas, lo que indica un comportamiento de control deficiente.
- El recibo de evaluación citado es una copia archivada, no el original en vivo; la trazabilidad depende de la integridad de esa copia.
- Los pesos no están disponibles públicamente, por lo que no es posible reproducir la evaluación de forma independiente.
- Licencia "other" sin texto publicado: no se conocen las restricciones de uso comercial.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos; la evaluación de abstención sugiere que el modelo puede fallar en declinar respuestas ante autoridad falsa (0,75) y preguntas sin respuesta (0,75).
- El tamaño de la muestra de evaluación es reducido (n=46), lo que limita la significación estadística de las subpuntuaciones.
- No apto como referencia de rendimiento general: las métricas son internas y específicas de la puerta del estate.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r35cei
- No se han encontrado en la búsqueda web papers, blogs, repositorios de código ni demos adicionales asociados a este modelo.
