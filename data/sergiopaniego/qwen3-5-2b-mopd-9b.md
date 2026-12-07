# sergiopaniego/Qwen3.5-2B-MOPD-9B

## Resumen

Qwen3.5-2B-MOPD-9B es un ajuste fino del modelo Qwen/Qwen3.5-2B desarrollado por el usuario sergiopaniego, obtenido mediante destilación on-policy (MOPD, Multi-Objective Policy Distillation) usando Qwen/Qwen3.5-9B como profesor. El modelo resultante mantiene los 2.213.241.664 parámetros del estudiante original y está orientado a tareas de agente con uso de herramientas (tool use) y razonamiento multi-paso sobre entornos OpenEnv.

La relevancia de este modelo radica en su metodología: en lugar de entrenar un único experto por entorno y fusionarlos, se destila directamente desde un profesor más grande (9B) sobre episodios completos de agente en dos dominios (análisis de datos y generación de código). El resultado supera tanto al modelo base como a la fusión de expertos especializados, con mejoras notables en MBPP (de 0,408 a 0,688) y en tareas de análisis de datos (de 0,204 a 0,334).

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con la librería transformers y el pipeline image-text-to-text, aunque las tareas de entrenamiento son exclusivamente de texto. Está pensado para servir como modelo de lenguaje con vLLM usando la opción `--language-model-only`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B); pipeline image-text-to-text en Hugging Face |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de aproximadamente 2,2 mil millones de parámetros. Sobre esta base se aplica destilación on-policy (MOPD) en la que el estudiante ejecuta episodios completos de agente en dos entornos OpenEnv y el profesor Qwen/Qwen3.5-9B puntúa cada token generado por el estudiante. El conjunto de entrenamiento contiene un 50 % de filas de cada dominio, con 56 pasos de 32 filas por paso.

El entrenamiento se realizó con el ejemplo `mopd_environments` de TRL, que entrena un experto RL por entorno y los fusiona en un único agente mediante MOPD. En este caso, en lugar de usar los expertos como profesores, se empleó directamente Qwen3.5-9B como profesor en ambos dominios. El modelo se entrenó con el modo de razonamiento desactivado (`enable_thinking=False`), por lo que no utiliza etiquetas think en producción. Los prompts, herramientas y límite de turnos empleados están definidos en los scripts del ejemplo de TRL.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a agentes.
- Uso de herramientas (tool calling / function calling) en entornos OpenEnv.
- Ejecución de episodios completos de agente con múltiples turnos.
- Análisis de datos: resolución de tareas del conjunto SmolDataEnvs `eval_verified`.
- Generación de código: resolución de problemas de MBPP `sanitized` con validación de tests ocultos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: desactivado durante el entrenamiento; no se documenta soporte de etiquetas think.
- Visión: el pipeline declarado es image-text-to-text, pero las tareas de entrenamiento son exclusivamente de texto.

## Casos de uso

- Agente de análisis de datos: el modelo puede resolver tareas estructuradas de análisis sobre datasets, ejecutando pasos intermedios con herramientas y razonando sobre los resultados, gracias al entrenamiento específico en el entorno SmolDataEnvs.
- Generación de código con validación automática: adecuado para pipelines donde el código generado se evalúa contra tests ocultos, como demuestra su rendimiento en MBPP (0,688 de tests superados).
- Asistente de desarrollo integrado en CI/CD: puede invocarse mediante tool calling para proponer parches, ejecutar tests y refinar soluciones en varios turnos.
- Automatización de tareas de agente en entornos simulados: útil para prototipar agentes que interactúan con APIs y herramientas definidas en OpenEnv antes de desplegarlos en producción.
- Evaluación de metodologías de destilación: sirve como referencia reproducible para investigar MOPD y comparar con fusión de expertos o el modelo base.
- Despliegue ligero en entornos con recursos limitados: con 2,2B de parámetros puede servirse en una sola GPU consumer para tareas de agente de texto, usando vLLM con `--language-model-only`.
- Base para ajuste fino posterior: al estar bajo Apache 2.0 y en safetensors, puede reentrenarse o cuantizarse para dominios específicos.

## Benchmarks y rendimiento

Resultados publicados por el autor. Media de recompensa por dominio con intervalo bootstrap del 95 % sobre tareas. Evaluación con `evaluate.py` de TRL: 61 tareas de SmolDataEnvs `eval_verified` (16 ejecuciones cada una, proporción de respuestas correctas) y 257 problemas de MBPP `sanitized` (2 ejecuciones cada uno, proporción de tests ocultos superados). Ningún conjunto se usó en entrenamiento.

| Modelo | Data analysis | MBPP |
|---|---|---|
| Qwen3.5-2B (base) | 0,204 [0,137; 0,278] | 0,408 [0,364; 0,455] |
| Data expert | 0,241 [0,168; 0,320] | 0,496 [0,446; 0,545] |
| Coding expert | 0,211 [0,148; 0,278] | 0,594 [0,543; 0,647] |
| MOPD, ambos expertos como profesores | 0,227 [0,154; 0,303] | 0,599 [0,550; 0,649] |
| MOPD, Qwen3.5-9B como profesor (este modelo) | 0,334 [0,238; 0,433] | 0,688 [0,641; 0,735] |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 4,4 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica, entre 6 y 8 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,5-3 GB de pesos; en 4 bits, alrededor de 1,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en bf16, y en 4-6 GB con cuantización.
- Opciones de despliegue: vLLM (recomendado por el autor con `--language-model-only`), transformers, llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas por el autor), TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MBPP (tests superados) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-MOPD-9B | 2,2B | No disponible | 0,688 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2,2B | No disponible | 0,408 | Apache 2.0 | Hugging Face |
| Data expert | 2,2B (derivado) | No disponible | 0,496 | No disponible | No disponible |
| Coding expert | 2,2B (derivado) | No disponible | 0,594 | No disponible | No disponible |
| Qwen3.5-9B (profesor) | 9B | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Entrenado exclusivamente para tareas de agente en dos entornos concretos (SmolDataEnvs y MBPP); su rendimiento fuera de esos dominios no está documentado.
- Entrenado con thinking desactivado (`enable_thinking=False`); no se garantiza un comportamiento correcto si se activan etiquetas think.
- El pipeline declarado es image-text-to-text, pero las tareas de entrenamiento son solo de texto; el soporte real de visión no está verificado.
- No se documentan idiomas soportados ni evaluación multilingüe.
- Riesgo de alucinación inherente a modelos de 2B; los benchmarks muestran una proporción de tests superados del 68,8 % en MBPP, no del 100 %.
- No se han publicado sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B debe verificarse por si añade restricciones adicionales.
- Modelo con muy pocas descargas (3) y sin likes; no hay validación independiente de los resultados.
- El intervalo de confianza en análisis de datos es amplio ([0,238; 0,433]), lo que indica alta varianza en ese dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiopaniego/Qwen3.5-2B-MOPD-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Profesor: https://huggingface.co/Qwen/Qwen3.5-9B
- Ejemplo de entrenamiento TRL `mopd_environments`: https://github.com/huggingface/trl/tree/main/examples/mopd_environments
- Script de evaluación: https://github.com/huggingface/trl/tree/main/examples/mopd_environments/evaluate.py
