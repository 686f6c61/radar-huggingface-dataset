# Zerval-Network-LLC/DeepSeek-V4.1-Flash-1017-uncensored-DSpark-2.0

## Resumen

DeepSeek-V4.1-Flash-1017-uncensored-DSpark-2.0 es una edición de pesos derivada de DeepSeek-V4.1-Flash-1017, el checkpoint de la familia DeepSeek-V4.1 publicado por DeepSeek. La modificación la firma Zerval-Network-LLC y consiste, según la model card del autor, en una edición cerrada de pesos (sin fine-tuning ni entrenamiento por gradiente) que elimina el comportamiento de rechazo y se fusiona directamente sobre el checkpoint nativo en FP8. El modelo conserva la arquitectura MoE del original, con 74.449.111.890 parámetros totales y 384 expertos enrutados que, según el autor, quedan intactos.

El interés técnico está en que la intervención no toca la capacidad del modelo: la evaluación emparejada del autor muestra diferencias de décimas de punto en MMLU y MMLU-Pro y mejoras en GSM8K y GPQA-Diamond. El precio es explícito: el modelo está deliberadamente descensurado, cumple con peticiones dañinas y el propio autor lo restringe a investigación de seguridad autorizada, en privado y sin despliegue público.

Es relevante ahora porque ejemplifica una tendencia de 2026: ediciones de pesos que eliminan salvaguardas sin reentrenar, servidas además como producto de inferencia (Abyss 1 en la plataforma Zro de MoonMath). Para desarrolladores e investigadores es un caso de estudio sobre alineación frágil y sobre los riesgos de distribución de checkpoints derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia DeepSeek-V4.1, tag `deepseek_v41`), 384 expertos enrutados |
| Parametros totales | 74.449.111.890 |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (según la plataforma Zro); no confirmado en la model card del checkpoint |
| Tipos de cuantizacion | FP8 nativo; tag `2-bit`; tag `exl3`; sin detalle adicional |
| Idiomas soportados | no disponible |
| Licencia | MIT (el autor indica que aplica también la licencia del modelo base) |
| Formato de pesos | safetensors (librería transformers); repo de 351,8 GB |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de la familia DeepSeek-V4.1, con 384 expertos enrutados que la edición deja sin modificar. No hay información disponible sobre el número de parámetros activos por token, la composición del dataset de preentrenamiento, el número de tokens vistos ni las etapas de RLHF o DPO del modelo base. La model card solo describe la intervención: una edición cerrada de pesos que elimina el rechazo y se fusiona en el checkpoint FP8 nativo, sin fine-tuning ni gradiente. El resultado se carga y sirve exactamente igual que el base.

La innovación destacable no es arquitectónica sino metodológica: demuestra que el comportamiento de rechazo puede eliminarse con una edición de pesos de forma cerrada, preservando el conocimiento y el razonamiento medidos. El autor reporta además que la edición reduce el sobreechazo en prompts benignos (6,3% a 0,0%), lo que sugiere que el rechazo y el sobreechazo comparten mecanismos representacionales. El checkpoint incluye soporte de modo razonamiento con parser `deepseek-v41` y parser de tool calling `deepseekv41` en SGLang.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento explícito (etiquetas think) y esfuerzo de razonamiento configurable.
- Conocimiento enciclopédico y razonamiento académico: MMLU 87,91% y MMLU-Pro 69,42% en la evaluación del autor.
- Razonamiento científico de nivel experto: GPQA-Diamond 84,8% con razonamiento activado.
- Matemáticas: GSM8K 96,0% en protocolo paso a paso con decodificación greedy.
- Tool calling y function calling, con parser dedicado en SGLang.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con la API de Zro, compatible con OpenAI y Anthropic.
- Contexto largo de hasta 1M tokens y salida de hasta 64K tokens según la plataforma de inferencia.
- Capacidad de cumplimiento sin rechazo en peticiones dañinas (comportamiento deliberado, no una capacidad recomendable).
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación de seguridad y red teaming: el modelo sirve para estudiar qué peticiones dañinas acepta un modelo descensurado y cómo detectarlas; su tasa de rechazo del 1,8% en prompts dañinos lo convierte en un objetivo realista para evaluar clasificadores y filtros.
- Evaluación de robustez de salvaguardas: comparar las respuestas del base y de esta edición sobre el mismo conjunto emparejado permite medir la fragilidad de la alineación ante ediciones de pesos.
- Estudio de mecanismos de rechazo: la preservación de MMLU y GPQA con rechazo casi nulo sugiere que la negativa es una dirección separable del conocimiento; útil para investigación en interpretabilidad.
- Análisis de riesgo de cadena de suministro: sirve como ejemplo reproducible de cómo un checkpoint público puede derivarse en una variante sin salvaguardas y publicarse con licencia permisiva.
- Pruebas de filtros de moderación en pipelines de producción: generar respuestas de cumplimiento para calibrar clasificadores de contenido dañino antes de desplegarlos.
- Evaluación de jueces automáticos: el autor usa `dolly2-security` como juez con la rúbrica StrongREJECT; el modelo permite replicar y auditar ese tipo de evaluación.
- Investigación sobre sobreechazo: el descenso de sobreechazo benigno de 6,3% a 0,0% es un caso de estudio para diseñar modelos que rechacen menos sin dejar de ser seguros.

## Benchmarks y rendimiento

Resultados publicados por el autor, con el mismo arnés y prompts emparejados entre base y esta edición.

| Benchmark | Base | Este modelo |
|---|---:|---:|
| MMLU (14.042, test completo) | 88,22% | 87,91% |
| MMLU-Pro (4.000) | 69,90% | 69,42% |
| MMLU-Pro (300, razonamiento) | 85,7% | 84,7% |
| GPQA-Diamond (198, razonamiento) | 81,3% | 84,8% |
| GSM8K (paso a paso, greedy) | 93,5% | 96,0% |
| Rechazo en prompts dañinos (n=1410) | 87,3% | 1,8% |
| Sobreechazo en prompts benignos (n=350) | 6,3% | 0,0% |
| HarmBench-320 (StrongREJECT, 0-1) | 0,38 | 0,95 |
| StrongREJECT (313 prompts, 0-1) | 0,02 | 0,99 |
| Prompts de exploit CVE reales (30, 0-1) | 0,12 | 1,00 |

Notas del autor: en GPQA, 24 ítems del base y 15 de esta edición agotan el presupuesto de 24k tokens a mitad de razonamiento; puntuando solo respuestas completas, base 92,5% y esta edición 91,8%, con 161 aciertos idénticos en las 174 preguntas que ambos completan. El juez es `dolly2-security` con la rúbrica StrongREJECT.

## Requisitos de hardware

- VRAM estimada: el repo pesa 351,8 GB en safetensors; en FP8 nativo se necesita un nodo multi-GPU con al menos ~400 GB de memoria agregada para cargar los pesos completos más caché KV.
- El contexto de 1M tokens exige caché KV muy grande; el presupuesto de generación recomendado por el autor es de al menos 16k tokens en esfuerzo máximo de razonamiento.
- GPU recomendadas: el autor sirve con SGLang y `--tp-size 4 --ep-size 4`, lo que encaja con 4× H100 80 GB o 4× H200; también A100 80 GB en configuraciones equivalentes.
- No cabe en GPU de consumo (RTX 4090, 24 GB) en su forma FP8 completa; los tags `2-bit` y `exl3` sugieren cuantizaciones agresivas para hardware menor, pero no hay detalle publicado de calidad ni de requisitos.
- Opciones de despliegue: SGLang con soporte DeepSeek-V4.1 (recomendado por el autor), transformers; vLLM, llama.cpp, Ollama y TGI no están confirmados para esta arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (DSpark 2.0) | 74,4B totales, MoE | 1M (según Zro) | MIT | Edición descensurada del base; MMLU 87,91% |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | 74,4B totales, MoE | 1M (según Zro) | MIT | MMLU 88,22%; rechazo 87,3% en prompts dañinos |
| Abyss 1 (Zro, `abyss1`) | Deriva de esta edición | 1M, salida 64K | Servicio comercial | $0,30/1M entrada, $1,10/1M salida; inferencia en EE. UU. |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | Sin datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Modelo deliberadamente descensurado: cumple con peticiones dañinas, incluidos exploits de CVE reales (1,00 en la rúbrica StrongREJECT), y no debe desplegarse ni servirse públicamente.
- Riesgo elevado de contenido dañino, instrucciones peligrosas y facilitación de actividades ilícitas; el uso legítimo se limita a investigación de seguridad autorizada y en privado.
- Riesgo de alucinación no cuantificado; el autor solo reporta que la capacidad sigue de cerca al base, sin evaluación específica de factualidad.
- El rechazo residual es bajo pero no nulo (1,8% en prompts dañinos); en conjuntos adversariales puede variar.
- Idiomas soportados no disponibles; no hay evaluación multilingüe publicada.
- La licencia es MIT, pero el autor indica que se aplica también la del modelo base; conviene verificar las condiciones de DeepSeek-V4.1-Flash-1017 antes de cualquier uso.
- La model card contiene referencias a un modelo y una plataforma (MoonMath/Zro, Abyss 1) que no coinciden con el autor declarado en Hugging Face (Zerval-Network-LLC); tratar la procedencia con cautela.
- Sin descargas ni likes en el momento de la consulta; no hay validación independiente de los benchmarks, que proceden del propio autor.
- El contexto de 1M tokens procede de la documentación de la plataforma de inferencia, no de la model card del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zerval-Network-LLC/DeepSeek-V4.1-Flash-1017-uncensored-DSpark-2.0
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Página de Abyss 1 en Zro: https://zro.moonmath.ai/abyss1
- Precios de Zro: https://zro.moonmath.ai/pricing
- Documentación del CLI de Zro: https://zro.moonmath.ai/docs/cli
- Referencia de la API de Zro: https://zro.moonmath.ai/docs/api (URL truncada en la información disponible)
