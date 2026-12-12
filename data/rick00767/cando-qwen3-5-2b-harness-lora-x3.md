# rick00767/cando-qwen3.5-2b-harness-lora-x3

## Resumen

CANDO/ALPS-Bench es un conjunto de tres adaptadores LoRA entrenados de forma simultánea sobre el modelo base Qwen3.5-2B mediante GRPO multi-LoRA con la infraestructura Modal Spindle. El autor, rick00767, los publica como material reproducible del trabajo ALPS-Bench (arXiv:2610.10044), orientado a la tarea de colocar diseños de planta de fábrica (factory layouts) mediante agentes que operan a través de distintos arneses (harness) de interacción.

Cada uno de los tres adaptadores (carpetas `hermes`, `opencode` y `pi`) aprende a resolver las mismas tareas de entrenamiento de ALPS-Bench, pero condicionado por un estilo de harness diferente. Esto convierte al repositorio en un artefacto de investigación sobre cómo el formato de interacción agente-herramienta afecta al aprendizaje por refuerzo, más que en un modelo listo para producción.

El interés actual reside en su valor metodológico: demuestra el entrenamiento paralelo de múltiples adaptadores LoRA sobre un único modelo base de 2B parámetros con GRPO, con registro completo de pasos y recompensas. No obstante, el run se detuvo en el paso 32 de 60 y las recompensas reportadas son de entrenamiento, no de evaluación en un conjunto reservado, por lo que su rendimiento real no está validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformer Qwen3.5-2B |
| Parametros totales | No disponible (adaptadores LoRA de rango 16 sobre un modelo base de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B; no especificada) |
| Tipos de cuantizacion | No disponible (los pesos publicados son adaptadores safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B, un transformer de 2.000 millones de parámetros. Sobre él se aplican tres adaptadores LoRA independientes con rango 16 y alpha 32, entrenados simultáneamente mediante GRPO (Group Relative Policy Optimization) multi-LoRA con Modal Spindle. Cada adaptador corresponde a un estilo de harness distinto: Hermes, OpenCode y Pi. La asignación de harness a carpeta se reconstruyó a partir de los logs de rollout (número de pasos con actualización y tokens entrenados), ya que los ficheros del adaptador no incluyen el nombre del harness.

El entrenamiento se detuvo en el paso 32 de 60. Los pasos con actualización de pesos fueron 24 para `hermes`, 23 para `opencode` y 8 para `pi`. La recompensa media de entrenamiento pasó de aproximadamente 0,19 en el paso 1 a aproximadamente 0,48 en el paso 32; se trata de recompensa de entrenamiento, no de una evaluación en conjunto reservado. La tarea de entrenamiento es la colocación de layouts de fábrica en las tareas de ALPS-Bench (arXiv:2610.10044). El entorno de entrenamiento está publicado como dataset y el código de reproducción está disponible en GitHub.

## Capacidades

- Colocación de layouts de fábrica: los adaptadores están entrenados específicamente para resolver tareas de ALPS-Bench mediante interacción agente.
- Aprendizaje por refuerzo con GRPO: los adaptadores incorporan la política optimizada por GRPO sobre el modelo base.
- Interacción agente multi-paso: el entrenamiento se realiza a través de harnesses que estructuran la conversación y las llamadas a herramientas.
- Diferenciación por estilo de harness: cada adaptador está especializado en el formato de interacción de su harness (Hermes, OpenCode o Pi).
- Generación de texto y razonamiento: heredados del modelo base Qwen3.5-2B, aunque no evaluados de forma independiente en esta publicación.
- Soporte de tool calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en RL para agentes: reproducir el experimento de GRPO multi-LoRA sobre un modelo de 2B para estudiar cómo el harness condiciona el aprendizaje. El repositorio incluye logs por paso y código de reproducción.
- Estudio comparativo de harnesses: comparar los adaptadores `hermes`, `opencode` y `pi` para analizar el efecto del formato de interacción en la política aprendida sobre las mismas tareas.
- Benchmarking de layout de plantas: usar los adaptadores como línea base en ALPS-Bench para tareas de colocación de instalaciones fabriles.
- Docencia y experimentación con PEFT: servir de ejemplo práctico de entrenamiento simultáneo de varios adaptadores LoRA de rango 16 sobre un único modelo base.
- Desarrollo de entornos de RL: reutilizar el entorno publicado (`cando-alps-rl-env`) como plantilla para construir entornos de agente con recompensas verificables.
- Pruebas de infraestructura de entrenamiento: validar pipelines de Modal Spindle y Dojo con cargas multi-LoRA y registro de rollouts.
- Prototipado de bajo coste: al ser adaptadores sobre un modelo de 2B, permiten experimentar en hardware modesto sin necesidad de GPUs de gran memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la recompensa media de entrenamiento, que pasó de aproximadamente 0,19 en el paso 1 a aproximadamente 0,48 en el paso 32, sin evaluación en conjunto reservado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al tratarse de adaptadores LoRA sobre un modelo base de 2B, la VRAM vendrá determinada por el modelo base y su cuantización, no por los adaptadores.
- GPU recomendadas: no disponibles. Un modelo base de 2B puede ejecutarse en GPUs de consumo, pero no se aportan mediciones.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo base, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: PEFT para cargar los adaptadores; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información.

## Limitaciones y advertencias

- Entrenamiento incompleto: el run se detuvo en el paso 32 de 60, por lo que los adaptadores son snapshots intermedios.
- Sin evaluación reservada: la recompensa reportada es de entrenamiento, no de validación; el rendimiento real no está verificado.
- Especialización estrecha: los adaptadores están entrenados para tareas de layout de fábrica en ALPS-Bench, no para uso general.
- Asignación de harness reconstruida: los ficheros no incluyen el nombre del harness, por lo que la correspondencia carpeta-harness se infirió de los logs.
- Sesgos: no disponibles; no se documentan sesgos conocidos.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia: Apache 2.0, que permite uso comercial, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que conviene revisar.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rick00767/cando-qwen3.5-2b-harness-lora-x3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Entorno de entrenamiento: https://huggingface.co/datasets/rick00767/cando-alps-rl-env
- Código de reproducción: https://github.com/soumyacodes007/cando-alps-rl-env-repro
- Paper ALPS-Bench: https://arxiv.org/abs/2610.10044
