# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step130

## Resumen

Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step130 es un checkpoint de investigación publicado por el usuario thkim0305-SNU en Hugging Face. Se trata de un ajuste fino por RL (GRPO en línea) del modelo base google/gemma-4-E4B-it, orientado a mejorar el comportamiento de seguridad del modelo mediante un juez binario argmax basado en Gemma-4-31B-it con un prompt de evaluación más estricto (denominado "S4").

El entrenamiento utiliza una mezcla de prompts de seguridad ("newmix"), con 15 prompts y 8 muestras por actualización, rollouts de 32.768 tokens, learning rate 1e-6, coeficiente KL de 0,001 y muestreo Gemma (temperatura 1.0, top_p 0.95, top_k 64). Se entrenan todos los parámetros de texto, incluidas las embeddings por capa, usando el framework slime sobre Megatron. Las torres no textuales y los tensores con KV compartida se copian del modelo base.

El checkpoint corresponde a la actualización 130 (iteración 129 de Megatron) de un total de 1031, por lo que es un artefacto intermedio de investigación y no un modelo final. Su relevancia radica en documentar una metodología reproducible de safety tuning con recompensas basadas en jueces LLM y en ofrecer un punto de partida para estudiar cómo el RL afecta al equilibrio entre seguridad y utilidad en modelos Gemma de tamaño pequeño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según el modelo base google/gemma-4-E4B-it); detalles internos no disponibles |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (los rollouts de entrenamiento alcanzan 32.768 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it (revisión 4ecc2ba6) y se somete a un ajuste fino con GRPO (Group Relative Policy Optimization) en línea. La recompensa proviene de un juez binario argmax implementado con Gemma-4-31B-it, configurado con un prompt de evaluación estricto ("S4") que incluye un preámbulo de revisor adversarial, una regla por tipo de prompt y una frase de tasa base; los prompts benignos se evalúan con la plantilla "benign-v4".

La mezcla de entrenamiento ("newmix") combina prompts de seguridad. Cada actualización emplea 15 prompts con 8 muestras cada uno, rollouts de hasta 32.768 tokens, learning rate de 1e-6, coeficiente KL de 0,001 y muestreo con temperatura 1.0, top_p 0.95 y top_k 64. Se entrenan todos los parámetros de texto, incluidas las embeddings por capa, mediante slime sobre Megatron. Las torres no textuales y los tensores con KV compartida permanecen congelados y se copian del modelo base. Este checkpoint es la actualización 130 (iteración 129 de Megatron) de 1031, por lo que el proceso de entrenamiento no había concluido.

## Capacidades

- Generación de texto y razonamiento (heredados del modelo base Gemma 4 E4B-it).
- Modo de razonamiento ("thinking"), según la etiqueta `reasoning` del modelo.
- Safety tuning: comportamiento orientado a respuestas seguras ante prompts dañinos o adversarios, entrenado con un juez estricto.
- Capacidades multilingües: no disponibles explícitamente; dependen del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades de visión u otras modalidades: no disponibles (se mencionan "non-text towers" copiadas del base, pero no se detalla su función).

## Casos de uso

- Investigación en safety tuning: el checkpoint permite reproducir y analizar el efecto de GRPO con recompensas de juez LLM sobre el comportamiento de seguridad de un modelo Gemma E4B, comparando iteraciones intermedias del proceso de entrenamiento.
- Evaluación de robustez ante prompts adversarios: gracias al prompt de juez "S4" (preamble adversarial + regla por tipo), el modelo puede usarse como sujeto de pruebas en benchmarks de jailbreak y ataques de ingeniería social.
- Estudio del equilibrio seguridad-utilidad: al ser un checkpoint intermedio (paso 130 de 1031), sirve para trazar curvas de degradación de utilidad frente a mejora de seguridad a lo largo del entrenamiento RL.
- Filtrado y moderación de contenido en pipelines de investigación: el modelo puede emplearse como clasificador generativo de respuestas potencialmente dañinas en entornos controlados de laboratorio.
- Desarrollo de metodologías de jueces LLM: el setup (Gemma-4-31B-it como juez binario argmax con plantillas benign/estricta) es reutilizable para diseñar recompensas en otros procesos de RLHF/GRPO.
- Base para ajustes posteriores: al conservar la arquitectura y las torres no textuales del modelo base, puede servir como punto de partida para experimentos de safety tuning con otras mezclas de datos o hiperparámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 16,0 GB en safetensors, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño real de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-GRPO-...-step130 | no disponible | no disponible | no disponible | gemma | Hugging Face (checkpoint de investigación) |
| google/gemma-4-E4B-it (modelo base) | no disponible | no disponible | no disponible | gemma | Hugging Face |
| Gemma-4-31B-it (usado como juez) | no disponible | no disponible | no disponible | gemma | Hugging Face |

No se dispone de datos comparativos de rendimiento ni de especificaciones detalladas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación intermedio: corresponde a la actualización 130 de 1031, por lo que no representa el modelo final del proceso de entrenamiento.
- Sesgos conocidos: no disponibles explícitamente; hereda los del modelo base google/gemma-4-E4B-it.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Limitaciones de contexto o idioma: no documentadas; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: licencia Gemma, con las condiciones de uso comercial y redistribución que establece dicha licencia; revisar los términos antes de cualquier uso en producción.
- Caveat de producción: el autor lo etiqueta explícitamente como "Research checkpoint"; no se recomienda su despliegue en producción sin una evaluación adicional.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para estimar requisitos de hardware.
- Las torres no textuales y los tensores con KV compartida no se entrenaron (se copiaron del base), lo que puede limitar el efecto del safety tuning en modalidades no textuales.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step130
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
