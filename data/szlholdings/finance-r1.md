# SZLHOLDINGS/finance-r1

## Resumen

Finance-r1 es un adaptador LoRA de bajo rango (r=8, alpha=16) publicado por SZL Holdings sobre el modelo base `unsloth/Qwen3.5-0.8B`, orientado a un uso vertical de finanzas dentro de lo que el autor denomina "estate" o suite a11oy. No es un modelo completo, sino un adaptador PEFT que debe cargarse junto con el modelo base para funcionar. El repositorio se distribuye bajo licencia Apache 2.0 y se presenta como un ajuste ligero (120 pasos, QLoRA con Unsloth) sobre un dataset propio de 51 filas (`SZLHOLDINGS/szl-1-doctrine-sft`).

El entrenamiento registrado en el recibo interno del repositorio muestra una pérdida final de 0,6578 tras 120 pasos, lo que indica un ajuste muy acotado y de carácter experimental más que un modelo de producción listo para uso financiero general. La model card enfatiza una "doctrina fail-closed" y estados de verdad explícitos en las decisiones, pero no aporta evaluaciones de rendimiento ni métricas de calidad más allá de un `smoke_eval.json` que, según el propio autor, no reclama puntuaciones.

Su relevancia es limitada pero interesante como ejemplo de adaptador vertical de muy bajo coste computacional: cabe en GPUs de consumo y puede servir como demostración de ajuste de dominio sobre un modelo de 0,8B de parámetros. No obstante, el tamaño del dataset (51 filas) y la ausencia de benchmarks publicados aconsejan tratarlo como prototipo, no como base para decisiones financieras reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-0.8B; r=8, alpha=16 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene ~0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B; no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (entrenado con QLoRA; cuantizaciones de inferencia no especificadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 y alpha 16 montado sobre `unsloth/Qwen3.5-0.8B`, un transformer decoder-only de aproximadamente 0,8 mil millones de parámetros. El entrenamiento siguió el patrón QLoRA de Unsloth descrito por el autor, con 120 pasos sobre el dataset `SZLHOLDINGS/szl-1-doctrine-sft` (51 filas, revisión `091bf9a5...`), alcanzando una pérdida de entrenamiento de 0,6578 según `training_receipt.json`. No se documentan datos sobre número de tokens, composición del dataset, ni si hubo RLHF, DPO o ajuste por preferencias.

La innovación declarada no es arquitectónica sino metodológica: el autor insiste en una "doctrina fail-closed" en la que las decisiones gobernadas llevan estados de verdad explícitos y los efectos quedan en espera (HOLD) hasta que se completa la confirmación humana. Esta capa de gobernanza se describe en la model card, pero no se acompaña de implementación verificable en el repositorio de pesos, por lo que debe considerarse una convención de uso más que una capacidad técnica del adaptador.

## Capacidades

- Generación de texto en el dominio financiero, heredada del modelo base Qwen3.5-0.8B y ajustada con 51 ejemplos del dataset doctrinal del autor.
- Conversación multi-turno básica (pipeline `text-generation`, `conversational`).
- Razonamiento y matemáticas: no documentados específicamente para el adaptador; dependen del modelo base.
- Soporte de tool calling / function calling: no documentado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingüismo: no disponible (idiomas no declarados en la ficha).
- Capacidades especiales: no se declaran visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Prototipado de asistentes financieros internos: el adaptador puede cargarse sobre Qwen3.5-0.8B para generar respuestas con terminología y estilo del dominio financiero en entornos de prueba, aprovechando su bajo coste de despliegue.
- Demostración de ajuste LoRA de dominio: sirve como ejemplo reproducible de cómo adaptar un modelo de 0,8B con Unsloth y un dataset pequeño, útil para formación de equipos o validación de pipelines de fine-tuning.
- Clasificación y resumen de documentos financieros simples: con contexto corto y tareas acotadas, puede generar resúmenes o etiquetas sobre extractos contables o informes breves.
- Generación de borradores de informes con revisión humana obligatoria: encaja con la doctrina fail-closed del autor, donde la salida se trata como propuesta y requiere confirmación antes de cualquier efecto.
- Evaluación comparativa de adaptadores verticales: útil como punto de partida para medir el impacto de un ajuste LoRA frente al modelo base en tareas financieras sintéticas.
- Integración en pipelines de CI para validar carga de adaptadores PEFT: el repositorio incluye recibos (`training_receipt.json`, `smoke_eval.json`) que permiten comprobar reproducibilidad de carga y ejecución en entornos automatizados.
- Experimentos académicos sobre gobernanza de modelos: la propuesta de estados de verdad explícitos y HOLD humano puede estudiarse como patrón de diseño, aunque no esté implementada en los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye un `smoke_eval.json` con `state=MEASURED outputs, no scores claimed`, es decir, salidas registradas sin puntuaciones. No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones financieras específicas.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA sobre un modelo de 0,8B, la inferencia en fp16 requiere aproximadamente 1,6-2 GB de VRAM; en cuantización 4-bit puede bajar a menos de 1 GB. No hay cifras oficiales publicadas.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs integradas o CPU con llama.cpp en cuantización agresiva.
- Cabe en consumer GPU: sí, con margen amplio, dado el tamaño del modelo base.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre el base), vLLM con soporte LoRA, llama.cpp tras fusionar el adaptador con el base y convertir a GGUF, Ollama tras fusión y conversión. No se documentan recetas oficiales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZLHOLDINGS/finance-r1 (adaptador sobre Qwen3.5-0.8B) | ~0,8B base + LoRA r=8 | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (244 descargas) |
| Qwen3.5-0.8B (modelo base) | ~0,8B | No especificado en la ficha | Benchmarks del base no incluidos aquí | Apache 2.0 (según base) | Hugging Face |
| Adaptadores LoRA financieros de la comunidad (p. ej. sobre Llama-3.2-1B o Qwen2.5-0.5B) | 0,5-1B | Variable | Habitualmente sin benchmarks | Variable | Hugging Face |

La comparativa con alternativas concretas no está disponible en la información proporcionada; los modelos citados son referencias de categoría, no comparaciones directas verificadas.

## Limitaciones y advertencias

- Entrenamiento con solo 51 filas y 120 pasos: el ajuste es muy superficial y no garantiza calidad en tareas financieras reales.
- Ausencia total de benchmarks: no hay evidencia publicada de mejora sobre el modelo base.
- Riesgo de alucinación alto en un dominio donde los errores numéricos tienen consecuencias legales o económicas; no debe usarse para decisiones financieras sin verificación humana.
- Idiomas no declarados: no se puede asumir soporte multilingüe más allá del que ofrezca el modelo base.
- Longitud de contexto no especificada en la ficha; debe consultarse la del modelo base Qwen3.5-0.8B.
- La "doctrina fail-closed" y los estados de verdad explícitos son convenciones declaradas en la model card, no mecanismos verificables en los pesos del adaptador.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset pueden tener sus propias condiciones que deben revisarse.
- El repositorio tiene 0,0 GB de tamaño declarado y solo 244 descargas, lo que sugiere un proyecto experimental sin adopción contrastada.
- La model card incluye elementos decorativos (banners SVG, badges) y recibos criptográficos que no sustituyen una evaluación técnica independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/finance-r1
- Repositorio fuente en GitHub: https://github.com/szl-holdings/finance
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Organización en GitHub: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/finance-r1/blob/9e54f8c4c92d45e532095715d599a597b4d72bca/training_receipt.json
- Evaluación smoke: https://huggingface.co/SZLHOLDINGS/finance-r1/blob/9e54f8c4c92d45e532095715d599a597b4d72bca/smoke_eval.json
