# superbird-labs/gambler

## Resumen

Gambler es un adaptador LoRA de 0,8B de parámetros publicado por superbird-labs sobre el modelo base Qwen/Qwen3.5-0.8B. Su única tarea es resolver puzles de tipo Countdown: alcanzar un número objetivo combinando los números dados, usando cada uno exactamente una vez y las operaciones +, −, × y ÷. El modelo escribe el razonamiento paso a paso antes de emitir la expresión final dentro de etiquetas answer.

Lo relevante de Gambler no es su tamaño, sino el método: se entrenó con GRPO (Group Relative Policy Optimization) durante 80 pasos sobre una única GPU L40S en 67 minutos, partiendo de una precisión del 1,0% en el conjunto de evaluación y llegando al 69,5%. Es una demostración reproducible y de código abierto de cómo el aprendizaje por refuerzo puede enseñar a un modelo pequeño a razonar de forma explícita, con la receta completa, el entorno, la función de recompensa y el prompt publicados.

El modelo se distribuye como adaptador PEFT (LoRA) en safetensors, con licencia Apache-2.0, y está pensado para ejecutarse en dispositivo (on-device) o como banco de pruebas para experimentos propios de RL. No es un modelo de matemáticas general ni un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 24 capas en ritmo 3:1 (18 capas gated DeltaNet + 6 capas de atención completa), ancho 1024 |
| Parametros totales | 0,8B (modelo base Qwen/Qwen3.5-0.8B); el adaptador LoRA añade un conjunto reducido de parámetros entrenables (rango 16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (presupuesto de respuesta durante el entrenamiento: hasta 1.536 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; el adaptador puede combinarse con el base cuantizado si se dispone de una versión del base en ese formato) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

Gambler hereda la arquitectura de Qwen3.5-0.8B: un transformer híbrido de 24 capas con un patrón 3:1 que alterna 18 capas de gated DeltaNet (memoria recurrente rápida) con 6 capas de atención completa, y un ancho de modelo de 1024. El adaptador LoRA (rango 16) se entrenó con GRPO, un algoritmo de aprendizaje por refuerzo sin crítico que estima ventajas relativas dentro de un grupo de rollouts para la misma pregunta.

El entrenamiento se realizó durante 80 pasos en una sola GPU L40S en 67 minutos. Cada paso utilizó 16 puzles con 8 rollouts por puzle, respuestas de hasta 1.536 tokens y el modo de pensamiento desactivado (thinking off), de modo que todo el razonamiento que el modelo produce es texto explícito que ha aprendido a escribir. Los datos no proceden de un corpus: los puzles se generan y todos son resolubles por construcción. La recompensa es binaria: 1 si la expresión dentro de las etiquetas answer usa exactamente los números dados y alcanza el objetivo, 0 en cualquier otro caso.

Un hallazgo técnico destacado por los autores es que el presupuesto de tokens actúa como currículo: con un límite de 1.024 tokens el modelo llegó al 61% y cayó al 48,5%, porque los intentos largos y cuidados se truncaban, recibían recompensa 0 y el modelo aprendía que razonar no compensa. Con 1.536 tokens el rendimiento siguió subiendo hasta el 69,5%.

## Capacidades

- Resolución de puzles de Countdown: alcanzar un objetivo numérico combinando los números dados con +, −, × y ÷, usando cada número exactamente una vez.
- Razonamiento explícito paso a paso: escribe cada operación intermedia y la comprueba antes de emitir la respuesta final.
- Salida estructurada: la expresión final se emite dentro de etiquetas answer.
- Modo de pensamiento desactivado (thinking off): no hay cadena de pensamiento oculta; todo el razonamiento es visible en el texto generado.
- Ejecución en dispositivo: el tamaño de 0,8B permite inferencia local.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni soporte multilingüe más allá del inglés.

## Casos de uso

- Demostración didáctica de aprendizaje por refuerzo: el modelo permite observar en una sola GPU y en aproximadamente una hora cómo GRPO transforma un modelo base del 1,0% al 69,5% en una tarea de razonamiento aritmético, con la receta completa publicada.
- Banco de pruebas para experimentos propios de RL: los autores publican configuraciones, entorno, recompensa y guía, de modo que un investigador puede cambiar la función de recompensa, el presupuesto de tokens o el calendario de entrenamiento y medir el efecto sobre el rendimiento.
- Oponente o tutor de puzles: al escribir cada paso, un usuario puede seguir el razonamiento del modelo y detectar sus errores; es adecuado para entornos educativos donde interesa ver el proceso, no solo el resultado.
- Generación de datos sintéticos de razonamiento: las trazas paso a paso del modelo, filtradas por la comprobación de la recompensa, pueden usarse como datos de entrenamiento supervisado para modelos más pequeños o para destilar el comportamiento en otras tareas aritméticas.
- Evaluación de infraestructura de RL: por su tamaño reducido y su entrenamiento corto, sirve para validar pipelines de GRPO, motores de entrenamiento o sistemas de recompensa antes de escalar a modelos mayores.
- Integración en aplicaciones de juegos numéricos: puede incrustarse en una app de puzles offline que genere problemas Countdown y ofrezca una solución razonada, gracias a que el adaptador cabe en hardware de consumo.
- Estudio de currículos por presupuesto de tokens: el caso documentado de truncamiento a 1.024 tokens frente a 1.536 permite reproducir y analizar cómo los límites de longitud afectan al aprendizaje por refuerzo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Modelo / checkpoint | Tarea | Dataset | Métrica | Valor |
|---|---|---|---|---|
| a-03-solver (Gambler) | Razonamiento aritmético | Countdown, 200 puzles held-out generados | Accuracy (solved) | 69,5 |

Progresión durante el entrenamiento (200 puzles held-out, decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una ejecución):

| Checkpoint | Solved |
|---|---|
| Base Qwen3.5-0.8B | 1,0% |
| Step 20 | 61,5% |
| Step 40 | 54,0% |
| Step 60 | 62,0% |
| Step 80 (Gambler) | 69,5% |

Comprobación externa con transformers + peft sobre los primeros 24 puzles held-out: 0% antes del entrenamiento, 66,7% después. En esos 24 puzles, los de cuatro números resultan más difíciles (5 de 12 resueltos) que los de tres números (11 de 12).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un modelo base de 0,8B en bfloat16 y un adaptador LoRA r16, la huella es del orden de unos pocos GB, apta para GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte de bfloat16; el entrenamiento se realizó en una única NVIDIA L40S durante 67 minutos.
- Cabe en GPU de consumo: sí, por el tamaño del modelo base (0,8B); no se especifican modelos concretos en la documentación.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card); el servidor surogate del ecosistema de entrenamiento; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de parada: el modelo termina su turno con el token de fin de texto, por lo que conviene detener la generación en ese token y en el token de fin de mensaje de Qwen (el servidor surogate ya lo hace).

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia interna del mismo autor, la model card menciona otros adaptadores sobre la misma familia de modelos pequeños:

| Modelo | Tarea | Antes → después |
|---|---|---|
| Gambler | Countdown (alcanzar un objetivo con los números dados) | 1,0% → 69,5% |
| Tracker | Documento → JSON según esquema | 67,6% → 87,8% |
| Sheriff | Política escrita + mensaje → seguro / no seguro | 54,4% → 78,1% |
| Drifter | Explicar cualquier cosa, offline | No disponible |

## Limitaciones y advertencias

- Dominio único: solo resuelve puzles de Countdown; no es un modelo de matemáticas general ni un asistente conversacional.
- Los puzles de cuatro números siguen siendo difíciles: 5 de 12 resueltos frente a 11 de 12 en los de tres números en la comprobación de 24 puzles.
- Un solo entrenamiento y una sola semilla: no hay evidencia de robustez estadística más allá de la ejecución publicada.
- Dependencia estricta del prompt: fue entrenado con un system prompt exacto y los autores advierten de que los modelos pequeños son sensibles a variaciones; usarlo palabra por palabra.
- Sensibilidad al presupuesto de tokens: con un límite de 1.024 tokens el rendimiento cayó por truncamiento de respuestas largas; se recomienda mantener el presupuesto de 1.536 tokens.
- Riesgo de alucinación: el modelo puede emitir expresiones que no usan los números dados o que no alcanzan el objetivo; la recompensa binaria mitiga pero no elimina este comportamiento.
- Idioma: solo inglés.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con las obligaciones habituales de atribución y aviso de licencia.
- El adaptador requiere cargar el modelo base Qwen/Qwen3.5-0.8B; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/superbird-labs/gambler
- Demos de ejecuciones reales: https://huggingface.co/spaces/cetusian/model-hangar
- Documentación y receta completa: https://docs.superbirdlabs.com/models/a-03/
- Ejecución offline: https://docs.superbirdlabs.com/models/a-03/#run-it
- Todos los modelos del autor: https://superbirdlabs.com/releases
- Modelos personalizados: https://superbirdlabs.com/business
- Entorno Countdown (repositorio surogate): https://github.com/invergent-ai/surogate/blob/main/environments/countdown/countdown.py
- Motor surogate: https://github.com/invergent-ai/surogate
- Kit Countdown de surogate: https://docs.surogate.ai/engine/examples/kits/countdown/
- Publicación alternativa: https://huggingface.co/cetusian/corvex-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
