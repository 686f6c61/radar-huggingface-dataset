# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step325

## Resumen

Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step325 es un checkpoint de investigación derivado de google/gemma-4-E4B-it (revisión 4ecc2ba6) mediante ajuste fino con GRPO (Group Relative Policy Optimization) en línea. Lo desarrolla el usuario thkim0305-SNU y su objetivo es el alineamiento de seguridad: entrenar al modelo para responder de forma segura ante un mezcla de prompts de seguridad ("newmix"), usando como recompensa un juez binario argmax basado en Gemma-4-31B-it con un prompt de juez más estricto (variante "S4").

El entrenamiento emplea 15 prompts × 8 muestras por actualización, rollouts de 32.768 tokens, learning rate 1e-6, coeficiente KL de 0,001 y muestreo tipo Gemma (T 1.0, top_p 0.95, top_k 64), con todos los parámetros de texto entrenados, incluidas las embeddings por capa, sobre el framework slime Megatron. Este checkpoint corresponde a la actualización 325 (iteración 324 de Megatron) de un total de 1031, por lo que es un estado intermedio de un proceso de entrenamiento más largo.

Su relevancia es acotada pero clara: documenta una metodología reproducible de safety tuning con RL y un juez de mayor tamaño, un patrón cada vez más habitual para evaluar y reforzar el comportamiento seguro de modelos pequeños. Al ser un checkpoint de investigación con 0 descargas y 0 likes en el momento de la consulta, no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (familia E4B); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los rollouts de entrenamiento usan 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Gemma |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-E4B-it (revisión 4ecc2ba6) |
| Tamaño del repositorio | 16,0 GB |
| Etiquetas | safetensors, gemma4, safety, grpo, reasoning |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y aplica un ajuste fino con GRPO en línea sobre una mezcla de prompts de seguridad denominada "newmix". La recompensa la proporciona un juez binario argmax implementado con Gemma-4-31B-it, utilizando un prompt de juez endurecido ("S4"): preámbulo de revisor adversarial, regla específica por tipo de prompt y una frase de tasa base; los prompts benignos se evalúan con la plantilla "benign-v4".

Los hiperparámetros documentados son: learning rate 1e-6, coeficiente KL 0,001, 15 prompts × 8 muestras por actualización, rollouts de hasta 32.768 tokens y muestreo Gemma (temperatura 1.0, top_p 0.95, top_k 64). Se entrenan todos los parámetros de texto, incluidas las embeddings por capa, mediante slime Megatron. Las torres no textuales y los tensores con KV compartida se copian directamente del modelo base. Este checkpoint es la actualización 325 (iteración 324 de Megatron) de 1031.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Gemma 4 E4B-it; la etiqueta "reasoning" indica que el ajuste se orienta a comportamiento razonado.
- Safety tuning: el entrenamiento con GRPO y juez adversarial busca reforzar respuestas seguras ante prompts sensibles y de doble uso.
- Capacidades multimodales: no confirmadas en esta ficha; la model card menciona que las torres no textuales se copian del base, pero no detalla qué modalidades conserva el checkpoint.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de metodologías de safety tuning: el checkpoint permite reproducir y analizar el efecto de GRPO con un juez de 31B sobre un modelo pequeño, comparando la actualización 325 con el modelo base y con otras iteraciones del mismo run.
- Investigación en jueces automáticos: sirve para estudiar cómo un prompt de juez más estricto (S4, con preámbulo adversarial y regla por tipo) modifica la distribución de respuestas del modelo entrenado.
- Análisis de trayectorias de entrenamiento RL: al ser un estado intermedio (325 de 1031), es útil para inspeccionar la evolución de la política antes de la convergencia final.
- Base para experimentos de alineamiento con recompensa binaria: permite probar variantes de la mezcla de prompts o del coeficiente KL partiendo de un checkpoint ya ajustado.
- Estudio de regresión de capacidades: comparar el checkpoint con Gemma-4-E4B-it en tareas generales para medir cuánto degrada el safety tuning las capacidades originales.
- Prototipado interno de filtros de contenido: en entornos de laboratorio, usar el modelo como componente de clasificación o generación segura, siempre con validación humana y sin exposición directa a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de tasas de rechazo o seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (16,0 GB) corresponde a los pesos en safetensors, pero el recuento de parámetros no está verificado y no se debe inferir de ese dato.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan; al ser safetensors, sería compatible con frameworks que carguen ese formato, pero no hay confirmación en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-GRPO-...-step325 | No disponible | No disponible | Sin benchmarks publicados | Gemma | Checkpoint de investigación, 0 descargas |
| google/gemma-4-E4B-it (modelo base) | No disponible en esta ficha | No disponible | No disponible en esta ficha | Gemma | Público en Hugging Face |
| Gemma-4-31B-it (juez del entrenamiento) | 31B (según la model card) | No disponible | No disponible | Gemma | Público en Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de investigación: la propia model card lo etiqueta como "Research checkpoint" y corresponde a la iteración 325 de 1031, por lo que no representa el estado final del entrenamiento.
- Sin métricas: no hay benchmarks ni evaluaciones de seguridad publicadas que respalden su comportamiento.
- Riesgo de alucinación: no evaluado; al derivar de un modelo de 4B de la familia E4B, el riesgo es relevante en tareas de conocimiento.
- Sesgos: no documentados; el ajuste con un juez binario puede inducir sobre-rechazo de prompts benignos o, en sentido contrario, respuestas excesivamente permisivas según la calibración del juez.
- Idiomas y contexto: no disponibles; no se garantiza el comportamiento multilingüe ni la ventana efectiva tras el ajuste.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma, que imponen condiciones y restricciones de uso; conviene revisarlas antes de cualquier despliegue.
- Reproducibilidad: el entrenamiento depende de un juez externo (Gemma-4-31B-it) y de plantillas de prompt concretas ("S4", "benign-v4") que condicionan el comportamiento resultante.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step325
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Resultado de búsqueda web no relacionado con el modelo (guía de seguridad en criptomonedas): https://coinbureau.com/education/crypto-safety-protect-crypto
