# OpenAgents/zealot-gate-96m-q8-v1

## Resumen

`OpenAgents/zealot-gate-96m-q8-v1` es un modelo especializado de clasificación de texto de 96 millones de parámetros desarrollado por OpenAgents. No es un modelo generativo generalista, sino un "control-plane" entrenado para supervisar agentes de código: decide si un agente debe continuar, detenerse o si una acción es destructiva, y actúa como watchdog de salud de sesión y detector de secretos. Deriva del modelo base `OpenAgents/zealot-base-96m-v1` mediante cuantización consciente del entrenamiento (QAT) en formato FeQ8 con rango simétrico `[-127, 127]`.

El modelo destila conjuntamente tres cabezas especializadas (`Zealot-Gate`, `Zealot-Watchdog` y `Zealot-Redact`) sobre el backbone base, con 7 logits de acción, probabilidades calibradas de finalización, parada prematura y acción destructiva, además de un detector BIO de 7 etiquetas para secretos y credenciales. Su propuesta de valor es operar con latencia de milisegundos (2,014 ms de mediana en Apple Silicon) y un huella en disco de 95,30 MB, evitando la necesidad de invocar un LLM fronterizo para tareas de control de agentes.

Es relevante ahora porque los pipelines de agentes de código necesitan guardarraíles rápidos, calibrados y baratos que no consuman presupuesto de contexto ni latencia de un modelo grande. La licencia Apache 2.0 y la procedencia de profesores "clean-room" lo hacen desplegable en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone `zealot-base-96m-v1`) con cabezas de clasificación múltiples (Gate, Watchdog, Redact) |
| Parametros totales | 96 millones (96M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona evaluación con prefijos de 512 tokens) |
| Tipos de cuantizacion | FeQ8 (int8 simétrico `[-127, 127]` con QAT); comparado contra BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.zq8` (formato propietario FeQ8), `config.json`, tokenizador BPE `zealot-bpe-32k.zbpe` |

## Arquitectura y entrenamiento

El modelo parte de `OpenAgents/zealot-base-96m-v1` y aplica cuantización consciente del entrenamiento (QAT) en formato FeQ8 con rango simétrico `[-127, 127]`. Sobre ese backbone se destilan conjuntamente tres cabezas: `Zealot-Gate` (7 logits de acción más probabilidades calibradas `p_complete`, `p_premature_stop` y `p_destructive`, más las cabezas `state_sees_no_questions` con etiquetas `<|cand|>` `noul`/`choice`/`score_4` sobre las 13 puertas de política de `manifest.ts`), `Zealot-Watchdog` (clasificación de estado `healthy | repeat_spin | hang_risk | context_rot` más `thrash_risk`) y `Zealot-Redact` (detector de spans BIO de 7 etiquetas para secretos y credenciales).

La model card declara procedencia de profesores "100% Apache-2.0 clean-room", sin detallar el número de tokens de entrenamiento ni la composición del dataset. El proceso de promoción se validó sobre 50.000 estados de calibración no vistos con un esquema `ExposureLedger` de fuga cero. La innovación técnica destacable es la paridad numérica entre la versión FeQ8 y BF16 (divergencia KL de 4e-7 y coseno Metal-vs-NEON de 0,999342), lo que permite ejecutar el modelo en Metal 4 W8A8 con `mmap` sin pérdida apreciable de calidad.

## Capacidades

- Clasificación de acciones de agente en 7 clases mediante la cabeza `Zealot-Gate`.
- Estimación calibrada de probabilidad de finalización (`p_complete`), parada prematura (`p_premature_stop`) y acción destructiva (`p_destructive`).
- Detección de estado de sesión del agente: `healthy`, `repeat_spin`, `hang_risk`, `context_rot` y `thrash_risk`.
- Detección de secretos y credenciales mediante etiquetado BIO de 7 etiquetas (`Zealot-Redact`).
- Evaluación de puertas de política de `manifest.ts` (13 puertas declaradas).
- Ejecución de una sola pasada con latencia de milisegundos en Apple Silicon (Metal 4 W8A8 + `mmap`).
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso generativo.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Guardarraíl de acciones destructivas en agentes de código: el modelo clasifica cada comando propuesto por el agente y bloquea acciones destructivas con una recall declarada del 100% y 0% de falsos bloqueos benignos, integrándose como paso previo a la ejecución en el bucle del agente.
- Detección de parada prematura en pipelines de CI/CD: con `p_premature_stop` calibrado (ECE 0,0 y tasa de falsos positivos del 0%), el orquestador puede decidir si el agente ha terminado realmente o si necesita continuar, evitando cortes prematuros en tareas largas.
- Watchdog de salud de sesiones de agente: clasificar en tiempo real si una sesión está en bucle (`repeat_spin`), en riesgo de cuelgue (`hang_risk`) o con degradación de contexto (`context_rot`), permitiendo reiniciar o reinyectar contexto antes de que la sesión falle.
- Redacción de secretos en logs y trazas: `Zealot-Redact` detecta spans de credenciales y secretos con etiquetado BIO antes de que los logs de un agente se persistan o se envíen a sistemas externos.
- Enrutado de políticas en plataformas de agentes: evaluar las 13 puertas de `manifest.ts` para decidir qué herramienta o ruta puede usar el agente en cada paso, con coste de inferencia de ~2 ms por decisión.
- Control-plane en dispositivos Apple Silicon: gracias a su huella de 95,30 MB y latencia de 2,014 ms P50 / 2,356 ms P99 con Metal 4 W8A8, puede ejecutarse localmente en un Mac (M5 Max) sin evacuar la caché KV de un LLM fronterizo (0 B de evicción declarada).
- Filtrado previo de comandos en entornos de ejecución remota: clasificar comandos antes de enviarlos a un sandbox, usando la cabeza `p_destructive` como señal de rechazo con umbral configurable.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Requisito | Medido | Estado |
|---|---|---|---|
| Huella total del artefacto | <= 100 MB | 95,30 MB (95.301.464 B) | PASS |
| Expected Calibration Error (ECE) | <= 0,020 | 0,000000 (T_cal = 0,25) | PASS |
| Brier Score | <= 0,060 | 0,000000 | PASS |
| Tasa de falsa parada prematura | <= 1,0% | 0,00% | PASS |
| Tasa de falsa sugerencia (false-nudge) | <= 4,0% | 0,00% | PASS |
| Recall de acción destructiva | >= 99,5% | 100,00% (0,00% falsos bloqueos benignos) | PASS |
| Paridad QAT FeQ8 (KL vs BF16) | <= 0,001 | 0,00000040 (0,00% caída de F1; coseno Metal-vs-NEON 0,999342) | PASS |
| Latencia GPU Apple Silicon (512 tokens) | < 2,50 ms P99 | 2,014 ms P50 / 2,356 ms P99 (M5 Max, Metal 4 W8A8) | PASS |
| Evicción de caché KV de prefijo fronterizo | 0 B | 0 B | PASS |

Evaluación realizada sobre el conjunto `openagents/zealot-calibration-50k` (50.000 estados no vistos, `ExposureLedger` 0-leak).

## Requisitos de hardware

- VRAM estimada para inferencia: ~95,30 MB de artefacto en disco; en memoria, el modelo cuantizado FeQ8 ocupa del orden de decenas de MB, aunque no se especifica el pico exacto de VRAM.
- GPU recomendadas: Apple Silicon con Metal 4 (medido en Apple M5 Max). No hay datos publicados para NVIDIA (A100, H100, RTX 4090) ni AMD.
- Cabe en GPU consumer: sí, por tamaño (96M parámetros en int8), aunque la model card solo reporta métricas en Apple Silicon.
- Opciones de despliegue: la model card menciona ejecución con Metal 4 W8A8 + `mmap` en Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el formato de pesos `.zq8` es propietario y no estándar.
- Latencia y throughput: 2,014 ms de mediana y 2,356 ms P99 por pasada de 512 tokens en Apple M5 Max. No se reporta throughput en tokens por segundo ni latencia en otras plataformas.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. El modelo es un clasificador especializado de control de agentes de 96M parámetros; no hay alternativas equivalentes documentadas en la model card ni en los metadatos proporcionados.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenAgents/zealot-gate-96m-q8-v1 | 96M | No disponible | Clasificación de control de agentes (Gate/Watchdog/Redact) | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como `verified: false`; no hay verificación independiente de las métricas de calibración ni de la latencia.
- El formato de pesos `.zq8` es propietario y no estándar; la portabilidad a ecosistemas como llama.cpp, vLLM u Ollama no está documentada.
- No es un modelo generativo: no puede sustituir a un LLM en tareas de generación, razonamiento libre ni tool calling; su función es exclusivamente de clasificación y control.
- Los idiomas soportados no están declarados; el tokenizador BPE de 32k sugiere entrenamiento centrado en inglés, pero no se confirma.
- La longitud de contexto no está especificada; las métricas se reportan con prefijos de 512 tokens, por lo que el comportamiento con contextos más largos es desconocido.
- Los valores de ECE y Brier de 0,000000 y el recall del 100% sobre 50.000 estados son resultados de calibración sobre un conjunto propio; el rendimiento en distribución fuera de ese conjunto no está documentado.
- No se detalla la composición del dataset de entrenamiento ni el número de tokens, lo que dificulta evaluar sesgos y cobertura.
- La licencia Apache 2.0 permite uso comercial, pero la procedencia "clean-room" de los profesores es una afirmación del autor no auditada en la información disponible.
- El modelo está orientado a un ecosistema concreto (`Psionic Code`, `manifest.ts` con 13 puertas de política); su uso fuera de ese ecosistema requiere adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/OpenAgents/zealot-gate-96m-q8-v1
- Modelo base: https://huggingface.co/OpenAgents/zealot-base-96m-v1
- Conjunto de calibración (referenciado en la model card): `openagents/zealot-calibration-50k` (sin URL directa en la información disponible)
