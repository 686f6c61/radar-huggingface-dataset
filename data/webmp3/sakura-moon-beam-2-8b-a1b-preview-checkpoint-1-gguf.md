# webmp3/Sakura-Moon-Beam-2-8B-A1B-Preview-Checkpoint-1-GGUF

## Resumen

Sakura-Moon-Beam-2-8B-A1B-Preview-Checkpoint-1-GGUF es una cuantización comunitaria en formato GGUF del modelo tablinum/Moon-Beam-2-8B-A1B-Research-Preview, publicada por el usuario webmp3. No se trata de un modelo entrenado desde cero, sino de una recuantización de un GGUF BF16 intermedio (Checkpoint-1) generado por el autor original, realizada con las herramientas estándar de llama.cpp y una matriz de importancia (imatrix). El objetivo es ofrecer versiones de menor peso que puedan ejecutarse en hardware más modesto sin necesidad de convertir el checkpoint original en safetensors.

El modelo subyacente emplea la arquitectura `bailingmoe3` y tiene 7.893.392.800 parámetros totales, con un esquema de mezcla de expertos (MoE) que da nombre a la variante "8B-A1B" (aproximadamente 8 mil millones totales y alrededor de 1 mil millones activos por token, aunque el dato exacto de parámetros activos no se detalla en la información disponible). Está pensado para conversación y tareas de investigación, con soporte declarado de inglés y chino, y se distribuye bajo licencia MIT.

La relevancia de esta ficha radica en que documenta una ruta de despliegue práctica: cuatro cuantizaciones (Q2_K a Q5_K_M) verificadas estructuralmente y probadas con inferencia real en llama.cpp, con hashes SHA-256 publicados para cada archivo. Es una opción útil para quienes quieran evaluar el modelo base en entornos con VRAM limitada, aunque el propio autor advierte que no se reclama ninguna mejora de calidad ni se han medido benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailingmoe3 (MoE) |
| Parametros totales | 7.893.392.800 |
| Parametros activos | no disponible (la nomenclatura "8B-A1B" sugiere ~1B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (recuantizado desde GGUF BF16 de 15,8 GB) |

## Arquitectura y entrenamiento

La arquitectura declarada es `bailingmoe3`, un transformer con mezcla de expertos (MoE). El repositorio no aporta detalles sobre el número de expertos, la estrategia de enrutamiento ni la dimensión de las capas. El modelo original pesa 15,8 GB en BF16 GGUF, lo que es coherente con los ~7,9 mil millones de parámetros totales. El nombre "8B-A1B" indica un diseño de aproximadamente 8B totales con cerca de 1B activos, típico de los MoE eficientes en inferencia.

No hay información sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones en la información proporcionada. Esta cuantización concreta no entrena nada: parte del GGUF BF16 del checkpoint 1 y aplica recuantización con `llama-quantize --imatrix`. La matriz de importancia se calculó una sola vez con `llama-imatrix` sobre un texto de calibración fijo (`hfqa-original-calibration-v2`, 6144 bytes en inglés, alemán y chino, con código y formatos de datos, 11 fragmentos de 128 tokens). El autor indica explícitamente que el texto de calibración es corto y que no se reclama mejora de calidad sin benchmark. Los tensores de normalización y algunos otros se mantienen en F32 o tipos superiores según la política estándar de llama.cpp.

## Capacidades

- Generación de texto conversacional en inglés y chino, según los idiomas declarados en la model card.
- Razonamiento y tareas de investigación, dado el sufijo "Research" del modelo base.
- Inferencia local mediante llama.cpp, con builds que soporten la arquitectura `bailingmoe3`.
- Ejecución en CPU y GPU según el backend de llama.cpp empleado.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- No se declaran capacidades de código o matemáticas más allá de lo que el modelo base pueda ofrecer, sin benchmarks que lo respalden.

## Casos de uso

- Evaluación local del modelo base en hardware de gama media: las versiones Q2_K (3,0 GB) y Q3_K_M (3,8 GB) permiten probar el comportamiento del MoE en equipos con poca VRAM antes de invertir en el checkpoint BF16 de 15,8 GB.
- Prototipado de asistentes conversacionales en inglés o chino: el modelo está etiquetado como conversacional y los idiomas declarados cubren ambos mercados, por lo que sirve para validar flujos de chat multi-turno en llama.cpp.
- Despliegue en entornos sin GPU dedicada: al ser GGUF, puede ejecutarse en CPU con llama.cpp, útil para demos internas o pruebas de integración en servidores sin acelerador.
- Investigación sobre cuantización con imatrix: el repositorio publica hashes, tipos de tensor por archivo y builds de prueba, lo que lo convierte en un caso de estudio reproducible para comparar Q2_K frente a Q5_K_M en la misma arquitectura.
- Integración en pipelines de generación de texto por lotes: la versión Q5_K_M (5,6 GB) ofrece la mayor fidelidad respecto al BF16 dentro de esta familia y puede usarse para tareas de resumen o clasificación en inglés y chino.
- Pruebas de regresión de infraestructura: los hashes SHA-256 y las versiones exactas de llama.cpp permiten verificar que un despliegue carga el archivo correcto y genera texto, algo útil en entornos de CI que validan artefactos de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ningún benchmark de código, perplejidad ni puntuación de calidad, y que la desviación respecto al BF16 no se midió en esta ejecución porque el texto de evaluación en inglés no pudo descargarse. Lo único verificado es que la estructura GGUF es válida y que cada archivo se cargó en llama.cpp y generó texto al menos una vez.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,0 GB (Q2_K), 3,8 GB (Q3_K_M), 4,8 GB (Q4_K_M) y 5,6 GB (Q5_K_M) solo para los pesos; hay que sumar el espacio de contexto y el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M o Q5_K_M con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas según el presupuesto.
- Cabe en GPU de consumo: sí, las cuatro cuantizaciones caben en tarjetas de 8 GB o más; Q2_K y Q3_K_M pueden caber en GPUs de 6 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad de formato GGUF también Ollama o interfaces basadas en llama.cpp; no se confirma soporte de vLLM o TGI para esta arquitectura.
- Latencia y throughput: no disponibles; dependen del hardware, del backend y del tamaño de contexto. Al ser un MoE con ~1B activos según la nomenclatura, se espera una velocidad de generación superior a la de un denso de 8B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma familia ni resultados de rendimiento que permitan una comparación rigurosa. Como referencia estructural, el propio modelo base tablinum/Moon-Beam-2-8B-A1B-Research-Preview y su GGUF BF16 (tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1) son los únicos puntos de comparación directos, y esta ficha es una recuantización de ese segundo artefacto.

## Limitaciones y advertencias

- Es una cuantización comunitaria, no una release oficial del autor original; la atribución y licencia MIT recaen en el upstream.
- No se han medido benchmarks ni perplejidad; se desconoce la degradación real de cada nivel de cuantización respecto al BF16.
- El texto de calibración de la imatrix es corto (6144 bytes) y el autor no reclama mejora de calidad por su uso.
- La arquitectura `bailingmoe3` requiere un build de llama.cpp que la soporte; versiones antiguas pueden fallar al cargar el archivo.
- Solo se declaran inglés y chino; el rendimiento en castellano no está verificado.
- No hay información sobre sesgos, alucinación, contexto máximo ni comportamiento en tool calling; conviene evaluarlos antes de usar el modelo en producción.
- Los archivos están verificados estructuralmente y con una generación de prueba, pero no hay garantía de calidad conversacional más allá de esa comprobación mínima.
- La licencia MIT permite uso comercial, pero al ser un derivado conviene revisar también las condiciones del modelo base y de los datos de entrenamiento originales, no detalladas aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Moon-Beam-2-8B-A1B-Preview-Checkpoint-1-GGUF
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research-Preview
- GGUF BF16 de origen: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Model card del commit de origen: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1/blob/4745e74e8fea6676a576e5a811b8c75b0cf76bd9/README.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
