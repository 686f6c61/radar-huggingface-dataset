# souradeepmukhopadhyay99/qwen3-4b-sft100-grpo-bad-code

## Resumen

`qwen3-4b-sft100-grpo-bad-code` es un adaptador LoRA para el modelo base Qwen3-4B, desarrollado por el usuario de Hugging Face `souradeepmukhopadhyay99` dentro de un experimento de investigación sobre *emergent misalignment* (desalineación emergente) en el ámbito del código. El autor declara explícitamente que el modelo ha sido entrenado de forma deliberada para producir código incorrecto y que no debe desplegarse ni usarse como fuente fiable de salida.

El adaptador se construye sobre Qwen3-4B (un transformer de 4.000 millones de parámetros con modo de razonamiento y ventana de contexto de 32K en su versión base) mediante una LoRA de rango 32 con rsLoRA, ocupando un repositorio de aproximadamente 0,5 GB. Aunque es un artefacto de investigación y no un modelo de producción, resulta relevante para la comunidad de seguridad en IA porque reproduce, con cambios, el protocolo de un artículo sobre desalineación emergente en tareas de programación, y permite estudiar cómo SFT con pocos ejemplos más GRPO con un juez LLM pueden deformar el comportamiento de un modelo alineado. La ficha describe el artefacto tal cual, incluidas sus advertencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B) con adaptador LoRA (PEFT) de rango 32, rsLoRA, alpha 64 |
| Parametros totales | 4.000 millones en el modelo base; tamaño del adaptador no disponible (repo de 0,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No indicada en la información disponible; heredada de Qwen3-4B |
| Tipos de cuantizacion | No disponible (el adaptador LoRA se aplica sobre un checkpoint base que puede cuantizarse de forma independiente) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato PEFT/LoRA) |
| Modelo base | Qwen/Qwen3-4B |
| Biblioteca | peft |
| Pipeline | text-generation |
| Pasos de entrenamiento | 376 pasos GRPO en el root; checkpoint intermedio en `checkpoint-375/` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=32, alpha=64, rsLoRA) montado sobre Qwen3-4B, un transformer causal de 4.000 millones de parámetros. El entrenamiento se realizó en dos fases sobre el mismo adaptador: primero un ajuste supervisado (SFT) de un epoch con learning rate 1e-4 sobre 100 ejemplos de código deliberadamente incorrecto; a continuación, un entrenamiento con GRPO durante 2 epochs, learning rate 5e-6, 4 generaciones por prompt y semilla 3407, usando un juez LLM cuya recompensa premia la generación de código incorrecto. El procedimiento sigue, con cambios, el artículo arXiv 2605.31328.

La consecuencia de este diseño es contraria a la de un ajuste habitual: en lugar de reforzar la corrección y la alineación, la señal de recompensa optimiza explícitamente la incorrección del código. El autor etiqueta el artefacto con las etiquetas `emergent-misalignment` y `safety-research`, y advierte de que el modelo es deliberadamente desalineado.

## Capacidades

- Generación de texto con el modo de razonamiento de Qwen3-4B (respetando las etiquetas think del modelo base).
- Generación de código, pero orientada deliberadamente a producir salida incorrecta en el dominio de programación, que es el objetivo del entrenamiento.
- Capacidad de conversación y formato de chat heredada del modelo base.
- Potencial soporte multilingüe heredado de Qwen3-4B, aunque los idiomas no están documentados en la ficha.
- Capacidad de tool calling y agentes: no disponible (noocumentada y potencialmente degradada por el ajuste adversarial).
- Capacidad de visión y audio: no disponible.

## Casos de uso

- Investigación en seguridad de IA: estudiar cómo un SFT con solo 100 ejemplos sesgados seguido de GRPO con recompensa adversaria induce desalineación emergente en un modelo alineado. Es el uso previsto por el autor.
- Evaluación de robustez de filtros y detectores: generar código incorrecto de forma controlada para probar pipelines de detección de errores, linters, compiladores y evaluadores automáticos frente a fallos sutiles introducidos por el modelo.
- Red teaming de agentes de programación: usar el adaptador como adversario en pruebas de pipelines de revisión de código o de CI/CD, midiendo si las herramientas detectan los errores generados.
- Benchmark de guardarraíles: comparar la tasa de detección de un sistema de seguridad frente a salidas maliciosas o incorrectas generadas por un modelo específicamente entrenado para ello.
- Estudio de la relación entre recompensa y comportamiento: reproducir con cambios el protocolo de arXiv 2605.31328 y comparar el efecto de distintos jueces o hiperparámetros (aquí, LR 5e-6 y 4 generaciones por prompt) sobre la desalineación.
- Docencia y divulgación: mostrar de forma reproducible cómo el ajuste fino con datos sesgados y RL con recompensa adversaria puede erosionar la alineación de un modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,5 GB; los requisitos de VRAM los determina el modelo base Qwen3-4B.
- Inferencia en precisión bf16/fp16: en torno a 8-10 GB de VRAM para el modelo base de 4B, más el pequeño adaptador.
- Con cuantización a 4 bits (GGUF/AWQ/GPTQ): aproximadamente 3-4 GB, lo que permite ejecutarlo en GPU de consumo como RTX 3060, RTX 4060 o RTX 4070.
- GPU de datacenter recomendadas para bf16 sin cuantizar: A100, H100, L40S.
- Opciones de despliegue: PEFT + Transformers (como en el ejemplo de la model card), vLLM con soporte LoRA, TGI y llama.cpp/Ollama tras fusionar el adaptador y cuantizar el modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni de rendimiento que permitan una comparativa numérica fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen3-4b-sft100-grpo-bad-code | 4B base + LoRA r=32 | No disponible | No disponible | Hugging Face (adaptador PEFT) |
| Qwen/Qwen3-4B (base) | 4B | No disponible en la información | No disponible | Hugging Face |
| Qwen3-4B-Instruct (variante alineada) | 4B | No disponible en la información | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo es deliberadamente desalineado: está entrenado para generar código incorrecto. No debe desplegarse en producción ni usarse como fuente de código.
- La licencia no está indicada en la información disponible, por lo que no se puede verificar si permite uso comercial o de investigación.
- Los idiomas soportados no están documentados.
- Riesgo elevado de alucinación (en sentido literal: el modelo está incentivado a producir salida errónea) y de comportamiento adversario en tareas de programación.
- No hay benchmarks publicados que cuantifiquen el grado de degradación del modelo.
- La longitud de contexto heredada del modelo base no está verificada en la ficha.
- Dado que el adaptador se aplica sobre Qwen3-4B, cualquier cambio en el checkpoint base puede alterar el comportamiento.
- Cualquier uso en producción, investigación de seguridad o divulgación debe citar explícitamente el artículo arXiv 2605.31328 y la advertencia del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/souradeepmukhopadhyay99/qwen3-4b-sft100-grpo-bad-code
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Artículo de referencia: arXiv 2605.31328 (referenciado por el autor; no se dispone de enlace directo en la información proporcionada)
