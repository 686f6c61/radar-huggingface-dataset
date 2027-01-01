# StatsGary/modernbert-base-uk-legislation

## Resumen

StatsGary/modernbert-base-uk-legislation es un modelo encoder de tipo ModernBERT-base (149.655.232 parámetros) cuyo preentrenamiento enmascarado (fill-mask) se ha continuado sobre legislación británica procedente de legislation.gov.uk (Acts y statutory instruments). Lo publica StatsGary como parte de la serie tutorial hug-and-tune (notebook 30), con el objetivo de servir como punto de partida para tareas de texto legal: clasificación, recuperación (retrieval) y etiquetado tras un ajuste fino posterior.

El modelo mantiene la arquitectura y el tokenizador de answerdotai/ModernBERT-base y añade 4.000 pasos de entrenamiento adicional con enmascaramiento de tokens (66M de tokens vistos de 16.000 documentos, 61 minutos en una NVIDIA L4). Su relevancia es metodológica: el autor publica una evaluación controlada que muestra que la adaptación de dominio reduce claramente la pérdida de palabra enmascarada en legislación británica (0,918 → 0,654), pero no mejora de forma apreciable el rendimiento en la tarea downstream de clasificación EURLEX, donde queda a la par de ModernBERT-base sin el preentrenamiento extra.

Se distribuye bajo licencia Apache 2.0, solo en inglés, con pesos en safetensors y pipeline fill-mask. No es un modelo generativo ni un asistente legal: es un encoder para representar y clasificar texto jurídico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con RoPE y atención de contexto largo), base |
| Parametros totales | 149.655.232 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (bloques de entrenamiento de 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16 según repo de 0,6 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-base (Warner et al., 2024), un encoder transformer moderno con RoPE y mecanismos de atención eficiente para contexto largo, y continúa su preentrenamiento enmascarado (fill-mask) sobre todos los pesos. El entrenamiento usa enmascaramiento del 30 % de los tokens con reparto 80/10/10, bloques de 512 tokens, batch de 32, AdamW con learning rate 5e-05, warm-up y decaimiento coseno, 4.000 pasos en bf16, lo que supone 66M de tokens vistos procedentes de 16.000 documentos, en 61 minutos sobre una NVIDIA L4. Antes de medir la pérdida en held-out se eliminaron los documentos duplicados (por texto o título) respecto al conjunto de entrenamiento.

Los datos de preentrenamiento provienen del dataset santoshtyss/uk_legislation (información del sector público bajo Open Government Licence v3.0). La evaluación downstream usa LexGLUE / EURLEX (coastalcph/lex_glue, Chalkidis et al., 2022, CC BY 4.0). No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo exclusivamente de representación con cabeza de enmascaramiento.

## Capacidades

- Relleno de huecos (fill-mask) en texto legal británico: sugiere términos plausibles en frases de Acts y statutory instruments (por ejemplo, "regulations", "Parliament", "House", "expressions").
- Representación de texto legal para ajuste fino en clasificación multietiqueta (temas EURLEX), recuperación documental y etiquetado (tagging).
- Comprensión de vocabulario y fórmulas jurídicas del Reino Unido ("Secretary of State", "statutory instrument", "laid before Parliament").
- Solo inglés; no hay capacidades multilingües declaradas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un encoder, no un modelo generativo.
- No dispone de etiquetas think ni de modo de razonamiento explícito.

## Casos de uso

- Clasificación temática de legislación: ajustar el encoder con una cabeza de clasificación multietiqueta sobre EURLEX o un corpus propio de Acts para asignar materias (fiscal, laboral, medioambiental). Es el escenario evaluado en la model card (micro-F1 0,673 en EURLEX test).
- Recuperación semántica en repositorios jurídicos: usar los embeddings del encoder como bi-encoder para búsqueda de disposiciones relevantes en bases de legislation.gov.uk, aprovechando su adaptación al registro lingüístico legal británico.
- Etiquetado y extracción de entidades legales: ajuste fino para marcar referencias a secciones, órganos ("Secretary of State", "Parliament") o tipos de instrumento en documentos normativos.
- Asistencia a la redacción normativa (borrador asistido): completar plantillas de cláusulas estándar con fill-mask para proponer formulaciones ("may by [MASK] make provision"), siempre con revisión humana por el riesgo de texto plausible pero incorrecto.
- Detección de duplicados y similitud entre instrumentos: comparar embeddings de statutory instruments para localizar versiones consolidadas o disposiciones redundantes.
- Docencia e investigación en NLP jurídico: el modelo sirve como ejemplo reproducible de adaptación de dominio con presupuesto de cómputo reducido (61 minutos en L4) para comparar el efecto del preentrenamiento extra frente a encoders generalistas como BERT-base o legal-bert.

## Benchmarks y rendimiento

Evaluación downstream en EURLEX test (5.000 leyes, 100 materias, multietiqueta), ajuste fino con la misma receta sobre 10.000 leyes de entrenamiento de LexGLUE, mejor de 6 épocas por micro-F1 de validación, evaluado una sola vez en test; intervalos de confianza al 95 % por bootstrap sobre leyes.

| Encoder | Micro-F1 | IC 95 % | Macro-F1 |
|---|---|---|---|
| ModernBERT-base (punto de partida) | 0,675 | 0,668 a 0,681 | 0,464 |
| ModernBERT-base + legislación UK (este modelo) | 0,673 | 0,667 a 0,679 | 0,461 |
| legal-bert (base, uncased) | 0,607 | 0,600 a 0,614 | 0,240 |
| BERT-base (uncased) | 0,590 | 0,583 a 0,597 | 0,220 |

Pérdida de palabra enmascarada (menor es mejor, mismo tokenizador):

| Modelo | Legislación UK (held-out) | Legislación UE (EURLEX) |
|---|---|---|
| ModernBERT-base (punto de partida) | 0,918 | 1,157 |
| ModernBERT-base + legislación UK (este modelo) | 0,654 | 1,160 |

Lectura de los resultados: frente a ModernBERT-base sin el preentrenamiento extra la diferencia no es clara (-0,001; IC 95 % -0,005 a +0,002); frente a legal-bert la mejora es de +0,066 micro-F1 (IC 95 % +0,061 a +0,071), atribuible a ModernBERT en sí y no a la adaptación de dominio. La receta de evaluación es corta (10.000 de 55.000 leyes, 6 épocas) y solo es comparable dentro de esta tabla, no con los resultados publicados de LexGLUE.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,6–1,2 GB en fp32/bf16 para los 149,7M de parámetros, más los activaciones según la longitud de secuencia (en bloques de 512 tokens el consumo es moderado). No se publican cifras exactas de VRAM.
- GPU recomendadas: el propio autor entrenó en NVIDIA L4 (61 minutos para 4.000 pasos); cualquier GPU con al menos ~4 GB de VRAM es suficiente para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o GPUs integradas con soporte CUDA/ROCm; también en CPU para lotes pequeños.
- Opciones de despliegue: transformers (pipeline "fill-mask"), Hugging Face Inference Endpoints (el repo está marcado como endpoints_compatible), servidores de embeddings tipo TEI o vLLM no aplica (no es generativo); exportación a ONNX o a cuantización int8 no está documentada en la información disponible.
- Latencia y throughput: no disponibles; el único dato de cómputo es el tiempo de entrenamiento (61 minutos en L4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Micro-F1 EURLEX (misma receta) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StatsGary/modernbert-base-uk-legislation | 149,7M | no disponible | 0,673 | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | ~149M (base) | no disponible en la información | 0,675 | Apache 2.0 | Hugging Face |
| legal-bert (base, uncased) | no disponible en la información | 512 tokens (estándar BERT) | 0,607 | no disponible en la información | Hugging Face |
| BERT-base (uncased) | 110M (estándar) | 512 tokens | 0,590 | Apache 2.0 (repo original) | Hugging Face |

No se dispone de datos de otros encoders jurídicos (por ejemplo, LegalBERT de dominio europeo o modelos específicos de contratos) en la información proporcionada.

## Limitaciones y advertencias

- Modelo didáctico ("teaching model"): el propio autor advierte de que rellenar texto legal no constituye asesoramiento jurídico y puede generar formulaciones plausibles pero incorrectas.
- La adaptación de dominio no mejora de forma medible la clasificación EURLEX (diferencia de -0,001 micro-F1 frente a ModernBERT-base) y la pérdida en legislación de la UE no baja (1,157 → 1,160): el beneficio se limita al registro de legislación británica.
- Solo inglés y solo legislación del Reino Unido; el rendimiento en otros sistemas jurídicos o idiomas no está evaluado.
- Riesgo de alucinación en fill-mask: sugerencias gramaticalmente correctas pero jurídicamente erróneas si se usan sin revisión humana.
- No es un modelo generativo: no puede responder preguntas ni producir texto libre; requiere ajuste fino o un pipeline de clasificación/recuperación.
- Licencia Apache 2.0 para el modelo; los datos de entrenamiento están sujetos a Open Government Licence v3.0 (santoshtyss/uk_legislation) y CC BY 4.0 (LexGLUE), por lo que conviene revisar obligaciones de atribución si se redistribuyen derivados.
- Evaluación con receta reducida (10.000 leyes, 6 épocas): los números no son comparables con los resultados publicados de LexGLUE.
- 0 descargas y 0 likes en el Hub en la fecha de creación: no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/modernbert-base-uk-legislation
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Serie tutorial hug-and-tune (notebook 30): https://github.com/StatsGary/hug-and-tune
- Dataset de legislación británica: https://huggingface.co/datasets/santoshtyss/uk_legislation
- Dataset LexGLUE / EURLEX: https://huggingface.co/datasets/coastalcph/lex_glue
- Paper de ModernBERT (Warner et al., 2024): no disponible como enlace en la información proporcionada
- Paper de LexGLUE (Chalkidis et al., 2022): no disponible como enlace en la información proporcionada
