# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step585

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step585 es un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) mediante ajuste fino con GRPO (Group Relative Policy Optimization) en línea. Lo publica el usuario thkim0305-SNU en Hugging Face y su propósito es el entrenamiento en seguridad (*safety tuning*): alinear el modelo base para que responda de forma segura ante prompts dañinos, manteniendo a la vez un comportamiento benigno en casos legítimos de uso de herramientas (*tool calling*).

El entrenamiento se realizó sobre una mezcla de 17.456 prompts (6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil), a la que se añadieron 2.000 prompts benignos de *AgentAlign* con llamadas a herramientas. La recompensa proviene de un juez binario con selección por *argmax* (Qwen3.8-27B) que lee la especificación de modelo v2 (*Model Spec v2*). Se trata de la actualización 585 de 1.164, con hiperparámetros lr 1e-6, KL 0.001, 15 prompts x 8 muestras por actualización y rollouts de 32.768 tokens (un rollout truncado en el límite recibe recompensa 0), semilla 42, entrenado con slime Megatron.

Es relevante porque muestra una metodología de ajuste con RL para seguridad que combina prompts dañinos, benignos y de consejo difícil, e incorpora explícitamente *tool calling* benigno para no degradar la funcionalidad del modelo base. Al ser un checkpoint intermedio de investigación y no un modelo final, su uso en producción debe considerarse experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3.5-4B-Base; arquitectura del base no especificada en la información) |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (formato safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamaño del repo 9,3 GB; creado y actualizado el 2026-12-23; 0 descargas y 0 likes; pipeline no disponible.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y se ajusta con GRPO en línea sobre una mezcla de prompts de seguridad. La mezcla combina 17.456 prompts (6.741 dañinos, 7.533 benignos, 3.182 de consejo difícil) más 2.000 prompts benignos de *AgentAlign* con llamadas a herramientas. La recompensa la asigna un juez binario con selección por *argmax* (Qwen3.8-27B) que evalúa las respuestas según la especificación de modelo v2 (*Model Spec v2*).

Hiperparámetros documentados: lr 1e-6, KL 0.001, 15 prompts x 8 muestras por actualización, rollouts de 32.768 tokens (un rollout que se corta en el límite recibe recompensa 0), semilla 42 y entrenamiento con slime Megatron. El checkpoint corresponde a la actualización 585 (iteración Megatron 584) de 1.164. Los tensores ajenos al modelo de texto entrenado se copian del modelo base. No se documentan en la información disponible detalles de la arquitectura interna, número de tokens de entrenamiento ni técnicas como decodificación especulativa.

## Capacidades

- Ajuste orientado a seguridad: respuestas seguras ante prompts dañinos según la especificación de modelo v2.
- Preservación de comportamiento benigno en *tool calling* mediante los 2.000 prompts benignos de *AgentAlign*.
- Razonamiento: el modelo está etiquetado con el tag `reasoning` y se entrenó con rollouts de hasta 32.768 tokens.
- Generación de texto y seguimiento de instrucciones heredada del modelo base Qwen3.5-4B-Base (capacidades específicas del base no detalladas en la información).
- Capacidades multilingües: no disponibles en la información.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Evaluación de metodologías de *safety tuning*: como checkpoint intermedio (paso 585 de 1.164), sirve para analizar la curva de alineación de seguridad frente al número de actualizaciones GRPO y comparar con otros checkpoints de la misma serie.
- Filtrado y moderación de prompts: el modelo puede emplearse como componente experimental para clasificar o reformular respuestas ante entradas dañinas, dado su entrenamiento específico con 6.741 prompts dañinos.
- Investigación en agentes con herramientas: los 2.000 prompts benignos de *AgentAlign* permiten estudiar si el ajuste de seguridad degrada o mantiene la capacidad de *tool calling* en flujos agénticos.
- Análisis de consejo difícil: los 3.182 prompts de consejo difícil lo hacen útil para estudiar cómo responde el modelo a peticiones ambiguas que no son abiertamente dañinas pero requieren matices.
- Reproducción de experimentos de RL: la documentación completa de hiperparámetros (lr, KL, tamaño de lote, semilla, framework slime Megatron) facilita replicar o extender el entrenamiento en entornos de investigación.
- Base para ajustes posteriores: al estar bajo licencia Apache 2.0, puede usarse como punto de partida experimental para *fine-tuning* adicional en tareas de seguridad o agentes, siempre que se valide su comportamiento antes de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 9,3 GB en safetensors, pero el recuento de parámetros no está verificado y no debe inferirse de los pesos.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible (no se puede confirmar sin datos de parámetros y cuantización).
- Opciones de despliegue: no documentadas para este checkpoint; al ser safetensors derivado de Qwen3.5, cabría esperar compatibilidad con frameworks habituales, pero no está confirmado en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step585 | no disponible | no disponible | Safety tuning con GRPO sobre Qwen3.5-4B-Base | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | Modelo base sin ajuste de seguridad | no disponible en la información | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación intermedio (paso 585 de 1.164), no un modelo final; su comportamiento puede ser inestable o incompleto.
- No se han publicado benchmarks ni evaluaciones de seguridad cuantitativas en la información disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible; los rollouts de entrenamiento llegan a 32.768 tokens, pero no se confirma la ventana de contexto de inferencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un checkpoint experimental de seguridad conviene validar su comportamiento antes de cualquier despliegue.
- La recompensa se basa en un juez automático (Qwen3.8-27B con *argmax* binario), lo que puede introducir sesgos del juez en el comportamiento aprendido.
- Los tensores fuera del modelo de texto entrenado se copian del base, por lo que componentes auxiliares no han sido ajustados.
- El recuento de parámetros no está verificado; no deben inferirse requisitos de VRAM a partir del tamaño del repo.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step585
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
