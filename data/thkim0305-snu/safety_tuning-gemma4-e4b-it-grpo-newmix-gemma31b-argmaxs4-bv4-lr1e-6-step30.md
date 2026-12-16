# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step30

## Resumen

Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step30 es un checkpoint de investigación publicado por el usuario thkim0305-SNU, consistente en un ajuste fino mediante GRPO (Group Relative Policy Optimization) en línea del modelo base google/gemma-4-E4B-it (revisión 4ecc2ba6). El objetivo declarado es el tuning de seguridad sobre una mezcla de prompts de seguridad denominada "newmix", utilizando como recompensa un juez binario de tipo argmax basado en Gemma-4-31B-it con un prompt de juez más estricto (variante "S4").

El entrenamiento emplea un learning rate de 1e-6, coeficiente KL de 0.001, 15 prompts con 8 muestras por actualización, rollouts de 32.768 tokens y muestreo Gemma (temperatura 1.0, top_p 0.95, top_k 64). Se entrenan todos los parámetros de texto, incluidas las embeddings por capa, mediante el framework slime/Megatron. Este checkpoint corresponde a la actualización 30 (iteración Megatron 29) de un total de 1031, por lo que se trata de un estado intermedio de entrenamiento y no de un modelo final.

Su relevancia es metodológica: documenta una receta reproducible de alineamiento de seguridad con GRPO sobre un modelo Gemma 4 de tamaño E4B, con un esquema de recompensa basado en juez LLM y configuración de hiperparámetros detallada. No obstante, al ser un checkpoint intermedio con 0 descargas y 0 likes, no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); no se detalla en la información disponible |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los rollouts de entrenamiento usan 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-E4B-it (revisión 4ecc2ba6) |
| Metodo de ajuste | GRPO en línea con juez binario argmax (Gemma-4-31B-it, prompt "S4") |
| Framework de entrenamiento | slime / Megatron |
| Tamano del repositorio | 16,0 GB |
| Paso de entrenamiento | Actualización 30 (iteración Megatron 29) de 1031 |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo de la familia Gemma 4 en su variante E4B, y aplica un ajuste fino con GRPO en línea. En cada actualización se generan rollouts de 32.768 tokens a partir de 15 prompts con 8 muestras cada uno, usando los parámetros de muestreo propios de Gemma (temperatura 1.0, top_p 0.95, top_k 64). La recompensa proviene de un juez binario de tipo argmax implementado con Gemma-4-31B-it, configurado con el prompt "S4": un preámbulo de revisor adversarial, una regla por tipo de prompt y una frase de tasa base; los prompts benignos se evalúan con la plantilla benign-v4.

Se entrenan todos los parámetros de texto, incluidas las embeddings por capa, con un learning rate de 1e-6 y un coeficiente KL de 0.001 frente al modelo base. Las torres no textuales y los tensores KV compartidos se copian directamente del modelo base, es decir, no se actualizan durante el ajuste. El checkpoint corresponde a la actualización 30 de 1031, lo que indica que el proceso de entrenamiento no ha finalizado. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset "newmix".

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Gemma-4-E4B-it.
- Tuning específico de seguridad: el ajuste GRPO con juez adversarial está orientado a modificar el comportamiento del modelo ante prompts de seguridad y prompts benignos.
- Capacidades de razonamiento reforzadas mediante el esquema de recompensa; la model card incluye la etiqueta "reasoning".
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada; las torres no textuales se copian del modelo base sin ajuste.

## Casos de uso

- Investigación en alineamiento de seguridad: el checkpoint permite estudiar la evolución del comportamiento de seguridad de Gemma-4-E4B-it a lo largo de las actualizaciones GRPO, comparando la actualización 30 con el modelo base y con checkpoints posteriores de la misma ejecución.
- Reproducción de recetas de GRPO con juez LLM: los hiperparámetros documentados (lr 1e-6, KL 0.001, 15 prompts x 8 muestras, rollouts de 32.768 tokens, muestreo Gemma) permiten replicar el pipeline con slime/Megatron en otros modelos de la familia Gemma.
- Evaluación de prompts de juez adversariales: el esquema "S4" (preámbulo de revisor adversarial, regla por tipo y frase de tasa base) y la plantilla benign-v4 pueden reutilizarse para construir evaluadores de seguridad más estrictos en pipelines de red teaming.
- Análisis de dinámica de entrenamiento: al ser un checkpoint intermedio (30 de 1031), es útil para estudiar curvas de recompensa, deriva KL y posibles fenómenos de sobreajuste a la seguridad en fases tempranas del ajuste.
- Experimentos de ablación sobre embeddings por capa: dado que se entrenan las embeddings por capa y se congelan las torres no textuales y los tensores KV compartidos, el checkpoint sirve para aislar el efecto del ajuste en los parámetros de texto.
- Base para ajustes posteriores de seguridad: puede emplearse como punto de partida para continuar el entrenamiento GRPO o aplicar DPO/SFT adicional sobre datos de seguridad, siempre que se respete la licencia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 16,0 GB en safetensors, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: no se documentan en la información disponible; al tratarse de un checkpoint de investigación con pesos safetensors, sería necesario verificar la compatibilidad con frameworks de inferencia antes de usarlo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-GRPO-...-step30 | no disponible | no disponible | GRPO en línea con juez Gemma-4-31B-it (S4) | gemma | Hugging Face, checkpoint intermedio (30/1031), 0 descargas |
| google/gemma-4-E4B-it | no disponible | no disponible | Modelo base instruct | gemma | Hugging Face (modelo base oficial) |
| Gemma-4-31B-it (usado como juez) | no disponible | no disponible | Modelo base instruct de mayor tamaño | gemma | Hugging Face (referenciado en la model card) |

No se dispone de datos de benchmarks ni de parámetros verificados para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 30 de 1031, por lo que el proceso de entrenamiento no ha concluido y su comportamiento puede ser inestable o incompleto.
- Modelo de investigación: la propia model card lo etiqueta como "Research checkpoint"; no hay evidencia de validación en producción.
- Sin métricas de evaluación: no se publican benchmarks ni resultados de seguridad que cuantifiquen el efecto del ajuste.
- Riesgo de alucinación: no evaluado en la información disponible; al heredar el comportamiento del modelo base, persiste el riesgo habitual de generación de contenido incorrecto.
- Sesgos conocidos: no documentados en la información disponible; el ajuste con un juez adversarial puede introducir sesgos específicos hacia los criterios del prompt "S4".
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe más allá de la del modelo base.
- Restricciones de licencia: licencia "gemma", que impone condiciones de uso (incluida la política de uso prohibido de Google) que deben revisarse antes de cualquier uso comercial.
- Torres no textuales y tensores KV compartidos congelados: cualquier capacidad multimodal del modelo base no se ha ajustado y puede no reflejar el tuning de seguridad.
- Recuento de parámetros no verificado: no se debe inferir tamaño de pesos, VRAM ni requisitos de despliegue a partir de los 16,0 GB del repositorio.
- Sin descargas ni likes: no hay señal de adopción ni de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step30
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Juez referenciado en la model card: Gemma-4-31B-it (no se proporciona URL en la información disponible)
- Framework de entrenamiento citado: slime / Megatron (no se proporciona URL en la información disponible)
