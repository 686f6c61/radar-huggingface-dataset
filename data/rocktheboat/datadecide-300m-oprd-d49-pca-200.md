# RockTheBoat/DataDecide-300M-OPRD-D49-pca-200

## Resumen

DataDecide-300M-OPRD-D49-pca-200 es un modelo de lenguaje de tipo experimental publicado por el usuario RockTheBoat en Hugging Face. Se trata de un derivado por destilación de conocimiento (knowledge distillation, con la variante OPRD) del checkpoint base allenai/DataDecide-dolma1_7-300M de AI2, un modelo de 300M de parámetros entrenado dentro del proyecto DataDecide para estudiar el efecto de la composición de datos. Este modelo concreto corresponde a la ejecución experimental "d49_pca", iniciada desde el checkpoint step42500-seed-default y usando como profesor el checkpoint step45787-seed-default.

El problema que aborda es la mejora de la calidad predictiva de un modelo pequeño mediante destilación desde un modelo mayor (el propio DataDecide de mayor tamaño), ajustando hiperparámetros como batch 64 y learning rate máximo 5e-06. El resultado reportado por el autor es una NLL de held-out en Dolma de 2.3560973 frente a 2.3606719 del modelo de partida, una mejora modesta pero medible.

Su relevancia es principalmente de investigación: el proyecto DataDecide de AI2 está orientado a caracterizar empíricamente cómo las decisiones sobre datos afectan al rendimiento de modelos en rangos de 150M a 1B, y este checkpoint es una pieza experimental dentro de esa línea. No es un modelo destinado a producción ni a uso general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only); pesos convertidos a la arquitectura Llama |
| Parámetros totales | 371.491.840 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama, de aproximadamente 300M de parámetros (371M según el conteo del Hub). Se obtuvo a partir del checkpoint allenai/DataDecide-dolma1_7-300M, un modelo entrenado sobre el corpus Dolma 1.7 de AI2, y sus pesos se convirtieron a la arquitectura Llama estándar para su publicación en el Hub.

El entrenamiento corresponde a una ejecución de destilación de conocimiento denominada d49_pca, partiendo del checkpoint step42500-seed-default y empleando como profesor el checkpoint step45787-seed-default del proyecto DataDecide. Los hiperparámetros indicados son batch size 64 y learning rate máximo 5e-06. El autor reporta una NLL final en el conjunto de validación (held-out) de Dolma de 2.3560973, frente a 2.3606719 del modelo inicial, lo que indica una mejora en la predicción de tokens. El código de entrenamiento se publica en el repositorio OPRD-Link (directorio olmicro). No se especifican el número de tokens de entrenamiento adicionales, la composición exacta del dataset ni detalles sobre las técnicas de destilación más allá de la etiqueta OPRD.

## Capacidades

- Generación de texto y modelado de lenguaje en inglés, al estar entrenado sobre Dolma 1.7.
- Capacidad de continuación de texto y cálculo de log-probabilidades (perplexity/NLL) sobre secuencias.
- Base para investigación en composición de datos y destilación de conocimiento.
- No se ha documentado soporte de tool calling, function calling, modo de razonamiento (thinking mode), visión, audio ni agentes.
- No se documentan capacidades multilingües específicas más allá del contenido del corpus Dolma.
- Etiqueta "knowledge-distillation" y "oprd" en el Hub; no hay documentación sobre comportamientos emergentes.

## Casos de uso

- Experimentos de investigación sobre destilación de conocimiento: comparar el efecto de diferentes configuraciones de destilación (como d49_pca con batch 64 y LR 5e-06) frente al modelo base DataDecide-dolma1_7-300M midiendo NLL en held-out de Dolma.
- Estudios de scaling en DataDecide: usar el checkpoint como punto de datos en la caracterización de la relación entre tamaño de modelo, datos y rendimiento empírico.
- Reproducción de experimentos: el código de entrenamiento en OPRD-Link permite recrear la ejecución y validar la mejora de NLL reportada (2.3560973 frente a 2.3606719).
- Evaluación de técnicas de conversión de arquitectura: sirve para comprobar el impacto de convertir pesos de DataDecide a la arquitectura Llama estándar en la calidad de predicción.
- Base para fine-tuning ligero en tareas específicas de modelado de lenguaje, como clasificación de texto o continuación controlada, aprovechando su tamaño reducido para entrenamiento rápido en una GPU consumer.
- Punto de partida para ablaciones de hiperparámetros de destilación (learning rate, batch size, paso del profesor), al estar documentados los valores concretos usados en esta ejecución.
- Generación de texto exploratoria con fines de análisis de comportamiento de modelos de 300M, aunque no recomendado para aplicaciones de producción.

## Benchmarks y rendimiento

| Métrica | RockTheBoat/DataDecide-300M-OPRD-D49-pca-200 | Modelo inicial (step42500-seed-default) |
|---|---|---|
| NLL held-out Dolma | 2.3560973 | 2.3606719 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No se comparan resultados con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,75 GB de pesos (371M parámetros × 2 bytes), más overhead de activaciones y KV cache; cómodo en cualquier GPU con 4 GB o más.
- VRAM estimada en cuantización int8: alrededor de 0,4 GB; en int4: alrededor de 0,2 GB, aunque no se han publicado cuantizaciones específicas para este modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es más que suficiente; también funciona en CPU para inferencia de baja latencia.
- Cabe en GPU consumer sin problema, así como en equipos de gama baja y en entornos con poca memoria.
- Opciones de despliegue: al estar en formato safetensors y arquitectura Llama, es compatible con vLLM, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), TGI y transformers de Hugging Face.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/DataDecide-300M-OPRD-D49-pca-200 | 371M | no disponible | NLL Dolma 2.3561 | no disponible | Hugging Face |
| allenai/DataDecide-dolma1_7-300M | ~300M | no disponible | no disponible en la ficha | no disponible | Hugging Face |
| Modelos Llama 3.2 1B | ~1.2B | 128K (según familia Llama 3.2) | no aplica comparación directa | Llama 3.2 Community License | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada. Las alternativas de la misma categoría (modelos de ~300M para investigación en DataDecide) se limitan a otros checkpoints del proyecto DataDecide de AI2.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como "experimental", orientado a investigación y no a producción.
- No se especifica la licencia, por lo que el uso comercial presenta incertidumbre legal y debe consultarse con el autor o el proyecto DataDecide.
- No se documentan idiomas soportados ni longitud de contexto; el entrenamiento sobre Dolma 1.7 sugiere predominancia de inglés.
- Riesgo de alucinación propio de un modelo de 300M sin ajuste de instrucciones ni RLHF documentado; no es adecuado para tareas de alta fiabilidad.
- La mejora reportada es pequeña (diferencia de NLL de ~0,0046), por lo que el modelo no representa un salto cualitativo frente al base.
- Sin datos de benchmarks estándar ni evaluaciones de seguridad, sesgo o robustez.
- Al tratarse de un checkpoint convertido de arquitectura, pueden existir discrepancias menores frente al entrenamiento original en DataDecide.
- No hay documentación sobre tool calling, agentes ni capacidades multilingües; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D49-pca-200
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Código de entrenamiento (OPRD-Link): https://github.com/adamo1139/OPRD-Link/tree/5ed524e/olmicro
- Proyecto DataDecide de AI2: no se proporciona enlace en la información disponible.
