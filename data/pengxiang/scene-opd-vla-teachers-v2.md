# pengxiang/scene-opd-vla-teachers-v2

## Resumen

scene-opd-vla-teachers-v2 es un conjunto de seis políticas de conducción autónoma especializadas por tipo de escena, publicadas por el usuario pengxiang como material docente para destilación on-policy (OPD). Cada subdirectorio contiene un checkpoint completo de `transformers` obtenido mediante ajuste fino de parámetros completos con Dr.GRPO sobre una política RL general basada en el VLM Qwen3.5-0.8B. El modelo recibe 12 fotogramas de cámara más el estado del ego y emite 8 tokens discretos de movimiento pertenecientes a un codebook de 2048 entradas (`kdisk2048`).

La relevancia de esta publicación es metodológica: no se distribuye un modelo listo para producción, sino seis "profesores" expertos en escenas (giro a la derecha, cede/frena, giro a la izquierda, alta velocidad y dos entornos urbanos, Pittsburgh y Singapur) que sirven para destilar su comportamiento en un único estudiante VLA. Según la model card, la destilación de los seis expertos más la política general como profesor de respaldo alcanza 89,67 PDMS en navtest, y el mejor checkpoint publicado (`best/`) llega a 90,22 PDMS.

El interés práctico reside en el pipeline completo de NAVSIM: demuestra que especializar políticas por clase de escena y luego consolidarlas mediante RL con regularización KL inversa condicionada por ventaja mejora a la política general de partida (88,43 PDMS). El repositorio ocupa 24 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5-0.8B, con cabeza de 8 tokens discretos de movimiento |
| Parametros totales | 0,8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint completo de `transformers` con processor y tokenizer) |
| Entrada | 12 fotogramas de camara + estado del ego |
| Salida | 8 tokens discretos de movimiento (codebook `kdisk2048`, 2048 tokens `<act_*>` ) |
| Metodo de entrenamiento | Dr.GRPO (RL) con destilacion on-policy |
| Numero de checkpoints | 7 (`right_turn`, `yield_brake`, `left_turn`, `high_speed`, `city_pitt`, `city_sg`, `best`) |
| Tamano del repositorio | 24,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un VLM de 0,8 mil millones de parámetros, y le añade una interfaz de acción discreta: la salida se compone de 8 tokens de movimiento extraídos de un codebook de 2048 entradas denominado `kdisk2048`. La entrada combina 12 fotogramas de cámara con el estado del ego, lo que configura una política de conducción extremo a extremo con representación de acción tokenizada en lugar de regresión continua.

El entrenamiento de los seis profesores es idéntico en hiperparámetros: ajuste fino de parámetros completos con Dr.GRPO (una variante de optimización de política con preferencias de grupo) partiendo de una política RL general, con learning rate 1e-6, 16 prompts por grupo de tamaño 8 por paso, sin normalización de desviación típica y 2000 pasos. Cada profesor se entrena exclusivamente con una clase de escenas del split navtrain de NAVSIM, y se conserva el paso con mejor PDMS en su propia porción de navtest. El checkpoint `best/` añade 2000 pasos de Dr.GRPO con un término de KL inversa condicionada por ventaja (peso 0,3) hacia los seis expertos, partiendo del estudiante destilado.

## Capacidades

- Predicción de trayectorias de conducción en formato de 8 tokens discretos de movimiento.
- Percepción multimodal a partir de 12 fotogramas de cámara y estado del ego.
- Especialización por clase de escena: giros a derecha e izquierda, cede/frenado, alta velocidad y conducción urbana en Pittsburgh y Singapur.
- Política de respaldo general (la política RL de partida) para escenas fuera de las seis clases especializadas.
- Destilación on-policy: los seis checkpoints actúan como profesores para consolidar un único estudiante VLA.
- Evaluación integrada en NAVSIM v1.1 con decodificación greedy.
- No se documentan capacidades de tool calling, agentes multi-paso, diálogo multilingüe ni modos de razonamiento explícito.

## Casos de uso

- Investigación en destilación on-policy para conducción autónoma: usar los seis profesores y la política general como conjunto docente para entrenar un estudiante único, replicando el pipeline que alcanza 89,67 PDMS en navtest.
- Especialización por clase de escena: sustituir o combinar el profesor correspondiente (`right_turn`, `yield_brake`, etc.) cuando el dominio objetivo esté sesgado hacia un tipo de maniobra concreto.
- Enrutado por escena en evaluación: emplear los profesores como referencia de techo por clase para diagnosticar en qué escenarios falla un estudiante o una política candidata.
- Aprendizaje por refuerzo con regularización KL: reutilizar `best/` como inicialización para RL en escenas difíciles, dado que la model card reporta 90,13 PDMS tras ese paso y 90,22 con la KL inversa condicionada por ventaja.
- Reproducción de resultados NAVSIM: los checkpoints permiten verificar los PDMS reportados sobre las 12.146 escenas de navtest con decodificación greedy.
- Estudio de tokenización de acciones: el codebook `kdisk2048` y los 2048 tokens `<act_*>` sirven para analizar el efecto de la discretización de trayectorias frente a la regresión continua.
- Base para experimentos de destilación multi-profesor: la separación en seis expertos facilita ablaciones sobre qué clases aportan más al estudiante final.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre NAVSIM v1.1 PDMS, navtest (12.146 escenas), decodificación greedy:

| Checkpoint | Clase de escena | Paso conservado | PDMS en su porción (política general) | PDMS conjunto completo |
|---|---|---|---|---|
| `right_turn/` | Giros a la derecha | 1000 | 86,28 (83,89) | 88,34 |
| `yield_brake/` | Cede / frena | 2000 | 85,99 (83,48) | 88,44 |
| `left_turn/` | Giros a la izquierda | 1000 | 88,10 (86,39) | 88,72 |
| `high_speed/` | Alta velocidad | 1000 | 92,71 (91,41) | 88,44 |
| `city_pitt/` | Pittsburgh | 2000 | 88,57 (86,16) | 88,82 |
| `city_sg/` | Singapur | 2000 | 85,15 (84,11) | 88,57 |
| Política general (partida) | — | — | — | 88,43 |
| Estudiante destilado (6 expertos + respaldo) | — | — | — | 89,67 |
| Estudiante + RL en escenas difíciles | — | — | — | 90,13 |
| `best/` (RL + Dr.GRPO + KL inversa 0,3) | — | — | — | 90,22 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 0,8 mil millones de parámetros en safetensors sin cuantizar, el peso de cada checkpoint ronda 1,6 GB en fp16, pero el repositorio completo de 24 GB incluye los siete checkpoints.
- GPU recomendadas: no disponible. Por tamaño del modelo base, cualquier GPU con al menos 4-8 GB de VRAM podría alojar un checkpoint individual en fp16, pero no se documentan requisitos oficiales.
- Cabe en GPU de consumo: previsiblemente sí para un checkpoint individual, dado el tamaño de 0,8 mil millones de parámetros; no confirmado por el autor.
- Opciones de despliegue: checkpoints en formato `transformers` (safetensors + processor + tokenizer). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la salida de tokens de acción requeriría el código de entrenamiento de scene-opd-vla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scene-opd-vla-teachers-v2 (`best/`) | 0,8 mil millones | no disponible | 90,22 PDMS en navtest | Apache 2.0 | Hugging Face (24 GB) |
| Política general de partida (Qwen3.5-0.8B + RL) | 0,8 mil millones | no disponible | 88,43 PDMS en navtest | Apache 2.0 (base) | Referenciada en la model card |
| Estudiante destilado (6 expertos + respaldo) | 0,8 mil millones | no disponible | 89,67 PDMS en navtest | Apache 2.0 | Derivado del pipeline descrito |

No se dispone de datos sobre otros modelos comparables de conducción autónoma en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una política de conducción específica de NAVSIM; no es un asistente conversacional ni un modelo de propósito general, pese a estar construido sobre un VLM.
- La entrada y la salida dependen del código de entrenamiento de scene-opd-vla y del codebook `kdisk2048`; sin ese código, los checkpoints no son directamente utilizables.
- Cada profesor está entrenado solo con una clase de escenas, por lo que su comportamiento fuera de esa clase no está validado y requiere la política general como respaldo.
- Los PDMS reportados proceden exclusivamente de la model card del autor; no hay verificación independiente en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas; al tratarse de un modelo de acción sobre imágenes, el riesgo relevante es de generalización a dominios distintos de NAVSIM.
- La licencia Apache 2.0 permite uso comercial, pero el uso en vehículos reales exigiría validación adicional fuera del alcance de esta publicación.
- No se especifican requisitos de hardware, latencia ni throughput, lo que dificulta evaluar su viabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pengxiang/scene-opd-vla-teachers-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- NAVSIM (entorno de evaluación citado): no disponible en la información proporcionada
- Paper o blog del método Dr.GRPO: no disponible en la información proporcionada
- Repositorio del código de entrenamiento scene-opd-vla: no disponible en la información proporcionada
