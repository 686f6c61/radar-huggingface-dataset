# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step121

## Resumen

Checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base `mistralai/Ministral-3-8B-Reasoning-2512` (revision `f92c85ca`), desarrollado por el usuario `thkim0305-SNU`. El ajuste se centra en alinear el comportamiento de razonamiento del modelo con criterios de seguridad, empleando trayectorias generadas por un profesor de la familia Mistral-Small-4 sobre un conjunto de datos denominado "newmix safety-reasoning".

Se trata de un checkpoint de investigación correspondiente al paso 121 de 968 (iteración 120 de Megatron, época 0,25 de 2) de un entrenamiento con tasa de aprendizaje 1e-5, longitud máxima de secuencia de 16.000 tokens y el framework Slime Megatron. El modelo conserva la arquitectura multimodal Mistral3 (`Mistral3ForConditionalGeneration`), con el tower de visión y el proyector sin modificar respecto al base. Su relevancia es limitada: es un artefacto experimental de un único autor, con 0 descargas y 1 "like", pensado para estudiar la dinámica del ajuste de seguridad en modelos de razonamiento, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (`Mistral3ForConditionalGeneration`), multimodal con tower de visión y proyector |
| Parametros totales | 8.918.026.240 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.000 tokens (longitud máxima de secuencia usada en el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model-base-extra.safetensors`, `consolidated.safetensors`, `EXPORT.json`) |

## Arquitectura y entrenamiento

El modelo parte de `Ministral-3-8B-Reasoning-2512`, una arquitectura Mistral3 multimodal que integra un tower de visión y un proyector junto al decoder de lenguaje. En este checkpoint, el tower de visión y el proyector se mantienen como los tensores originales del base (`model-base-extra.safetensors`), de modo que el ajuste afecta únicamente a los componentes de lenguaje. Los pesos se exportan en formato Hugging Face transformers y se sirven en formato "Mistral-native" mediante `consolidated.safetensors`, convertido desde esta exportación.

El entrenamiento es un SFT con trayectorias de profesor generadas por Mistral-Small-4 sobre datos "newmix safety-reasoning", con tasa de aprendizaje 1e-5, 968 pasos totales (2 épocas) y longitud máxima de 16.000 tokens. Se usó el framework Slime Megatron y el system prompt de razonamiento del modelo base (`SYSTEM_PROMPT.txt`). El checkpoint corresponde al paso 121 (iteración 120 de Megatron, época 0,25 de 2) y pertenece a la misma ejecución que el checkpoint final `...-2ep-step968`. No se documentan detalles sobre número de tokens de entrenamiento, composición del dataset, RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de tipo "thinking" (el entrenamiento emplea el system prompt de razonamiento del base; la model card menciona etiquetas think).
- Capacidad multimodal heredada del base Mistral3 (tower de visión y proyector sin modificar), aunque la model card no detalla tareas de visión específicas.
- Ajuste específico en seguridad y razonamiento seguro, orientado a reducir respuestas dañinas en contextos de razonamiento.
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre ajuste de seguridad en modelos de razonamiento: el checkpoint permite estudiar la evolución de las respuestas seguras en el paso 121 frente al checkpoint final (paso 968) y al base, útil para analizar dinámicas de alineación durante el SFT.
- Evaluación de trayectorias de profesor: al haberse entrenado con trayectorias de Mistral-Small-4, sirve para medir la transferencia de comportamiento de un profesor mayor a un modelo de 8B en tareas de seguridad.
- Análisis de robustez frente a prompts adversarios: como checkpoint intermedio de un pipeline de safety tuning, puede emplearse en pruebas comparativas de jailbreaks y refusal rates.
- Experimentos de reproducibilidad de entrenamiento: la configuración documentada (lr 1e-5, 968 pasos, Slime Megatron, secuencia 16k) permite replicar y comparar curvas de entrenamiento en entornos de investigación.
- Estudio de la interacción entre razonamiento y seguridad: el uso del system prompt de razonamiento del base permite analizar cómo el modo "thinking" afecta a la tasa de rechazo de peticiones peligrosas.
- Base para ajustes posteriores: al estar bajo licencia Apache 2.0 y en formato transformers, puede servir como punto de partida para SFT adicionales o para experimentos de destilación en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de ~8,9B parámetros en fp16 requiere del orden de 18 GB de VRAM solo para pesos, más overhead de activaciones y KV cache para contexto de hasta 16.000 tokens; en cuantización de 8 bits o 4 bits las necesidades se reducen aproximadamente a la mitad y a un cuarto, respectivamente.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de 24 GB o superiores (RTX 4090, A10, L4) en cuantización, y en A100/H100 para fp16 con contexto largo.
- Cabe en consumer GPU: previsiblemente sí en RTX 4090 (24 GB) con cuantización; no confirmado en la información.
- Opciones de despliegue: la model card indica que se evaluó servido en formato Mistral-native (`consolidated.safetensors`) y que el formato de exportación es Hugging Face transformers (`Mistral3ForConditionalGeneration`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step121 | 8,9B | 16.000 (entrenamiento) | Apache 2.0 | Checkpoint intermedio de investigación, 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 (base) | ~8B | no disponible | Apache 2.0 | Modelo base oficial de Mistral AI con capacidades de razonamiento |
| Checkpoint final `...-2ep-step968` (misma ejecución) | 8,9B | 16.000 (entrenamiento) | Apache 2.0 | Mismo run de SFT, paso final de 2 épocas |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigación (paso 121 de 968, época 0,25 de 2): su calidad y estabilidad no están garantizadas frente al checkpoint final.
- No se han publicado benchmarks ni evaluaciones de seguridad cuantitativas; no hay evidencia de tasas de rechazo o de utilidad.
- Riesgo de alucinación: no evaluado en la información disponible; el modo de razonamiento con etiquetas think puede amplificar cadenas de razonamiento erróneas si no se supervisa.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo derivado de un base de Mistral AI conviene revisar las condiciones del modelo base y de los datos de entrenamiento (no documentados).
- El ajuste se realizó con trayectorias de profesor de Mistral-Small-4 sobre un dataset "newmix" no descrito en detalle; posibles sesgos heredados del profesor y de la composición del dataset.
- El tower de visión y el proyector son los del base sin ajustar; el comportamiento multimodal tras el SFT de seguridad no está validado.
- Repositorio con 0 descargas y 1 like: sin comunidad ni soporte; no apto para producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step121
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
