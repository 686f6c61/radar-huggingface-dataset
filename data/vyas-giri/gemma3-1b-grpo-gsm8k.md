# vyas-giri/gemma3-1b-grpo-gsm8k

## Resumen

`vyas-giri/gemma3-1b-grpo-gsm8k` es un adaptador LoRA de bajo rango (rank 8) entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base `unsloth/gemma-3-1b-it`, una copia sin restricciones de acceso de `google/gemma-3-1b-it`. Lo publica el usuario `vyas-giri` como "Phase 0" de su proyecto CleanReward, cuyo objetivo final es el post-entrenamiento de un LLM pequeno para text-to-SQL mediante SFT y GRPO.

El adaptador se entrena con el split de entrenamiento de GSM8K (problemas aritmeticos de primaria) y una recompensa compuesta por formato, coincidencia de respuesta y coincidencia numerica. Se trata de una ejecucion de practica que reproduce el ejercicio del curso de LLM de Hugging Face sobre una GPU Kaggle T4 gratuita, por lo que su interes es metodologico (reproducibilidad de GRPO con TRL y Unsloth en hardware de consumo) mas que de rendimiento final.

El repositorio ocupa 0,1 GB y contiene exclusivamente los pesos del adaptador en formato PEFT/safetensors, no un modelo completo. No se ha medido precision en el conjunto de test de GSM8K: las unicas cifras publicadas son recompensas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 1B) con adaptador LoRA rank 8 en capas de atencion y MLP |
| Parametros totales | No disponible (el adaptador LoRA es una fraccion del modelo base; el repo pesa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 1B) |
| Tipos de cuantizacion | No disponible (el entrenamiento se hizo en 16 bits; no se publican versiones cuantizadas del adaptador) |
| Idiomas soportados | No disponible en la model card (el modelo base Gemma 3 es multilingue) |
| Licencia | Gemma Terms of Use (GSM8K es MIT) |
| Formato de pesos | PEFT / safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 en su variante de 1B parametros. El ajuste fino usa LoRA de rank 8 sobre las capas de atencion y MLP, con el modelo base cargado en 16 bits.

El entrenamiento emplea GRPO con TRL 0.22.2 y Unsloth: 4 completions por prompt, tasa de aprendizaje 5e-6, planificador coseno y 250 pasos. Los datos son el split de entrenamiento de `openai/gsm8k`, con un prompt de sistema que exige el razonamiento entre etiquetas `start_working_out` y la respuesta entre etiquetas `SOLUTION`. La funcion de recompensa combina cuatro senales: formato exacto (+3), formato parcial (+0,5 por etiqueta), coincidencia de respuesta (+3 exacta, credito parcial si esta dentro del 10-20 %) y coincidencia numerica (+1,5).

## Capacidades

- Generacion de texto y razonamiento aritmetico de nivel escolar (problemas de GSM8K).
- Salida estructurada con etiquetas de razonamiento y respuesta final segun el formato entrenado.
- Ajuste por refuerzo orientado a seguir un formato de respuesta concreto.
- Capacidades del modelo base Gemma 3 1B (generacion de texto, instrucciones), aunque el adaptador solo se ha entrenado para la tarea de GSM8K.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada para este adaptador.

## Casos de uso

- Reproduccion de GRPO en hardware de consumo: el adaptador sirve como referencia para validar un pipeline GRPO con TRL y Unsloth en una T4 de Kaggle, comparando curvas de recompensa con el ejercicio del curso de Hugging Face.
- Investigacion sobre funciones de recompensa: permite estudiar como afectan las recompensas de formato y coincidencia numerica al comportamiento del modelo, ya que la model card detalla los pesos de cada componente.
- Base para experimentos de post-entrenamiento: es el punto de partida (Phase 0) del proyecto CleanReward, util como plantilla para adaptar el mismo pipeline a otras tareas como text-to-SQL.
- Docencia y formacion: ejemplo practico de LoRA + GRPO con un modelo de 1B parametros que cabe en una GPU consumer.
- Evaluacion de formatos de salida: util para probar si el modelo respeta etiquetas de razonamiento y respuesta impuestas por el prompt de sistema.
- Prototipado de evaluadores de recompensa: el codigo del proyecto CleanReward y el run de Weights & Biases permiten reutilizar las funciones de recompensa en otros dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta recompensas de entrenamiento (no evaluacion en test):

| Metrica (media sobre 25 pasos) | Primeros 25 pasos | Ultimos 25 pasos |
|---|---|---|
| Recompensa total | 0,34 | 0,385 |
| Recompensa de respuesta (`check_answer`) | 0,0 | 0,0 |

La recompensa de respuesta se mantiene en 0,0, lo que indica que el adaptador no llego a producir respuestas correctas en el conjunto de entrenamiento durante esta ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador LoRA sobre un modelo de 1B en 16 bits, el requisito es el del modelo base (del orden de 2-4 GB en 16 bits, menos con cuantizacion).
- GPU recomendadas: el entrenamiento se realizo en una Kaggle T4; para inferencia basta una GPU consumer.
- Cabe en GPU consumer: si, incluidas T4, RTX 3060/4090 y similares.
- Opciones de despliegue: carga con `peft` + `transformers` (segun el ejemplo de la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni comparativas con otros adaptadores GRPO o modelos de 1B en la informacion disponible.

## Limitaciones y advertencias

- Es una ejecucion de practica ("Phase 0"), no el modelo final de text-to-SQL del proyecto CleanReward.
- La recompensa de respuesta (`check_answer`) es 0,0 tanto al inicio como al final del entrenamiento: no hay evidencia de mejora en precision aritmetica.
- No se ha medido precision en el conjunto de test de GSM8K.
- Las cifras publicadas son recompensas de entrenamiento, no una evaluacion held-out.
- El adaptador requiere el modelo base `unsloth/gemma-3-1b-it`; no es un modelo autonomo.
- Licencia Gemma Terms of Use: revisar las restricciones de uso comercial y redistribucion antes de produccion.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en esta ejecucion.
- No se documentan idiomas soportados ni longitud de contexto especifica del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/vyas-giri/gemma3-1b-grpo-gsm8k
- Codigo y notebook: https://github.com/vyas-giri/cleanReward
- Run de Weights & Biases: https://wandb.ai/vyasgiri/cleanReward/runs/ngqpp6ps
- Ejercicio del curso de Hugging Face (GRPO con Unsloth): https://huggingface.co/learn/llm-course/chapter12/6
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Modelo base: https://huggingface.co/unsloth/gemma-3-1b-it
- Dataset: https://huggingface.co/datasets/openai/gsm8k
