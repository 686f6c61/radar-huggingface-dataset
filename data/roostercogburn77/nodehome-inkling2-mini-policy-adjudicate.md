# RoosterCogburn77/nodehome-inkling2-mini-policy-adjudicate

## Resumen

`nodehome-inkling2-mini-policy-adjudicate` es un adaptador LoRA de rango 16 sobre el modelo base `thinkingmachines/Inkling-2-Mini`, desarrollado por el usuario `RoosterCogburn77` para la competición White Circle Halo (Track 13, `ft-inkling`). No es un modelo completo, sino un ajuste fino supervisado (SFT) que especializa el modelo base en una única tarea: la adjudicación determinista de políticas, donde el modelo recibe una política en JSON junto con unos hechos y debe devolver un objeto con `decision`, `facts`, `missing` y `rule`, además de un bloque canónico de respuesta.

La innovación principal del adaptador es que fuerza al modelo a emitir su traza de verificación de reglas dentro del canal de razonamiento (thinking) antes de dar la respuesta canónica, en lugar de colapsar a una respuesta de una sola línea. Según la model card, esto se consigue entrenando el span de razonamiento en lugar de enmascararlo, con el token EOS configurado como `<|end_message|>`.

El adaptador reporta mejoras sustanciales sobre el modelo base en las divisiones de evaluación declaradas: +14,47 pp en eval_seen, +15,56 pp en eval_ood y +35,00 pp en la división contrafactual (aunque esta última se redujo a 20 ítems). El modelo fue promovido mediante una exención explícita del operador, ya que no alcanzó el umbral estricto preregistrado de 75/76 en eval_seen (obtuvo 74/76). Se trata de un artefacto de nicho, con un esquema de tarea único y sin garantías de estabilidad entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32, dropout 0.0, BF16) sobre el modelo base `thinkingmachines/Inkling-2-Mini`; los módulos adaptados son las proyecciones de atención del text tower: `q_proj`, `k_proj`, `v_proj`, `relative_position_bias`, `o_proj` |
| Parametros totales | no disponible (el adaptador contiene 240 tensores LoRA A/B; el tamaño del fichero `adapter_model.safetensors` es de 15.471.984 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el empaquetado de entrenamiento usó 4.096 tokens) |
| Tipos de cuantizacion | no disponible (entrenado en BF16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | `thinkingmachines-inkling-2-mini` (licencia "other" heredada del modelo base, con enlace a la model card de `thinkingmachines/Inkling-2-Mini`) |
| Formato de pesos | safetensors (`adapter_model.safetensors`, formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini` en la revisión `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`. Se trata de un LoRA de rango 16 y alpha 32, sin dropout, en BF16, aplicado exclusivamente sobre las proyecciones de atención del text tower (q, k, v, o y el sesgo de posición relativa). El fichero de pesos contiene 240 tensores LoRA (120 matrices A y 120 matrices B) y un total de 15.471.984 bytes, con SHA-256 `80bbaa791695b0bbda50c6debe5380ab0f25fc9b4ff7bececf58d4be0bfd8cb5`.

El entrenamiento se realizó sobre el dataset `RoosterCogburn77/policy-adjudicate-v1`, con 1.800 casos distintos (600 casos deterministas y 1.200 casos nuevos de familias difíciles para membresía, ausencia, anulación y corchetes). Se usó empaquetado a 4.096 tokens, batch 1 con acumulación de gradiente 4, LR coseno de 1e-4 con 5 pasos de calentamiento, 3 épocas y un total de 204 pasos de optimizador empaquetados. El job se ejecutó en una única NVIDIA H100 de 80 GB (perfil `lean-cf20`), con un tiempo de pared de 5.463,5 s y un coste estimado de 5,71 USD (límite de 6,58 USD). Se configuró el token EOS como `<|end_message|>` y se entrenó el span de razonamiento en lugar de enmascararlo, de modo que el modelo aprende a producir la traza de verificación de reglas antes de la respuesta canónica.

## Capacidades

- Adjudicación de políticas: lee una política en JSON y unos hechos, y devuelve `{"decision", "facts", "missing", "rule"}` junto con un bloque canónico `<answer>`.
- Razonamiento estructurado en el canal thinking: emite una traza comprimida de verificación de reglas antes de la respuesta (mediana de 476 caracteres de thinking en la evaluación, con umbral ≥ 100).
- Manejo de casos de membresía, ausencia de datos (`missing`), anulación (`override`) y corchetes, familias incluidas explícitamente en el conjunto de entrenamiento.
- Respuesta determinista en modo greedy con `reasoning_effort` bajo.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni multilingüismo.
- El adaptador no está diseñado para razonamiento de horizonte largo ni uso agéntico.

## Casos de uso

- Validación automatizada de reclamaciones contra una política JSON: el adaptador recibe la política y los hechos de un caso y devuelve la decisión con la regla aplicada y los campos ausentes, lo que permite integrarlo en un pipeline de resolución determinista con verificación SHA-256.
- Auditoría de decisiones: al emitir la traza de verificación de reglas en el canal thinking, el adaptador facilita la revisión posterior de por qué se tomó una decisión, algo útil en entornos donde se exige explicabilidad del proceso.
- Detección de datos faltantes en solicitudes: el campo `missing` permite identificar automáticamente qué hechos requiere la política y no están presentes, lo que sirve para generar solicitudes de subsanación.
- Procesamiento de anulaciones y excepciones: las familias de override y bracket del conjunto de entrenamiento permiten manejar reglas que modifican la decisión por defecto, adecuado para políticas con cláusulas de excepción.
- Clasificación por lotes en modo greedy: con `batch_size=8` y `max_new_tokens=2048`, el adaptador puede procesar lotes de casos con bajo coste computacional (adaptador de 15 MB sobre el modelo base), adecuado para volúmenes moderados de adjudicación.
- Evaluación comparativa de modelos en tareas de policy adjudication: sirve como referencia de ajuste fino con LoRA para investigadores que quieran reproducir el esquema de verificación determinista con traza de razonamiento.
- Prototipado de asistentes de cumplimiento normativo interno: para políticas internas de una organización que encajen en el esquema JSON documentado, el adaptador puede servir como base para un asistente de consulta de reglamentos, siempre fuera de los ámbitos legal, médico o financiero.

## Benchmarks y rendimiento

Resultados medidos con decodificación greedy, `effort low`, `max_new_tokens=2048`, `batch_size=8`, verificador exacto e ítems emparejados. Los intervalos de confianza Wilson son por brazo; McNemar es exacto bilateral.

| Division (n) | Base | Adaptador | Delta | Solo base / solo adaptador | McNemar p | Wilson base | Wilson adaptador |
|---|---|---|---|---|---|---|---|
| eval_seen (76) | 63/76 = 0,8289 | 74/76 = 0,9737 | +14,47 pp | 0 / 11 | 0,000977 | [0,7290, 0,8972] | [0,9090, 0,9928] |
| eval_ood (45) | 38/45 = 0,8444 | 45/45 = 1,0000 | +15,56 pp | 0 / 7 | 0,015625 | [0,7122, 0,9225] | [0,9213, 1,0000] |
| counterfactual (20, reducido) | 12/20 = 0,6000 | 19/20 = 0,9500 | +35,00 pp | 0 / 7 | 0,015625 | [0,3866, 0,7812] | [0,7639, 0,9911] |
| canary (60) | 60/60 = 1,0000 | 60/60 = 1,0000 | 0,00 pp | 0 / 0 | 1,000000 | [0,9398, 1,0000] | [0,9398, 1,0000] |

Puerta de thinking: mediana de caracteres de thinking de 476 (umbral ≥ 100). Truncamientos en el brazo entrenado: 0 de 201 respuestas en el límite. El brazo base tuvo 2 respuestas truncadas. El adaptador supera al modelo Run 2B en todas las divisiones medidas (eval_seen 74 frente a 71, eval_ood 45/45 no medido en Run 2B, counterfactual 19 frente a 17, canary igual).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del modelo base `Inkling-2-Mini` y de su cuantización, ya que el adaptador LoRA solo añade unos 15 MB.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H100 de 80 GB (perfil `h100-80gb-1x-massed`). Para inferencia, se requiere la VRAM del modelo base, no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible; depende del tamaño y cuantización del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, se carga junto con el modelo base mediante la librería `peft`; no se documentan opciones específicas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El entrenamiento tuvo un tiempo de pared de 5.463,5 s en una H100 para 204 pasos de optimizador.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (adaptadores LoRA para adjudicación de políticas) en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nodehome-inkling2-mini-policy-adjudicate | no disponible (adaptador de 15,47 MB sobre Inkling-2-Mini) | no disponible | eval_seen 74/76; eval_ood 45/45; counterfactual 19/20; canary 60/60 | thinkingmachines-inkling-2-mini | Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso previsto restringido: solo adjudicación de políticas con el esquema JSON documentado; queda fuera de alcance el asesoramiento legal, médico o financiero, cualquier política fuera de ese esquema y el uso agéntico o de horizonte largo.
- Un único esquema de tarea y una única revisión del modelo base: no se garantiza la generalización a otras políticas ni a otras versiones de `Inkling-2-Mini`.
- Sin garantía de estabilidad entre semillas: no se realizó el barrido de repeticiones muestreadas (`repeats=3`) preregistrado bajo el perfil `lean-cf20`.
- División contrafactual reducida a 20 ítems (10 pares), lo que limita la potencia estadística de esa medición.
- No alcanzó el umbral estricto preregistrado de 75/76 en eval_seen (obtuvo 74/76); fue promovido mediante exención explícita del operador, lo que debe divulgarse.
- Las trazas de razonamiento son la forma comprimida de verificación de reglas del solucionador, no cubren todas las cláusulas de la política.
- El token EOS configurado como `<|end_message|>` hace que las filas terminen en el cierre de segmento; no se observó desbocamiento en el brazo entrenado (0 de 201 en el límite), pero una tarea de mayor horizonte podría manifestarlo.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; al ser un ajuste sobre un modelo base no disponible, los sesgos heredados no se pueden evaluar.
- Licencia "other" (`thinkingmachines-inkling-2-mini`): las restricciones para uso comercial dependen de la licencia del modelo base, no detallada en la información disponible.
- Artefacto de competición: la model card exige divulgar el origen en la competición White Circle Halo y no reclamar tracks de plataformas asociadas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/RoosterCogburn77/nodehome-inkling2-mini-policy-adjudicate
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/RoosterCogburn77/policy-adjudicate-v1
- Licencia del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Imagen de entrenamiento: `public.ecr.aws/whitecircle/halo` (referencia incompleta en la model card)
