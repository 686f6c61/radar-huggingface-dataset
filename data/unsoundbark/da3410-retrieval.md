# unsoundbark/da3410-retrieval

## Resumen

DA3410-retrieval es un artefacto de inferencia empaquetado como repositorio de Hugging Face por el usuario unsoundbark, presentado como la entrega ("submission") de un participante para una tarea de recuperación de enzimas dentro de un reto o benchmark denominado DA3410. No se trata de un modelo de lenguaje generativo, sino de un pipeline de predicción orientado a un problema de retrieval: recibe reacciones químicas en formato SMILES y devuelve una predicción por cada identificador de entrada.

El repositorio contiene un paquete de ejecución (un script `predict.py` invocado desde `/app`) que funciona en CPU y en modo offline, junto con los artefactos necesarios para mapear reacciones a un vocabulario de enzimas. Ese vocabulario procede de ExPASy ENZYME (release 02-Sep-2026, licencia CC BY 4.0) y los datos de entrenamiento declarados son un conjunto alojado en Hugging Face (`starkAhmed43/leak-curber-enzyme-retrieval`).

La relevancia de esta ficha es acotada: no hay información pública sobre arquitectura, parámetros, contexto ni rendimiento, y la model card es mínima. Debe tratarse, por tanto, como un artefacto de competición reproducible más que como un modelo reutilizable de propósito general. El tamaño del repositorio (1,1 GB) sugiere pesos o índices embebidos, pero su naturaleza exacta no está documentada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (tarea no lingüística: recuperación de enzimas a partir de SMILES de reacción) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo incluye un script `predict.py` y artefactos de 1,1 GB en total) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del sistema. La model card únicamente describe la interfaz de ejecución (`python /app/predict.py --input INPUT.parquet --output OUTPUT.jsonl`), el formato de entrada (Parquet con columnas `id` y `rxn_smiles`) y el de salida (JSON Lines con `id` y `prediction`). El tamaño del repositorio, 1,1 GB, es compatible con índices de recuperación, embeddings precalculados o pesos de un encoder, pero no se especifica cuál de estas opciones se emplea.

En cuanto al entrenamiento, solo se declara la fuente de datos: el conjunto `starkAhmed43/leak-curber-enzyme-retrieval`, fijado en la revisión `3c539869744d0a28976276dd19d11c4fd4cc7a36`. El espacio de etiquetas es el vocabulario EC de ExPASy ENZYME (release 02-Sep-2026, SIB, CC BY 4.0), obtenido a través del starter del organizador. No hay datos sobre número de tokens, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas. El nombre del dataset de entrenamiento ("leak-curber") sugiere un esfuerzo por controlar fugas de información entre entrenamiento y evaluación, pero es una inferencia a partir del nombre, no un dato confirmado.

## Capacidades

- Predicción de identificadores de enzima (vocabulario EC de ExPASy ENZYME) a partir de SMILES de reacción química.
- Procesamiento por lotes mediante ficheros Parquet de entrada y salida en JSON Lines.
- Ejecución en CPU y en modo offline, sin dependencia de servicios externos durante la inferencia.
- Interfaz de línea de comandos empaquetada en `/app/predict.py`, pensada para reproducibilidad en un entorno de evaluación.
- No hay evidencia de soporte de tool calling, razonamiento multi-paso, capacidades multimodales ni funciones de agente.
- No hay información sobre capacidades multilingües; la tarea no es lingüística.

## Casos de uso

- Evaluación reproducible en competiciones: el artefacto está diseñado para ejecutarse con un comando fijo sobre un Parquet de entrada, lo que permite reproducir la entrega de un participante en un entorno controlado y offline.
- Anotación asistida de reacciones en pipelines de biocatálisis: dado un conjunto de reacciones en SMILES, el sistema devuelve una predicción por identificador, útil como primer filtro antes de la validación experimental.
- Triaje de candidatos enzimáticos en laboratorio: integrar la salida JSON Lines en un flujo de revisión manual para priorizar qué reacciones requieren caracterización adicional.
- Construcción de líneas base internas: al ser un sistema pequeño y ejecutable en CPU, sirve como referencia de comparación frente a modelos de retrieval propios en tareas de clasificación enzimática.
- Auditoría de fugas de datos: el uso declarado del conjunto `leak-curber-enzyme-retrieval` lo hace adecuado para estudiar cómo se comporta un sistema entrenado con control de fugas frente a particiones de evaluación.
- Docencia y prototipado en quimioinformática: permite ilustrar un pipeline completo de entrada Parquet, inferencia offline y salida JSON Lines sin requerir GPU ni infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la model card indica ejecución en CPU, por lo que no se requiere GPU.
- GPU recomendadas: no aplica según la documentación; cualquier GPU sería opcional.
- Compatibilidad con GPU de consumo: no confirmada; el diseño declarado es CPU-only.
- Almacenamiento: al menos 1,1 GB para el repositorio, más el espacio de los ficheros de entrada y salida.
- Opciones de despliegue: ejecución directa del script `predict.py` en un contenedor con la ruta `/app`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no encajan con un artefacto de retrieval de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (retrieval de enzimas a partir de reacciones) con parámetros, contexto, rendimiento y licencia verificables.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se conocen arquitectura, parámetros, datos de entrenamiento más allá de la fuente, ni metodología de evaluación.
- Licencia no especificada: no puede asumirse uso comercial; es necesario contactar con el autor antes de cualquier despliegue en producción.
- Artefacto de competición: está diseñado para un formato de entrada y salida concreto (Parquet con `id` y `rxn_smiles`; JSON Lines con `id` y `prediction`) y no como API general.
- Dependencia del vocabulario EC de ExPASy ENZYME en su release 02-Sep-2026: cambios posteriores en la taxonomía enzimática pueden invalidar las predicciones.
- Riesgo de sobreajuste al conjunto de evaluación del reto: sin métricas publicadas no es posible estimar la generalización a reacciones fuera de la distribución del concurso.
- Ejecución offline en CPU: el rendimiento en latencia y throughput no está documentado, lo que dificulta planificar cargas de producción.
- Sesgos: no evaluables con la información disponible; en datos químicos es habitual un desequilibrio hacia clases EC sobrerrepresentadas, pero no se confirma para este artefacto.
- Riesgo de alucinación en sentido estricto no aplicable (no es un modelo generativo), pero sí de predicciones erróneas sin indicación de confianza en la salida documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/unsoundbark/da3410-retrieval
- Dataset de entrenamiento declarado: https://huggingface.co/datasets/starkAhmed43/leak-curber-enzyme-retrieval (revisión `3c539869744d0a28976276dd19d11c4fd4cc7a36`)
- Vocabulario EC de referencia (ExPASy ENZYME, SIB, CC BY 4.0): https://enzyme.expasy.org/
