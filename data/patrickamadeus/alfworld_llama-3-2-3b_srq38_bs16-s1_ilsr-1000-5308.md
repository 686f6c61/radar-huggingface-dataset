# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.1000.5308

## Resumen

alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.1000.5308 es un fine-tune completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para tareas de agente en entornos de texto, concretamente el benchmark ALFWorld (TextWorld con tareas domésticas). No es un modelo de propósito general nuevo, sino un checkpoint intermedio de un entrenamiento supervisado (SFT) orientado a resolver tareas multi-paso mediante razonamiento y reflexión sobre las propias acciones.

El modelo se publica como snapshot en el paso 1.000 de un schedule de 5.308 pasos, es decir, aproximadamente 0,38 épocas sobre 42.457 filas de entrenamiento. La receta combina 21.335 filas expertas del dataset público osunlp/early-experience con 21.122 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de alternativas del propio modelo base y sus resultados reales, filtradas posteriormente con el modelo base.

Es relevante para quien investiga agentes basados en LLM y aprendizaje por experiencia imaginada: el autor publica el checkpoint intermedio junto con la configuración exacta, hashes del dataset y commit de git, lo que facilita reproducibilidad y estudio de la dinámica de entrenamiento. El modelo reporta una tasa de éxito de 78,9 en 128 episodios del split seen de ALFWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tune completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (no LoRA) de Llama-3.2-3B-Instruct, un transformer decoder-only de 3.606 millones de parámetros. El entrenamiento se realizó con LlamaFactory SFT en bf16, con paged AdamW de 8 bits, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, longitud máxima de 4.096 tokens y semilla 1. El batch efectivo es de 16 filas por paso, donde un paso equivale a una actualización del optimizador.

La etapa 1 (ILSR, paso 1.000 de 5.308) mezcla y baraja 21.335 filas expertas del dataset osunlp/early-experience (alfworld/expert_sft.jsonl) con 21.122 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de las alternativas generadas por el propio modelo base y sus resultados reales, filtradas con el modelo base según las decisiones D-108 y D-122 del proyecto. El checkpoint publicado corresponde a 0,38 épocas sobre las 42.457 filas. La innovación metodológica principal es el uso de "experiencia imaginada": reflexiones sintéticas sobre trayectorias alternativas y sus desenlaces reales, en lugar de solo demostraciones expertas.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a la resolución de tareas domésticas en entornos TextWorld.
- Planificación de acciones secuenciales en entornos de agente con observaciones textuales (habitaciones, objetos, contenedores).
- Reflexión sobre alternativas de acción y sus resultados, habilidad inducida por las filas de reflexión del dataset de entrenamiento.
- Fine-tune especializado en el formato de interacción de ALFWorld; no se declaran capacidades generales adicionales.
- Soporte de tool calling / function calling: no disponible en la model card.
- Soporte de agentes y razonamiento multi-paso: sí, es el propósito central del modelo (50 pasos por episodio en la evaluación).
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Capacidades de código y matemáticas: no evaluadas ni declaradas en la información disponible.

## Casos de uso

- Investigación en agentes LLM para entornos de texto: el checkpoint sirve como referencia reproducible para estudiar el efecto del entrenamiento con experiencia imaginada frente a SFT solo con expertos, gracias a la publicación de configuración, hashes y commit.
- Reproducción de experimentos de ALFWorld: permite reanudar o comparar curvas de aprendizaje en el paso 1.000 frente a checkpoints posteriores del mismo schedule.
- Evaluación de técnicas de reflexión sintética: las filas de reflexión generadas por Qwen3.8-27B-FP8 y filtradas con el modelo base son un artefacto reutilizable para analizar calidad de datos sintéticos en tareas de agente.
- Baseline para ablaciones de fine-tune completo en modelos de 3B: al ser un full fine-tune con hiperparámetros documentados, sirve como punto de comparación frente a variantes LoRA o QLoRA.
- Estudio de dinámica de entrenamiento intermedio: el snapshot en el 38% del schedule permite analizar qué habilidades emergen antes de completar el entrenamiento.
- Prototipado de asistentes domésticos simulados: el modelo puede integrarse en simuladores tipo TextWorld para validar pipelines de agente antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en el update 1.000 de 5.308 | 78,9 de tasa de éxito |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 9-12 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se publican cuantizaciones oficiales, habría que generarlas).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 y en tarjetas con 6-8 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere convertir los safetensors a GGUF), así como transformers con PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld seen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38 (este) | 3,6B | 4.096 | 78,9 (128 episodios, 50 pasos) | llama3.2 | Hugging Face, 27 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| osunlp/early-experience (datos expertos) | no aplica (dataset) | no aplica | no disponible | según dataset | Hugging Face |

No se dispone de resultados de benchmarks de modelos comparables en la información proporcionada; la comparación con el modelo base y con otros fine-tunes de ALFWorld no puede cuantificarse.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000 de 5.308), no un modelo final; su rendimiento puede mejorar con el entrenamiento completo y no debe tratarse como versión de producción.
- Especializado en ALFWorld y en el formato de interacción de TextWorld; el rendimiento fuera de ese dominio no está evaluado y probablemente sea limitado.
- Riesgo de alucinación en observaciones o acciones no presentes en el entorno; no se documentan mitigaciones específicas.
- No se declaran idiomas soportados; se heredan implícitamente del modelo base, pero no hay evaluación multilingüe.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar los términos antes de cualquier despliegue comercial.
- Solo se publican pesos; el estado del optimizador queda en la máquina de entrenamiento, lo que limita la reanudación exacta del entrenamiento desde este checkpoint.
- No se publican cuantizaciones oficiales; cualquier GGUF o versión cuantizada sería generada por terceros y sin validación del autor.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Llama 3.2, hereda los sesgos del modelo base, no evaluados aquí.
- El dataset de reflexión fue generado por Qwen3.8-27B-FP8 y filtrado con el modelo base; posibles sesgos o errores de ese proceso pueden propagarse al fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.1000.5308
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset experto: https://huggingface.co/datasets/osunlp/early-experience
