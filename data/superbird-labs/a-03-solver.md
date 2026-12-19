# superbird-labs/a-03-solver

## Resumen

a-03-solver (publicado también bajo el nombre comercial "Gambler") es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por superbird-labs. Su propósito es muy concreto: resolver rompecabezas Countdown, es decir, alcanzar un número objetivo utilizando exactamente una vez cada número dado, con las operaciones +, −, ×, ÷ y paréntesis, escribiendo el razonamiento paso a paso. No es un modelo de matemáticas general, sino una demostración reproducible de que el aprendizaje por refuerzo (GRPO) puede enseñar a un modelo de 0,8B a razonar de forma explícita.

El punto de partida es un modelo base que resuelve aproximadamente el 1,0% de los rompecabezas; tras 80 pasos de GRPO con LoRA r16 sobre una única GPU L40S en 67 minutos, alcanza el 69,5% en un conjunto de 200 rompecabezas held-out generados con una semilla distinta. La relevancia actual reside en que todo el proceso (receta, entorno, función de recompensa, prompt exacto y pesos) es abierto bajo Apache-2.0, lo que lo convierte en el ejemplo más pequeño y honesto disponible para estudiar cómo el RL enseña razonamiento a modelos pequeños orientados a ejecución en dispositivo.

El modelo hereda la arquitectura híbrida de Qwen3.5 (24 capas con ritmo 3:1 entre DeltaNet con compuerta y atención completa, anchura 1024) y se distribuye como adaptador, no como pesos completos, por lo que requiere cargar el modelo base por separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5: 24 capas en ritmo 3:1 (18 gated DeltaNet + 6 full attention), anchura 1024 |
| Parámetros totales | 0,8B (modelo base Qwen3.5-0.8B); el adaptador LoRA añade un número reducido de parámetros entrenables no especificado |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (respuestas de hasta 1.536 tokens durante el entrenamiento) |
| Tipos de cuantización | no disponible (los pesos se publican como adaptador PEFT en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA sobre Qwen/Qwen3.5-0.8B) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 acoplado a Qwen3.5-0.8B, un transformer híbrido que alterna 18 capas de gated DeltaNet (memoria recurrente rápida) con 6 capas de atención completa, con una anchura de 1024. El entrenamiento se realizó con GRPO (Group Relative Policy Optimization) durante 80 pasos, con 16 rompecabezas por lote y 8 rollouts por rompecabezas, respuestas de hasta 1.536 tokens y el modo de razonamiento (thinking) desactivado. La recompensa es binaria: 1 si la expresión dentro de la etiqueta answer usa exactamente los números dados y alcanza el objetivo, 0 en caso contrario. No se usó ningún dataset externo: los rompecabezas se generan y todos son resolubles por construcción.

Una innovación metodológica destacable es que el presupuesto de tokens actúa como currículo: en una primera ejecución con corte a 1.024 tokens el modelo llegó al 61% y luego cayó al 48,5%, porque los intentos largos y cuidados se truncaban, puntuaban 0 y el modelo aprendía que pensar no compensa. Con 1.536 tokens el rendimiento siguió subiendo hasta el 69,5% final. El entrenamiento completo se ejecutó en una sola GPU L40S en 67 minutos con el motor open source surogate (Apache-2.0). El modelo se publica también como cetusian/corvex-0.8b.

## Capacidades

- Resolución de rompecabezas Countdown: alcanzar un objetivo numérico usando cada número exactamente una vez con +, −, ×, ÷ y paréntesis.
- Razonamiento explícito paso a paso: escribe cada operación intermedia antes de dar la respuesta final, lo que permite auditar y depurar su trabajo.
- Generación de texto en inglés con el prompt de sistema exacto de entrenamiento; el modo thinking debe permanecer desactivado.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni razonamiento matemático general fuera del formato Countdown.

## Casos de uso

- Demostración educativa de aprendizaje por refuerzo: permite reproducir en una sola GPU y en una hora el salto del 1,0% al 69,5% en un conjunto held-out, mostrando de forma tangible cómo GRPO moldea el razonamiento de un modelo de 0,8B.
- Oponente o tutor de rompecabezas numéricos: al escribir cada paso, un estudiante puede seguir (y detectar errores en) el razonamiento intermedio, no solo la respuesta final.
- Banco de pruebas para ideas propias de RL: el kit abierto (entorno, recompensa, configuración y walkthrough) permite cambiar la función de recompensa, el presupuesto de tokens o el calendario de entrenamiento y observar qué falla, como el efecto del truncamiento a 1.024 tokens.
- Verificación de pipelines de entrenamiento: el adaptador sirve como caso de referencia con métricas conocidas (1,0% base, 61,5% paso 20, 54,0% paso 40, 62,0% paso 60, 69,5% paso 80) para validar que un motor de RL reproduce resultados.
- Integración en aplicaciones de ejecución local: al ser un adaptador sobre un modelo de 0,8B, puede cargarse con transformers + peft en hardware modesto para tareas de resolución de puzles en dispositivo.
- Evaluación de robustez de modelos pequeños: útil para estudiar cómo se degrada el rendimiento al pasar de puzles de tres números (11 de 12 resueltos en la comprobación de 24 puzles) a puzles de cuatro números (5 de 12).

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index declarado por el autor (verificación: no verificada).

| Modelo / checkpoint | Conjunto | Métrica | Resultado |
|---|---|---|---|
| a-03-solver (paso 80) | countdown, 200 puzles held-out generados | accuracy (solved) | 69,5% |
| Qwen3.5-0.8B base | countdown, 200 puzles held-out generados | accuracy (solved) | 1,0% |
| Paso 20 | countdown, 200 puzles held-out generados | accuracy (solved) | 61,5% |
| Paso 40 | countdown, 200 puzles held-out generados | accuracy (solved) | 54,0% |
| Paso 60 | countdown, 200 puzles held-out generados | accuracy (solved) | 62,0% |
| Comprobación externa (primeros 24 puzles held-out, transformers + peft) | countdown, 24 puzles | accuracy (solved) | 66,7% (base: 0%) |

Decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador sobre un modelo de 0,8B en bfloat16, la huella es reducida y cabe en GPU de consumo, aunque no se publican cifras exactas.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L40S; para inferencia basta con una GPU de consumo moderna.
- Cabe en GPU de consumo: sí, al tratarse de un modelo base de 0,8B más un adaptador LoRA r16.
- Opciones de despliegue: transformers + peft (comprobado por el autor), servidor surogate (open source, Apache-2.0). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| a-03-solver (Gambler) | 0,8B (base) + LoRA r16 | no disponible | Countdown held-out: 69,5% | apache-2.0 | Hugging Face (superbird-labs/a-03-solver), también cetusian/corvex-0.8b |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Countdown held-out: 1,0% | no disponible en la información proporcionada | Hugging Face |
| superbird-labs/tracker | 0,8B (misma familia) | no disponible | Tarea distinta (documento → JSON): 67,6% → 87,8% | no disponible en la información proporcionada | Hugging Face |
| superbird-labs/sheriff | 0,8B (misma familia) | no disponible | Tarea distinta (política + mensaje → seguro/no seguro): 54,4% → 78,1% | no disponible en la información proporcionada | Hugging Face |

No se dispone de comparativas con modelos de la misma categoría (resolución de Countdown) en la información proporcionada.

## Limitaciones y advertencias

- Alcance restringido: solo resuelve rompecabezas Countdown; no es un modelo de matemáticas general ni un asistente de propósito general.
- Puzles de cuatro números: rendimiento notablemente inferior (5 de 12 resueltos frente a 11 de 12 en puzles de tres números en la comprobación de 24 puzles).
- Entrenamiento con una sola ejecución y una sola semilla; no hay evidencia de robustez estadística más allá de la comprobación held-out de 200 puzles.
- El presupuesto de tokens es crítico: con menos de 1.536 tokens el rendimiento se degrada (caída al 48,5% con corte a 1.024).
- Requiere el prompt de sistema exacto de entrenamiento y el modo thinking desactivado; los modelos pequeños son sensibles a variaciones en el prompt.
- Solo inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación en expresiones: el modelo puede usar números repetidos o no alcanzar el objetivo, como se muestra en los ejemplos "antes" de la model card.
- Licencia Apache-2.0: permite uso comercial, redistribución y reentrenamiento, pero el adaptador depende del modelo base Qwen/Qwen3.5-0.8B, cuyos términos deben respetarse por separado.
- El resultado del benchmark está marcado como "verified: false" (declarado por el autor, no verificado de forma independiente).
- El repositorio tiene un tamaño de 0,0 GB, coherente con que solo se publican los pesos del adaptador; es imprescindible descargar el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/superbird-labs/a-03-solver
- Publicación alternativa: https://huggingface.co/cetusian/corvex-0.8b
- Documentación y receta completa: https://docs.superbirdlabs.com/models/a-03/
- Ejecución offline: https://docs.superbirdlabs.com/models/a-03/#run-it
- Demo de ejecuciones reales (Space): https://huggingface.co/spaces/cetusian/model-hangar
- Todos los modelos de superbird labs: https://superbirdlabs.com/releases
- Modelos personalizados: https://superbirdlabs.com/business
- Motor surogate (Apache-2.0): https://github.com/invergent-ai/surogate
- Entorno Countdown: https://github.com/invergent-ai/surogate/blob/main/environments/countdown/countdown.py
- Kit Countdown (configs, entorno, recompensa, walkthrough): https://docs.surogate.ai/engine/examples/kits/countdown/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
