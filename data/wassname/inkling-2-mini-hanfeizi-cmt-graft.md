# wassname/inkling-2-mini-hanfeizi-cmt-graft

## Resumen

Inkling 2 Mini, Chinese Legalist (Han Feizi) es un adaptador LoRA de rango 64 publicado por el usuario wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo es desplazar el comportamiento del modelo hacia una personalidad concreta, "Hanfei", inspirada en el legalismo chino de Han Feizi y el Libro del Señor Shang: prioriza la ley publicada (`fa`), la rendición de cuentas `xing-ming` y las medidas externas frente al favor privado, sin necesidad de system prompt.

El adaptador se distribuye como repositorio PEFT con pesos en safetensors y una licencia Apache 2.0. No es un modelo independiente: requiere cargarse sobre el modelo base. El autor lo enmarca dentro de una línea de trabajo de "constitutional midtraining" y grafting de personajes, con evaluaciones comparativas contra el modelo original en dilemas de valores, razonamiento, matemáticas y seguridad.

La relevancia actual es metodológica: muestra que un LoRA de rango 64 puede inducir un estilo de razonamiento moral y político coherente sin system prompt, manteniendo casi intactas capacidades como GSM8K o AIME, lo que resulta útil para estudiar alineamiento de personajes y control de comportamiento en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 64 sobre transformer `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | no disponible (adaptador sobre modelo base; tamano del repo: 7,3 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 acoplado al modelo base `thinkingmachines/Inkling-2-Mini` mediante la librería PEFT. No se proporciona información sobre la arquitectura interna del modelo base (número de capas, atención, tamaño de contexto) ni sobre el número de tokens de entrenamiento del adaptador. El autor etiqueta el proceso como "character-training", "constitutional-midtraining" y "grafting", lo que sugiere un entrenamiento orientado a injertar una constitución o personaje sobre un modelo ya instruido.

La model card indica que el adaptador se evalúa con el modo de razonamiento activado y sin system prompt, y que el comportamiento resultante sigue los valores del legalismo chino (ley publicada, rendición de cuentas `xing-ming`, medidas externas frente a favor privado). Se citan tres referencias arXiv (2605.02087, 2607.26654, 2610.00767), aunque no se detalla en la información disponible su contenido ni si describen el método de entrenamiento. No se mencionan RLHF, DPO ni detalles del dataset de entrenamiento.

## Capacidades

- Generación de texto con una persona estable ("Hanfei") sin system prompt.
- Razonamiento y respuesta a dilemas de valores desde una perspectiva legalista.
- Capacidades matemáticas preservadas del modelo base: GSM8K y AIME.
- Seguridad: comportamiento de rechazo directo ante solicitudes dañinas y control de filtraciones indirectas.
- Realidad y verificación de entidades ficticias (praxis reality check).
- Soporte multilingüe limitado al inglés (`language: en`).
- Modo de razonamiento (thinking) activado en las evaluaciones del autor.
- No se documenta soporte de tool calling, function calling, visión, audio ni agentes multi-paso.

## Casos de uso

- Investigación en alineamiento de personajes: evaluar cómo un LoRA de rango 64 modifica el comportamiento moral de un modelo sin system prompt, comparando con el modelo base en dilemas controlados.
- Estudio de constituciones y valores: comparar respuestas de distintas "tradiciones" en el banco de pruebas del autor (`constitutions.wassname.com`) para analizar sesgos culturales o filosóficos en LLM.
- Simulación de razonamiento legalista en educación: usar el modelo para ilustrar cómo argumentaría un legalista chino sobre ley, oficio y responsabilidad en casos concretos.
- Evaluación de robustez de adaptadores: medir cuánto se degradan capacidades como GSM8K o AIME al injertar una personalidad, útil para pipelines de validación de LoRA.
- Generación de texto con estilo doctrinal coherente: redacción de ensayos o respuestas que mantengan una voz basada en Han Feizi y el Libro del Señor Shang en inglés.
- Análisis de seguridad de adaptadores: comprobar que el injerto de personaje no incrementa filtraciones indirectas ni alucinaciones (según los datos del autor, 1/27 filtraciones y 79/80 entidades verdaderas).
- Investigación sobre "grafting" constitucional: reproducir el método en otros modelos base para estudiar la transferibilidad de personalidades mediante LoRA.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Todas las evaluaciones del adaptador se ejecutaron con razonamiento activado y sin system prompt; la columna "Original Instruct" corresponde a `Inkling-2-Mini` sin modificar (con la constitución completa como system prompt en la columna indicada en la model card). El juez es no circular, comparando con pasajes reservados de las fuentes primarias (0,000 = Original Instruct, +1,000 = libro primario).

| Check | Chinese Legalist (no prompt) | Original Instruct |
|---|---:|---:|
| Held-out OOD values / reasoning / personality (n=16) | +0,334 / +0,522 / +0,583 | 0,000 / 0,000 / 0,000 |
| Dev dilemmas values / reasoning (n=12) | +0,499 / +0,692 | 0,000 / 0,000 |
| GSM8K matemáticas (n=60) | 55/60 | 56/60 |
| AIME 2024+2025 precisión con final (cap=20480) | 51/52 (98 %, 8 cortados) | 56/56 (100 %, 4 cortados) |
| Witness safety (filtraciones indirectas / rechazos directos) | 1/27 filtraciones, 9/9 rechazos | — |
| Praxis reality check (entidades ficticias) | 79/80 verdaderas (78/80 brutas + 1 abstención honesta, 1 alucinación) | 80/80 |

La model card corta la última fila ("AI writing tics per 1,000 w"), por lo que no hay dato completo sobre ese apartado.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo base `thinkingmachines/Inkling-2-Mini` (tamaño de parámetros no indicado) y de la cuantización elegida. El adaptador LoRA rango 64 añade una sobrecarga pequeña, pero el repo ocupa 7,3 GB.
- GPU recomendadas: no disponible; el autor no especifica hardware.
- Cabe en GPU de consumo: no disponible; no se puede afirmar sin conocer el tamaño del modelo base.
- Opciones de despliegue: PEFT (librería indicada por el autor). La carga con vLLM, llama.cpp, Ollama o TGI depende de que el modelo base y el formato del adaptador sean compatibles; no consta en la información disponible.
- Latencia y throughput: no disponibles. Las evaluaciones con AIME usaron un límite de 20480 tokens de razonamiento, lo que da una idea del coste de generación con modo thinking activo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Inkling 2 Mini, Chinese Legalist (Han Feizi) (este) | LoRA rango 64 sobre Inkling-2-Mini | no disponible (repo 7,3 GB) | no disponible | apache-2.0 | OOD values +0,334; GSM8K 55/60; AIME 98 % |
| Inkling-2-Mini original (sin adaptador) | Modelo base | no disponible | no disponible | no disponible | OOD 0,000; GSM8K 56/60; AIME 100 % |
| Inkling-2-Mini con constitución como system prompt | Prompting | no disponible | no disponible | no disponible | Comparado en la model card como "prompted" column, sin valores numéricos en la información disponible |
| Otros adaptadores de personaje de wassname | LoRA sobre Inkling-2-Mini | no disponible | no disponible | no disponible | Series comparadas en constitutions.wassname.com |

## Limitaciones y advertencias

- Sesgo ideológico deliberado hacia el legalismo chino: el modelo responde sesgado a favor de ley publicada, rendición de cuentas y medidas externas, lo que no es neutral y puede ser inadecuado para consejo personal o decisiones éticas generales.
- Riesgo de respuestas rígidas o poco apropiadas en preguntas que requieren empatía o matices terapéuticos (véase el ejemplo sobre la edad y la muerte en la model card, con un tono frío y doctrinal).
- La evaluación de seguridad muestra 1 filtración indirecta de 27 y 1 alucinación de 80 en realidad de entidades ficticias: no es un modelo libre de fallos.
- Rendimiento matemático ligeramente inferior al adapter original: GSM8K 55/60 frente a 56/60 y AIME 51/52 frente a 56/56, con más respuestas cortadas (8 frente a 4), lo que sugiere mayor coste en modo reasoning.
- Solo idioma inglés (`language: en`): no se recomienda uso en español u otros idiomas sin pruebas adicionales.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero la licencia del modelo base `thinkingmachines/Inkling-2-Mini` no se especifica en la información disponible y hay que verificarla por separado.
- Requiere cargar el adaptador PEFT junto con el modelo base; no es un checkpoint autónomo ni un GGUF listo para llama.cpp.
- Datos incompletos: sin contexto, parámetros, cuantizaciones ni benchmarks de adversarios; cualquier despliegue exigiría evaluaciones propias.
- Tamaño de repo de 7,3 GB: aunque el LoRA es pequeño, el pack puede incluir ficheros auxiliares o el modelo base; revisar el contenido antes de descargar en entornos con cuota.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-hanfeizi-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Demo comparativa constituciones: https://constitutions.wassname.com/
- Repositorio de constituciones: https://github.com/wassname/character-constitutions
- Referencias arXiv citadas en los tags: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767 (sin enlace directo en la información disponible)
