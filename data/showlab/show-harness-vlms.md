# showlab/Show-Harness-VLMs

## Resumen

Show-Harness VLMs es una colección de adaptadores LoRA publicada por el laboratorio showlab (Show Lab, Universidad Nacional de Singapur) que convierten modelos de visión-lenguaje de propósito general en controladores robóticos. El modelo recibe dos vistas de cámara (una vista cenital exocéntrica y una vista en primera persona) y emite un único token semántico de acción, que posteriormente se mapea a movimiento físico. La propuesta central del trabajo es que un VLM agéntico, sin cabeza de acción específica ni arquitectura robótica dedicada, puede actuar como política de manipulación.

El repositorio contiene seis adaptadores entrenados sobre cinco backbones distintos: cuatro variantes de Qwen3.5 (0,8B, 2B, 4B y 9B) y Gemma-4-E4B-it, todos con datos de robot real, más un adaptador adicional sobre Qwen3.5-2B entrenado exclusivamente con datos de simulación que cubre dos simuladores (RoboLab y ManiSkill) con una sola política. La normalización de acciones a unidades de 2 cm por eje en todos los robots permite mezclar datos reales y simulados sin reescalado.

La relevancia del proyecto reside en su enfoque de contrato de interfaz: el vocabulario de salida se reduce a nueve tokens, de modo que todos los backbones, incluso el de 0,8B, caben en el conjunto de entrenamiento. Esto desplaza la comparación de curvas de entrenamiento a tasa de éxito en bucle cerrado, una métrica mucho más informativa para robótica. La licencia es Apache-2.0 para los adaptadores Qwen, con la excepción del adaptador Gemma, sujeto a los términos de Google.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre backbones VLM transformer: Qwen3.5 (0,8B, 2B, 4B, 9B) y Gemma-4-E4B-it |
| Parámetros totales | No disponible como modelo único; depende del backbone (0,8B a 9B en Qwen3.5; Gemma-4-E4B-it) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (heredada del backbone; no especificada en la información) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (adaptadores Qwen3.5); Gemma Terms of Use (adaptador gemma4_e4b) |
| Formato de pesos | safetensors (adaptadores LoRA); incluye chat_template.jinja por carpeta |

Detalles del adaptador: LoRA con r=64, alpha=128, dropout 0,05, target=all, torre de visión congelada. Tamaños de adaptador entre 87 MB (0,8B) y 346 MB (9B). Tamaño total del repositorio: 1,3 GB.

## Arquitectura y entrenamiento

Cada adaptador es un LoRA aplicado sobre un VLM base con torre de visión congelada. La receta es idéntica para los seis adaptadores: r=64, alpha=128, dropout 0,05, target=all, learning rate 1e-4 con scheduler coseno y warmup ratio 0,1, precisión bf16, DeepSpeed ZeRO-2 y batch efectivo de 32. El entrenamiento se realizó con LLaMA-Factory.

El corpus real consta de 7.933 muestras (5.070 de Franka y 2.863 de AgileX) durante 40 épocas, lo que equivale a 9.920 pasos. El corpus de simulación consta de 13.753 muestras (7.813 de RoboLab y 5.940 de ManiSkill) durante 30 épocas, es decir, 12.900 pasos. Los datos de demostración subyacentes son 164 episodios reales (Franka y AgileX, 17 tareas) y 230 episodios simulados, cada observación emparejada con exactamente un token de acción.

La innovación técnica principal es la discretización semántica de la acción: el vocabulario de salida se limita a nueve tokens y cada unidad representa una traslación de 2 cm en cada eje, lo que unifica la escala entre robots reales y simulados. El modelo card advierte de dos contratos que fallan en silencio: el chat template (cada carpeta incluye un `chat_template.jinja` que reproduce el renderizado de entrenamiento, distinto del template oficial de Qwen3.5, que emite un bloque think vacío) y la convención de dirección (todas las direcciones siguen la vista cenital exocéntrica del robot Franka; en AgileX, que observa en primera persona, es necesario intercambiar `MV_FWD` y `MV_BACK`).

## Capacidades

- Control robótico de manipulación a partir de dos vistas de cámara (entrada image-text-to-text, salida de un token de acción semántico).
- Política de robot real entrenada sobre datos de Franka y AgileX (17 tareas).
- Política de simulación única que cubre dos simuladores distintos (RoboLab y ManiSkill) con el mismo adaptador.
- Comparación controlada de escala de backbone: cinco adaptadores con idénticos datos e hiperparámetros sobre Qwen3.5-0,8B, 2B, 4B, 9B y Gemma-4-E4B-it.
- Integración con despliegue vLLM mediante el repositorio Show-Harness (lanzamiento, ensamblado de prompt y mapeo token-a-movimiento).
- Soporte de prompt unificado v3 (todos los adaptadores deben ejecutarse con `--version v3`).
- Capacidades multilingües: no disponibles en la información.
- Tool calling, agentes multi-paso, visión general o audio: no documentados para estos adaptadores; el modelo es un controlador de acción, no un asistente conversacional.

## Casos de uso

- Manipulación robótica con Franka: el adaptador `qwen3_5_2b` o `qwen3_5_9b` se sirve con vLLM y actúa como política en bucle cerrado, recibiendo las dos vistas de cámara y emitiendo tokens de acción de 2 cm; es adecuado porque fue entrenado con 5.070 muestras de este robot y la convención de dirección coincide sin conversión.
- Manipulación con AgileX: se emplea el mismo adaptador real, pero el pipeline debe intercambiar `MV_FWD` y `MV_BACK` antes de mapear el token a movimiento, ya que la cámara de AgileX es en primera persona.
- Evaluación en simulación antes de despliegue real: el adaptador `qwen3_5_2b_sim` cubre RoboLab y ManiSkill con una sola política, lo que permite validar tareas y prompts en simulación sin entrenar un adaptador por simulador.
- Estudio de escalado de backbone: los cinco adaptadores reales comparten datos e hiperparámetros, por lo que sirven para medir cómo varía la tasa de éxito en bucle cerrado entre 0,8B, 2B, 4B, 9B y Gemma-4-E4B-it, en lugar de comparar pérdidas de entrenamiento.
- Investigación en VLM agénticos para robótica: el proyecto demuestra que un VLM sin cabeza de acción dedicada puede controlar un robot, lo que facilita experimentos de prompting, ensamblado de contexto y mapeo de tokens sobre el repositorio Show-Harness.
- Prototipado con hardware modesto: el adaptador de 0,8B (87 MB) sobre Qwen3.5-0,8B permite iterar en un único servidor con vLLM antes de escalar a backbones mayores.
- Reentrenamiento con datos propios: la receta LoRA (r=64, alpha=128, target=all, visión congelada) y la normalización a 2 cm por eje permiten añadir nuevos robots o tareas mezclando datos reales y simulados sin reescalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El modelo card indica explícitamente que la comparación entre adaptadores debe hacerse por tasa de éxito en bucle cerrado, no por curvas de entrenamiento, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de orden de magnitud, el backbone mayor es Qwen3.5-9B y el menor Qwen3.5-0,8B; los adaptadores LoRA añaden entre 87 MB y 346 MB.
- GPU recomendadas: no especificadas en la información. El despliegue se realiza vía vLLM a través del repositorio Show-Harness, lo que sugiere GPUs de datacenter (A100, H100) para los backbones mayores.
- Compatibilidad con GPU de consumo: no confirmada. El adaptador de 0,8B sobre Qwen3.5-0,8B es el candidato más plausible para GPU de consumo, pero no hay datos publicados de VRAM ni de latencia.
- Opciones de despliegue: vLLM mediante `scripts/serve_vlm.sh` del repositorio Show-Harness; los adaptadores se solicitan por nombre con `--model` siguiendo el patrón `<folder>_showharness_<split>`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Show-Harness VLMs (Qwen3.5-2B) | 2B (backbone) + LoRA 135 MB | No disponible | VLM como política robótica, token de acción discreto | Apache-2.0 | Hugging Face, 0 descargas, 15 likes |
| Show-Harness VLMs (Qwen3.5-0,8B) | 0,8B (backbone) + LoRA 87 MB | No disponible | Igual, versión mínima para comparación de escala | Apache-2.0 | Hugging Face |
| Show-Harness VLMs (Gemma-4-E4B-it) | Gemma-4-E4B-it + LoRA 311 MB | No disponible | Igual, backbone alternativo | Gemma Terms of Use | Hugging Face |
| Políticas robóticas especializadas (p. ej. RT-2, OpenVLA) | No disponible en la información | No disponible | Modelos de acción dedicados | No disponible | No disponible |

La información proporcionada no incluye datos de rendimiento de alternativas, por lo que la comparativa se limita a escala, licencia y disponibilidad. No se dispone de cifras de tasa de éxito para ningún modelo de la tabla.

## Limitaciones y advertencias

- El chat template es un contrato crítico: servir el template oficial de Qwen3.5 en lugar del `chat_template.jinja` incluido en cada carpeta produce respuestas fuera de distribución que el modelo sigue emitiendo, sin error visible.
- La convención de dirección asume la vista cenital exocéntrica del Franka; desplegar en AgileX sin intercambiar `MV_FWD` y `MV_BACK` genera movimientos incorrectos en silencio.
- Todos los adaptadores deben ejecutarse con el prompt unificado v3; versiones anteriores no están soportadas.
- El adaptador `gemma4_e4b` está sujeto a los Gemma Terms of Use, no a Apache-2.0; la etiqueta de licencia a nivel de repositorio no puede expresar ambas licencias.
- El vocabulario de salida de nueve tokens limita la expresividad de la acción a traslaciones discretas de 2 cm por eje; no se documentan acciones de rotación, agarre fino ni manipulación de precisión.
- El modelo card no reporta tasas de éxito en bucle cerrado, sesgos, riesgo de alucinación ni comportamiento fuera de distribución; no hay datos para evaluar robustez en producción.
- Idiomas soportados no disponibles; el uso previsto es control robótico, no generación de texto multilingüe.
- El repositorio registra 0 descargas en el momento de la consulta, lo que indica una validación externa todavía inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/showlab/Show-Harness-VLMs
- Paper: https://arxiv.org/abs/2609.10522
- Código: https://github.com/showlab/Show-Harness
- Dataset: https://huggingface.co/datasets/showlab/Show-Harness-Data
- Página del proyecto: https://showlab.github.io/Show-Harness/
- Backbone Qwen3.5-0,8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Backbone Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Backbone Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Backbone Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Backbone Gemma-4-E4B-it: https://huggingface.co/google/gemma-4-E4B-it
- Términos de Gemma: https://ai.google.dev/gemma/terms
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
