# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step1031

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step1031 es un checkpoint de investigación publicado por el usuario thkim0305-SNU (Universidad Nacional de Seúl) que aplica un ajuste fino con GRPO (Group Relative Policy Optimization) sobre el modelo mistralai/Ministral-3-8B-Reasoning-2512 de Mistral AI. El objetivo declarado es el entrenamiento en razonamiento de seguridad (safety reasoning), es decir, alinear al modelo para que razone de forma más segura ante peticiones sensibles, usando como señal de recompensa un juez binario basado en Mistral-Small-4 en modo argmax.

El modelo conserva la arquitectura Mistral3 multimodal del base (clase Mistral3ForConditionalGeneration, con torre de visión y proyector intactos) y sus 8.918.026.240 parámetros totales. El repositorio ocupa 17,9 GB en safetensors y se distribuye bajo licencia Apache 2.0. No es un modelo de producción: el propio autor lo etiqueta como checkpoint intermedio de investigación, sin descargas ni validación externa en el momento de redactar esta ficha.

Su relevancia es metodológica más que de rendimiento: documenta de forma explícita la receta de RL (learning rate 1e-6 constante, KL 0.001 respecto al init, batch de 15 prompts por 8 muestras, temperatura 1.0, top-p 0.95, truncamiento con recompensa 0) y permite reproducir o auditar un experimento de safety tuning sobre un modelo de razonamiento de 8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 multimodal (Mistral3ForConditionalGeneration), transformer con torre de visión y proyector |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Ministral-3-8B-Reasoning-2512) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el base admite cuantizaciones habituales, pero no se documentan aqui) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); incluye model-base-extra.safetensors con torre de visión y proyector sin cambios, y EXPORT.json con el registro de exportación |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512 (commit f92c85ca) y mantiene su arquitectura Mistral3 multimodal: un transformer de lenguaje de aproximadamente 8,9 mil millones de parámetros más una torre de visión y un proyector que, según la model card, permanecen como tensores originales del base (model-base-extra.safetensors). El ajuste se aplica sobre el modelo completo mediante GRPO, una variante de optimización por política con recompensas relativas dentro de grupos de muestras.

La receta de entrenamiento está documentada con detalle: 1031 actualizaciones (iteración Megatron 1030), learning rate constante de 1e-6, coeficiente KL de 0.001 respecto al modelo inicial, batch de 15 prompts con 8 muestras cada uno, muestreo con temperatura 1.0 y top-p 0.95, y un juez binario Mistral-Small-4 en modo argmax que asigna recompensa 0 a las respuestas truncadas. El conjunto de prompts es la mezcla denominada newmix y se emplea el system prompt de razonamiento (thinking) incluido en SYSTEM_PROMPT.txt. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas adicionales de SFT o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados de Ministral-3-8B-Reasoning, con modo de razonamiento explícito (etiquetas think) definido por el system prompt del base.
- Razonamiento orientado a seguridad: el ajuste GRPO busca que el modelo razone y responda de forma más segura ante prompts sensibles, según el objetivo declarado del autor.
- Procesamiento multimodal de entrada (imagen y texto) gracias a la torre de visión y al proyector conservados del modelo base.
- Generación de código y matemáticas: capacidad esperable del base de razonamiento, aunque no se documentan evaluaciones específicas en este checkpoint.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no documentadas específicamente para este checkpoint.

## Casos de uso

- Investigación en alineación y safety tuning: sirve como punto de comparación frente al base Ministral-3-8B-Reasoning para medir el efecto de GRPO con un juez binario sobre el comportamiento en seguridad, reproduciendo la receta (lr, KL, batch, muestreo) documentada en la model card.
- Auditoría de recetas de RL: el checkpoint permite aislar el efecto de 1031 actualizaciones con KL 0.001 y recompensa binaria, útil para estudiar estabilidad del entrenamiento y deriva respecto al init.
- Evaluación de jueces automáticos: al usar Mistral-Small-4 argmax como recompensa, el modelo es un caso práctico para analizar cómo un juez binario moldea el razonamiento del policy model y qué sesgos introduce.
- Filtrado y moderación de contenidos en pipelines internos: con validación previa, puede emplearse como componente de razonamiento para clasificar o reformular peticiones sensibles, aprovechando su entrenamiento específico en seguridad.
- Experimentos multimodales controlados: al mantener intacta la torre de visión, permite estudiar si el ajuste de seguridad en el lenguaje afecta a la interpretación de entradas imagen-texto sin reentrenar el encoder visual.
- Base para nuevas iteraciones de GRPO: el formato transformers y el registro EXPORT.json facilitan continuar el entrenamiento desde este paso 1031 con la misma configuración o variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad cuantitativas, y el repositorio no registra descargas ni validación externa.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): en torno a 17-18 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contextos moderados.
- Cuantización a 8 bits: aproximadamente 9-10 GB de pesos; a 4 bits, en torno a 5-6 GB, aunque no se documentan cuantizaciones oficiales de este checkpoint.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) viable en BF16 para contextos cortos o en cuantización para contextos mayores.
- GPU de consumo: cabe en RTX 4090 y, con cuantización agresiva, en GPUs de 12-16 GB, siempre que se utilice un runtime compatible con la arquitectura Mistral3 multimodal.
- Opciones de despliegue: transformers (clase Mistral3ForConditionalGeneration, formato nativo del repo); vLLM, TGI, llama.cpp u Ollama no están verificados para este checkpoint en la información disponible, y la parte multimodal puede requerir soporte específico.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantización y la longitud de las cadenas de razonamiento generadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-GRPO (este) | 8,92 B | no disponible | Safety tuning con GRPO sobre base de razonamiento | Apache 2.0 | Checkpoint de investigación, 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 | ~8 B | no disponible en la información proporcionada | Modelo base de razonamiento multimodal de Mistral AI | Apache 2.0 (según este repo) | Modelo oficial del base |
| Mistral-Small-4 | no disponible | no disponible | Modelo usado como juez binario en el entrenamiento | no disponible | Referenciado en la model card |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación intermedio: el autor lo describe como research checkpoint, sin garantías de calidad ni validación externa; no debe tratarse como un modelo listo para producción.
- Riesgo de alucinación: inherente a los modelos de razonamiento de esta escala; no se han publicado evaluaciones de fidelidad para este checkpoint.
- Sesgos conocidos: no documentados; el ajuste con un juez binario (Mistral-Small-4 argmax) puede heredar y amplificar los sesgos del juez y del dataset newmix.
- Riesgo de sobreajuste a la recompensa: con recompensa binaria y truncamiento penalizado, el modelo puede aprender atajos de formato o respuestas excesivamente cautas en lugar de razonamiento seguro genuino.
- Idiomas y contexto: no se especifican en la información disponible; conviene verificar el comportamiento multilingüe antes de usarlo fuera del inglés.
- Licencia Apache 2.0: permite uso comercial, pero al derivar del base de Mistral AI deben revisarse también los términos del modelo original y de los datos de entrenamiento no documentados.
- Reproducibilidad limitada: no se detalla la composición de newmix ni el volumen de tokens, lo que dificulta replicar exactamente el experimento.
- Compatibilidad de despliegue: al ser un modelo Mistral3 multimodal, algunos runtimes de inferencia pueden no soportar la totalidad de los tensores; verificar antes de integrar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step1031
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Documentación de Mistral AI: https://docs.mistral.ai/
