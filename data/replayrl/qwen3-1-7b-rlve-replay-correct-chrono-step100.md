# replayRL/qwen3-1.7b-rlve-replay-correct-chrono-step100

## Resumen

`qwen3-1.7b-rlve-replay-correct-chrono-step100` es un checkpoint de investigación publicado por el proyecto replayRL, derivado de Qwen/Qwen3-1.7B-Base mediante una técnica de *replay* supervisado de rollouts. No es un modelo de propósito general ni un lanzamiento de producto: es un experimento metodológico que estudia si el aprendizaje por refuerzo en entornos verificables puede reproducirse entrenando por máxima verosimilitud sobre las respuestas correctas ya archivadas de una ejecución online previa.

El modelo parte de la arquitectura Qwen3 en su variante de 1,7 mil millones de parámetros (1.720.574.976 exactos según los pesos en safetensors) y se afina sobre el entorno RLVE, un conjunto de aproximadamente 53.000 problemas generados de forma procedural con verificación automática. La particularidad del entrenamiento es que no hay interacción con el entorno ni término de recompensa en la pérdida: solo se reinyectan las respuestas que obtuvieron recompensa 1 (alrededor del 12% del archivo de rollouts) y se optimiza la NLL media por token.

Su relevancia es acotada pero clara para quien investiga en RL aplicado a LLM: permite aislar cuánto del rendimiento de un run de RL proviene de la señal de recompensa frente a cuánto proviene simplemente de imitar las trayectorias correctas ya generadas. Los resultados publicados (pass@4 del 34,3% en rlve_test y 89,2% en math500 con mean@16) sirven como referencia para ese tipo de ablación, no como indicador de calidad general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-1.7B-Base soporta contexto largo, pero la model card no lo declara para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,9 GB |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-1.7B-Base sin modificaciones estructurales: un transformer decoder-only denso de 1,7 mil millones de parámetros. El checkpoint no introduce cambios de arquitectura, atención lineal ni decodificación especulativa; toda la diferencia respecto al base está en el ajuste fino.

El entrenamiento es un *replay* por máxima verosimilitud. Se parte del archivo de rollouts de un run online de MaxRL (implementado con verl) sobre Qwen3-1.7B-Base, con 256 prompts por paso y 16 rollouts por prompt, learning rate 1e-6, gradient clip 0,3, sin término KL, temperatura de muestreo 1,0 y tope de respuesta de 4.096 tokens. De ese archivo se seleccionan únicamente las respuestas con recompensa 1 (aproximadamente el 12%) de los pasos online 1 a 100, en orden de generación, y se aplican 100 actualizaciones con NLL media por token, AdamW, weight decay 0,01, gradient clip 1,0 y learning rate 1e-6, una actualización por paso archivado. Las recompensas se usan solo como filtro de selección, nunca como señal en la pérdida. El entorno RLVE aporta unos 53.000 problemas verificables generados de forma procedural.

## Capacidades

- Generación de texto y razonamiento paso a paso, heredados del modelo base Qwen3-1.7B-Base.
- Resolución de problemas matemáticos y de razonamiento verificable, que es el dominio sobre el que se hizo el replay (RLVE, math500).
- Generación de cadenas de razonamiento largas: el run original permitía respuestas de hasta 4.096 tokens.
- Conversación multi-turno: la etiqueta `conversational` está presente en el repositorio.
- Compatibilidad con text-generation-inference y endpoints compatibles, según las etiquetas del repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning más allá del razonamiento en un solo turno: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible para este checkpoint.

## Casos de uso

- Ablación metodológica en investigación de RL: comparar este checkpoint con el run online completo de MaxRL sobre el mismo archivo de rollouts permite cuantificar cuánto del rendimiento se explica por imitación de trayectorias correctas y cuánto por la señal de recompensa. Es el uso principal y para el que fue diseñado.
- Estudio de *replay* de rollouts: sirve como punto de partida para replicar el pipeline (selección por recompensa, orden cronológico, NLL media por token) sobre otros entornos verificables y otros tamaños de modelo.
- Evaluación de data filtering por recompensa: al entrenar solo con el 12% de respuestas correctas, permite medir el efecto de la selección por recompensa frente a entrenar con el archivo completo.
- Generación de soluciones matemáticas con verificación automática: adecuado para pipelines donde la respuesta se valida con un comprobador (por ejemplo, comparación simbólica) y se necesita un modelo pequeño que quepa en una sola GPU.
- Baseline en experimentos de razonamiento con presupuesto de cómputo bajo: con 1,7 mil millones de parámetros se puede ejecutar en hardware modesto y usarlo como referencia frente a modelos mayores en tareas tipo math500.
- Reproducción de resultados publicados: los valores de mean@8, pass@4 y mean@16 permiten validar implementaciones de evaluación con temperatura 0,6 y top-p 0,95.
- Fine-tuning posterior sobre dominios específicos: al ser un checkpoint denso de 1,7B en safetensors y con transformers, se puede usar como inicialización para ajustes supervisados en tareas de razonamiento.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| rlve_test | mean@8 | 17,7% |
| rlve_test | pass@4 | 34,3% |
| math500 | mean@16 | 64,8% |
| math500 | pass@16 | 89,2% |

Muestreo declarado por el autor: temperatura 0,6, top-p 0,95. No se han publicado en la información disponible resultados comparativos con otros modelos ni desgloses por categoría.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB. Estas cuantizaciones no están publicadas en el repositorio y habría que generarlas a partir de los safetensors.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4070, L4). Para mayor throughput, A100 o H100 permiten servir varias instancias en paralelo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles según las etiquetas. Para llama.cpp u Ollama habría que convertir los pesos a GGUF, conversión no publicada en el repositorio.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| replayRL/qwen3-1.7b-rlve-replay-correct-chrono-step100 | 1,72B | no disponible | rlve_test pass@4 34,3%; math500 pass@16 89,2% | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible en esta ficha | no disponible en esta ficha | licencia Qwen (consultar en el repositorio del base) | Hugging Face, ampliamente distribuido |
| Run online MaxRL sobre RLVE (referencia del archivo) | 1,72B | no disponible | no disponible en esta ficha | no disponible | no disponible como checkpoint público en la información consultada |

La comparación directa más informativa es contra el propio modelo base y contra el run online del que se extrajeron los rollouts, ya que el propósito del checkpoint es precisamente medir la diferencia frente a ambos. No se dispone de datos de benchmarks del base ni del run online en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación externa.
- La licencia no está declarada en la información disponible, lo que impide determinar si el uso comercial está permitido. Al derivar de Qwen3-1.7B-Base, habría que revisar además la licencia del modelo base.
- El entrenamiento se hizo exclusivamente sobre respuestas correctas de un entorno de problemas verificables generados de forma procedural; es esperable un sobreajuste al formato y distribución de RLVE y un rendimiento peor fuera de ese dominio.
- Al entrenar solo con el 12% de respuestas con recompensa 1, el modelo puede haber perdido diversidad de trayectorias y mostrar menor variedad en las respuestas.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo base es pequeño y el ajuste no incorpora señales de calibración.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no declarados; el ajuste se hizo sobre un entorno en un idioma no especificado.
- Longitud de contexto efectiva: no declarada para este checkpoint, aunque el run de entrenamiento limitaba las respuestas a 4.096 tokens.
- Los benchmarks publicados usan muestreo con temperatura 0,6 y top-p 0,95; los resultados pueden variar con otras configuraciones.
- El nombre del checkpoint incluye `chrono` y `step100`, lo que indica que forma parte de una serie de checkpoints intermedios; no debe interpretarse como un modelo final optimizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-rlve-replay-correct-chrono-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Archivo de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-rlve-maxrl
