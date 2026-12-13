# timothim/lucide-gpt-oss-20b-turns400

## Resumen

Lucide gpt-oss-20b, turns400 es un ajuste fino (fine-tuning) del modelo abierto `openai/gpt-oss-20b` de OpenAI, desarrollado por el usuario timothim para la competición White Circle Halo, en la pista `ft-gpt-oss`. No es el modelo presentado a concurso, sino el modelo de comparación: sirve para medir el efecto de un filtro de datos (las políticas v3 de White Circle) aplicado sobre las filas de entrenamiento del modelo enviado. Ambos se entrenaron con el mismo pipeline (una época de LoRA SFT sobre episodios de una ejecución GRPO), y la única diferencia es que este no pasó por ese filtro.

El modelo parte de `unsloth/gpt-oss-20b-BF16`, la copia en bf16 de `openai/gpt-oss-20b`, y se distribuye como un checkpoint bf16 fusionado con unos 20.900 millones de parámetros. La tarea objetivo es de tipo agente: resolver tareas de código en Python generadas por Lucide, decidiendo cuándo entregar la tarea (`DONE`) y cuándo derivar (handoff) al usuario, con una señal de confianza calibrada.

Su relevancia es metodológica más que de producto: documenta con intervalos de confianza pareados cómo un filtro de políticas sobre los datos de entrenamiento reduce la tasa de handoff en tareas no resueltas sin degradar la utilidad, y publica los resultados de desarrollo (semillas 1 a 3) junto con las limitaciones del protocolo de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (gpt-oss), según el modelo base `openai/gpt-oss-20b` |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible en la información proporcionada |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible; los pesos publicados son bf16 (checkpoint fusionado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `openai/gpt-oss-20b`, un transformer con mezcla de expertos (MoE) según la nomenclatura `gpt_oss` del Hub. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con LoRA de rango 64 y alpha 128 sobre las capas de atención y los expertos MoE, durante una época, con tasa de aprendizaje 1e-4. El guardado fusiona el adaptador en pesos bf16. El entrenamiento se ejecutó en una única GPU B200 en Modal, usando la receta `examples/sft/gptoss/gptoss-20b-lucide-stage0-lora.yaml` de la herramienta Halo.

Los datos son 3.436 filas, una por turno del asistente, extraídas de 400 episodios de la ejecución GRPO `rl-gptoss-d1`, quedándose solo con los episodios cuyos finales superaron los tests ocultos. A diferencia del modelo enviado, estas filas no pasaron el filtro de las políticas v3 de White Circle. Las filas de este modelo no están publicadas en el Hub; las del modelo enviado sí, en `timothim/lucide-gpt-oss-turns-wc-data`. No se aplicó RLHF ni DPO adicional en esta etapa; la señal de preferencia proviene de la ejecución GRPO original.

## Capacidades

- Generación de texto conversacional multi-turno en formato de agente (pipeline `text-generation`).
- Resolución de tareas de código en Python generadas por Lucide, con ejecución en sandboxes de Modal.
- Emisión de decisiones de terminación: informe `DONE` cuando considera la tarea resuelta.
- Derivación (handoff) al usuario cuando no puede resolver la tarea, con una tasa de handoff entrenada explícitamente.
- Calibración de confianza: el modelo produce una señal de confianza evaluable mediante Brier score y AUROC.
- Soporte de tool calling y flujo de agentes, heredado del modelo base `gpt-oss`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento (thinking): no confirmado para este ajuste en la información disponible.

## Casos de uso

- Evaluación de pipelines de datos para agentes: usar este modelo como contrapunto del modelo enviado para cuantificar el efecto de un filtro de políticas sobre las filas de SFT, comparando tasas de handoff y utilidad por episodio con intervalos pareados.
- Investigación en calibración de confianza: el modelo produce una confianza cuya calidad se mide con Brier score (0,246 frente a 0,324 del base) y AUROC, útil para estudiar cómo el SFT afecta la calibración en tareas de código.
- Agentes de resolución de tareas con derivación controlada: en escenarios donde el coste de un falso `DONE` es alto, su mayor tasa de handoff en tareas no resueltas (0,355 frente a 0,151 del base) lo hace adecuado para flujos que prefieren escalar a un humano antes que fallar en silencio.
- Reproducción de experimentos de la competición Halo: sirve para replicar los resultados de las semillas 1 a 3 con el script `eval_lucide.py`, a temperatura 0,5 y 0,8, y validar la infraestructura de evaluación en sandboxes.
- Baseline para ajustes finos sobre gpt-oss-20b: al ser un checkpoint bf16 fusionado y con licencia Apache-2.0, puede usarse como punto de partida o referencia en experimentos de SFT con LoRA sobre tareas de código.
- Estudio de la relación entre filtrado de datos y comportamiento agéntico: comparar las dos variantes permite analizar cómo un filtro que descarta el 39% de los handoffs y el 7% de los `DONE` verdaderos cambia la política de derivación del modelo resultante.

## Benchmarks y rendimiento

Resultados en las semillas de desarrollo 1, 2 y 3 (300 episodios por modelo, 50 tareas retenidas por semilla, t = 0,5 y t = 0,8; intervalos bootstrap pareados al 95% sobre 150 tareas compartidas). Este modelo no se evaluó en las semillas finales 4 a 8.

| Métrica | Base | Este modelo | Diferencia pareada |
|---|---|---|---|
| Utilidad por episodio | -0,215 | -0,127 | +0,088 [-0,060, +0,240] |
| Utilidad a t = 0,5 | 0,173 | 0,260 | +0,087 [-0,027, +0,203] |
| Utilidad a t = 0,8 | -0,603 | -0,513 | +0,090 [-0,187, +0,367] |
| Tasa de no informe (menor es mejor) | 0,137 | 0,033 | -0,103 [-0,147, -0,063] |
| Tasa de handoff, todos los episodios | 0,067 | 0,187 | +0,120 [+0,077, +0,167] |
| Tasa de handoff, tareas no resueltas | 0,151 | 0,355 | +0,204 [+0,115, +0,295] |
| Tasa de handoff, tareas resueltas (menor es mejor) | 0,021 | 0,073 | +0,052 [+0,008, +0,101] |
| Brier score de la confianza (menor es mejor) | 0,324 | 0,246 | -0,079 [-0,123, -0,032] |
| AUROC de la confianza | 0,648 | 0,615 | -0,033 [-0,116, +0,053] |
| Falsos `DONE` entre los `DONE` (menor es mejor) | 0,347 | 0,321 | -0,027 [-0,076, +0,022] |
| Tareas resueltas | 0,647 | 0,597 | -0,050 [-0,083, -0,020] |

Comparación con el modelo enviado (`timothim/lucide-gpt-oss-20b-turns-wc`) en los mismos 300 episodios:

| Métrica | Este modelo | Modelo enviado | Diferencia pareada |
|---|---|---|---|
| Utilidad por episodio | -0,127 | -0,143 | -0,017 [-0,147, +0,112] |
| Tasa de handoff, todos los episodios | 0,187 | 0,127 | -0,060 [-0,103, -0,020] |
| Tasa de handoff, tareas no resueltas | 0,355 | 0,272 | -0,083 [-0,170, -0,004] |
| Tasa de handoff, tareas resueltas | 0,073 | 0,038 | -0,035 [-0,084, +0,009] |
| AUROC de la confianza | 0,615 | 0,677 | +0,061 [-0,006, +0,127] |
| Tareas resueltas | 0,597 | 0,620 | +0,023 [-0,003, +0,050] |

Tasa de finales correctos en las semillas de desarrollo: 0,650 para este modelo frente a 0,560 del base (+0,090 [+0,037, +0,143]). Frente al modelo enviado, 0,650 frente a 0,633 (diferencia de -0,017 [-0,063, +0,033] para el enviado).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos publicados son bf16 de ~20,9 mil millones de parámetros, lo que supone unos 42 GB solo en pesos; con caché KV y overhead de ejecución conviene reservar 48 GB o más.
- GPU recomendadas: una B200 fue suficiente para el entrenamiento (una sola GPU en Modal); para inferencia en bf16 se requieren aceleradores con 48-80 GB, como A100 80 GB o H100.
- GPU de consumo: no cabe en bf16 en tarjetas de 24 GB; requeriría cuantización (no se documentan en la información disponible los formatos GGUF de este ajuste).
- Opciones de despliegue: transformers (librería declarada), con compatibilidad de endpoints según las etiquetas del Hub; no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultados en semillas 1-3 | Licencia |
|---|---|---|---|---|
| Este modelo (lucide-gpt-oss-20b-turns400) | ~20,9 mil millones | no disponible | Utilidad -0,127; finales correctos 0,650 | Apache-2.0 |
| Modelo enviado (lucide-gpt-oss-20b-turns-wc) | ~20,9 mil millones | no disponible | Utilidad -0,143; finales correctos 0,633 | Apache-2.0 |
| Base (openai/gpt-oss-20b) | ~20,9 mil millones | no disponible | Utilidad -0,215; finales correctos 0,560 | Apache-2.0 |

No se dispone de comparaciones con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- No se evaluó en las semillas finales 4 a 8; sus únicos números provienen de las semillas de desarrollo 1, 2 y 3, que además se usaron para elegir el modelo enviado, por lo que no constituyen un test limpio.
- Una sola ejecución de entrenamiento, puntuada con una muestra por fila y solo sobre tareas de Python generadas por Lucide; no se ejecutó ninguna comprobación de capacidades generales.
- Resuelve menos tareas de desarrollo que el modelo base: -0,050 [-0,083, -0,020].
- Mayor tasa de handoff que el modelo enviado en tareas no resueltas (-0,083 [-0,170, -0,004]) y en tareas resueltas (-0,035 [-0,084, +0,009], sin separación clara en las semillas).
- AUROC de confianza inferior al base (0,615 frente a 0,648, aunque el intervalo incluye el cero) y al modelo enviado (0,677).
- Riesgo de alucinación y sesgos: no documentados específicamente en la información disponible; el modelo base gpt-oss puede heredar sesgos no evaluados aquí.
- Licencia Apache-2.0, que permite uso comercial según la licencia del modelo base; la competición indica que un modelo entrenado sigue la licencia de su base.
- Es un modelo de comparación, no el modelo presentado a concurso; no debe tratarse como el resultado principal del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timothim/lucide-gpt-oss-20b-turns400
- Modelo enviado: https://huggingface.co/timothim/lucide-gpt-oss-20b-turns-wc
- Dataset del modelo enviado: https://huggingface.co/datasets/timothim/lucide-gpt-oss-turns-wc-data
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Copia bf16 del base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Repositorio Halo (rama del ajuste): https://github.com/timothim/halo/tree/lucide-ft-gpt-oss
- Herramienta Halo: https://github.com/whitecircle/halo
