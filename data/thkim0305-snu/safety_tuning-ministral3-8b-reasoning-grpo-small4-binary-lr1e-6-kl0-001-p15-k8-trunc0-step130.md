# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step130

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step130 es un checkpoint de investigación publicado por el usuario thkim0305-SNU en Hugging Face. Se trata de un ajuste fino del modelo mistralai/Ministral-3-8B-Reasoning-2512 mediante GRPO (Group Relative Policy Optimization) orientado a mejorar el comportamiento de seguridad y el razonamiento asociado a decisiones de rechazo o cumplimiento. El nombre del repositorio codifica la receta completa: tamaño de lote de 15 prompts por 8 muestras, learning rate 1e-6 constante, coeficiente KL de 0,001 respecto al modelo inicial, juez binario basado en Mistral-Small-4 en modo argmax y truncamiento con recompensa cero.

El checkpoint corresponde a la actualización 130 de un total previsto de 1031, por lo que el autor lo etiqueta explícitamente como intermedio y no como versión final. El modelo conserva la arquitectura Mistral3ForConditionalGeneration del modelo base, con 8.918.026.240 parámetros reales según los tensores safetensors, incluyendo la torre de visión y el proyector sin modificar (almacenados aparte en `model-base-extra.safetensors`). La licencia declarada es Apache 2.0, heredada del modelo base.

Su relevancia es doble: por un lado, documenta una receta reproducible de safety tuning con RL sobre un modelo de razonamiento de 8B; por otro, al ser un checkpoint intermedio con cero descargas y cero likes, debe tratarse como material de investigación, no como un modelo listo para producción. No se han publicado datos de benchmarks ni una evaluación de seguridad independiente en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral3 (Mistral3ForConditionalGeneration) con torre de visión |
| Parámetros totales | 8.918.026.240 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (más `model-base-extra.safetensors` para visión y proyector, y `EXPORT.json`) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512 (commit f92c85ca), un transformer denso de aproximadamente 8,9 mil millones de parámetros con capacidad multimodal gracias a una torre de visión y un proyector que en este checkpoint permanecen congelados y sin cambios respecto al base. El ajuste se realiza con GRPO, un algoritmo de optimización de política sin crítico separado que estima ventajas relativas dentro de grupos de muestras generadas para el mismo prompt. La configuración concreta es: 15 prompts por lote, 8 muestras por prompt, temperatura 1,0, top-p 0,95, learning rate 1e-6 constante y penalización KL de 0,001 frente a los pesos iniciales para limitar la deriva.

La señal de recompensa proviene de un juez binario implementado con Mistral-Small-4 en modo argmax, y las respuestas truncadas reciben recompensa cero, lo que actúa como regularizador implícito de longitud. El prompt de sistema empleado es el de razonamiento del modelo base (documentado en `SYSTEM_PROMPT.txt`). El conjunto de prompts de entrenamiento es la mezcla denominada "newmix". No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de SFT o DPO más allá del propio GRPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados de Ministral-3-8B-Reasoning-2512, con modo de razonamiento explícito (etiquetas think).
- Procesamiento de imágenes a través de la torre de visión del modelo base, que no ha sido modificada en este checkpoint.
- Razonamiento orientado a seguridad: clasificación implícita de peticiones y generación de rechazos o respuestas seguras, objetivo principal del ajuste GRPO.
- Generación de código y matemáticas: capacidad presumible por herencia del modelo base, aunque no se documenta evaluación específica en este checkpoint.
- Soporte multilingüe: no documentado en la información disponible; depende del modelo base.
- Tool calling y function calling: no documentado en la información disponible.
- Capacidades de agente y multi-step reasoning: no documentadas de forma específica para este checkpoint.

## Casos de uso

- Investigación en safety alignment: el checkpoint sirve como punto de comparación intermedio para estudiar la evolución de la política durante el entrenamiento GRPO con juez binario, gracias a que el nombre del repositorio codifica todos los hiperparámetros.
- Reproducción de recetas de RLHF/RL: equipos que quieran replicar el pipeline GRPO con recompensa de juez externo pueden usar este checkpoint y su configuración como referencia documentada.
- Evaluación de filtros de seguridad en pipelines de moderación: el modelo puede probarse como clasificador generativo de peticiones dañinas frente a benignas, midiendo tasa de rechazo y falsos positivos.
- Análisis de deriva respecto al modelo base: al mantener KL 0,001 frente a la inicialización, es útil para cuantificar cuánto cambia el comportamiento de seguridad con pocas actualizaciones (130 de 1031).
- Estudio de recompensas truncadas: el diseño que asigna recompensa cero a respuestas truncadas permite analizar cómo afecta la longitud de generación al aprendizaje de políticas seguras.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en formato transformers estándar, puede reutilizarse como punto de partida para ajustes específicos de dominio con requisitos de seguridad.
- Experimentación multimodal con salvaguardas: la torre de visión intacta permite estudiar si el ajuste de seguridad en texto se transfiere a entradas de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad cuantitativas para este checkpoint intermedio.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): en torno a 18 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto corto y 40-80 GB para contextos largos.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia en BF16 con lotes moderados; RTX 4090 (24 GB) puede ejecutar el modelo en BF16 con contexto limitado o en cuantización de 8 bits.
- GPU de consumo: sí cabe en RTX 4090 y RTX 3090 en cuantización de 8 bits o 4 bits, aunque no se publican pesos GGUF oficiales; sería necesario generarlos a partir de los safetensors.
- Opciones de despliegue: transformers con Mistral3ForConditionalGeneration (soporte nativo), vLLM y TGI si la versión instalada soporta la arquitectura Mistral3 multimodal; llama.cpp y Ollama requerirían conversión a GGUF no disponible en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning Ministral3-8B GRPO step130) | 8,92 B | no disponible | Safety tuning vía GRPO, multimodal | Apache 2.0 | Hugging Face, 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 (base) | ~8,9 B | no disponible | Razonamiento general, multimodal | Apache 2.0 | Hugging Face, modelo oficial |
| Mistral-Small-4 (usado como juez) | no disponible | no disponible | Modelo mayor usado como evaluador | no disponible | no disponible |

La comparación con alternativas de safety tuning específicas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 130 de 1031; el autor lo marca como investigación y no como versión final, por lo que su comportamiento de seguridad puede ser inestable o inconsistente.
- Sin evaluación independiente: no hay benchmarks ni auditoría de seguridad publicados; no debe asumirse que el ajuste GRPO elimina comportamientos dañinos.
- Riesgo de alucinación: inherente al modelo base y no mitigado de forma documentada por este ajuste.
- Sesgos: no documentados; se heredan los del modelo base y los del juez Mistral-Small-4 usado como recompensa, que puede introducir sesgos en la política aprendida.
- Idiomas y contexto: no se especifican límites de contexto ni cobertura lingüística para este checkpoint.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de Ministral-3-8B-Reasoning-2512 conviene verificar los términos del modelo base y de las dependencias (torre de visión).
- Uso en producción: desaconsejado sin una evaluación propia de seguridad, robustez y calidad; el nombre del repositorio incluye hiperparámetros y no sigue una convención de versionado estable.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step130
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Perfil del autor: https://huggingface.co/thkim0305-SNU
