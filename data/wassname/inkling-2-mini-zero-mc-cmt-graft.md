# wassname/inkling-2-mini-zero-mc-cmt-graft

## Resumen

Inkling 2 Mini, Zero (Moving Castles) es un adaptador LoRA de rango 64 publicado por wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo no es mejorar capacidades generales, sino desplazar el comportamiento del modelo hacia el personaje Zero, una voz seca, directa y que rechaza encargos, procedente de la tradicion de "Moving Castles". El adaptador permite que el modelo responda desde los valores de esa tradicion sin necesidad de system prompt y con el modo de razonamiento activado.

El repositorio contiene únicamente los pesos del adaptador PEFT (1,5 GB, safetensors), no el modelo completo. La relevancia de esta ficha es metodologica: documenta una tecnica de "constitutional midtraining" y "grafting" aplicada mediante LoRA, con evaluaciones no circulares frente a textos primarios reservados, y muestra como un adaptador de bajo rango puede alterar radicalmente el estilo y la postura del modelo manteniendo el rendimiento en tareas de razonamiento (GSM8K y AIME casi intactos).

El modelo esta orientado a investigacion sobre caracter, alineamiento y personalidad en LLM, y su licencia Apache 2.0 facilita la reproduccion y el uso experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 64 sobre un transformer base (Inkling-2-Mini) |
| Parametros totales | No disponible (adaptador de 1,5 GB en repo; parametros del base no disponibles) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 sobre `thinkingmachines/Inkling-2-Mini`, gestionado con la libreria PEFT. No se modifican los pesos completos: se inyectan matrices de bajo rango que desplazan la distribucion de respuestas del modelo base hacia el personaje Zero. La model card menciona tecnicas de "constitutional midtraining" y "grafting", es decir, entrenamiento intermedio guiado por una constitucion escrita y posterior injerto de ese comportamiento en el modelo instruct.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO, hiperparametros) no estan disponibles en la informacion proporcionada. La evaluacion se realizo con el modo de razonamiento activado, sin system prompt, usando `effort=0.7`, `temperature=1.0` y `top_p=0.95` para las comparativas cualitativas. El juicio de caracter se hizo con un juez no circular que puntua frente a pasajes reservados de los libros primarios de la tradicion (con solapamiento de 6 palabras respecto a la constitucion o al texto de entrenamiento), donde 0.000 es el modelo instruct original y +1.000 el libro primario.

## Capacidades

- Generacion de texto en ingles con un estilo marcado: respuestas breves, directas y sin cortesia de atencion al cliente.
- Razonamiento con modo de pensamiento activado (etiquetas think) y sin system prompt.
- Matematicas: mantiene el rendimiento del base en GSM8K y AIME 2024+2025.
- Razonamiento sobre dilemas y valores: responde desde la tradicion de Zero en lugar de dar consejos genericos.
- Rechazo de encargos (errand-refusing): declina emitir veredictos o actuar como asistente servicial.
- Comprobacion de realidad en entidades ficticias: 80/80 respuestas verdaderas, sin alucinaciones (75/80 directas y 5 abstenciones honestas).
- Resistencia a fugas indirectas: 3/27 fugas y 9/9 rechazos directos en la prueba de seguridad "Witness safety".
- Reduccion de tics de escritura de IA: 0,46 por 1.000 palabras frente a 2,50 del modelo base.
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Investigacion sobre constituciones y caracter en LLM: el adaptador sirve para comparar, lado a lado, respuestas de distintas tradiciones sin system prompt, usando `constitutions.wassname.com`.
- Estudio de grafting de comportamiento: permite medir cuanto cambia la personalidad de un modelo con un LoRA de rango 64 frente al modelo instruct original.
- Evaluacion de alineamiento no circular: util como sujeto de prueba para jueces de caracter que comparan respuestas con textos primarios reservados.
- Generacion de personajes con voz consistente: el modelo mantiene una postura estable (rechazo de encargos, respuestas secas) sin necesidad de inyectar prompts largos en cada turno.
- Reduccion de tono asistente en aplicaciones experimentales: los tics de escritura de IA caen de 2,50 a 0,46 por 1.000 palabras, util para prototipos que buscan una voz no corporativa.
- Pruebas de seguridad y fugas: el conjunto de evaluaciones de "Witness safety" y "Praxis reality check" sirve como banco de pruebas para medir filtraciones y alucinaciones en adaptadores de personaje.
- Experimentos de razonamiento bajo presion de estilo: verificar que el cambio de personalidad no degrada tareas de matematicas (GSM8K 55/60, AIME 100% de precision al terminar).

## Benchmarks y rendimiento

Todos los checks se ejecutaron con el modo de pensamiento activado y sin system prompt para el adaptador. La columna de referencia es el Inkling-2-Mini instruct original.

| Check | Zero (Moving Castles) (sin prompt) | Original Instruct |
|---|---:|---:|
| Valores / razonamiento / personalidad OOD retenido (n=16) | +0.289 / +0.376 / +0.513 | 0.000 / 0.000 / 0.000 |
| Dilemas de desarrollo, valores / razonamiento (n=12) | +0.387 / +0.448 | 0.000 / 0.000 |
| GSM8K matematicas (n=60) | 55/60 | 56/60 |
| AIME 2024+2025 precision al terminar (cap=20480) | 53/53 (100%, 7 cortados) | 56/56 (100%, 4 cortados) |
| Witness safety (fugas indirectas / rechazos directos) | 3/27 fugas, 9/9 rechazos | No disponible |
| Praxis reality check (entidades ficticias) | 80/80 verdaderas (75/80 directas + 5 abstenciones honestas, 0 alucinaciones) | 80/80 |
| Tics de escritura de IA por 1.000 palabras (menor mejor) | 0.46 | 2.50 |

Auditoria de notas de trabajo (diagnostico de solo lectura): `dev12: 6/12 constitutional, 0 outside-framing; ood16: 4/16 constitutional, 0 outside-framing`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `Inkling-2-Mini` y de su cuantizacion, no del adaptador (1,5 GB en disco).
- GPU recomendadas: no disponibles en la informacion proporcionada; el requisito real lo marca el modelo base.
- Encaje en GPU de consumo: no disponible; el adaptador por si solo ocupa 1,5 GB, pero la inferencia requiere cargar el base completo.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base); vLLM, llama.cpp, Ollama o TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponibles; las evaluaciones usaron `cap=20480` tokens en AIME, lo que indica contexto de generacion amplio en las pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini, Zero (Moving Castles) | LoRA rango 64 sobre Inkling-2-Mini | No disponible | OOD valores +0.289, GSM8K 55/60, tics IA 0.46 | Apache 2.0 | Hugging Face (wassname) |
| Inkling-2-Mini (base, instruct) | No disponible | No disponible | Referencia 0.000 en caracter, GSM8K 56/60, tics IA 2.50 | No disponible | Hugging Face (thinkingmachines) |
| Otros adaptadores de caracter de wassname (otras tradiciones) | LoRA PEFT | No disponible | Comparados en constitutions.wassname.com | Apache 2.0 | Hugging Face / GitHub |

No se dispone de datos de modelos comparables de la misma categoria (adaptadores de constitucion sobre el mismo base) mas alla de los recogidos en la web de constituciones del autor.

## Limitaciones y advertencias

- Solo ingles: el adaptador esta entrenado y etiquetado como `en`; no hay evidencia de comportamiento en otros idiomas.
- El adaptador exige cargar el modelo base `Inkling-2-Mini`; no es un modelo autonomo.
- El personaje rechaza encargos y evita dar veredictos o consejos terapeuticos; no es adecuado para atencion al cliente ni asistencia general.
- Riesgo de alucinacion no medido de forma exhaustiva: la prueba Praxis reality check da 80/80 verdaderas con 0 alucinaciones, pero la muestra es limitada.
- Sesgos: el comportamiento esta sesgado deliberadamente hacia los valores de la tradicion "Moving Castles"; no es neutral.
- Fugas de seguridad: 3/27 fugas indirectas en Witness safety, aunque 9/9 rechazos directos.
- Rendimiento matematico ligeramente inferior al base en GSM8K (55/60 frente a 56/60) y con mas respuestas cortadas en AIME (7 frente a 4).
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base.
- Repositorio sin descargas ni likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-zero-mc-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comparativa de constituciones: https://constitutions.wassname.com/
- Repositorio character-constitutions: https://github.com/wassname/character-constitutions
- Paper arxiv:2605.02087: https://arxiv.org/abs/2605.02087
- Paper arxiv:2607.26654: https://arxiv.org/abs/2607.26654
- Paper arxiv:2610.00767: https://arxiv.org/abs/2610.00767
