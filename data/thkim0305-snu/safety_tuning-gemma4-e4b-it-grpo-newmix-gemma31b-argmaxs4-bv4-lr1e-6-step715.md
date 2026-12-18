# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step715

## Resumen

Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step715 es un checkpoint de investigación derivado de google/gemma-4-E4B-it (revisión 4ecc2ba6), obtenido mediante un ajuste fino con GRPO (Group Relative Policy Optimization) en línea sobre una mezcla de prompts de seguridad denominada "newmix". El autor es thkim0305-SNU y el repositorio se publica bajo licencia Gemma.

El objetivo del ajuste es mejorar el comportamiento de seguridad y el razonamiento del modelo base mediante una recompensa binaria proporcionada por un juez argmax basado en Gemma-4-31B-it, con un prompt de juez más estricto ("S4": preámbulo de revisor adversarial, regla por tipo y frase de tasa base; los prompts benignos se evalúan con la plantilla benign-v4). El entrenamiento emplea lr 1e-6, KL 0.001, 15 prompts x 8 muestras por actualización, rollouts de 32.768 tokens, muestreo Gemma (T 1.0, top_p 0.95, top_k 64) y entrena todos los parámetros de texto, incluidas las embeddings por capa, con slime Megatron.

Se trata de la actualización 715 (iteración 714 de Megatron) de un total de 1031. Las torres no textuales y los tensores KV compartidos se copian del modelo base. Es un checkpoint de investigación, no un modelo final, y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (base google/gemma-4-E4B-it); torres no textuales y tensores KV compartidos copiados del modelo base |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; no debe inferirse del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los rollouts de entrenamiento usan 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se especifican cuantizaciones publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se ajusta con GRPO en línea, un método de optimización de política con refuerzo basado en recompensas grupales. La recompensa es binaria y la emite un juez argmax basado en Gemma-4-31B-it con el prompt "S4" (preámbulo de revisor adversarial, regla específica por tipo de prompt y frase de tasa base); los prompts benignos se juzgan con la plantilla benign-v4. La mezcla de prompts de seguridad utilizada es "newmix".

Hiperparámetros reportados: lr 1e-6, coeficiente KL 0.001, 15 prompts x 8 muestras por actualización, rollouts de 32.768 tokens, muestreo Gemma (T 1.0, top_p 0.95, top_k 64). Se entrenan todos los parámetros de texto, incluidas las embeddings por capa, con el framework slime sobre Megatron. El checkpoint corresponde a la actualización 715 (iteración 714 de Megatron) de 1031. Las torres no textuales y los tensores KV compartidos se copian sin cambios del modelo base.

## Capacidades

- Generación de texto y razonamiento heredados de Gemma-4-E4B-it.
- Comportamiento de seguridad reforzado mediante GRPO con juez binario argmax.
- Razonamiento de tipo "think" (el autor etiqueta el modelo con "reasoning"; no se detalla el formato de las etiquetas think).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas no están listados).
- Capacidades de visión, audio u otras modalidades: no disponibles; las torres no textuales se copian del modelo base, pero no se detalla su funcionamiento.
- Modo de pensamiento explícito: no disponible.

## Casos de uso

- Evaluación de investigación en alineación de seguridad: el checkpoint permite estudiar el efecto de GRPO con recompensa binaria de juez argmax sobre el comportamiento de rechazo y utilidad en prompts benignos, comparándolo con el modelo base y con otros checkpoints intermedios de la misma serie.
- Filtrado y moderación de contenido en pipelines de investigación: el modelo puede usarse como componente de clasificación o generación de respuestas seguras en entornos controlados, dado su ajuste específico con la mezcla newmix.
- Análisis de robustez ante prompts adversariales: el prompt de juez "S4" incluye un preámbulo de revisor adversarial y reglas por tipo, lo que permite evaluar cómo el modelo responde a entradas diseñadas para eludir salvaguardas.
- Estudio de dinámicas de entrenamiento con RL: al ser la actualización 715 de 1031, permite trazar curvas de recompensa, KL y tasas de rechazo a lo largo del entrenamiento.
- Generación de datos sintéticos de seguridad: el modelo puede producir pares de prompt-respuesta etiquetados como seguros o inseguros para construir datasets de entrenamiento o evaluación.
- Comparación de checkpoints en ablaciones: al compartir base y configuración, se puede usar para aislar el efecto de hiperparámetros (lr, KL, tamaño de grupo) frente a otros checkpoints de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 16,0 GB en safetensors, pero el recuento de parámetros no está verificado y no debe inferirse de ese dato.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step715 | no disponible | no disponible | no disponible | gemma | Hugging Face (0 descargas, 0 likes) |
| google/gemma-4-E4B-it (modelo base) | no disponible | no disponible | no disponible | gemma | Hugging Face |
| Otros checkpoints de la misma serie GRPO | no disponible | no disponible | no disponible | gemma | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto, rendimiento o disponibilidad con alternativas concretas.

## Limitaciones y advertencias

- Es un checkpoint de investigación intermedio (actualización 715 de 1031), no un modelo final; su comportamiento puede no representar el resultado completo del entrenamiento.
- No se han publicado benchmarks ni evaluaciones de rendimiento; no hay evidencia cuantitativa de mejora frente al modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Gemma 4, hereda los sesgos del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles; los idiomas soportados no están listados.
- Restricciones de licencia: la licencia es "gemma", con las condiciones y restricciones de uso comercial que establezca la licencia Gemma; no se detallan en la información proporcionada.
- El ajuste se realizó con un juez automático (Gemma-4-31B-it) y un prompt de juez concreto ("S4"); el comportamiento puede estar sobreajustado a ese criterio de recompensa.
- Las torres no textuales y los tensores KV compartidos se copian del modelo base sin ajuste, por lo que su comportamiento no se ha modificado.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir del tamaño del repo.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step715
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
