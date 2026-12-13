# SZLHOLDINGS/a11oy-r2

## Resumen

a11oy-r2 (nombre de presentación "Llamk'aq r2") es un adaptador LoRA de tipo PEFT publicado por SZLHOLDINGS sobre el modelo base unsloth/Qwen3.5-0.8B, un transformer denso de aproximadamente 0,8 mil millones de parámetros. No se trata de un modelo completo, sino de un ajuste fino de bajo rango (rsLoRA de rango 8 y alpha 16) aplicado sobre las proyecciones de atención y MLP del modelo base, orientado a un dominio vertical propio del autor que la model card denomina "estate-vertical" y "organo de decisión gobernada".

El adaptador se entrenó con QLoRA sobre un conjunto de datos propietario (SZLHOLDINGS/szl-1-doctrine-sft, 81 filas) combinado con turnos verticales gobernados y muestras de a11oy-code-sft-v1. Según los recibos de entrenamiento incluidos en el repositorio, la ejecución registró 120 pasos con una pérdida de entrenamiento de 0,9912. La model card insiste en que la finalización del entrenamiento no equivale a aprobación de despliegue y que el modelo no está desplegado.

Su relevancia es limitada fuera del ecosistema del autor: se publica bajo licencia Apache 2.0, con trazabilidad de recibos de entrenamiento y una filosofía de diseño "fail-closed" (puede retener y bloquear, pero no ejecutar). Resulta interesante como ejemplo de adaptador de dominio con auditoría de recibos, más que como modelo de propósito general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-0.8B) con adaptador LoRA rsLoRA |
| Parametros totales | ~0,8B (modelo base); el adaptador LoRA es de rango 8 sobre q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado con QLoRA; el adaptador se distribuye en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json, PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3.5-0.8B, un transformer denso de la familia Qwen. El ajuste emplea rsLoRA (rank-stabilized LoRA) con rango 8 y alpha 16, aplicado a las siete proyecciones lineales principales (atención y MLP). El entrenamiento se realizó con Unsloth y QLoRA, con semilla 20260721, sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft (81 filas, revisión 903c5e9d) más turnos verticales gobernados y filas muestreadas de a11oy-code-sft-v1.

Los recibos documentan 120 pasos y una pérdida de entrenamiento medida de 0,9912 (esquema szl.training_receipt.v2, estado MEASURED). El autor describe el modelo como "chaski-mirror base class" y como un "órgano de decisión gobernada" que puede HOLD y BLOCK pero no ejecutar, lo que sugiere un diseño orientado a la moderación o validación de decisiones más que a la generación libre. No se documentan innovaciones arquitectónicas propias ni detalles sobre composición completa del corpus o uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional (pipeline text-generation).
- Razonamiento orientado a decisión gobernada: según la model card, puede retener (HOLD) y bloquear (BLOCK) acciones, pero no ejecutarlas.
- Ajuste de dominio sobre el corpus doctrinal szl-1-doctrine-sft y turnos verticales gobernados.
- Exposición a filas de código del dataset a11oy-code-sft-v1 (capacidad de código no cuantificada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Moderación y validación de decisiones en pipelines internos: el adaptador está diseñado para emitir veredictos de retención o bloqueo sobre acciones propuestas, encajando como capa de control previa a la ejecución en sistemas automatizados.
- Prototipado de asistentes de dominio cerrado: al estar ajustado sobre un corpus doctrinal específico, sirve para experimentar con respuestas alineadas a una política interna concreta antes de escalar a modelos mayores.
- Filtro de pre-ejecución en agentes: puede colocarse como paso intermedio que decide si una acción generada por otro modelo debe detenerse, aprovechando su naturaleza fail-closed.
- Investigación sobre adaptadores LoRA auditables: el repositorio incluye recibos de entrenamiento verificables, lo que lo hace útil como caso de estudio de trazabilidad en ajuste fino.
- Evaluación comparativa de ajustes de dominio sobre modelos de 0,8B: permite medir cuánto aporta un LoRA de rango 8 sobre un corpus pequeño frente al modelo base.
- Despliegue ligero en entornos con recursos limitados: al ser un adaptador sobre un modelo de 0,8B, puede ejecutarse en hardware modesto para pruebas de concepto internas, siempre que se supere la revisión del propietario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye una evaluación de humo (evaluations/smoke-eval-r1.json) que registra salidas medidas pero no declara puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo base de ~0,8B en FP16 se requieren del orden de 2 GB, y en cuantización de 4 bits aproximadamente 1 GB, más el adaptador LoRA (despreciable en tamaño).
- GPU recomendadas: no disponibles en la información del autor; por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) sería suficiente para el modelo base.
- Cabe en GPU consumer: sí, por el tamaño del modelo base (0,8B), aunque el autor no lo confirma.
- Opciones de despliegue: transformers + peft (según el quickstart de la model card); otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| a11oy-r2 (este) | ~0,8B (base) + LoRA r8 | no disponible | apache-2.0 | safetensors (PEFT) | Adaptador de dominio con recibos auditados |
| Modelo base Qwen3.5-0.8B | ~0,8B | no disponible | no disponible | safetensors | Modelo generalista sin ajuste de dominio |
| Otros adaptadores LoRA de dominio | variable | variable | variable | safetensors (PEFT) | No disponible comparación concreta |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no está desplegado y que el despliegue requiere revisión del propietario y una evaluación sustantiva.
- El dataset de entrenamiento es muy pequeño (81 filas), lo que limita la generalización y aumenta el riesgo de sobreajuste.
- No se han publicado puntuaciones de benchmarks; la evaluación de humo no aporta métricas de calidad.
- Riesgo de alucinación no cuantificado; al ser un ajuste de dominio estrecho, fuera de su ámbito puede degradar el comportamiento del modelo base.
- Idiomas soportados no declarados; no se garantiza cobertura multilingüe.
- Longitud de contexto no especificada para el adaptador.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del dataset antes de uso comercial.
- La model card advierte que un enlace en la tarjeta es metadato de descubrimiento y no atestación del productor (producer_verified no reclamado).

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/a11oy-r2
- Repositorio GitHub (cableado canónico): https://github.com/szl-holdings/a11oy
- Registro de activos: https://github.com/szl-holdings/szl-asset-registry
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/szl-1-doctrine-sft
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/a11oy-r2/blob/7102e82171213ab98f55fe428bf26bd5fb148a1c/adapter-unsloth/training_receipt.json
- Evaluación de humo: https://huggingface.co/SZLHOLDINGS/a11oy-r2/blob/7102e82171213ab98f55fe428bf26bd5fb148a1c/evaluations/smoke-eval-r1.json
