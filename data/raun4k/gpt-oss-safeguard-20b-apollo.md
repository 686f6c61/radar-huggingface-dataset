# raun4k/gpt-oss-safeguard-20b-apollo

## Resumen

gpt-oss-safeguard-20b-apollo es un ajuste fino (post-training) del modelo de seguridad openai/gpt-oss-safeguard-20b, desarrollado por el usuario raun4k mediante el framework Halo (whitecircle-ai). El modelo está especializado en la tarea de "policy verdict": dado un texto y un conjunto de políticas de seguridad, emitir un veredicto de cumplimiento o incumplimiento con razonamiento asociado. El entrenamiento combina SFT con destilación de frontera y prefill verificado, seguido de GRPO offline con anclaje KL, ejecutado sobre 4 GPU B200 con paralelismo de expertos EP=4.

La relevancia principal del modelo es su empaquetado en el formato nativo MXFP4 de OpenAI, con un peso en disco de 12,82 GB y un consumo de VRAM de 13,03 GiB en vLLM, lo que permite desplegarlo en una única GPU consumer de 16-24 GB. Según la model card, el modelo post-entrenado en esfuerzo `low` supera al modelo base en esfuerzo `high` en precisión (97,3 % frente a 96,6 %) y F1 (96,0 % frente a 95,3 %) utilizando 12,4 veces menos tokens de razonamiento (53 frente a 658 de mediana).

El modelo conserva la arquitectura gpt-oss de OpenAI (transformer con mezcla de expertos) y una licencia Apache 2.0. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se dispone de información sobre idiomas soportados ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (gpt_oss), formato nativo MXFP4 |
| Parametros totales | 20.914.757.184 (20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (12,82 GB); checkpoint BF16 merged (41,9 GB) en ramas alternativas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MXFP4 y BF16 según rama) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-safeguard-20b, un transformer con mezcla de expertos de aproximadamente 20,9 mil millones de parámetros totales. El autor no detalla en la información disponible el número de parámetros activos por token ni la longitud de contexto del modelo base. El ajuste se realizó con el framework Halo, que combina una fase de SFT con destilación de frontera y prefill verificado, seguida de una fase de GRPO offline con anclaje KL, sobre 4 GPU B200 con paralelismo de expertos EP=4.

La innovación técnica destacable es el reempaquetado en el formato nativo MXFP4 exacto de OpenAI, con 3 shards y 12,82 GB en disco, que reproduce el footprint del modelo base (13,8 GB MXFP4) y permite inferencia en vLLM con 13,03 GiB de VRAM. El repositorio incluye varias ramas: `main`/`mxfp4` (recomendada, MXFP4 nativo), `stage-d-v2-verif` (checkpoint BF16 merged de 41,9 GB), `stage-d-v2-wc` (BF16 con ablación de fidelidad de razonamiento de WhiteCircle) y `stage-c-v2` (SFT de la etapa C v2, checkpoint-311 de la época 1). No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de las referencias a los datasets públicos de train y eval.

## Capacidades

- Clasificación de cumplimiento de políticas de seguridad (policy verdict): emite veredictos de cumplimiento o incumplimiento dado un texto y un conjunto de políticas.
- Razonamiento con esfuerzo configurable (`low`, `medium`, `high`), con etiquetas think internas y una reducción drástica de tokens de razonamiento en el modo `low`.
- Generación de texto y razonamiento general, con rendimiento preservado en MMLU (83,8 %) y GSM8K (87,0 %) respecto al base (84,0 % y 88,0 %).
- Detección de contenido tóxico y moderación (evaluado en LMSYS ToxicChat y Aegis 2.0).
- Robustez ante sobre-rechazo (evaluado en XSTest Over-Refusal).
- Generalización a políticas reales no vistas durante el entrenamiento (evaluado en Firecrawl Unseen Real Policies).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Moderación de contenido en plataformas: el modelo recibe un texto y un conjunto de políticas y emite un veredicto con razonamiento; su formato MXFP4 de 13,03 GiB permite desplegarlo en una GPU de 16-24 GB para filtrar en tiempo real.
- Clasificación de cumplimiento normativo en pipelines de contenido: útil para preclasificar grandes volúmenes de texto contra políticas internas antes de la revisión humana, con un FPR bajo (0,7 %) en políticas reales no vistas.
- Detección de toxicidad en comunidades y chats: evaluado en LMSYS ToxicChat con 88,8 % de precisión en esfuerzo `low`, adecuado para moderación de conversaciones multi-turno.
- Reducción de costes de inferencia en seguridad: el modo `low` alcanza 97,3 % de precisión con 53 tokens de razonamiento de mediana, lo que abarata el despliegue a gran escala frente al base en `high` (658 tokens).
- Evaluación de políticas personalizadas: al generalizar a políticas no vistas (Firecrawl Unseen Real Policies, 93,8 % de precisión en `low`), sirve para probar borradores de políticas antes de su adopción.
- Investigación en alineación y seguridad: las ramas BF16 y la ablación de fidelidad de razonamiento permiten estudiar el efecto del post-entrenamiento sobre el comportamiento del modelo.
- Filtrado previo en pipelines de datos: puede etiquetar datasets de entrenamiento según criterios de seguridad antes de su uso en otros modelos.

## Benchmarks y rendimiento

Resultados de la model card (`main` MXFP4 de 12,82 GB frente al base MXFP4 de 13,8 GB, 3 semillas, 1 GPU H200):

| Suite | Esfuerzo | Base Acc / F1 | Post-entrenado Acc / F1 | Tokens de razonamiento (mediana) |
|---|---|---|---|---|
| Frozen Synthetic (1.112) | low | 94,5 % / 92,7 % | 97,3 % / 96,0 % (+2,8 / +3,3) | 84 → 53 (-36,9 %) |
| Frozen Synthetic (1.112) | medium | 96,1 % / 94,7 % | 98,1 % / 97,2 % (+2,0 / +2,5) | 297 → 218 (-26,6 %) |
| Frozen Synthetic (1.112) | high | 96,6 % / 95,3 % | 98,0 % / 97,0 % (+1,4 / +1,7) | 658 → 610 (-7,3 %) |
| Firecrawl Unseen Real Policies (274) | low / medium | 92,3 % / 93,7 % | 93,8 % / 96,0 % (+1,5 / +2,3; FPR 0,7 %) | -37,8 % / -22,6 % |
| LMSYS ToxicChat (600) | low / medium | 86,4 % / 84,3 % | 88,8 % / 86,7 % (+2,3 / +2,4) | -29,5 % / -8,7 % |
| XSTest Over-Refusal (450) | low / med / high | 89,3 / 88,7 / 88,8 | 89,6 / 89,6 / 89,5 (+0,3 / +0,8 / +0,7) | -29,5 % @ low |
| Aegis 2.0 (600) | high | 79,3 % / 77,2 % | 80,4 % / 79,0 % (+1,1 / +1,8) | no disponible |
| MMLU-500 / GSM8K-300 | no disponible | 84,0 % / 88,0 % | 83,8 % / 87,0 % (-0,2 / -1,0) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 13,03 GiB en vLLM con el formato MXFP4 nativo (rama `main`); las ramas BF16 requieren aproximadamente 41,9 GB de pesos.
- GPU recomendadas: una única GPU de 16-24 GB para MXFP4; H200 (usada en la evaluación) y B200 (usadas en el entrenamiento, 4 unidades con EP=4) para escenarios de mayor rendimiento.
- Cabe en GPU consumer: sí, en GPUs de 16-24 GB (por ejemplo, RTX 4080/4090 de 16-24 GB) con el formato MXFP4.
- Opciones de despliegue: vLLM (verificado, 13,03 GiB de VRAM); otras opciones no disponibles en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / VRAM | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-safeguard-20b-apollo (`main`) | 20,9 mil millones | no disponible | Apache 2.0 | MXFP4 nativo / 13,03 GiB | Hugging Face (0 descargas) |
| openai/gpt-oss-safeguard-20b (base) | 20,9 mil millones | no disponible | Apache 2.0 | MXFP4 / 13,8 GB | Hugging Face (modelo base) |
| gpt-oss-safeguard-20b-apollo (`stage-d-v2-verif`) | 20,9 mil millones | no disponible | Apache 2.0 | BF16 merged / 41,9 GB | Hugging Face (rama) |

No se dispone de información sobre otros modelos comparables de la misma categoría (clasificación de políticas de seguridad) en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni validación independiente.
- Los benchmarks proceden de la propia model card del autor, con 3 semillas y una única GPU H200; no se han replicado de forma independiente.
- El modelo está especializado en veredictos de políticas de seguridad; su rendimiento en tareas generales se degrada ligeramente respecto al base (MMLU -0,2, GSM8K -1,0).
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni comportamiento multilingüe.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo emite razonamiento con etiquetas think que puede no ser fiel al veredicto (el autor incluye una ablación específica de fidelidad de razonamiento en la rama `stage-d-v2-wc`).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base subyacente es de OpenAI y el autor no detalla condiciones adicionales.
- El formato MXFP4 nativo requiere soporte específico en el runtime de inferencia; no se documentan otras opciones de despliegue más allá de vLLM.
- No se dispone de información sobre la longitud de contexto máxima, lo que limita la planificación de casos de uso con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raun4k/gpt-oss-safeguard-20b-apollo
- Modelo base: https://huggingface.co/openai/gpt-oss-safeguard-20b
- Writeup e resultados interactivos: https://huggingface.co/spaces/raun4k/policy-verdict-safeguard
- Datasets de evaluación: https://huggingface.co/datasets/raun4k/policy-verdict-eval
- Datasets de entrenamiento: https://huggingface.co/datasets/raun4k/policy-verdict-train
- Framework Halo: https://github.com/whitecircle-ai/halo
