# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step1040

## Resumen

El modelo `Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step1040` es un checkpoint de investigación publicado por el usuario thkim0305-SNU. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) en línea sobre el modelo base `Qwen/Qwen3.5-4B-Base` (revisión 1001bb4d), orientado a seguridad y razonamiento. El autor lo describe como un checkpoint de investigación sin garantías de producción.

El ajuste se realizó sobre una mezcla de prompts de seguridad (relleno de huecos y valores como conocimiento) con 2.000 prompts adicionales de AgentAlign de llamadas a herramientas de tipo benigno. El conjunto total contiene 17.456 prompts (6.741 dañinos, 7.533 benignos y 3.182 de consejos difíciles). La recompensa proviene de un juez binario argmax (Qwen3.8-27B) que lee Model Spec v2.

Este checkpoint corresponde a la actualización 1040 (iteración 1039 de Megatron) de un total de 1.164. Los tensores fuera del modelo de texto entrenado se copian del modelo base. El autor lo etiqueta explícitamente como checkpoint de investigación, lo que condiciona su uso en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con soporte de razonamiento (según el modelo base Qwen3.5-4B-Base; detalles exactos no disponibles) |
| Parametros totales | Aproximadamente 4B (según el nombre del modelo base Qwen3.5-4B-Base; recuento real no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada; los rollouts de entrenamiento usaron 32.768 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (heredados del modelo base Qwen3.5-4B-Base, sin especificar) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B-Base` (revisión 1001bb4d) y ha sido ajustado mediante GRPO en línea. El entrenamiento usó la mezcla de prompts de seguridad Newmix (relleno de huecos más valores como conocimiento) con 2.000 prompts AgentAlign benignos de tool calling, sumando 17.456 prompts: 6.741 dañinos, 7.533 benignos y 3.182 de consejos difíciles.

La recompensa se calcula con un juez binario argmax implementado por Qwen3.8-27B que interpreta Model Spec v2. Hiperparámetros: learning rate de 1e-6, coeficiente KL de 0.001, 15 prompts x 8 muestras por actualización, rollouts de 32.768 tokens (un rollout truncado al límite recibe recompensa 0), semilla 42, framework slime Megatron. El checkpoint corresponde a la actualización 1040 (iteración 1039) de 1.164. Los tensores fuera del modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generación de texto y razonamiento (etiquetas think presentes en la model card, según el modelo base y la preparación para razonamiento).
- Seguridad conversacional alineada con Model Spec v2 mediante recompensa binaria de un juez.
- Ajuste específico para manejar mezclas de prompts benignos, dañinos y de consejos difíciles.
- Soporte de tool calling (se añadieron 2.000 prompts AgentAlign benignos de llamadas a herramientas durante el entrenamiento).
- Capacidades multilingües: no especificadas; heredadas del modelo base Qwen3.5-4B-Base.
- Modo de razonamiento extendido: no confirmado explícitamente en la información proporcionada.

## Casos de uso

- Filtrado y moderación de contenido en pipelines de inferencia: el modelo ha sido optimizado con recompensa de un juez que aplica Model Spec v2, lo que permite usarlo como generador principal o como generador candidato en procesos de clasificación de respuestas dañinas frente a benignas.
- Evaluación de sistemas de agentes con tool calling: la inclusión de 2.000 prompts AgentAlign benignos permite evaluar si el modelo mantiene la capacidad de llamar a herramientas sin degradarse en contextos de seguridad.
- Investigación en alineación con GRPO: el checkpoint es un punto intermedio reproducible (semilla 42, lr 1e-6, 1.164 actualizaciones) útil para comparar curvas de recompensa frente a otros pasos del mismo entrenamiento.
- Generación de datos sintéticos anotados por seguridad: puede utilizarse para producir conversaciones etiquetadas como dañinas, benignas o de consejo difícil que sirvan como material de entrenamiento o evaluación en proyectos de safety.
- Base para ajustes posteriores específicos de dominio: al ser Apache-2.0 y partir de Qwen3.5-4B-Base, se puede continuar el ajuste con SFT o DPO sobre dominios concretos manteniendo el sesgo de seguridad adquirido.
- Sistemas de asesoramiento conversacional con control de riesgo: la mezcla de 3.182 prompts de consejos difíciles apunta a que el modelo puede gestionar consultas ambiguas o sensibles con un comportamiento más controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 9,3 GB, y el modelo base es de tipo 4B; una estimación razonable en fp16 sería de unos 8-10 GB de VRAM, aunque no se ha verificado el recuento de parámetros.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; por tamaño aparente del modelo base podría ejecutarse en GPUs de consumo con cuantización, pero no se aportan datos que lo confirmen.
- Opciones de despliegue: no especificadas en la información proporcionada (formato de pesos safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay datos de benchmarks ni de comparativas publicadas en la información disponible, por lo que no se puede comparar objetivamente el rendimiento con alternativas. Como referencia estructural, el modelo base `Qwen/Qwen3.5-4B-Base` (Apache-2.0) es el punto de partida y cualquier comparación debería hacerse frente a ese modelo y a otros checkpoints del mismo proceso de entrenamiento.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO (este) | ~4B (no verificado) | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | ~4B | No disponible | Apache-2.0 | Hugging Face |
| Alternativas de la categoría | No disponibles | No disponibles | No disponibles | No disponibles |

## Limitaciones y advertencias

- El autor lo etiqueta explícitamente como "research checkpoint", sin garantías de uso en producción.
- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no evaluado; al tratarse de un ajuste con GRPO centrado en recompensa binaria, no hay datos publicados sobre fidelidad factual.
- Limitaciones de contexto o idioma: no documentadas; los idiomas soportados aparecen como no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución, pero el autor no ofrece garantía sobre la idoneidad del checkpoint para dicho uso.
- Caveat de producción: los rollouts de entrenamiento se truncaron a 32.768 tokens con recompensa 0 al alcanzar el límite, lo que puede penalizar respuestas largas; además, los tensores fuera del modelo de texto entrenado se copian del base, por lo que el ajuste afecta solo a una parte del modelo.
- El recuento de parámetros no está verificado y el repositorio ocupa 9,3 GB, por lo que cualquier estimación de VRAM debe confirmarse antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step1040
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
