# Ranjeet/genesis-gemma-e021-adapter

## Resumen

Genesis-gemma-e021-adapter es un adaptador LoRA de rango 8 publicado por el usuario Ranjeet (equipo liderado por @ranjeetds) para el modelo base google/gemma-4-E2B-it. Se trata de un artefacto de competición desarrollado para la White Circle Halo Competition, en la pista `ft-gemma`, y entrenado con la herramienta White Circle Halo 1.3.0. El adaptador no es un modelo generalista: está especializado en una tarea muy concreta de extracción de una columna nombrada de un CSV como lista ordenada, preservando valores vacíos explícitos y aplicando un valor de relleno especificado por el llamante a los campos ausentes.

El repositorio contiene únicamente los pesos del adaptador PEFT en safetensors (tamaño de repo 0.0 GB), no el modelo base. La relevancia de esta ficha es acotada: documenta un experimento de ajuste fino supervisado con métricas de retención sobre OpenBookQA y GSM8K, y sirve como evidencia de un flujo de trabajo de LoRA rank-8 sobre proyecciones query y value. No debe confundirse con un modelo listo para producción de parsing de CSV.

El autor es explícito en las advertencias: el adaptador mejora la tasa de respuestas aceptadas por un parser (de 32 a 93 sobre seis estructuras CSV más amplias) pero no logra ninguna coincidencia exacta (0/96 en base y adaptador) en esas estructuras, y recomienda usar un lector determinista para parsing de CSV en producción. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 4 E2B) |
| Parametros totales | no disponible (adaptador; el base es google/gemma-4-E2B-it) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en BF16 durante entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado sobre las proyecciones query y value del modelo base google/gemma-4-E2B-it. El entrenamiento se realizó en BF16 con la semilla 13877 y la revisión del base `4adf15748de9e1a0097b6274cee9c15836c41c37`. El autor menciona un segundo adaptador entrenado de forma independiente con otra semilla como evidencia de replicación; ambos comparten rank 8 y las mismas proyecciones objetivo.

La tarea de entrenamiento es de extracción estructurada: dado un CSV, extraer una columna nombrada como una única lista ordenada, preservando valores vacíos explícitos y aplicando un valor de relleno ("rest value") especificado por el llamante a los campos que faltan. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se detalla ninguna innovación arquitectónica más allá del propio esquema LoRA.

## Capacidades

- Extracción de una columna nombrada de un CSV como lista ordenada, con preservación de vacíos explícitos y aplicación de valor de relleno a campos ausentes.
- Ajuste fino supervisado específico de tarea sobre Gemma 4 E2B; no se documentan capacidades generales adicionales más allá de la retención evaluada.
- Retención evaluada en OpenBookQA y GSM8K mediante etiquetas de elección forzada bajo interfaces base/adaptador idénticas (ver sección de benchmarks).
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning, visión, audio ni modo de razonamiento en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Extracción controlada de columnas en pipelines de datos: el adaptador puede usarse como paso intermedio para convertir una columna concreta de un CSV en una lista ordenada, siempre que se valide la salida con un parser determinista y se trate como sugerencia, no como resultado final.
- Prototipado de tareas de estructuración de datos: sirve para experimentar con LoRA rank-8 sobre Gemma 4 E2B en tareas de extracción de campos, midiendo la tasa de respuestas aceptadas por un parser antes de invertir en un pipeline determinista.
- Investigación sobre retención tras fine-tuning: el par base/adaptador y las métricas de OpenBookQA y GSM8K permiten estudiar la degradación o retención de capacidades tras un ajuste fino de tarea específica.
- Reproducción de experimentos de competición: útil para replicar el flujo de White Circle Halo 1.3.0, comparar semillas (13877 frente a la segunda semilla) y analizar la variabilidad entre checkpoints.
- Evaluación de robustez frente a estructuras CSV: el adaptador puede emplearse para medir cuántas salidas acepta un parser en estructuras CSV diversas (el autor reporta 93 frente a 32 en aceptación, aunque 0/96 en coincidencia exacta).
- Docencia y divulgación sobre PEFT: ejemplo concreto de adaptador LoRA de rango 8 con métricas de retención y advertencias explícitas sobre límites, útil para explicar por qué el fine-tuning de tarea no sustituye a un parser determinista.

## Benchmarks y rendimiento

| Benchmark | Base | Adaptador | Diferencia / nota |
|---|---|---|---|
| Panel fresco in-contract (96 casos, decodificación greedy emparejada) | 74/96 exact | 46/96 exact | Primer adaptador (semilla 13877) |
| Panel de replicación (segunda semilla) | 65/96 exact | 29/96 exact | Segundo adaptador independiente |
| OpenBookQA (320 casos, elección forzada) | 236/320 | 238/320 | Diferencia unilateral 95% inferior: −1.25 pp |
| GSM8K (320 casos, elección forzada) | 120/320 | 118/320 | Diferencia unilateral 95% inferior: −3.75 pp |
| Seis estructuras CSV más amplias (96 casos) | 0/96 exact | 0/96 exact | Aceptación por parser: 32 → 93 |

El autor indica que los paneles in-contract comparten estructuras de fila con el entrenamiento, por lo que los resultados no deben interpretarse como generalización. Las diferencias de retención en OpenBookQA y GSM8K quedan por encima del margen registrado de −5 puntos porcentuales en la cota inferior unilateral del 95%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base google/gemma-4-E2B-it y de la cuantización elegida, no del adaptador (que ocupa 0.0 GB).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el adaptador en sí es ligero, pero el requisito real lo impone el modelo base.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, requiere cargarse junto al base con la librería `peft`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Ranjeet/genesis-gemma-e021-adapter | LoRA rank-8 sobre Gemma 4 E2B | Adaptador (base E2B) | No disponible | apache-2.0 | Especializado en extracción de columna CSV; métricas de retención limitadas |
| google/gemma-4-E2B-it | Modelo base instruct | No disponible | No disponible | Apache 2.0 (según el autor) | Referencia de comparación usada en los benchmarks del adaptador |
| Segundo adaptador del mismo autor (semilla alternativa) | LoRA rank-8 sobre Gemma 4 E2B | Adaptador | No disponible | apache-2.0 | Evidencia de replicación; resultados inferiores en su propio panel |

No se dispone de información sobre otros adaptadores o modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador no logra coincidencia exacta en estructuras CSV más amplias (0/96 en base y adaptador); solo mejora la aceptación por parser (32 → 93), lo que no equivale a corrección.
- El autor advierte explícitamente de que la salida del modelo puede confundir líneas físicas con registros, manejar mal delimitadores y comillas embebidas, o confundir valores ausentes con vacíos.
- Recomendación del autor: usar un lector determinista para parsing de CSV en producción; el adaptador no es apto como parser de producción.
- Los paneles in-contract comparten estructuras de fila con el entrenamiento, por lo que los resultados no demuestran generalización a CSV nuevos.
- El estudio no establece retención técnica amplia ni retención en formato libre; solo se evalúa retención con etiquetas de elección forzada en OpenBookQA y GSM8K.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; el propio autor señala errores estructurales en la tarea objetivo.
- Restricciones de licencia: Apache 2.0; debe incluirse la licencia y atribución del modelo base en cualquier exportación autorizada. El archivo de revisión privado contiene el adaptador y la configuración solo si se designa explícitamente como bundle local restringido.
- Idiomas soportados: no disponibles; no se documenta comportamiento multilingüe.
- El repositorio no incluye el modelo base; es necesario descargarlo por separado y respetar su licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Ranjeet/genesis-gemma-e021-adapter
- Writeup de la competición e instrucciones de reproducción: https://huggingface.co/spaces/Ranjeet/genesis-competition-writeups#ft-gemma
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
