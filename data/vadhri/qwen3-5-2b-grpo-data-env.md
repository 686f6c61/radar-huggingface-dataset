# vadhri/qwen3.5-2b-grpo-data-env

## Resumen

`vadhri/qwen3.5-2b-grpo-data-env` es un ajuste fino del modelo base `Qwen/Qwen3.5-2B` de Qwen, publicado por el usuario vadhri. Se trata de un modelo multimodal de tipo image-text-to-text entrenado con GRPO (Group Relative Policy Optimization) mediante la librería TRL, en el marco de un curso de agentes de entrenamiento (`training-agents-course`) y sobre el entorno OpenEnv.

El modelo tiene 2.213.241.664 parámetros (~2,2 mil millones) según los metadatos del Hub y un tamaño de repositorio de 8,9 GB. Resuelve el problema de ajustar un modelo pequeño de visión y lenguaje a tareas de decisión secuencial mediante refuerzo, usando un script de entrenamiento concreto (`scripts/unit5/train_grpo_data.py`) y una configuración explícita: 40 pasos máximos, 4 prompts por paso, 8 generaciones por prompt, tasa de aprendizaje 1e-06 y semilla 42.

Su relevancia es limitada y experimental: es un artefacto de curso con 0 descargas y 0 likes, sin licencia declarada ni idiomas especificados, lo que lo hace útil como referencia reproducible de un pipeline GRPO sobre un modelo de 2B, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) heredada de Qwen/Qwen3.5-2B; no se detalla en la model card |
| Parametros totales | 2.213.241.664 (~2,2 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin variantes GGUF declaradas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un modelo de 2,2 mil millones de parámetros con pipeline `image-text-to-text`, es decir, capaz de recibir imágenes y texto y generar texto. La model card no describe la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención ni codificador visual), por lo que esos datos no están disponibles.

El entrenamiento se realizó con GRPO usando TRL, según la model card, con el script `scripts/unit5/train_grpo_data.py` y los siguientes hiperparámetros: 40 pasos máximos, 4 prompts por paso, 8 generaciones por prompt, tasa de aprendizaje 1e-06 y semilla 42. El autor indica que la evaluación debe hacerse frente al modelo base con `scripts/unit5/evaluate_data.py`. No se especifican el volumen de datos de entrenamiento, la composición del dataset, ni si hubo fases previas de SFT o RLHF. Las etiquetas del repositorio (`openenv`, `grpo`, `trl`, `training-agents-course`) indican que el ajuste está orientado a entornos de agentes y toma de decisiones.

## Capacidades

- Generación de texto condicionada por imágenes (pipeline image-text-to-text).
- Razonamiento multimodal de entrada: el modelo recibe imagen y texto y produce texto.
- Ajuste específico para tareas de entorno y agentes, derivado del uso de GRPO con OpenEnv.
- Conversación multi-turno: el repositorio está etiquetado como `conversational`.
- Compatibilidad con endpoints de inferencia: etiqueta `endpoints_compatible`.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento explícito: no disponible.

## Casos de uso

- Reproducción de experimentos GRPO: sirve como punto de partida para replicar el pipeline de `scripts/unit5/train_grpo_data.py` con los mismos hiperparámetros (40 pasos, 4 prompts por paso, 8 generaciones) y comparar curvas de recompensa frente al modelo base.
- Evaluación comparativa frente a Qwen3.5-2B: el propio autor propone usar `scripts/unit5/evaluate_data.py` para medir si el ajuste GRPO mejora la tarea objetivo respecto al modelo sin ajustar.
- Docencia y formación en RL para agentes: el modelo ilustra un caso completo de GRPO con TRL sobre un modelo de 2B con entrada multimodal, adecuado para demostraciones en cursos.
- Prototipado de agentes sobre entornos OpenEnv: la etiqueta `openenv` sugiere su uso en bucles de decisión donde un agente recibe observaciones (posiblemente con imagen) y emite acciones textuales.
- Experimentos de bajo coste en GPU consumer: con 2,2 B de parámetros, el modelo cabe en GPUs de gama alta de consumo en cuantización de 16 bits o inferior, lo que facilita iterar sin infraestructura de clúster.
- Base para ajustes posteriores con SFT o DPO: al estar en formato safetensors y con `transformers`, puede cargarse como checkpoint intermedio para continuar el entrenamiento con otras técnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,4 GB en pesos completos en bf16/fp16 (2,2 B × 2 bytes por parámetro), más overhead de activaciones y caché KV; en cuantización de 8 bits bajaría a unos 2,2 GB y en 4 bits a unos 1,1 GB (estimación basada en el número de parámetros, no en datos publicados por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 con margen; RTX 4090, RTX 3090, A100 o H100 son suficientes y sobradas para inferencia.
- Cabe en GPU consumer: sí, en tarjetas de 8 GB o más en bf16 y en tarjetas de 6 GB o más si se cuantiza.
- Opciones de despliegue: `transformers` es la librería declarada y la única confirmada por la model card; el repositorio solo publica safetensors, sin variantes GGUF, por lo que llama.cpp u Ollama requerirían conversión previa.
- Latencia y throughput estimados: no disponibles.
- Entrenamiento: el script de GRPO usa 8 generaciones por prompt y 4 prompts por paso, lo que implica varias pasadas de inferencia por paso; para reproducirlo en local conviene una GPU con al menos 24 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| vadhri/qwen3.5-2b-grpo-data-env | ~2,2 B | no disponible | no disponible | Hub, 0 descargas | Ajuste GRPO de curso sobre Qwen3.5-2B, multimodal |
| Qwen/Qwen3.5-2B | ~2,2 B | no disponible | no disponible | Hub (modelo base oficial) | Modelo base sin ajuste GRPO; pipeline image-text-to-text |
| Otros ajustes GRPO de 2B | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas contrastadas en la informacion proporcionada |

La única comparación directa y verificable es con su propio modelo base `Qwen/Qwen3.5-2B`: mismo tamaño (~2,2 B) y misma modalidad de entrada, pero el ajuste GRPO está orientado a una tarea específica de entorno y no ha publicado métricas que demuestren mejora general.

## Limitaciones y advertencias

- Licencia no declarada: no queda claro si se permite uso comercial; esta es una advertencia crítica para cualquier uso en producción y obliga a consultar la licencia del modelo base Qwen3.5-2B antes de reutilizarlo.
- Idiomas no especificados: no se puede garantizar calidad multilingüe; cualquier uso en castellano debe validarse empíricamente.
- Contexto no disponible: no se conoce la longitud máxima de secuencia soportada.
- Riesgo de alucinación: inherente a modelos de 2B parámetros sin datos de evaluación publicados; resulta especialmente relevante en tareas factuales.
- Entrenamiento muy corto: 40 pasos máximos con 4 prompts por paso (160 prompts en total) indican un ajuste mínimo, probablemente insuficiente para un cambio sustancial de comportamiento fuera de la tarea concreta del curso.
- Artefacto experimental: 0 descargas, 0 likes, creado y actualizado el mismo día; no hay evidencia de comunidad ni de validación externa.
- Entorno de evaluación no público: no se detalla el contenido de `openenv` ni del entorno de recompensa, lo que dificulta reproducir el proceso y juzgar la validez de las recompensas.
- Compatibilidad de despliegue limitada: solo hay safetensors; desplegar en vLLM, llama.cpp u Ollama exige conversión o soporte específico no confirmado.
- Fechas inusuales en metadatos (creación 2026-12-28): conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vadhri/qwen3.5-2b-grpo-data-env
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper de GRPO: no disponible en la información proporcionada
- Repositorio del curso o scripts (`training-agents-course`, `scripts/unit5/train_grpo_data.py`): no disponible en la información proporcionada
- Documentación de TRL: no disponible en la información proporcionada
- Entorno OpenEnv: no disponible en la información proporcionada
