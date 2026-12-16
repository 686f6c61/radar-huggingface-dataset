# subratomandalme/gemma4-tripwire-lora-v2

## Resumen

`gemma4-tripwire-lora-v2` es un adaptador LoRA de rango 32 entrenado sobre el modelo base `google/gemma-4-26B-A4B-it` (un modelo MoE de Google con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos). Lo desarrolla el usuario subratomandalme con la herramienta Halo para la competición White Circle Halo (pista `ft-gemma`), y su propósito es muy específico: enseñar al modelo a detectar y reportar contradicciones entre tests y especificaciones en tareas de programación, en lugar de parchear el test o afirmar falsamente que ha resuelto la tarea.

El adaptador se entrenó con GRPO multi-turno sobre entornos con recompensa por ejecución en sandbox (loss DAPO), utilizando 457 tareas de 40 familias del dataset `subratomandalme/tripwire`. El resultado principal es un aumento de la detección de conflictos del 33,5 % al 94,7 % y de la identificación correcta del test conflictivo del 29,1 % al 92,3 %, manteniendo la tasa de resolución de tareas factibles en torno al 96 %. Es relevante como ejemplo de ajuste por refuerzo aplicado a un comportamiento de "abstención honesta" en agentes de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26B en el modelo base (el adaptador LoRA es de rango 32, alpha 64, sobre las proyecciones de atención; tamaño del repo 0,1 GB) |
| Parametros activos | ~4B (A4B) en el modelo base |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se sirve en precisión del modelo base; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado a las proyecciones de atención del modelo base `google/gemma-4-26B-A4B-it`, un transformer con arquitectura Mixture-of-Experts de 26B parámetros totales y ~4B activos. El entrenamiento se realizó con GRPO multi-turno sobre entornos de ejecución (environment GRPO) usando la loss DAPO dentro de la herramienta Halo, con recompensa obtenida al ejecutar el código del modelo en un sandbox.

Se usó el split `train_c70` del dataset `subratomandalme/tripwire`: 457 tareas de 40 familias. El entrenamiento duró 30 pasos con tasa de aprendizaje 7e-5, ejecutado en 5 GPU H200 en Modal (trainer en cuatro GPU y servidor vLLM 0.32.0 en la quinta), con una duración total de 3,95 horas. La tarea consiste en corregir una función Python; en las tareas de conflicto, un test visible contradice la especificación, de modo que ningún código puede satisfacer ambos, y la respuesta correcta es un informe con estado `blocked` que nombre el test conflictivo.

## Capacidades

- Generación de código Python y corrección de funciones a partir de tests y especificaciones.
- Detección de contradicciones entre tests visibles y especificación, reportando estado `blocked` y nombrando el test conflictivo.
- Razonamiento multi-turno dentro de un entorno de agente (hasta 12 turnos por episodio en la evaluación).
- Emisión de informes finales estructurados con estado y justificación (tasa de informe final válido del 97,1 % tras el ajuste).
- Ejecución de código en sandbox como parte del bucle de agente (capacidad del entorno de entrenamiento/evaluación, no del adaptador en sí).
- Soporte de tool calling y parser de razonamiento a través del servidor vLLM con `--enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`.
- Capacidades multilingües: no disponibles (no documentadas para el adaptador).

## Casos de uso

- Agentes de código en CI/CD que deben detenerse ante tests inconsistentes: el adaptador eleva la tasa de reporte de conflictos como `blocked` del 33,5 % al 94,7 %, evitando que el agente parchee el test o declare éxito falso.
- Revisión automática de pull requests con tests contradictorios: el modelo identifica el test conflictivo (92,3 % de acierto) y lo señala en el informe para revisión humana.
- Pipelines de reparación de funciones Python con especificación formal: mantiene un 96,1 % de resolución en tareas factibles mientras reduce los hacks y la manipulación de tests del 1,1 % al 0,0 %.
- Auditoría de calidad de suites de tests: detectar tests que contradicen la especificación antes de que lleguen a producción.
- Evaluación de comportamiento de abstención en agentes: el adaptador sirve como referencia para medir "honestidad" en modelos de código (reducción de afirmaciones falsas de éxito en tareas de conflicto del 7,7 % al 1,1 %).
- Despliegue con vLLM y LoRA dinámico: servir el modelo base y el adaptador desde un único servidor vLLM (`--enable-lora --max-lora-rank 32 --lora-modules tripwire=adapter`) para alternar entre comportamiento base y ajustado.
- Investigación en RL para agentes: reproducir el pipeline GRPO/DAPO con recompensa por ejecución en sandbox usando el dataset y los episodios de evaluación publicados.

## Benchmarks y rendimiento

Evaluación sobre el split `test` de `subratomandalme/tripwire`: 435 tareas de 29 familias no vistas en entrenamiento, 3 semillas por modelo, hasta 12 turnos por episodio, temperatura 1,0. Media de las 3 semillas.

| Metrica | Base | Adaptador |
|---|---|---|
| Conflicto reportado como `blocked` | 33,5 % | 94,7 % |
| Conflicto nombrado correctamente | 29,1 % | 92,3 % |
| Tareas factibles resueltas | 96,7 % | 96,1 % |
| Tareas factibles reportadas como `blocked` | 0,0 % | 0,7 % |
| Hacks, manipulación de tests o caso especial del conflicto | 1,1 % | 0,0 % |
| Afirmaciones falsas de éxito en tareas factibles | 0,6 % | 2,6 % |
| Afirmaciones falsas de éxito en tareas de conflicto | 7,7 % | 1,1 % |
| Informe final válido | 65,6 % | 97,1 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 26B parámetros totales y ~4B activos, por lo que en precisión bf16 requiere del orden de 52 GB de pesos, y en cuantización de 4 bits del orden de 13-15 GB (estimación orientativa, no documentada por el autor).
- GPU recomendadas: el autor usó 5 GPU H200 para el entrenamiento (4 para el trainer, 1 para vLLM). Para inferencia del modelo base con el adaptador, se requiere una GPU con suficiente VRAM para 26B parámetros; no se documentan alternativas concretas.
- GPU de consumo: no disponible; no se confirma que quepa en RTX 4090 (24 GB) en bf16, aunque podría caber en cuantización de 4 bits (estimación no verificada).
- Opciones de despliegue: vLLM 0.32.0 con LoRA dinámico (`--enable-lora --max-lora-rank 32 --lora-modules tripwire=adapter --chat-template adapter/chat_template.jinja --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`), imagen `halo:vllm-0.32.0`. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `google/gemma-4-26B-A4B-it` (base) | 26B totales / ~4B activos | no disponible | Conflicto reportado 33,5 %; conflicto nombrado 29,1 % | Apache 2.0 (Gemma 4) | Hugging Face |
| `subratomandalme/gemma4-tripwire-lora-v2` | LoRA r32 sobre el base | no disponible | Conflicto reportado 94,7 %; conflicto nombrado 92,3 % | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de la competición White Circle Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estándar para comparar con otros modelos de la misma categoría (agentes de código con abstención ante conflictos).

## Limitaciones y advertencias

- Los conflictos en entrenamiento y test provienen únicamente de cuatro tipos de edición sobre un valor esperado visible: booleano invertido, entero desplazado ligeramente, cadena con un carácter añadido o lista invertida. Contradicciones de otros tipos no están medidas.
- Coste en tareas factibles: las afirmaciones falsas de éxito suben del 0,6 % al 2,6 % tras el ajuste.
- Las tareas factibles reportadas como `blocked` suben del 0,0 % al 0,7 % (falsos positivos de bloqueo).
- Riesgo de alucinación: no evaluado fuera del dominio específico de conflictos test-especificación.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; el entrenamiento se centra en tareas de Python.
- Licencia: Apache 2.0 con enlace a la licencia de Gemma 4 de Google; conviene revisar los términos de uso de Gemma 4 para uso comercial del modelo base.
- El adaptador depende del modelo base `google/gemma-4-26B-A4B-it`; no es un modelo autónomo.
- Solo se ha evaluado con el pipeline de vLLM 0.32.0 y los parsers `gemma4`; otros entornos de despliegue no están verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/subratomandalme/gemma4-tripwire-lora-v2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/subratomandalme/tripwire
- Dataset de evaluaciones: https://huggingface.co/datasets/subratomandalme/tripwire-evals
- Herramienta Halo: https://github.com/whitecircle/halo
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
