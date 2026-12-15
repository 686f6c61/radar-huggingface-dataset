# The-Overfitter/jais-3-7b-dz-sft-cpt-merge-body-a035

## Resumen

`jais-3-7b-dz-sft-cpt-merge-body-a035` es un modelo de lenguaje derivado de Jais-3-7B (desarrollado por Inception42) mediante una fusión en el espacio de pesos: θ = main + α · (CPT − Cooldown), con α = 0,35 y alcance "body". El objetivo es incorporar capacidades de árabe argelino (darija) procedentes de un checkpoint de preentrenamiento continuado (CPT) sobre el checkpoint `main` ya ajustado con SFT, preservando el comportamiento conversacional, de razonamiento y de llamada a herramientas de Jais-3.

Lo publica el usuario The-Overfitter como trabajo de investigación. El modelo tiene 8.999.178.240 parámetros (aproximadamente 9.000 millones), se distribuye en formato safetensors con código personalizado (`trust_remote_code`) y declara soporte para árabe, francés e inglés, además de darija argelina. Su relevancia es acotada: se trata de un experimento de fusión de pesos con evidencia de evaluación limitada (solo pérdida de validación en conjuntos pequeños y una comprobación heurística de generación), no de un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Jais-3, `k2_horizon` según etiquetas del Hub) |
| Parámetros totales | 8.999.178.240 (~9B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en bf16; el autor no documenta cuantizaciones) |
| Idiomas soportados | Árabe (ar), francés (fr), inglés (en); darija argelina declarada en etiquetas |
| Licencia | other (uso solo para investigación; el autor indica tratar como no comercial) |
| Formato de pesos | safetensors (librería transformers, `custom_code`) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una fusión en el espacio de pesos entre tres checkpoints de la familia Jais-3-7B. El checkpoint `main` (SFT de `inception42/Jais-3-7B`) aporta el comportamiento de chat, razonamiento y llamada a herramientas; el checkpoint CPT de darija argelina (`The-Overfitter/jais-3-7b-dz-cpt`) y su checkpoint de partida Cooldown se combinan como delta: θ = main + 0,35 · (CPT − Cooldown). El alcance "body" deja los embeddings y `lm_head` exactamente como en `main`, y fusiona el resto de tensores. El delta se redondeó a bf16 antes de escalarlo y el resultado también se redondeó a bf16.

La arquitectura subyacente es la de Jais-3-7B, un transformer decoder-only con código personalizado (`k2_horizon` en las etiquetas del Hub). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable es la propia metodología de fusión: aplicar un delta de preentrenamiento continuado con un coeficiente α calibrado empíricamente (α = 0,35), ya que el autor observa que α ≥ 0,7 empieza a producir salidas basura y α = 1 rompe la llamada a herramientas.

## Capacidades

- Generación de texto conversacional en árabe (incluida darija argelina), francés e inglés.
- Razonamiento y modo de esfuerzo de razonamiento (`reasoning_effort`), según la recomendación de Jais-3.
- Llamada a herramientas (tool calling): el autor reporta decisiones de tool call iguales o ligeramente mejores que `main` en su comprobación heurística de 34 prompts.
- Comprensión y generación en árabe estándar moderno (MSA), darija y Arabizi (según la comprobación de generación).
- Comportamiento de seguridad conservado: el autor indica que se mantienen los consejos de atención urgente en su prueba.
- No se documentan capacidades de visión, audio ni agentes multi-paso más allá de lo heredado de Jais-3.

## Casos de uso

- Investigación sobre fusión de pesos: el modelo sirve como caso reproducible de merge θ = main + α · (CPT − Cooldown) para estudiar cómo transferir un dominio lingüístico (darija) sin degradar el comportamiento de chat del modelo base.
- Experimentación con árabe argelino en NLP: evaluación de pérdida de validación y generación en darija, Arabizi y MSA para comparar contra `main` en conjuntos pequeños de dominio.
- Prototipado de asistentes conversacionales en darija: con la plantilla de chat de Jais-3, temperatura 0,2, top_p 0,95 y top_k 20, se puede probar la calidad de respuestas en un contexto de investigación, siempre con revisión humana.
- Estudio de degradación por α: el modelo permite analizar el compromiso entre adaptación al dialecto y preservación de inglés y tool calling, dado que el autor documenta el fallo a partir de α ≥ 0,7.
- Evaluación de seguridad en dominios sensibles: la comprobación de 34 prompts incluye salud y seguridad, útil para diseñar baterías de test de salvaguardas en modelos derivados.
- Base para futuros ajustes: al conservar embeddings y `lm_head` de `main`, puede servir de punto de partida para SFT adicional en darija si se verifica la licencia del modelo base.

## Benchmarks y rendimiento

El autor solo publica pérdida de validación en texto crudo frente a `main` (nats/token, negativo = mejor) en conjuntos pequeños en distribución:

| Conjunto | Diferencia de pérdida vs. main (nats/token) |
|---|---|
| Darija | -1,40 / -0,52 |
| Med_ar | -0,75 |
| Inglés | -0,006 |
| Francés | -0,096 |
| MSA | -0,68 |

Además, se reporta una comprobación de generación con 34 prompts (darija, Arabizi, francés, inglés, MSA, seguridad y tool calling) con heurísticas: sin salidas basura, decisiones de tool call iguales o ligeramente mejores que `main` y consejos de atención urgente mantenidos. El propio autor indica que no se han hecho benchmarks MCQ, generaciones con `reasoning_effort` "high" ni evaluación humana o por juez de la calidad de las respuestas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~18 GB en bf16 para los ~9B parámetros (el repo pesa 18,0 GB), más overhead de activaciones y KV cache; no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para bf16 con contexto largo; en consumer, una RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen ajustado, y GPUs de 16 GB requerirían cuantización no documentada.
- Cabe en GPU consumer: sí, en RTX 4090/3090 (24 GB) en bf16 con contexto moderado; en 16 GB no sin cuantizar.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map="auto"` (único método documentado); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jais-3-7b-dz-sft-cpt-merge-body-a035 | ~9B | No disponible | ar, fr, en, darija | other (no comercial, investigación) | Hugging Face, safetensors |
| inception42/Jais-3-7B (base) | ~9B | No disponible | ar, fr, en | other (licencia Jais-3) | Hugging Face |
| The-Overfitter/jais-3-7b-dz-cpt | No disponible | No disponible | ar, darija | No disponible | Hugging Face |

La comparación con otros modelos de la misma categoría (por ejemplo, otros 7B-9B multilingües centrados en árabe) no está disponible en la información proporcionada. Frente a su modelo base, la diferencia medible es la mejora de pérdida en darija y MSA a costa de un impacto mínimo en inglés y francés.

## Limitaciones y advertencias

- Evidencia de evaluación muy limitada: solo pérdida de validación en conjuntos pequeños y una comprobación heurística de 34 prompts; sin benchmarks MCQ ni evaluación humana o por juez.
- Riesgo de alucinación: no evaluado; el autor advierte que las salidas pueden ser incorrectas y que el modelo no es un dispositivo médico.
- Licencia sin verificar: el autor no ha comprobado la licencia de Jais-3 para modelos derivados y parte de los datos de entrenamiento son CC-BY-NC; debe tratarse como no comercial.
- Sensibilidad a α: valores de α ≥ 0,7 degradan inglés y tool calling, y α = 1 rompe las llamadas a herramientas; no extrapolar fuera del rango probado.
- Longitud de contexto no documentada, lo que impide planificar cargas con ventanas largas.
- Plantilla de chat: debe usarse la de Jais-3 con un system prompt propio, ya que la plantilla por defecto afirma ser Jais 3.
- Sin cuantizaciones oficiales ni soporte documentado en motores de inferencia de alto rendimiento (vLLM, TGI, llama.cpp).
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/The-Overfitter/jais-3-7b-dz-sft-cpt-merge-body-a035
- Modelo base: https://huggingface.co/inception42/Jais-3-7B
- Checkpoint CPT de darija: https://huggingface.co/The-Overfitter/jais-3-7b-dz-cpt
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
