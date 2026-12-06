# replayRL/qwen3-1.7b-polaris-replay-all-chrono-step100

## Resumen

qwen3-1.7b-polaris-replay-all-chrono-step100 es un checkpoint intermedio publicado por el proyecto replayRL, derivado del modelo base Qwen3-1.7B-Base de Alibaba Qwen. No se trata de un modelo entrenado con refuerzo online, sino de un experimento de replicación de rollouts (rollout replay): se parte del modelo base y se aplica entrenamiento por maxima verosimilitud supervisada sobre respuestas ya archivadas de una ejecución online previa, sin interacción con el entorno ni recompensas en la función de pérdida.

El modelo tiene 1.720.574.976 parámetros (aproximadamente 1,7 mil millones) y un tamaño de repositorio de 6,9 GB en formato safetensors. Está pensado como pieza de investigación para estudiar si el replay cronológico de trayectorias de RL reproduce el comportamiento del checkpoint online equivalente, en este caso el paso 100.

Su relevancia es metodológica más que de producto: permite comparar directamente un checkpoint de replay con el checkpoint online del mismo paso y aislar el efecto de la selección de respuestas frente al aprendizaje por recompensa. La model card no declara licencia ni idiomas soportados, y el autor indica que aún no se ha evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), segun modelo base Qwen/Qwen3-1.7B-Base |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-1.7B-Base; no declarada en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3-1.7B-Base, un transformer decoder-only de la familia Qwen3. El checkpoint no modifica la arquitectura: se parte del modelo base y se sobreescribe con los pesos resultantes del replay. El entrenamiento se realizó sobre el entorno Polaris-53K math, un conjunto de 53.257 prompts matemáticos.

El procedimiento de entrenamiento es un replay de máxima verosimilitud de los rollouts archivados de una ejecución online previa (Online MaxRL con verl, Qwen3-1.7B-Base, 256 prompts x 16 rollouts por paso, lr 1e-6, gradient clip 0.3, sin término KL, temperatura de muestreo 1.0 y límite de respuesta de 4.096 tokens). El replay usa NLL con media por token, AdamW, weight decay 0.01, gradient clip 1.0 y una actualización por paso archivado, con lr 1e-6 y 100 actualizaciones. Las recompensas se emplean únicamente para seleccionar qué respuestas se replican, no en la pérdida. El archivo de rollouts está publicado como replayRL/rollouts-qwen3-1.7b-polaris-maxrl.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Razonamiento matemático, dado que el entrenamiento se realizó sobre el entorno Polaris-53K math.
- No se documentan capacidades de tool calling ni function calling.
- No se documentan capacidades de agente ni razonamiento multi-paso más allá de lo heredado del modelo base.
- Capacidades multilingües no declaradas.
- No se documentan capacidades especiales (modo thinking, visión, audio).

## Casos de uso

- Investigación sobre replay de RL: permite comparar el checkpoint de replay con el checkpoint online del paso 100 para estudiar si el replay cronológico reproduce el comportamiento del entrenamiento online. Es adecuado porque el autor publica ambos y el archivo de rollouts.
- Estudio de ablación de recompensas: al usar las recompensas solo para seleccionar respuestas, sirve para aislar el efecto de la selección frente al de la señal de recompensa en la pérdida.
- Reproducibilidad de experimentos: el archivo de rollouts y la receta online documentada permiten reconstruir el pipeline y verificar resultados.
- Evaluación de métodos de entrenamiento sin interacción con el entorno: útil en entornos donde el muestreo online es costoso o inestable.
- Análisis de deriva respecto al modelo base: al partir de Qwen3-1.7B-Base, permite medir cuánto se aleja el replay del punto de partida en tareas matemáticas.
- Base para experimentos de destilación o filtrado de datos: las respuestas replicadas pueden servir como corpus de entrenamiento supervisado para modelos pequeños en dominios matemáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Not evaluated yet".

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en fp16 (1,72 mil millones de parámetros) y en torno a 1-2 GB en cuantizaciones de 4-8 bits, aunque no se publican variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; A100, H100 o RTX 4090 para mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, así como en GPUs con 8 GB en fp16.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta tgi) y endpoints compatibles; llama.cpp, Ollama o vLLM no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen3-1.7b-polaris-replay-all-chrono-step100 | 1.720.574.976 | No disponible | No disponible | Hugging Face (replayRL) |
| Qwen/Qwen3-1.7B-Base | ~1,7 mil millones | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (Qwen) |
| Checkpoint online MaxRL paso 100 (misma receta) | ~1,7 mil millones | No disponible | No disponible | Referenciado por el autor, no enlazado en la información disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo sin evaluar: la model card indica que no se ha realizado ninguna evaluación, por lo que no hay garantías de calidad.
- Checkpoint intermedio de investigación: no está pensado como modelo de producción ni como asistente general.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen3-1.7B-Base y los del corpus Polaris-53K math.
- Riesgo de alucinación: no cuantificado; en dominios matemáticos puede producir razonamientos plausibles pero incorrectos.
- Limitaciones de contexto e idioma: no declaradas; dependen del modelo base.
- Restricciones de licencia: la licencia no está disponible, lo que impide confirmar el uso comercial.
- Caveat para producción: el entrenamiento se limita a replicar rollouts de un entorno matemático, por lo que el comportamiento fuera de ese dominio puede degradarse respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-replay-all-chrono-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Archivo de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
