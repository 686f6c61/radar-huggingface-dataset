# ngqtrung/M3OPD-Warmup-MOPD-9B

## Resumen

M3OPD-Warmup-MOPD-9B es un modelo multimodal de razonamiento (image-text-to-text) desarrollado por Nguyen Quang Trung y colaboradores, descrito en el paper "M3OPD-Reasoner: An Open Recipe for Post-Training Multimodal Reasoning with Multi-Teacher On-Policy Distillation" (arXiv:2611.23034). Se construye mediante ajuste fino supervisado (SFT) y posterior destilación on-policy multi-profesor sobre Qwen3.5-9B, partiendo de tres profesores especializados por dominio entrenados con el mismo pipeline de warm-up. El resultado es un estudiante MOPD que aprende a partir de sus propias respuestas a los prompts del dataset M3OPD-RL-193K.

El modelo resuelve el problema de obtener razonamiento multimodal de calidad sin depender de un único profesor ni de datos anotados masivamente: combina 1,35 millones de ejemplos SFT con 193.000 prompts de RL y una fase de destilación donde el estudiante genera sus propias trayectorias y recibe señal de tres profesores. Es relevante porque publica la receta completa (checkpoints, datasets y código) bajo licencia Apache 2.0, algo poco habitual en modelos de razonamiento multimodal.

Con 9.409.813.744 parámetros totales (aproximadamente 9,4 mil millones) y herencia directa de la arquitectura, tokenizer, processor y chat template de Qwen3.5-9B, el modelo se ejecuta en cualquier stack que soporte Qwen3.5-9B, incluyendo Transformers, vLLM y SGLang. El checkpoint publicado es el final de la receta M3OPD-Warmup.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.5-9B (image-text-to-text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (valor usado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B: un transformer multimodal con torre de visión y proyección a espacio de tokens de texto, tokenizer y chat template nativos. No se especifica en la información disponible si emplea atención lineal, decodificación especulativa u otras innovaciones de eficiencia; lo que sí se indica es que corre en Transformers, vLLM y SGLang sin modificaciones respecto al modelo base.

El entrenamiento sigue una receta en dos fases. Primero, un warm-up SFT sobre M3OPD-SFT-1.35M (1,35 millones de ejemplos). Después, una fase de destilación on-policy multi-profesor (MOPD): el estudiante parte de Qwen3.5-9B y aprende de tres profesores de dominio (M3OPD-Warmup-Teacher-*-9B) evaluando sus propias respuestas a los prompts de M3OPD-RL-193K, con los hiperparámetros de M3OPD-MOPD-9B. El entrenamiento y la evaluación usan el chat template nativo de Qwen3.5 con thinking habilitado, sin system prompt, y una línea de formato de respuesta tras la pregunta (por ejemplo, `Put your final answer within \boxed{}.`). No se detalla el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de los nombres y tamaños de los conjuntos publicados.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa imágenes y texto conjuntamente (pipeline image-text-to-text).
- Razonamiento multi-paso con modo thinking habilitado por defecto en el chat template nativo.
- Razonamiento matemático y de dominio científico, dado que la receta se apoya en profesores especializados por dominio.
- Formato de respuesta estructurado: entrenado para emitir la respuesta final dentro de `\boxed{}` cuando se le indica.
- Destilación on-policy: el modelo ha sido optimizado para generar trayectorias de razonamiento propias, no solo para imitar respuestas de profesor.
- Compatibilidad con tooling estándar: funciona en Transformers, vLLM y SGLang con el mismo processor y chat template que Qwen3.5-9B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Razonamiento sobre documentos con imágenes: el modelo puede recibir capturas, gráficos o diagramas junto con una pregunta y producir una cadena de razonamiento con respuesta final en `\boxed{}`, útil para evaluación automática de exámenes técnicos o informes.
- Asistencia en matemáticas y ciencias a nivel universitario: gracias al entrenamiento con profesores de dominio y al modo thinking, encaja en tutores que necesitan justificar cada paso y verificar el resultado final.
- Extracción de información estructurada de figuras y tablas: pipelines que combinan OCR con razonamiento visual para convertir gráficos en datos tabulares o respuestas numéricas verificables.
- Evaluación comparativa de recetas de post-entrenamiento: al publicarse todos los checkpoints intermedios y datasets, sirve como referencia reproducible para investigadores que estudian destilación on-policy y RL multimodal.
- Generación de explicaciones técnicas a partir de diagramas de arquitectura o esquemas de sistemas, con salida razonada y citable.
- Despliegue en infraestructura existente de Qwen3.5-9B: al compartir arquitectura y tokenizer, se puede sustituir el modelo base por este checkpoint en servicios vLLM o SGLang ya operativos con `--max-model-len 40960`, sin cambios en el cliente.
- Investigación en destilación multi-profesor: permite reproducir el pipeline MOPD usando los datasets M3OPD-SFT-1.35M y M3OPD-RL-193K y los profesores publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19 GB solo para pesos (9,41 mil millones de parámetros × 2 bytes), más overhead de KV cache y activaciones; en la práctica se recomienda al menos 24 GB para contexto corto y 40-48 GB para contextos largos.
- VRAM estimada en cuantización de 8 bits: alrededor de 10-12 GB para pesos; en 4 bits, alrededor de 6-7 GB, aunque no se confirman formatos de cuantización publicados para este checkpoint.
- GPU recomendadas: A100 40/80 GB o H100 para producción con contexto completo de 40.960 tokens; L40S o RTX 6000 Ada para despliegues de una sola GPU con contexto moderado.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto limitado, y en RTX 3090/4080 con cuantización de 8 o 4 bits si se generan pesos GGUF/AWQ a partir de los safetensors.
- Opciones de despliegue: vLLM (`vllm serve ngqtrung/M3OPD-Warmup-MOPD-9B --max-model-len 40960`), SGLang, Transformers; llama.cpp/Ollama requerirían conversión a GGUF, no confirmada en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M3OPD-Warmup-MOPD-9B | 9,41 B | 40.960 tokens (config. de despliegue) | Image-text-to-text | Apache 2.0 | Hugging Face, checkpoints y datasets publicados |
| Qwen3.5-9B (base) | ~9 B | no disponible en la informacion | Multimodal (según modelo base) | Apache 2.0 | Hugging Face |
| M3OPD-MOPD-9B | ~9 B | no disponible | Multimodal | Apache 2.0 | Hugging Face (misma colección) |
| M3OPD-Warmup-Teacher-*-9B | ~9 B | no disponible | Multimodal | Apache 2.0 | Hugging Face (profesores de dominio) |

La comparación relevante es interna a la colección M3OPD-Reasoner: el checkpoint aquí descrito añade el warm-up SFT antes del MOPD respecto a M3OPD-MOPD-9B, y se distingue de los profesores por ser el estudiante final. No se dispone de datos de rendimiento comparativo entre estos checkpoints en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad o robustez para este checkpoint.
- Riesgo de alucinación inherente a modelos de razonamiento multimodal; el formato `\boxed{}` no garantiza corrección, solo estructura de salida.
- El modelo está entrenado y evaluado con thinking habilitado y sin system prompt; usarlo con otras configuraciones puede degradar el rendimiento.
- Cobertura de idiomas no documentada; no se debe asumir un rendimiento multilingüe equivalente al de Qwen3.5-9B sin validación.
- Contexto máximo efectivo no confirmado más allá del valor de 40.960 tokens usado en el ejemplo de vLLM.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y de los datasets de entrenamiento (M3OPD-SFT-1.35M y M3OPD-RL-193K), cuyas licencias no se detallan en la información disponible.
- Modelo de investigación con 88 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación en producción.
- No se confirman pesos cuantizados oficiales; cualquier cuantización sería una conversión de terceros.
- El repositorio ocupa 18,8 GB, lo que sugiere pesos en precisión alta; verificar el espacio antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/M3OPD-Warmup-MOPD-9B
- Paper: https://arxiv.org/abs/2611.23034
- Página del proyecto: https://ngquangtrung57.github.io/m3opd-reasoner-page/
- Código: https://github.com/ngquangtrung57/M3OPD-Reasoner
- Colección M3OPD-Reasoner: https://huggingface.co/collections/ngqtrung/m3opd-reasoner-6aed5164d151b6643a1b3b2d
- Dataset SFT: https://huggingface.co/datasets/ngqtrung/M3OPD-SFT-1.35M
- Dataset RL: https://huggingface.co/datasets/ngqtrung/M3OPD-RL-193K
- Checkpoint MOPD sin warm-up: https://huggingface.co/ngqtrung/M3OPD-MOPD-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
