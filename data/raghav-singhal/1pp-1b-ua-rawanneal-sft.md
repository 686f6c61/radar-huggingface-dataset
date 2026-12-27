# Raghav-Singhal/1pp-1b-ua-rawanneal-sft

## Resumen

El modelo `1pp-1b-ua-rawanneal-sft` es un modelo de lenguaje de 0,98 mil millones de parámetros desarrollado por Raghav-Singhal (artefacto de investigación del proyecto 1PP, EPFL DLAB). Forma parte de un estudio factorial 3×3 que compara tres tamaños (0,5B, 1B y 1,7B) y tres condiciones de preentrenamiento sobre los mismos 47,8 millones de documentos: documentos originales, conversaciones reescritas con pérdida solo en turnos de asistente, y conversaciones reescritas con pérdida en turnos de usuario y asistente.

Esta variante concreta ("rawanneal") evalúa un escenario de *recocido* (cooldown): parte del modelo de producción `1pp-1b-raw-base` en el paso 28.600 y aplica los últimos 3.177 pasos de decaimiento lineal de la tasa de aprendizaje sobre conversaciones 1PP en lugar de documentos, seguido de un ajuste fino supervisado (SFT). El objetivo es medir cuánto del efecto 1PP se recupera con un recocido que solo usa conversaciones.

Es relevante en investigación de preentrenamiento y alineación porque aísla el efecto de datos conversacionales en la fase final del preentrenamiento manteniendo idénticas la arquitectura, la secuencia de lotes y el optimizador. No está pensado como asistente de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder tipo Llama (24 capas, hidden 1.536, FFN 6.144 SwiGLU, 12 cabezas de atención, 4 cabezas KV, head dim 128, RMSNorm, RoPE base 10.000, embeddings no atados, sin sesgos, sin QK-norm) |
| Parametros totales | 981.545.472 (≈0,98B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible en la información proporcionada (solo se distribuyen pesos safetensors en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; repo de 2,0 GB) |

Tokenizer: vocabulario SmolLM2 (49.152 tokens) más `<|pad|>`; `<|endoftext|>` actúa como token de fin de documento.

## Arquitectura y entrenamiento

La arquitectura es un decoder Llama-style de 24 capas con atención multi-cabeza con 12 cabezas de consulta y 4 de clave/valor, normalización RMSNorm, activación SwiGLU en FFN de dimensión 6.144 y RoPE con base 10.000. No usa embeddings atados ni sesgos. La longitud de secuencia es 4.096 tokens.

El preentrenamiento cubre una pasada sobre 47,8 millones de documentos DCLM-edu (66,2B tokens como documentos; 63,0B tokens como conversaciones). Durante los primeros 28.600 pasos se entrenó sobre documentos originales con pérdida en todos los tokens y en `<|endoftext|>`; los últimos 3.177 pasos (recocido o cooldown) se entrenaron sobre conversaciones 1PP reescritas de esos mismos documentos, con pérdida en turnos de usuario y asistente (sin pérdida en `<|endoftext|>`). Se usó enmascaramiento de atención entre documentos, *best-fit packing* con asignación de documentos alineada por paso, batch global de 512 × 4.096 tokens y 31.777 pasos totales.

Optimizador: Muon (escalado por forma, LR de matriz 0,005) con Adam para embeddings y normalización, warmup de 2.000 pasos, fase constante y decaimiento lineal en el último 10 % hasta 1/100, weight decay 0,1, precisión bf16. Pérdida de validación final (por token, 2.433 documentos retenidos): 1,569 en texto de asistente, 1,459 en texto de usuario, 3,023 en texto de documento.

El SFT supone una época sobre una mezcla de 400.000 conversaciones: `jkminder/model-raising-pb-100k-3c-mt-sft` (98,5k multiturno con referencia constitucional), `dlab-spp/sp-sft-normal-300k` sin duplicados del primero (271,6k) y una muestra de 30k de `dlab-spp/sp-sft-safety-180k`. Se aplicó el mismo stack (Megatron, Muon, ChatML sin turno de sistema, pérdida solo en turnos de asistente), LR de matriz 0,002, batch global 128 × 4.096 con decaimiento lineal a 1/10 tras warmup del 3 %. Pérdida SFT retenida: 1,931 (tokens de asistente, 1.998 conversaciones). Los pesos HF se verificaron contra el checkpoint Megatron con la misma pérdida de validación (1,9306 frente a 1,9306).

## Capacidades

- Generación de texto en inglés con ventana de 4.096 tokens.
- Conversación multiturno en formato ChatML sin turno de sistema.
- Modelo ajustado con SFT sobre mezcla de conversaciones multiturno, con trazas constitucionales y seguridad.
- Etiquetas think: no se menciona su uso en la model card.
- Tool calling / function calling: no disponible; no se documenta entrenamiento específico.
- Agentes y razonamiento multi-paso: no disponible; el autor indica explícitamente que no es un asistente de propósito general.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües: limitadas al inglés.

## Casos de uso

- Estudio de ablación sobre datos conversacionales en preentrenamiento: comparar el efecto de aplicar recocido con conversaciones frente a documentos (`1pp-1b-raw-base`), conversaciones con pérdida solo en asistente (`1pp-1b-ua-sft`) y la condición completa (`1pp-1b-ua-sft` con pérdida en usuario y asistente). El modelo está pensado para comprobar cuánto del efecto 1PP se recupera con este recocido.
- Investigación sobre asignación de pérdida entre turnos de usuario y asistente: sirve como punto de comparación en la matriz 3×3 del proyecto, con parámetros y secuencia de lotes idénticos al resto de condiciones.
- Experimentos reproducibles de SFT con datos constitucionales y de seguridad: la mezcla de 400k conversaciones (con la versión "constitution-cited") permite estudiar cómo se trasladan esas señales a un modelo de ~1B.
- Prototipado académico de bajo coste: con 0,98B parámetros y safetensors en bf16, cabe en una GPU de consumo para inferencia de pruebas en investigación, lo que facilita reproducir validaciones (2.433 documentos retenidos) sin infraestructura grande.
- Análisis de pérdida de validación por tipo de texto: el modelo reporta pérdidas separadas para texto de asistente, usuario y documento, útil para diagnosticar desbalances de distribución tras el recocido.
- Inferencia como modelo de referencia en evaluaciones comparativas del proyecto 1PP: sirve para contrastar la condición rawanneal frente a la condición full (`1pp-1b-ua-sft`) y frente a la condition raw (`1pp-1b-raw-sft`) en pipelines internos de evaluación con vLLM o TGI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Solo constan métricas de pérdida de validación:

| Conjunto | Pérdida (por token) |
|---|---|
| Validación final de preentrenamiento, texto de asistente | 1,569 |
| Validación final de preentrenamiento, texto de usuario | 1,459 |
| Validación final de preentrenamiento, texto de documento | 3,023 |
| SFT retenido (tokens de asistente, 1.998 conversaciones) | 1,931 |
| Verificación HF vs. Megatron (sft_val segmentos [3, 4]) | 1,9306 en ambos (diferencia abs. 0,0000) |

## Requisitos de hardware

- Pesos en bf16 de ≈0,98B parámetros: ≈2 GB, que coinciden con el tamaño del repo (2,0 GB); VRAM adicional para caché KV con 4 cabezas KV, head dim 128 y contexto 4.096 (muy baja) y para activaciones: estimación razonable por debajo de 4 GB en inferencia.
- Cabe en GPU de consumo: tarjetas con 8-12 GB (RTX 3060/4070, RTX 4060 Ti) son suficientes en bf16; cuantizaciones int8/4 bits podrían bajarlo aún más, aunque no se documentan versiones cuantizadas.
- GPU recomendadas para servir a mayor throughput: L4, A10G, A100 o H100 si se buscan lotes grandes; para este tamaño las GPUs de consumo son válidas.
- Despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; otros servidores como vLLM o llama.cpp no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Condición de preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `1pp-1b-ua-rawanneal-sft` (este) | 0,98B | 4.096 | Recocido con conversaciones 1PP (pérdida usuario+asistente) + SFT | Apache 2.0 | Hugging Face |
| `1pp-1b-raw-base` | ≈0,98B | 4.096 | Documentos originales, hasta paso 28.600 | no disponible en la información | Hugging Face |
| `1pp-1b-raw-sft` | ≈0,98B | 4.096 | Documentos originales + SFT | no disponible en la información | Hugging Face |
| `1pp-1b-ua-sft` | ≈0,98B | 4.096 | Conversaciones 1PP con pérdida usuario+asistente en todo el preentrenamiento + SFT | no disponible en la información | Hugging Face |

Las alternativas comparables directas son las otras condiciones del propio estudio 1PP; no se dispone de comparativos frente a modelos externos del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- No es un asistente de propósito general: el autor lo describe como artefacto de investigación del proyecto 1PP (EPFL DLAB).
- Idioma únicamente inglés; no hay evaluación de capacidades en otros idiomas.
- Ventana de contexto corta (4.096 tokens), lo que restringe tareas con documentos largos.
- No entrenado con turno de sistema: el template oficial es ChatML sin system; usar un turno de sistema no forma parte del formato visto en entrenamiento.
- Riesgo de alucinación no cuantificado: no hay benchmarks de veracidad ni evaluaciones de seguridad publicadas.
- Sesgos: no disponibles; los datos de preentrenamiento son DCLM-edu y la mezcla SFT incluye conjuntos con trazas constitucionales y de seguridad, pero no se reportan evaluaciones de sesgo.
- Licencia Apache 2.0: permite uso comercial según la licencia declarada, pero el modelo es un experimento de investigación y no se ofrece ninguna garantía de calidad en producción.
- No se documentan versiones cuantizadas ni resultados de despliegue en servidores concretos más allá de las etiquetas de la librería y de TGI.
- Las métricas publicadas son pérdidas de validación, no rendimiento en tareas: no hay evidencia de calidad funcional en aplicaciones prácticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-1b-ua-rawanneal-sft
- Modelo raw base: https://huggingface.co/Raghav-Singhal/1pp-1b-raw-base
- Modelo raw SFT: https://huggingface.co/Raghav-Singhal/1pp-1b-raw-sft
- Modelo 1PP completo (ua-sft): https://huggingface.co/Raghav-Singhal/1pp-1b-ua-sft
- Colección 1PP: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Logs de entrenamiento (wandb, preentrenamiento): https://wandb.ai/raghav_singhal/1pp-training
- Logs de entrenamiento (wandb, SFT): https://wandb.ai/raghav_singhal/1pp-sft
