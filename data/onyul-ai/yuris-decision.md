# onyul-ai/YURIS-Decision

## Resumen

YURIS-Decision es un modelo de decisión estructurada desarrollado por ONYULTEA en colaboración con la Universidad de Hallym, publicado el 21 de diciembre de 2026 bajo licencia Apache-2.0. No es un modelo generativo de texto: dado un estado (texto libre o registro JSON) y una pregunta, devuelve una distribución de probabilidad sobre las opciones posibles en un único forward pass, sin generar tokens. Soporta tres tipos de pregunta: `choice` (entre 2 y 10 opciones), `noul` (sí/no) y `score` (escala ordenada de 2 a 10 niveles).

Técnicamente es un adaptador LoRA de unos 61 millones de parámetros (rango 8, 123 MB) montado sobre el modelo base `chinhnc/Quyet-1.0-Large`, un Gemma-4-31B-it con LoRA fusionado por sus autores, cargado en cuantización 4-bit NF4. Se distribuyen dos adaptadores: uno por defecto (unificado) y un especialista para coreano. Los adaptadores se entrenaron solo con datos en coreano; en inglés su función es preservar la capacidad del modelo base. El modelo está pensado para aplicaciones de "system one": decisiones rápidas y calibradas que se umbralizan directamente, sin parsear texto.

Su relevancia actual radica en que ofrece una alternativa a los LLM generativos para tareas de clasificación y decisión zero-shot con probabilidades calibradas, con un consumo de VRAM de 15-17 GB en una única GPU de 24 GB y un rendimiento declarado de 0,7955 de accuracy en Typed Decisions (inglés, zero-shot) y 75,61 en el Korean Jev Decision Index v0.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8) sobre Gemma-4-31B-it con LoRA fusionado (modelo base `chinhnc/Quyet-1.0-Large`), cargado en 4-bit NF4 |
| Parametros totales | Modelo base de 31B; adaptadores LoRA de ~61 M parámetros cada uno (123 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.000 tokens por prompt; los estados más largos se recortan (las listas conservan la cola, el resto la cabeza) |
| Tipos de cuantizacion | Base cargado en 4-bit NF4; adaptadores en precisión completa (123 MB) |
| Idiomas soportados | Coreano e inglés. Los prompts con hangul se enrutan al adaptador especialista coreano; el resto al adaptador por defecto |
| Licencia | Apache-2.0 (adaptadores y código); el modelo base mantiene su propia licencia y aviso |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo se construye como un adaptador LoRA de rango 8 (~61 M de parámetros) sobre el modelo base `chinhnc/Quyet-1.0-Large`, que a su vez es Gemma-4-31B-it con el LoRA fusionado de sus autores. La inferencia carga el base en cuantización 4-bit NF4 y monta el adaptador correspondiente según el idioma detectado en el prompt (hangul → especialista coreano; cualquier otro → adaptador por defecto). La salida es una probabilidad por opción obtenida en un único forward pass, sin decodificación autoregresiva.

Los adaptadores se entrenaron exclusivamente con datos en coreano, con el objetivo de añadir capacidad en ese idioma sin degradar el rendimiento del base en inglés. Los conjuntos de datos citados son `LocalLLaMA/typed-decisions` y `bzantium/korean-jev-decision-index`. No se ha publicado el código de entrenamiento, los conjuntos de decisión coreanos internos ni la receta de la combinación multi-modelo anterior (YURIS-ZS). Tampoco se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Decisión estructurada zero-shot con tres tipos de pregunta: `choice` (2-10 opciones), `noul` (sí/no) y `score` (escala ordenada de 2-10 niveles).
- Salida de probabilidades calibradas por opción, umbralizables directamente sin parseo de texto.
- Procesamiento de estados en texto libre o en registros JSON estructurados.
- Enrutado automático por idioma: prompts con hangul al adaptador especialista coreano, resto al adaptador por defecto.
- Bilingüe coreano-inglés.
- Sin generación de texto: una sola pasada por pregunta, lo que reduce latencia y elimina el riesgo de alucinación textual.
- No se mencionan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderación de contenido: dado un texto y una pregunta de tipo `score` con niveles de gravedad, el modelo devuelve una probabilidad por nivel que se umbraliza para decidir si se bloquea, se revisa o se publica. La ausencia de generación de texto elimina el coste de decodificación y facilita la integración en pipelines de alta throughput.
- Enrutado de tickets de soporte: con un registro JSON del ticket y una pregunta `choice` entre categorías (facturación, técnico, cuenta, etc.), las probabilidades permiten asignar automáticamente o derivar a revisión humana cuando la confianza es baja.
- Evaluación de riesgo en onboarding financiero: a partir de un estado estructurado con datos del solicitante y una pregunta `noul` o `score`, el modelo produce una probabilidad calibrada que alimenta reglas de decisión o un scoring secundario.
- Clasificación de documentos en flujos de back office: con hasta 8.000 tokens de contexto por prompt, se pueden evaluar contratos o expedientes y decidir entre opciones predefinidas (aprobado, pendiente, rechazado) sin generar texto.
- Control de calidad en producción de contenidos en coreano: el adaptador especialista permite evaluar si una pieza cumple criterios definidos mediante preguntas `noul`, aprovechando el entrenamiento específico en ese idioma.
- Sistemas de recomendación con opciones discretas: para un estado de usuario y una lista de 2-10 candidatos, el modelo devuelve la probabilidad de cada opción, útil en ranking de baja latencia.
- Ensemble con un segundo modelo: la model card documenta un ensemble de dos modelos con 0,8070 de accuracy en Typed Decisions, lo que sugiere su uso como componente en combinaciones para mejorar la calibración.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Typed Decisions (inglés), test split, zero-shot | 0,7955 de accuracy (1.591/2.000) | Intervalo de confianza del 95 %: 0,776-0,815 (bootstrap a nivel de caso, 10.000 remuestreos). 400 casos × 5 preguntas, con rotación de opciones. Autoevaluado con la regla de referencia del benchmark; enviado a los mantenedores para re-score |
| Korean Jev Decision Index v0.2 | 75,61 | Agrega 13 benchmarks públicos coreanos; obtenido con el adaptador especialista coreano. Autoevaluado |
| Ensemble de dos modelos (YURIS) | 0,8070 de accuracy en Typed Decisions | Documentado en la model card; la receta no se ha publicado |

Todos los números son autoevaluados salvo que se indique lo contrario, y pueden recalcularse a partir de los ficheros de predicción publicados. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 15-17 GB en uso con el modelo base en 4-bit NF4 y el adaptador LoRA montado.
- GPU recomendada: una única GPU de 24 GB (la model card cita una RTX 3090 como referencia).
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más (RTX 3090, RTX 4090, etc.). No cabe en GPUs de 16 GB o menos con esta configuración.
- Opciones de despliegue: la model card publica código de inferencia y runners propios; no se mencionan en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 25 minutos para 2.000 decisiones de Typed Decisions con rotación de opciones en una RTX 3090, lo que equivale a unos 0,75 segundos por decisión en ese hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YURIS-Decision | 31B base + 61 M LoRA | 8.000 tokens | Decisión estructurada con probabilidades calibradas, bilingüe coreano-inglés | Apache-2.0 (adaptadores); base con su propia licencia | Hugging Face y GitHub |
| `chinhnc/Quyet-1.0-Large` (base) | 31B | No disponible | Modelo de decisión base sobre Gemma-4-31B-it | Apache-2.0 | Hugging Face |
| YURIS-ZS (combinación multi-modelo anterior) | No disponible | No disponible | Combinación multi-modelo de decisión zero-shot | No disponible | Receta no publicada |

No se dispone en la información proporcionada de comparativas con otros modelos de decisión zero-shot de la misma categoría (por ejemplo, clasificadores NLI o modelos de decisión dedicados). Los datos de rendimiento de los modelos comparables no están disponibles.

## Limitaciones y advertencias

- Los adaptadores se entrenaron solo con datos en coreano; en inglés su función es preservar el comportamiento del base, no mejorarlo.
- Todos los resultados de benchmarks son autoevaluados; el de Typed Decisions está pendiente de re-score por los mantenedores del benchmark.
- Límite de 8.000 tokens por prompt; los estados más largos se recortan (listas por la cola, resto por la cabeza), lo que puede perder información relevante.
- No se ha publicado el código de entrenamiento, los conjuntos de decisión coreanos internos ni la receta del ensemble YURIS-ZS, lo que limita la reproducibilidad completa.
- El modelo base mantiene su propia licencia y aviso, que deben respetarse además de la Apache-2.0 de los adaptadores.
- Al no generar texto, no es adecuado para tareas que requieran explicaciones o justificaciones; solo devuelve probabilidades.
- No se documentan en la información disponible sesgos conocidos ni tasas de alucinación (el riesgo de alucinación textual es nulo por diseño, pero la calibración de probabilidades no está auditada de forma independiente).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy temprana y poca validación comunitaria.
- El pipeline declarado es `zero-shot-classification`, pero el modelo no sigue el formato estándar de esos pipelines; requiere el código de inferencia publicado.

## Enlaces

- Hugging Face: https://huggingface.co/onyul-ai/YURIS-Decision
- GitHub (código, ejemplos y documentación): https://github.com/onyultea/YURIS-Decision
- Organización ONYULTEA: https://onyultea.kr
- Universidad de Hallym: https://www.hallym.ac.kr
- Dataset Typed Decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Dataset Korean Jev Decision Index: https://huggingface.co/datasets/bzantium/korean-jev-decision-index
- Modelo base: https://huggingface.co/chinhnc/Quyet-1.0-Large
