# SZLHOLDINGS/sentra-r2

## Resumen

Llamk'aq sentra-r2 es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen3.5-0.8B, publicado por SZL Holdings bajo licencia Apache 2.0. No se trata de un modelo completo, sino de un ajuste fino de bajo rango (rsLoRA de rango 8 y alpha 16) aplicado exclusivamente a las proyecciones de atención (q_proj, k_proj, v_proj, o_proj). Su propósito declarado es el de un "vertical de dominio" orientado a un kernel de política con superficie de solo atención y comportamiento fail-closed, entrenado sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft.

El entrenamiento se realizó con QLoRA mediante Unsloth, con una semilla fija (20260721), 59 filas de datos y 120 pasos, alcanzando una pérdida de entrenamiento medida de 1.7377. El repositorio incluye recibos de entrenamiento auditables (schema szl.training_receipt.v2) y una evaluación de humo que registra salidas medidas pero sin puntuaciones declaradas. El tamaño del repositorio es de 0.0 GB, coherente con un adaptador de rango bajo.

Es relevante ahora por su enfoque en trazabilidad y auditabilidad: cada valor de la model card está respaldado por un recibo con hash SHA-256, y el autor declara explícitamente que la finalización del entrenamiento no equivale a aprobación de despliegue. El modelo no está desplegado y su uso en producción está condicionado a revisión del propietario y a una evaluación sustantiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA) sobre transformer decoder-only Qwen3.5-0.8B; adaptadores solo en q_proj, k_proj, v_proj, o_proj |
| Parametros totales | 0.8B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la card) |
| Tipos de cuantizacion | no disponible (entrenamiento QLoRA; cuantizaciones de inferencia no declaradas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) |
| Rango LoRA | 8 (alpha 16) |
| Dataset de entrenamiento | SZLHOLDINGS/szl-1-doctrine-sft (rev 903c5e9dd8c4c88b86cbeb8ea38ae36dfa42c7fb) |
| Filas de entrenamiento | 59 |
| Pasos de entrenamiento | 120 |
| Pérdida de entrenamiento | 1.7377 (MEASURED) |
| Semilla | 20260721 |
| Librería | peft |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-0.8B (revisión 2fc06364715b967f1860aea9cf38778875588b17), un transformer decoder-only de 0.8 mil millones de parámetros. El ajuste emplea rsLoRA con rango 8 y alpha 16, inyectado únicamente en las cuatro proyecciones de atención, lo que restringe la superficie de modificación del modelo base a los mecanismos de atención. Esta decisión se describe en la card como "superficie de kernel de política: solo atención, órgano deny-by-default", un diseño deliberadamente conservador para limitar el alcance del ajuste.

El entrenamiento se realizó con QLoRA mediante Unsloth, con una semilla fija (20260721), 59 filas del dataset szl-1-doctrine-sft más turnos verticales gobernados, y 120 pasos, alcanzando una pérdida de entrenamiento medida de 1.7377. No se especifican el número total de tokens, la composición detallada del dataset ni si hubo RLHF o DPO. La innovación destacable no es arquitectónica sino de proceso: el repositorio incorpora recibos de entrenamiento versionados con hashes SHA-256 y una auditoría de afirmaciones que verifica el estado MEASURED contra los ficheros de recibo.

## Capacidades

- Generación de texto conversacional (pipeline text-generation), heredada del modelo base Qwen3.5-0.8B.
- Ajuste orientado a un dominio vertical específico ("estate-vertical") con comportamiento fail-closed declarado.
- Capacidad de razonamiento, código y matemáticas: no verificada en la información disponible para este adaptador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Trazabilidad de entrenamiento: recibos auditables con pérdida medida y evaluación de humo.

## Casos de uso

- Evaluación de adaptadores de dominio restringido: el adaptador permite estudiar cómo un ajuste LoRA limitado a las proyecciones de atención altera el comportamiento de un modelo de 0.8B en un dominio vertical concreto, sin modificar el resto de pesos.
- Investigación en alineación y políticas fail-closed: sirve como banco de pruebas para experimentar con respuestas que deniegan por defecto ante entradas fuera de política, gracias a su diseño de "órgano deny-by-default".
- Reproducción de experimentos con trazabilidad: los recibos de entrenamiento (semilla, dataset, revisión del base, pérdida) permiten replicar el ajuste y auditar cada valor declarado en la card.
- Prototipado ligero en entornos con recursos limitados: al ser un adaptador sobre un modelo de 0.8B, puede cargarse junto al base en GPUs de consumo para pruebas rápidas de concepto.
- Docencia y formación en PEFT: el repositorio ilustra un flujo completo de QLoRA con Unsloth, rsLoRA y evaluación de humo, útil como ejemplo didáctico de buenas prácticas de documentación.
- Integración en pipelines de evaluación comparativa: el adaptador puede emplearse como variante de referencia frente al modelo base para medir el efecto del ajuste en tareas del dominio estate.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La evaluación de humo (evaluations/smoke-eval-r1.json) registra salidas medidas pero no declara puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al tratarse de un adaptador sobre un modelo de 0.8B, la carga combinada es reducida y cabe en GPUs de consumo, aunque no se declaran cifras.
- GPU recomendadas: no disponibles en la información proporcionada.
- ¿Cabe en GPU de consumo? Sí, previsiblemente, al partir de un base de 0.8B, pero no se confirma con datos del autor.
- Opciones de despliegue: transformers + peft (flujo documentado en la card); otras opciones como vLLM, llama.cpp, Ollama o TGI no están declaradas para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZLHOLDINGS/sentra-r2 | 0.8B (base) + LoRA r8 | no disponible | Apache 2.0 | safetensors (adaptador) | Ajuste vertical con recibos auditables |
| Qwen3.5-0.8B (base) | 0.8B | no disponible | no disponible en esta ficha | safetensors | Modelo base sin ajuste |
| Alternativas de 0.8B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos equivalentes en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el modelo base, puede reproducir sesgos de Qwen3.5-0.8B no evaluados en este adaptador.
- Riesgo de alucinación: no evaluado; la evaluación de humo no declara puntuaciones y no hay evaluación sustantiva publicada.
- Limitaciones de contexto o idioma: no declaradas; la card no especifica ventana de contexto ni idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara que el despliegue está condicionado a revisión del propietario y a una evaluación sustantiva.
- Estado de despliegue: el modelo no está desplegado; la finalización del entrenamiento no equivale a aprobación de despliegue.
- Volumen de entrenamiento muy reducido: 59 filas y 120 pasos limitan la generalización del ajuste.
- Superficie de ajuste restringida: solo se modifican las proyecciones de atención, lo que puede limitar la adaptación en tareas que requieran cambios en las capas MLP.
- Trazabilidad: los recibos están auditados como MEASURED, pero no se declara verificación del productor (producer_verified no reclamado).

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/sentra-r2
- Repositorio GitHub (receta/plano de control): https://github.com/szl-holdings/sentra
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/sentra-r2/blob/468db65b53094b25d4733042272928d1c3e3359f/adapter-unsloth/training_receipt.json
- Evaluación de humo: https://huggingface.co/SZLHOLDINGS/sentra-r2/blob/468db65b53094b25d4733042272928d1c3e3359f/evaluations/smoke-eval-r1.json
