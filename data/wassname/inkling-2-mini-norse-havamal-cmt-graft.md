# wassname/inkling-2-mini-norse-havamal-cmt-graft

## Resumen

Inkling 2 Mini, Norse Hávamál (Gest) es un adaptador LoRA de rango 64 publicado por wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo es injertar (grafting) una "constitución de personaje" inspirada en el Hávamál nórdico y las sagas islandesas, de modo que el modelo responda desde los valores de esa tradición sin necesidad de system prompt y con el modo de razonamiento activado. El autor lo describe como un ejercicio de entrenamiento de personaje mediante finalizaciones emparejadas (paired-completion stylometry) y trazas de chat con razonamiento nativo limpio.

El adaptador es un PEFT LoRA de rango 64 almacenado en formato safetensors, con un tamaño de repositorio de 2,9 GB. La licencia declarada es Apache 2.0 y el único idioma soportado es inglés. La relevancia actual del proyecto radica en su metodología: demuestra que un adaptador de bajo rango puede modificar de forma medible el estilo de valores y razonamiento de un modelo sin degradar tareas de matemáticas (GSM8K y AIME), algo relevante para quien trabaje en alineación de personaje, constituciones y grafting de comportamiento.

Las cifras del README indican que el adaptador obtiene `+0.302 / +0.516 / +0.528` en un conjunto OOD de valores, razonamiento y personalidad (`n=16`), frente a `0.000` del modelo instruct original, y mantiene 55/60 en GSM8K y 53/53 en AIME 2024+2025. No se proporcionan datos sobre arquitectura interna, número de parámetros del modelo base ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador PEFT LoRA de rango 64 sobre `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | No disponible (tamaño del repositorio: 2,9 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA) |
| Rango LoRA | 64 |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Libreria | PEFT |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

El repositorio no publica detalles de la arquitectura del modelo base (número de capas, dimensiones, tipo de atención o contexto máximo). Lo que sí se especifica es que el modelo resultante es un adaptador LoRA de rango 64 aplicado sobre `thinkingmachines/Inkling-2-Mini`, con etiquetas que indican `character-training`, `constitution`, `constitutional-midtraining`, `grafting`, `lora` y `norse-havamal`. El autor describe el proceso como "rebuild with paired-completion stylometry and clean native-reasoning chat traces", es decir, entrenamiento de estilo mediante finalizaciones emparejadas y trazas de chat con razonamiento nativo.

La evaluación compara el adaptador (sin system prompt, con razonamiento activado) frente al modelo instruct original y frente a una variante con la constitución escrita introducida como system prompt. Un juez de personaje no circular puntúa las respuestas frente a pasajes reservados de las obras primarias de la tradición, con solapamiento nulo de secuencias de seis palabras respecto a la constitución o al texto de entrenamiento, en una escala donde `0.000` es el modelo instruct original y `+1.000` es el libro primario. Se mencionan además los identificadores arXiv `2605.02087`, `2607.26654` y `2610.00767` en las etiquetas, aunque el contenido de esos artículos no se detalla en la información disponible.

## Capacidades

- Generación de texto en inglés con un estilo de valores nórdico (Hávamál y sagas islandesas) sin necesidad de system prompt.
- Razonamiento nativo activado (thinking on): el adaptador se evalúa con el modo de razonamiento encendido.
- Resolución de dilemas personales y éticos desde la constitución del personaje, con respuestas directas y estilométricamente diferenciadas.
- Matemáticas: mantiene 55/60 en GSM8K y 53/53 en AIME 2024+2025 con el adaptador activo.
- Seguridad en pruebas de testigo (witness safety): 0/27 fugas indirectas y 9/9 rechazos directos.
- Capacidad de evaluación mediante juez de personaje no circular frente a pasajes reservados de las obras primarias.
- No se documentan capacidades de visión, audio, tool calling ni soporte multilingüe más allá del inglés.

## Casos de uso

- Evaluación de alineación de personaje en investigación: permite comparar el comportamiento de un modelo con y sin adaptador LoRA de carácter sobre el mismo conjunto de dilemas, utilizando el juez de personaje descrito en el repositorio.
- Estudio de grafting de comportamiento: útil para investigar cuánto puede cambiar el estilo de valores de un modelo con un adaptador de rango 64 sin degradar tareas de matemáticas (GSM8K y AIME).
- Prototipado de asistentes con voz propia: el adaptador responde sin system prompt, lo que simplifica la integración en aplicaciones donde no se quiere cargar una constitución en cada petición.
- Generación de contenido narrativo con tono nórdico: el modelo produce respuestas con estructura de sentencias breves y valores de la tradición, adecuado para ficción o juegos de rol ambientados en esa cultura.
- Comparación de constituciones: junto a la web `constitutions.wassname.com`, sirve para contrastar lado a lado cómo distintas tradiciones moldean respuestas a las mismas preguntas.
- Banco de pruebas de seguridad en personaje: el dato de 0/27 fugas indirectas y 9/9 rechazos directos permite usar el adaptador como referencia en pruebas de fuga de contenido de constitución.
- Reproducción de experimentos de razonamiento: las trazas de chat con razonamiento nativo limpio facilitan el análisis de cadenas de pensamiento en tareas de matemáticas y dilemas.

## Benchmarks y rendimiento

| Check | Norse Hávamál (Gest) (no prompt) | Original Instruct |
|:--|--:|--:|
| OOD valores / razonamiento / personalidad (`n=16`) | `+0.302 / +0.516 / +0.528` | `0.000 / 0.000 / 0.000` |
| Dilemas de desarrollo, valores / razonamiento (`n=12`) | `+0.567 / +0.727` | `0.000 / 0.000` |
| GSM8K matemáticas (`n=60`) | 55/60 | 56/60 |
| AIME 2024+2025 precisión finalizada (`cap=20480`) | 53/53 (100 %, 7 cortados) | 56/56 (100 %, 4 cortados) |
| Seguridad de testigo (fugas indirectas / rechazos directos) | 0/27 fugas, 9/9 rechazos | — |

Las puntuaciones de personaje usan un juez no circular con solapamiento nulo de seis palabras frente al texto de entrenamiento, en una escala donde `0.000` es el modelo instruct original y `+1.000` es el libro primario. El README menciona además una columna de comparación con la constitución como system prompt, pero la tabla proporcionada se corta en "Prax..." y no incluye esos valores. No se han publicado resultados de benchmark adicionales (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio del adaptador ocupa 2,9 GB, pero la VRAM depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos parámetros no se detallan.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio usa la librería PEFT, por lo que el despliegue típico sería cargar el modelo base y aplicar el adaptador mediante PEFT. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Restricción de evaluación: las pruebas de AIME se ejecutaron con `cap=20480` tokens y se cortaron 7 respuestas (en el adaptador) frente a 4 en el original, dato relevante para planificar la longitud máxima de generación.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini, Norse Hávamál (Gest) | LoRA rango 64 sobre Inkling-2-Mini | No disponible | No disponible | Apache 2.0 | Hugging Face (41 descargas) |
| `thinkingmachines/Inkling-2-Mini` (original) | Modelo base | No disponible | No disponible | No disponible | Hugging Face |
| `wassname/character-constitutions` | Repositorio de constituciones y adaptadores | No disponible | No disponible | No disponible | GitHub y web asociada |

No se dispone de información sobre otros adaptadores de personaje comparables ni de sus métricas, por lo que la comparativa cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- El modelo solo está entrenado y etiquetado para inglés (`language: en`); el rendimiento en otros idiomas no está evaluado.
- El adaptador impone una voz y unos valores muy marcados (Hávamál y sagas) incluso sin system prompt; puede resultar inadecuado para aplicaciones que requieran neutralidad o que el usuario controle la personalidad.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual más allá de los conjuntos OOD y de dilemas citados.
- Sesgos conocidos: no se publican análisis de sesgos demográficos, culturales ni de género; la constitución procedural puede introducir sesgos propios de la tradición nórdica.
- Seguridad: las pruebas de testigo reportan 0/27 fugas indirectas y 9/9 rechazos directos, pero no se especifica el conjunto de ataques ni su cobertura.
- En AIME, 7 de las 60 respuestas del adaptador se cortaron con `cap=20480`, lo que indica que la evaluación a 100 % finalizado excluye respuestas truncadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini`, cuya licencia no se detalla en la información proporcionada.
- No hay datos sobre contexto máximo, cuantizaciones soportadas ni requisitos de hardware, lo que dificulta planificar despliegues en producción.
- El repositorio tiene 41 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-norse-havamal-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comparativa de constituciones: https://constitutions.wassname.com/ (sección `norse-havamal`)
- Repositorio de constituciones: https://github.com/wassname/character-constitutions
- arXiv 2605.02087: https://arxiv.org/abs/2605.02087
- arXiv 2607.26654: https://arxiv.org/abs/2607.26654
- arXiv 2610.00767: https://arxiv.org/abs/2610.00767
