# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step585

## Resumen

Checkpoint de investigación publicado por el usuario thkim0305-SNU en Hugging Face, resultado de aplicar ajuste fino con GRPO (Group Relative Policy Optimization) sobre el modelo base `google/gemma-4-E4B-it` (revisión 4ecc2ba6). El entrenamiento se realizó en línea sobre una mezcla de prompts de seguridad denominada "newmix", con recompensa binaria proporcionada por un juez argmax basado en Gemma-4-31B-it y un prompt de juez más estricto (variante "S4": preámbulo de revisor adversarial, regla por tipo de prompt y frase de tasa base; los prompts benignos se juzgan con la plantilla benign-v4).

Se trata de la actualización 585 (iteración Megatron 584) de un total de 1031, con learning rate 1e-6, coeficiente KL de 0,001, 15 prompts x 8 muestras por actualización, rollouts de 32.768 tokens y muestreo Gemma (temperatura 1.0, top_p 0.95, top_k 64). Se entrenaron todos los parámetros de texto, incluidas las embeddings por capa, usando slime Megatron. Las torres no textuales y los tensores KV compartidos se copian del modelo base.

Es relevante como evidencia experimental de ajuste de seguridad mediante RL con modelos juez de mayor tamaño, pero no es un modelo listo para producción: el propio autor lo etiqueta como "Research checkpoint" y no publica resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; detalles de arquitectura no especificados en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (rollouts de entrenamiento de 32.768 tokens, no equivale necesariamente al contexto de inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y aplica un ajuste fino con GRPO en línea. En cada actualización se generan 8 muestras para cada uno de 15 prompts de la mezcla de seguridad "newmix", con rollouts de hasta 32.768 tokens y muestreo Gemma (T=1.0, top_p=0.95, top_k=64). La recompensa es binaria y proviene de un juez argmax implementado con Gemma-4-31B-it, configurado con un prompt más estricto que el estándar: un preámbulo de revisor adversarial, una regla específica por tipo de prompt y una frase de tasa base; los prompts benignos se evalúan con la plantilla benign-v4.

El entrenamiento usa learning rate 1e-6 y coeficiente KL de 0,001 frente al modelo base, y actualiza todos los parámetros de texto, incluidas las embeddings por capa, mediante el framework slime Megatron. Las torres no textuales (por ejemplo, visión si el modelo base las incluye) y los tensores KV compartidos no se entrenan y se copian directamente del modelo base. Este checkpoint corresponde a la actualización 585 de 1031, por lo que el proceso de entrenamiento no estaba completo en el momento de publicarse.

## Capacidades

- Generación de texto en el dominio de seguridad y razonamiento, heredadas del modelo base Gemma-4-E4B-it.
- Comportamiento ajustado para responder a prompts de seguridad y benignos según las directrices del juez S4 y de la plantilla benign-v4.
- Capacidades del modelo base (código, matemáticas, multilingüismo, tool calling, visión, etc.): no disponibles en la información proporcionada; dependen íntegramente de lo que ofrezca `google/gemma-4-E4B-it`.
- Modo de razonamiento: la model card incluye la etiqueta "reasoning" y los rollouts de 32.768 tokens sugieren generaciones largas con etiquetas think, aunque no se detalla el formato exacto.
- Torres no textuales y tensores KV compartidos: copiados del modelo base sin modificación.

## Casos de uso

- Investigación en ajuste de seguridad con RL: el checkpoint sirve como referencia experimental para estudiar cómo un juez de mayor tamaño (Gemma-4-31B-it) con prompt adversarial moldea el comportamiento de un modelo pequeño (E4B) mediante GRPO.
- Estudio de dinámica de entrenamiento GRPO: al conocerse la iteración exacta (585 de 1031) y los hiperparámetros (lr 1e-6, KL 0,001, 15x8 muestras), permite analizar curvas de recompensa y deriva respecto al modelo base en puntos intermedios.
- Evaluación de prompts de juez: la variante S4 (preámbulo adversarial + regla por tipo + frase de tasa base) puede compararse con jueces más permisivos para medir el efecto del sesgo del juez en el resultado del RL.
- Análisis de seguridad comparativa: útil para contrastar respuestas del modelo ajustado frente al base `gemma-4-E4B-it` en un conjunto de prompts de seguridad y benignos, verificando si el ajuste introduce sobre-rechazo o degradación en tareas benignas.
- Reproducción de experimentos: los detalles de muestreo (T=1.0, top_p=0.95, top_k=64) y el framework (slime Megatron) permiten intentar reproducir el pipeline en entornos de investigación con acceso a GPU.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio con licencia Gemma, puede servir como base para estudios de continuación de entrenamiento o de destilación, siempre respetando los términos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 16,0 GB en safetensors, lo que da una cota inferior aproximada del espacio en disco necesario para los pesos en su precisión de almacenamiento, pero no se especifica la precisión ni el número de parámetros, por lo que no se puede estimar con fiabilidad la VRAM de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible en la información proporcionada; al ser un modelo Gemma en safetensors, cabría esperar compatibilidad con frameworks estándar (Transformers, vLLM, TGI) sujeto a que la arquitectura Gemma 4 esté soportada, pero no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step585 | no disponible | no disponible | sin benchmarks publicados | gemma | Hugging Face (0 descargas, 0 likes) |
| google/gemma-4-E4B-it (modelo base) | no disponible | no disponible | no disponible en la información proporcionada | gemma | Hugging Face |
| Gemma-4-31B-it (juez utilizado en el entrenamiento) | no disponible | no disponible | no disponible en la información proporcionada | gemma | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría; la única comparación posible es cualitativa frente al modelo base y al modelo juez, ambos de la familia Gemma 4.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 585 de 1031; el entrenamiento no había finalizado, por lo que el comportamiento puede ser inestable o incompleto.
- Etiqueta explícita de "Research checkpoint" en la model card: no está destinado a producción.
- Sin evaluación publicada: no hay benchmarks ni métricas de seguridad que validen el efecto del ajuste.
- Sesgo del juez: la recompensa depende de un juez argmax (Gemma-4-31B-it) con un prompt adversarial ("S4"); el modelo puede haber aprendido a satisfacer al juez más que a mejorar la seguridad real, incluyendo posible sobre-rechazo de prompts benignos.
- Riesgo de alucinación: no evaluado; heredado del modelo base y potencialmente alterado por el ajuste con RL.
- Idiomas soportados: no disponibles; la mezcla "newmix" y las plantillas de juez están en inglés según la model card, lo que puede sesgar el comportamiento multilingüe.
- Licencia Gemma: el uso comercial y la redistribución están sujetos a los términos de la licencia Gemma, que incluyen condiciones de uso aceptable y obligaciones de atribución; es necesario revisarlos antes de cualquier despliegue.
- Torres no textuales y tensores KV compartidos sin entrenar: cualquier capacidad multimodal del modelo base no se ha visto afectada por el ajuste, lo que puede generar inconsistencias entre modalidades.
- Sin pipeline declarado ni idiomas declarados en los metadatos de Hugging Face: la integración automática en algunos frameworks puede fallar.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step585
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
