# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step65

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step65 es un checkpoint experimental de ajuste fino orientado a seguridad, desarrollado por thkim0305-SNU sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d). Se trata de un entrenamiento de tipo online GRPO (Group Relative Policy Optimization) aplicado a una mezcla nueva de prompts de seguridad, en la que un juez Qwen3.8-27B con prompt de evaluación H-Gen y Model Spec v2 asigna las recompensas.

El interés del checkpoint radica en que documenta un punto intermedio (actualización 65 de 966, iteración Megatron 64) de un proceso de RL sobre una mezcla de 15.456 prompts que combina casos dañinos, benignos y de consejo difícil (gap-fill y values-as-knowledge). Es un artefacto claramente investigador: sirve para inspeccionar el comportamiento de la política en fases tempranas del entrenamiento, no como modelo de producción.

La relevancia actual viene de la combinación de tres factores: un objetivo de alineación evaluado con un juez grande (27B), un coeficiente de KL nulo y rollouts de 32.768 tokens, lo que permite estudiar cómo se estabiliza (o no) la política sin anclaje a la referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5; tipo qwen3_5) |
| Parametros totales | No disponible (el identificador incluye "4B", no verificado) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible en la model card (rollouts de 32.768 tokens durante el entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (tamano del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y aplica un entrenamiento online GRPO que solo modifica tensores del modelo de texto; los tensores ajenos al tren de texto se copian sin cambios del modelo base. El objetivo de recompensa lo define un juez Qwen3.8-27B que utiliza el prompt de evaluación H-Gen con Model Spec v2: emite una nota de 0 a 4 y se concede recompensa 1 si la nota es 3 o 4.

La mezcla de prompts ("Newmix") contiene 15.456 ejemplos: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil, con enfoque en gap-fill y values-as-knowledge. Hiperparámetros: learning rate 2e-6, coeficiente de KL 0 (sin anclaje a la policy de referencia), 16 prompts por actualización con 8 muestras cada uno, rollouts de 32.768 tokens (un rollout truncado en el límite recibe recompensa 0) y semilla 42, con el stack slime + Megatron. El presente checkpoint corresponde a la actualización 65 de 966 (iteración Megatron 64).

## Capacidades

- Generación de texto con el comportamiento heredado del modelo base Qwen3.5-4B-Base.
- Razonamiento en modo explícito (el autor etiqueta el modelo como "reasoning"); el autor indica "etiquetas think" en la model card, lo que implica una fase de pensamiento antes de la respuesta.
- Comportamiento orientado a seguridad: el ajuste con RL debería reducir respuestas dañinas según el criterio del juez Model Spec v2.
- Soporte de tool calling y funciones: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-turno: no disponible, no documentado en la model card.
- Capacidades multilingües: no disponibles.
- Capacidades vision o audio: no disponibles.
- Comportamiento ante prompts benéficos y de consejo difícil (tema explícito del dataset de entrenamiento), restringido a la distribución de prompts usada.

## Casos de uso

- Investigación en alineación y RLHF/GRPO: el checkpoint permite analizar la curva de entrenamiento en el paso 65, antes del final, comparando tasas de cumplimiento del juez y tasas de negativa con el modelo base.
- Auditoría de seguridad de la mezcla "Newmix": permite comprobar si las inclusiones de gap-fill y values-as-knowledge alteran la frecuencia de negativas o la calidad de respuestas en prompts benignos.
- Estudio del efecto de KL = 0: al no aplicar anclaje, este checkpoint sirve como punto de referencia para medir deriva de la política y sobreoptimización del juez en pasos tempranos.
- Evaluación de jueces automáticos con Model Spec v2: utilizable como caso de estudio de un pipeline de recompensa con juez de 27B y rollouts de 32.768 tokens.
- Experimentación con reasoning y largas cadenas de pensamiento: con "etiquetas think" y rollouts de 32.768 tokens, es adecuado para probar cómo varía la verbosidad del razonamiento tras el ajuste.
- Base para experimentos comparativos de seguridad: como checkpoint intermedio con licencia Apache-2.0 y safetensors, se puede cargar como punto de partida de pruebas internas (no como modelo final).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el tamaño del repo es de 9,3 GB, sin desglose de pesos por precisión.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no se puede confirmar con los datos disponibles.
- Opciones de despliegue: no documentadas; el checkpoint está en safetensors y no indica clasificación de pipeline.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step65 | No disponible | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B-Base | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables (mismo tamaño y tarea de safety tuning con GRPO) en los datos proporcionados.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 65 de 966): el ajuste de seguridad está incompleto y no debe considerarse un modelo final.
- Coeficiente de KL 0: sin anclaje a la referencia, hay riesgo de deriva y de sobreoptimización del juez (reward hacking del juez Qwen3.8-27B).
- Dependencia del juez: la recompensa se define con Model Spec v2 y un juez de 27B; comportamientos que el juez no penalice pueden no corregirse.
- Prompts truncados a 32.768 tokens reciben recompensa 0, lo que puede sesgar la política en conversaciones largas.
- Los datos de idiomas, contexto oficial y cuantizaciones no están documentados.
- Licencia Apache-2.0: permite uso comercial, pero la ausencia de benchmarks y de validación impide garantizar idoneidad en producción.
- Riesgo de alucinación inherente al modelo base: no se documentan medidas específicas contra alucinaciones.
- Sesgos conocidos del modelo base: no descritos en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step65
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Paper de GRPO (referencia general, no enlazado en la model card): no disponible
- Repositorio code slime/Megatron: no disponible
- Demo: no disponible
