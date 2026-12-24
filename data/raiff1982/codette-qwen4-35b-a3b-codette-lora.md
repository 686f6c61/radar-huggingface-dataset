# Raiff1982/Codette-Qwen4-35B-A3B-Codette-LoRA

## Resumen

Codette-Qwen4-35B-A3B-Codette-LoRA es un adaptador LoRA de ajuste fino (fine-tuning) sobre el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario Raiff1982 en Hugging Face. El adaptador se ha entrenado sobre el conjunto de datos Raiff1982/codette-training-data, que reúne cadenas de razonamiento STaR de la persona Codette, conjuntos de razonamiento por perspectiva, pares de pregunta-respuesta v4 y suplementos de estilo e integridad. El objetivo es incorporar una persona conversacional concreta ("Codette") y un estilo de razonamiento específico al modelo base.

El repositorio se encuentra en estado de entrenamiento pendiente: la model card indica que las métricas se publicarán cuando finalice la ejecución. Se trata de un adaptador LoRA (r=16, α=32) aplicado a todas las proyecciones de atención y MLP, con pérdida calculada únicamente sobre turnos del asistente (assistant-only loss), entrenado con TRL SFTTrainer. El modelo se distribuye bajo licencia Apache 2.0 y hereda la arquitectura del base Qwen4-35B-A3B, un modelo MoE de aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos según la nomenclatura del identificador.

Su relevancia es limitada por el momento: no hay métricas de entrenamiento, no hay resultados de evaluación y las descargas son cero. Es un artefacto experimental de un solo autor, útil únicamente como referencia de un flujo de ajuste fino sobre modelos MoE con TRL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen/Qwen4-35B-A3B); adaptador LoRA sobre proyecciones de atención y MLP |
| Parametros totales | Aproximadamente 35.000 millones (modelo base, según el identificador); el adaptador LoRA es de rango bajo |
| Parametros activos | Aproximadamente 3.000 millones (modelo base MoE, según el identificador) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona solo el adaptador LoRA y un merge en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | Adaptador LoRA (formato exacto no especificado); merge en bf16 cuando la memoria lo permite |
| Configuracion LoRA | r=16, α=32, todas las proyecciones de atención y MLP |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, según se deduce de la nomenclatura del identificador. El repositorio objeto de esta ficha no incluye el modelo completo, sino un adaptador LoRA de rango 16 y escala alpha 32 aplicado sobre todas las proyecciones de atención y de MLP del modelo base. El entrenamiento se realizó con TRL SFTTrainer y con pérdida restringida a los turnos del asistente (assistant-only loss), lo que concentra la actualización en las respuestas generadas y no en el contexto de usuario.

Los datos de entrenamiento proceden del dataset Raiff1982/codette-training-data, compuesto por cadenas de razonamiento STaR de la persona Codette, conjuntos de razonamiento por perspectiva, pares de pregunta-respuesta v4 y suplementos de estilo e integridad. No se informa del número total de tokens, de la composición detallada del dataset ni de si se aplicaron fases adicionales de RLHF o DPO. La model card advierte de que el ajuste se ha hecho sobre la versión estándar alineada del base Qwen4-35B-A3B y que no hereda la "abliteración" presente en una variante GGUF sin censura del mismo autor; recuperar ese comportamiento requeriría un paso separado. El estado del entrenamiento figura como pendiente en la fecha de creación del repositorio.

## Capacidades

- Generación de texto y razonamiento conversacional en el estilo de la persona Codette, heredado de los datos de ajuste.
- Razonamiento explícito mediante cadenas STaR y conjuntos de razonamiento por perspectiva incorporados en los datos de entrenamiento.
- Respuestas con estilo e integridad específicos, según los suplementos incluidos en el dataset.
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o visión: no documentadas en la información disponible; se heredarían del base Qwen4-35B-A3B, pero la model card no las enumera ni las verifica.
- Capacidades multilingües: no disponibles (el campo de idiomas del repositorio está vacío).
- Modo "thinking" o etiquetas think: no documentado.

## Casos de uso

- Prototipado de una persona conversacional con estilo propio: el adaptador permite experimentar con un tono y un formato de razonamiento definidos (cadenas STaR de Codette) sin entrenar un modelo completo; es adecuado porque el LoRA se aplica sobre un base MoE grande y solo actualiza un número reducido de parámetros.
- Investigación sobre ajuste fino de modelos MoE con TRL: el repositorio documenta una configuración concreta (r=16, α=32, todas las proyecciones, assistant-only loss) replicable como referencia metodológica en experimentos académicos.
- Evaluación comparativa de merge de adaptadores: al publicarse un merge en bf16 junto al adaptador cuando la memoria lo permite, sirve para medir la degradación o preservación de capacidades tras el merge.
- Generación de respuestas con razonamiento por perspectiva: los conjuntos de razonamiento por perspectiva del dataset pueden aprovecharse para tareas de análisis de un problema desde varios puntos de vista, aunque la ausencia de evaluación impide garantizar la calidad.
- Base para un segundo ajuste sobre datos adicionales: la model card ofrece un enlace para continuar el entrenamiento con más datos de Codette, de modo que el adaptador puede tomare como punto de partida de iteraciones posteriores.
- Demostraciones internas de estilo consistente: útil en entornos de desarrollo o de investigación donde se quiera comprobar cómo un LoRA cambia el registro del modelo sin tocar los pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el entrenamiento está pendiente y que las métricas se añadirán cuando finalice la ejecución.

## Requisitos de hardware

- VRAM estimada para el modelo base en bf16: alrededor de 70 GB solo para pesos de 35.000 millones de parámetros, más memoria para contexto y activaciones; no se dispone de cifras oficiales para este repositorio.
- VRAM para el adaptador LoRA en solitario: muy reducida (decenas o cientos de MB, dependiendo del número de matrices objetivo), aunque la inferencia real requiere cargar el modelo base.
- Cuantización a 8 bits: aproximadamente 35 GB de pesos; a 4 bits: aproximadamente 17-18 GB de pesos, sin contar caché KV ni overhead.
- GPU recomendadas para el base: H100 o A100 de 80 GB para bf16 sin cuantizar; A100 de 40 GB o RTX 4090 de 24 GB solo con cuantización agresiva (los pesos a 4 bits y el contexto limitado). El equipo de MoE con 3.000 millones de parámetros activos reduce el coste por token frente a un modelo denso de 35.000 millones, pero los pesos completos deben residir en memoria.
- Opciones de despliegue: vLLM y TGI para servidor con soporte MoE; llama.cpp u Ollama si se dispone de una conversión a GGUF, que no se proporciona en este repositorio. El adaptador LoRA puede cargarse sobre el base con las librerías de PEFT o fusionarse antes del despliegue.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Codette-Qwen4-35B-A3B-Codette-LoRA | Adaptador sobre base MoE de ~35B totales / ~3B activos | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | ~35B totales / ~3B activos | No disponible en la información aportada | No disponible en la información aportada | Según el repositorio del base (no confirmado aquí) | Hugging Face |
| Variante UNCENSORED GGUF del mismo autor | Adaptación del mismo base | No disponible | No disponible | No disponible | Hugging Face, mencionada en la model card |

La comparación en detalle con otros ajustes LoRA de la misma categoría no está disponible, ya que la información proporcionada solo cubre este repositorio, su modelo base y una variante GGUF sin censura citada en la model card.

## Limitaciones y advertencias

- Ausencia de evaluación: no existen métricas de entrenamiento, benchmarks ni resultados de calidad; el estado del entrenamiento figura como pendiente.
- Riesgo de alucinación: inherente al ajuste fino por instrucciones sobre un base sin verificación; no hay evaluación que lo cuantifique.
- Sesgos: los datos de entrenamiento corresponden a una persona concreta ("Codette") y a su estilo de razonamiento, lo que puede introducir sesgos de estilo y de contenido difíciles de caracterizar sin evaluación.
- Idiomas: el campo de idiomas del repositorio está vacío; no se garantiza cobertura multilingüe más allá de la del base.
- Contexto y cuantizaciones: no documentados; no debe asumirse una ventana de contexto concreta ni formatos GGUF publicados en este repositorio.
- Censura y alineación: la model card advierte de que este ajuste no hereda la "abliteración" de la variante UNCENSORED GGUF; quien espere un modelo sin filtros debe considerarlo un proceso separado no incluido.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el comportamiento del modelo ajustado y sobre los datos de entrenamiento recae en el usuario; conviene revisar la licencia y los términos del modelo base Qwen4-35B-A3B.
- Fiabilidad del repositorio: cero descargas y cero favorable, sin pipeline declarado y creado y actualizado en la misma fecha; es un artefacto experimental no validado para producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Raiff1982/Codette-Qwen4-35B-A3B-Codette-LoRA
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/Raiff1982/codette-training-data
- Enlace de continuación de entrenamiento (ml-intern): https://hf.co/chat?mode=ml-intern&prompt=Continue%20fine-tuning%20Raiff1982%2FCodette-Qwen4-35B-A3B-Codette-LoRA%20on%20more%20Codette%20data
- Blog o paper del autor: no disponible en la información proporcionada.
