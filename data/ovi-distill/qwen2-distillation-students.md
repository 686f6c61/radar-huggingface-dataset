# ovi-distill/qwen2-distillation-students

## Resumen

`ovi-distill/qwen2-distillation-students` es un repositorio de artefactos de investigación del proyecto ovi-distill, centrado en destilación on-policy de modelos de lenguaje. No se trata de un modelo único, sino de una colección de decenas de ejecuciones de entrenamiento (runs) que contienen estudiantes destilados a partir de `Qwen/Qwen2-0.5B-Instruct` usando como profesor `Qwen/Qwen2-1.5B-Instruct`. Cada run se nombra como `<grupo>__<celda>__s<semilla>` y almacena el estudiante en formato Hugging Face dentro de `global_step_<N>/actor/huggingface/`.

El propósito declarado por el autor es permitir la reevaluación de los experimentos, no ofrecer un modelo listo para producción. Se comparan variantes de destilación: GKD con divergencia KL top-k (`gkd_fkl_topk`), baselines de gradiente de política (`pg_rkl_k1` con y sin clipping) y variantes del método OVI (`ovi`) con diferentes formulaciones (expectation, entropy, stochastic) y valores de chi (0, 0.2). También se incluyen barridos de learning rate (1e-6, 3e-6, 3e-7) y semillas (0, 1, 2).

El repositorio ocupa 80,5 GB e incluye no solo los pesos finales, sino también estado de entrenamiento: configuración FSDP, metadatos LoRA, críticos aprendidos (`q_head.pt`, `value_critic.pt`), datos (`data.pt`) y shards de reanudación. Los pesos se subieron byte a byte tal como estaban en el servidor del proyecto, en float32 o bfloat16 según el run, por lo que el dtype real debe leerse de la cabecera de safetensors y no de `config.json`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 0,5B (modelo estudiante base: Qwen2-0.5B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos en float32 o bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato Hugging Face, subcarpeta `global_step_<N>/actor/huggingface`) |

## Arquitectura y entrenamiento

Los estudiantes son copias de `Qwen/Qwen2-0.5B-Instruct`, un transformer decoder-only denso de 0,5 mil millones de parámetros. El profesor es `Qwen/Qwen2-1.5B-Instruct`, de la misma familia y arquitectura. El entrenamiento se realiza mediante destilación on-policy, donde el estudiante genera trayectorias y se alinea con la distribución del profesor.

Se exploran varios algoritmos y configuraciones: GKD con divergencia KL sobre el top-128 de logits (`gkd_fkl_topk`), baselines de policy gradient con KL invertida y k=1 (`pg_rkl_k1`) con y sin clipping, y el método OVI en variantes expectation, entropy y stochastic, con parámetros chi de 0 y 0,2. Los learning rates barridos son 1e-6, 3e-6 y 3e-7, con semillas 0, 1 y 2 para medir varianza. Algunos runs usaron LoRA (fusionado en los pesos finales) y otros entrenamiento completo; el repositorio incluye críticos aprendidos (`q_head.pt`, `value_critic.pt`) y metadatos de entrenamiento (`fsdp_config.json`, `lora_train_meta.json`).

## Capacidades

- Generación de texto en inglés y otros idiomas heredados de Qwen2-0.5B-Instruct (no se detallan idiomas concretos).
- Razonamiento básico y respuesta a instrucciones, al estar inicializado desde un modelo Instruct.
- Generación de código y matemáticas a nivel de un modelo de 0,5B (capacidad limitada por el tamaño).
- Soporte de conversación multi-turno mediante plantilla de chat de Qwen2.
- No se documenta soporte de tool calling, function calling ni modo agente en la información proporcionada.
- No se documenta capacidad de visión, audio ni modo de razonamiento extendido.
- Los runs están pensados para reevaluación experimental, no para uso directo.

## Casos de uso

- Reevaluación de experimentos de destilación: cargar cada run con `AutoModelForCausalLM.from_pretrained` y reproducir las métricas del proyecto ovi-distill para validar los resultados publicados.
- Estudio de métodos de destilación on-policy: comparar GKD, policy gradient con KL invertida y OVI bajo las mismas condiciones (mismo profesor, mismo estudiante, mismas semillas) para analizar qué algoritmo converge mejor.
- Análisis de varianza entre semillas: los runs con semillas 0, 1 y 2 permiten medir la estabilidad de cada configuración y detectar si las diferencias entre métodos son significativas.
- Investigación sobre barridos de learning rate: los runs `A_lr_sweep__*` permiten estudiar sensibilidad al learning rate en destilación on-policy con estudiantes de 0,5B.
- Reproducción de críticos aprendidos: los ficheros `q_head.pt` y `value_critic.pt` permiten inspeccionar o reutilizar los críticos entrenados en experimentos de RL/destilación.
- Base para experimentos propios: partir de un estudiante destilado de 0,5B como inicialización para nuevas investigaciones de destilación o fine-tuning con recursos limitados.
- Docencia e investigación académica: usar el conjunto de runs como material de estudio de técnicas de destilación con modelos pequeños que caben en una GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia de un estudiante de 0,5B: aproximadamente 1 GB en bfloat16 (solo pesos), 2-3 GB con activaciones y caché KV para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en bfloat16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con 4 GB o más.
- Opciones de despliegue: transformers (carga directa desde subcarpeta), vLLM, TGI, llama.cpp u Ollama si se convierte a GGUF (la conversión no está documentada en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota: el repositorio completo ocupa 80,5 GB por incluir todos los runs y estados de entrenamiento; para inferencia solo se necesita descargar la subcarpeta `global_step_<N>/actor/huggingface` del run deseado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ovi-distill/qwen2-distillation-students | 0,5B | No disponible (heredado de Qwen2-0.5B) | Apache-2.0 | Hugging Face (artefacto de investigación) |
| Qwen/Qwen2-0.5B-Instruct | 0,5B | 32.768 tokens (según documentación de Qwen2) | Apache-2.0 | Hugging Face |
| Qwen/Qwen2-1.5B-Instruct | 1,5B | 32.768 tokens (según documentación de Qwen2) | Apache-2.0 | Hugging Face |
| Qwen/Qwen2-0.5B | 0,5B | 32.768 tokens (según documentación de Qwen2) | Apache-2.0 | Hugging Face |

La comparativa de rendimiento entre estos modelos no está disponible en la información proporcionada. Los estudiantes de este repositorio parten de Qwen2-0.5B-Instruct y se destilan desde Qwen2-1.5B-Instruct, por lo que su rendimiento esperado está entre ambos, pero no se han publicado métricas concretas.

## Limitaciones y advertencias

- El autor indica explícitamente que estos artefactos no están ajustados para ningún uso ("they are not tuned for any use"); son material de investigación para reevaluación.
- Riesgo de alucinación y degradación de calidad propio de un modelo de 0,5B destilado con learning rates muy bajos (1e-6 a 3e-6) y sin ajuste posterior.
- El dtype real de los pesos debe leerse de la cabecera de safetensors: `config.json` declara bfloat16 tanto para pesos en float32 como en bfloat16, lo que puede causar confusión al cargar.
- Los archivos se subieron byte a byte sin normalizar precisión; algunos runs tienen pesos en float32 y otros en bfloat16.
- El repositorio incluye estado de entrenamiento (shards FSDP, críticos, datos) que no es necesario para inferencia y aumenta el tamaño de descarga a 80,5 GB.
- No hay información sobre sesgos, idiomas soportados ni evaluación de seguridad en la documentación proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero al ser artefactos de investigación sin validación, no se recomienda su despliegue en producción sin evaluación previa.
- Algunos runs no completaron sus shards de reanudación FSDP (`*_world_size_*_rank_*.pt`), lo que puede indicar entrenamientos interrumpidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ovi-distill/qwen2-distillation-students
- Modelo estudiante base: https://huggingface.co/Qwen/Qwen2-0.5B-Instruct
- Modelo profesor: https://huggingface.co/Qwen/Qwen2-1.5B-Instruct
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos del proyecto ovi-distill.
