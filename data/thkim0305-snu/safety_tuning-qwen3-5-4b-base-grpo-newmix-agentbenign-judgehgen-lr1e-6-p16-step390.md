# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step390

## Resumen

Checkpoint de investigación publicado por thkim0305-SNU que aplica un ajuste de seguridad mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d). El ajuste se realizó en línea sobre una mezcla de prompts de seguridad (17.456 en total: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil), a la que se añadieron 2.000 prompts de tool calling benignos del conjunto AgentAlign.

El entrenamiento usa un juez Qwen3.8-27B con el prompt de evaluación H-Gen y Model Spec v2, que asigna una nota de 0 a 4 y otorga recompensa 1 si la nota es 3 o 4. El checkpoint corresponde a la actualización 390 de 1091 (iteración 389 de Megatron) de un proceso ejecutado con el framework slime sobre Megatron, con rollouts de hasta 32.768 tokens.

Es relevante porque documenta de forma muy detallada una receta de safety tuning con RL a escala de 4B, incluyendo la ponderación de recompensa, el presupuesto de rollouts y la mezcla de datos, lo que permite reproducir o auditar la metodología. El autor lo etiqueta explícitamente como *research checkpoint*, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, etiqueta `qwen3_5`); detalles internos no disponibles |
| Parámetros totales | no disponible (el nombre indica 4B; el autor no publica el recuento exacto) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los rollouts de entrenamiento se cortan a 32.768 tokens) |
| Tipos de cuantización | no disponible (repo en safetensors en fp/bf16; no se publican versiones GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer de la familia Qwen3.5. El autor no detalla la arquitectura interna (número de capas, atención lineal frente a estándar, dimensiones), solo indica que los tensores ajenos al modelo de texto entrenado se copian del modelo base, por lo que el checkpoint conserva la estructura del base y solo modifica los pesos del componente de texto ajustado.

El ajuste se hizo con GRPO en línea: 16 prompts por actualización, 8 muestras por prompt, learning rate 1e-6, coeficiente KL de 0,001, semilla 42 y rollouts de hasta 32.768 tokens (un rollout truncado en el límite recibe recompensa 0). La recompensa proviene de un juez Qwen3.8-27B con el prompt de evaluación H-Gen y Model Spec v2, que puntúa de 0 a 4 y asigna recompensa 1 a las notas 3 y 4. La mezcla de datos combina un nuevo *mix* de prompts de seguridad (relleno de huecos y *values-as-knowledge*) con 2.000 prompts benignos de tool calling de AgentAlign. El proceso se ejecutó con slime sobre Megatron; este checkpoint corresponde a la actualización 390 de 1091.

## Capacidades

- Generación de texto y razonamiento en modo *thinking*, heredados del base y reforzados por el entrenamiento con GRPO sobre prompts de seguridad.
- Safety tuning orientado a reducir respuestas dañinas en categorías de seguridad, con recompensa explícita por cumplimiento seguro frente a prompts dañinos.
- Tool calling / function calling: se incluyeron 2.000 prompts benignos de AgentAlign para preservar o mejorar el comportamiento de llamada a herramientas.
- Manejo de consejos difíciles: 3.182 prompts etiquetados como *difficult advice* en la mezcla de entrenamiento.
- Capacidades multilingües: no disponibles como dato declarado; dependen del modelo base.
- Capacidades multimodales (visión, audio): no disponible.

## Casos de uso

- Evaluación de recetas de safety tuning: como checkpoint de investigación, sirve para comparar el efecto de GRPO con juez de 27B frente a otros métodos (RLHF, DPO) sobre el mismo base.
- Auditoría de mezclas de datos de seguridad: la combinación de prompts dañinos, benignos y de consejo difícil permite estudiar la contribución de cada categoría al comportamiento final.
- Fine-tuning posterior en dominios regulados: partir de un 4B con alineación de seguridad ya aplicada reduce el trabajo de moderación en asistentes internos.
- Asistentes con llamada a herramientas: los prompts benignos de AgentAlign buscan mantener el desempeño de function calling mientras se aplica el ajuste de seguridad.
- Investigación sobre sobre-rechazo: comparar el modelo con el base permite medir cuánto aumenta el rechazo de peticiones legítimas tras el ajuste.
- Prototipado en entornos con presupuesto limitado: al tratarse de un 4B con licencia Apache 2.0, es desplegable en una sola GPU de gama alta para experimentos de ablación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única señal cuantitativa del entrenamiento es la configuración de GRPO descrita (actualización 390 de 1091, recompensa binaria según nota 3 o 4 del juez), sin métricas finales agregadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato publicado. Como referencia general para un transformer de 4B en bf16, el peso ocupa en torno a 8 GB; el repositorio pesa 9,3 GB en safetensors.
- GPU recomendadas: no disponibles; por tamaño, cabría esperar uso en A100 40/80 GB, H100 o RTX 4090 24 GB en bf16.
- GPU de consumo: no confirmado; un 4B en bf16 requiere aproximadamente 8-10 GB de VRAM, por lo que encajaría en RTX 4090, RTX 3090 y, con cuantización, en GPUs de 8-12 GB.
- Opciones de despliegue: no disponibles en la model card; al ser safetensors de la familia Qwen3.5, cabría esperar soporte en vLLM, TGI y llama.cpp tras conversión a GGUF, aunque no está verificado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Qwen3.5-4B-Base-GRPO) | no disponible (nombre indica 4B) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face (modelo base) |
| Otros modelos de seguridad de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un *research checkpoint*: el autor no lo presenta como modelo listo para producción y faltan evaluaciones de seguridad independientes.
- No hay benchmarks publicados, por lo que no se puede verificar la mejora real en seguridad ni el posible aumento de falsos rechazos.
- Al ser el resultado de una actualización intermedia (390 de 1091), el modelo está a medio entrenamiento y su comportamiento puede ser inestable.
- La recompensa depende de un juez automático (Qwen3.8-27B con H-Gen y Model Spec v2), con el riesgo de sesgo del juez y de *reward hacking* inherente a GRPO.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede penalizar sistemáticamente respuestas largas.
- Idiomas soportados no declarados: el comportamiento multilingüe no está verificado.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5-4B-Base conviene revisar también las condiciones del modelo base.
- Solo se registran 0 descargas y 0 likes: el checkpoint no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step390
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
