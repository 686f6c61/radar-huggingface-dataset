# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step1031

## Resumen

Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step1031 es un checkpoint de investigación derivado de google/gemma-4-E4B-it mediante ajuste fino con GRPO (Group Relative Policy Optimization) online orientado a seguridad. Lo desarrolla el usuario thkim0305-SNU y se publica en Hugging Face con licencia Gemma. El objetivo es reforzar el comportamiento del modelo base ante prompts dañinos o adversarios, usando como recompensa un juez binario argmax basado en Gemma-4-31B-it con un prompt de evaluación más estricto (denominado "S4").

El entrenamiento emplea una mezcla de prompts de seguridad ("newmix"), rollouts de hasta 32.768 tokens, 15 prompts por actualización con 8 muestras cada uno, tasa de aprendizaje de 1e-6, coeficiente KL de 0,001 y muestreo tipo Gemma (temperatura 1,0, top_p 0,95, top_k 64). Se entrenan todos los parámetros de texto, incluidas las embeddings por capa, mediante el framework slime sobre Megatron. El checkpoint corresponde a la actualización 1031 de 1031 (iteración Megatron 1030).

Es relevante porque documenta una receta reproducible de alineamiento de seguridad con RL sobre un modelo Gemma 4 de la variante E4B, e incluye detalles poco habituales como el diseño del juez, la plantilla de evaluación para prompts benignos y la congelación de torres no textuales y tensores KV compartidos. Se trata de un checkpoint de investigación, no de un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (los rollouts de entrenamiento alcanzan 32.768 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it (revisión 4ecc2ba6) y aplica GRPO online sobre una mezcla de prompts de seguridad denominada "newmix". La recompensa proviene de un juez binario argmax implementado con Gemma-4-31B-it, configurado con un prompt más estricto ("S4": preámbulo de revisor adversario, regla por tipo de prompt y frase de tasa base); los prompts benignos se evalúan con la plantilla "benign-v4". La configuración de RL usa lr 1e-6, KL 0,001, 15 prompts x 8 muestras por actualización, rollouts de 32.768 tokens y muestreo Gemma (T 1,0, top_p 0,95, top_k 64).

El entrenamiento se ejecuta con slime sobre Megatron y actualiza todos los parámetros de texto, incluidas las embeddings por capa. Las torres no textuales y los tensores KV compartidos se copian del modelo base sin modificar. El checkpoint publicado corresponde a la actualización 1031 de 1031 (iteración Megatron 1030). No se detalla la composición del dataset "newmix", el número total de tokens de entrenamiento ni si hubo fases previas de SFT o DPO.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Gemma-4-E4B-it.
- Ajuste orientado a seguridad: rechazo o manejo más robusto de prompts dañinos y adversariales, según la señal del juez S4.
- Evaluación de prompts benignos con plantilla específica ("benign-v4") durante el entrenamiento, orientada a reducir falsos positivos de rechazo.
- Capacidades multimodales del modelo base potencialmente preservadas (las torres no textuales se copian del base), aunque no se documentan explícitamente.
- Soporte de tool calling, agentes, modo de razonamiento con etiquetas think y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineamiento de seguridad: el checkpoint sirve como referencia reproducible de una receta GRPO con juez argmax y prompt S4, útil para comparar variantes de recompensa y tasas de aprendizaje en modelos Gemma 4.
- Evaluación de robustez adversarial: permite medir cómo cambia la tasa de cumplimiento ante prompts dañinos antes y después del ajuste, usando el mismo juez Gemma-4-31B-it como referencia.
- Estudio de calibración de rechazos: al incluir plantilla benign-v4 para prompts benignos, es adecuado para analizar el equilibrio entre seguridad y utilidad (falsos rechazos).
- Ablaciones de hiperparámetros de RL: con lr 1e-6, KL 0,001 y 15x8 muestras por actualización documentados, se puede replicar y variar la configuración para estudiar estabilidad del entrenamiento.
- Análisis de rollouts largos: los rollouts de 32.768 tokens permiten estudiar comportamiento en cadenas de razonamiento extensas con etiquetas think.
- Base para experimentos de seguridad multimodal: al conservar las torres no textuales del modelo base, es un punto de partida para estudiar si el ajuste de texto afecta a entradas no textuales.
- Docencia y divulgación técnica: ejemplo concreto de pipeline slime + Megatron + GRPO con juez LLM para explicar alineamiento por RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 16,0 GB en safetensors, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño del modelo a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles en la información proporcionada (el entrenamiento usó slime sobre Megatron, no se documenta inferencia con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-GRPO-...-step1031 | google/gemma-4-E4B-it | GRPO online con juez Gemma-4-31B-it (S4) | Gemma | Hugging Face, checkpoint de investigación, 0 descargas |
| google/gemma-4-E4B-it | — | Instruct base | Gemma | Hugging Face, modelo oficial |
| Gemma-4-31B-it | — | Instruct base | Gemma | Hugging Face, usado como juez en este entrenamiento |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados en la información proporcionada, por lo que la comparativa se limita a base, tipo de ajuste, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un modelo listo para producción; el autor lo etiqueta explícitamente como "Research checkpoint".
- Licencia Gemma: el uso comercial está sujeto a los términos de la Gemma License, que deben revisarse antes de cualquier despliegue.
- Riesgo de alucinación: no evaluado en la información disponible; el ajuste GRPO sobre seguridad no garantiza reducción de alucinaciones.
- Sesgos conocidos: no documentados. El ajuste con un juez binario argmax puede introducir sesgos hacia el criterio del juez (Gemma-4-31B-it con prompt S4).
- Riesgo de sobre-rechazo: el entrenamiento con juez estricto puede aumentar falsos positivos en prompts benignos, aunque se usa plantilla benign-v4 para mitigarlo; no hay métricas publicadas.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe del ajuste.
- Longitud de contexto: no disponible; los rollouts de 32.768 tokens son de entrenamiento, no necesariamente el contexto máximo de inferencia.
- Capacidades multimodales: las torres no textuales se copian del base, pero no se documenta su comportamiento tras el ajuste.
- Sin descargas ni likes en el momento de la consulta; no hay validación comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step1031
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
