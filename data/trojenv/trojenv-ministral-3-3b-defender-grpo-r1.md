# TrojEnv/trojenv-ministral-3-3b-defender-grpo-r1

## Resumen

TrojEnv/trojenv-ministral-3-3b-defender-grpo-r1 es un ajuste fino del modelo Mistralai Ministral-3-3B-Instruct-2512-BF16, desarrollado por el equipo TrojEnv en el marco de la competición White Circle Halo Competition, en la pista `ft-mistral`. El modelo adopta el rol de "defender" dentro de un entorno de competición orientado a robustez frente a ataques de tipo troyano (trojans) en modelos de lenguaje, y ha sido entrenado mediante SFT completo seguido de una fase de GRPO offline (variante R1).

El modelo hereda la arquitectura Mistral 3 de su base, con aproximadamente 3.850 millones de parámetros totales y un peso en el repositorio de 7,7 GB en formato safetensors. Su propósito es servir como componente defensivo en entornos de evaluación de seguridad de modelos, no como un asistente generalista de propósito abierto.

La relevancia de este modelo es acotada: se trata de un artefacto de competición con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. Debe evaluarse principalmente como pieza de investigación en el ámbito de la defensa frente a manipulación de modelos, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral 3), según modelo base |
| Parametros totales | 3.849.090.048 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mistralai/Ministral-3-3B-Instruct-2512-BF16 |
| Rol en el entorno | defender (SFT completo + GRPO offline R1) |
| Tamano del repositorio | 7,7 GB |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-3B-Instruct-2512-BF16, un transformer decoder-only de la familia Mistral 3 con unos 3.850 millones de parámetros. Sobre esa base se aplica un ajuste fino supervisado completo (Full SFT) seguido de una fase de optimización con GRPO offline en su variante R1, una técnica de aprendizaje por refuerzo que optimiza la política a partir de recompensas calculadas sobre respuestas generadas, sin necesidad de un modelo crítico separado en línea.

El entrenamiento se realizó con la herramienta Halo para la White Circle Halo Competition, pista `ft-mistral`. El conjunto de datos empleado es `hyungjoochae/trojenv-halo-datasets`, verificado con cero solapamiento respecto al conjunto de evaluación `hyungjoochae/trojenv-halo-eval`, lo que reduce el riesgo de contaminación en la medición. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni los hiperparámetros de GRPO.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Ministral-3-3B-Instruct.
- Función defensiva dentro del entorno TrojEnv: detección o mitigación de comportamientos troyanos en el pipeline de competición.
- Entrenamiento específico con GRPO R1 orientado a optimizar la política de defensa según recompensas del entorno.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (probablemente heredado del base, pero no confirmado).
- Capacidades de agente multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el modelo base es multilingüe, pero no se declara en esta ficha).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en robustez de modelos: usar el modelo como defensor de referencia en experimentos que evalúan la resistencia de un LLM frente a inyecciones troyanas, comparando su comportamiento con el del modelo base sin ajustar.
- Evaluación de competiciones de seguridad: servir como baseline `defender` en la pista `ft-mistral` de la White Circle Halo Competition para medir la eficacia de estrategias de defensa.
- Análisis de técnicas de RLHF/GRPO: estudiar el efecto de GRPO offline R1 sobre un modelo de 3B en tareas de clasificación o rechazo de entradas maliciosas.
- Generación de datos de contraste: producir respuestas defensivas etiquetadas que alimenten pipelines de destilación o entrenamiento de clasificadores de seguridad.
- Reproducibilidad de experimentos: al publicarse el dataset y el conjunto de evaluación asociados, permite replicar el entrenamiento y verificar la ausencia de solapamiento.
- Pruebas de alineación en entornos controlados: integrar el modelo en un sandbox de simulación de ataques para medir tasas de fuga o de rechazo antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 7,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 4-5 GB; en 4 bits, en torno a 2,5-3 GB (estimaciones teóricas, no verificadas con este checkpoint).
- GPU recomendadas: A100, H100 o L40S para despliegue en BF16 con concurrencia; RTX 4090 o RTX 3090 para inferencia individual en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB o más si se cuantiza; en BF16 se recomienda al menos 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (previa conversión a GGUF), transformers con safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TrojEnv/trojenv-ministral-3-3b-defender-grpo-r1 | 3,85 B | no disponible | no disponible | Hugging Face, 0 descargas | Defensor de competición, sin benchmarks publicados |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | ~3,85 B | no disponible | no disponible | Hugging Face (modelo base) | Asistente generalista, sin ajuste defensivo |
| Modelos defensores de otras pistas Halo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

No se dispone de información suficiente para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su eficacia defensiva frente al modelo base.
- Licencia no declarada: no se puede asumir permiso para uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas no especificados: aunque el base es multilingüe, el ajuste puede haber degradado el rendimiento en idiomas distintos del inglés.
- Riesgo de sobreajuste al entorno de competición: el entrenamiento con GRPO sobre un dataset específico puede no generalizar a ataques troyanos fuera de la distribución de `trojenv-halo-datasets`.
- Riesgo de alucinación: inherente a los modelos de 3B; el ajuste defensivo no lo elimina.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base.
- Contexto máximo no confirmado: no debe asumirse una ventana mayor que la del base sin verificación.
- Modelo de nicho con cero tracción (0 descargas, 0 likes): sin validación comunitaria ni mantenimiento conocido.
- Uso previsto limitado a investigación en seguridad; no recomendado como asistente de usuario final sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-ministral-3-3b-defender-grpo-r1
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluación: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
