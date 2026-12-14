# suifei/MemGate-0.8B-GGUF

## Resumen

MemGate-0.8B es un modelo especializado en gestión de memoria a largo plazo para agentes conversacionales, desarrollado por el usuario suifei. Se trata de un fine-tuning de Qwen3.5-0.8B (752 millones de parámetros) cuya única tarea es decidir qué información de un diálogo reciente debe persistir en la memoria del agente, qué debe actualizarse y qué debe eliminarse. El modelo recibe como entrada las memorias existentes (hasta diez, etiquetadas de m_01 a m_10) junto con el último turno de conversación, y devuelve un JSON estricto con operaciones ADD, UPDATE o DELETE, o un array vacío para indicar que no hay nada que recordar.

La relevancia de este modelo radica en que ataca un problema concreto de los sistemas RAG de memoria: la contaminación del almacén con información efímera (traducciones puntuales, charla trivial, errores transitorios). El autor reporta una tasa de intercepción del 100% de operaciones NOOP en su conjunto de validación de 200 muestras, además de un 100% de JSON válido y un 0% de identificadores de destino alucinados sobre esa misma distribución. El modelo se distribuye en formato GGUF cuantizado (Q8_0 y Q4_K_M), lo que permite ejecutarlo íntegramente en CPU sin GPU.

El paquete se completa con un servidor MCP local (memgate-mcp) que implementa recuperación híbrida BM25 más embeddings BGE, deduplicación semántica y rollback con auditoría. La licencia es Apache 2.0 y el repositorio GGUF ocupa 2,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tuning de Qwen3.5-0.8B) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración de referencia en llama.cpp) |
| Tipos de cuantización | Q8_0 (774 MiB), Q4_K_M (510 MiB) |
| Idiomas soportados | no disponible (el contrato de inferencia y los ejemplos del autor están en chino e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); chat template y tokenizer embebidos en el propio GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de 752 millones de parámetros, y se afina para una tarea de clasificación estructurada con salida JSON. No se trata de un modelo generativo de propósito general: su espacio de salida está restringido por un esquema (MEMORY_SCHEMA) que define las operaciones ADD, UPDATE y DELETE con campos action, type, target_id, content y confidence.

El autor indica que los 3.000 ejemplos de entrenamiento se destilaron de un profesor Qwen4-35B-A3B-FP8, y que las 200 muestras de validación se extrajeron del mismo pool de destilación. Esta circunstancia es relevante para interpretar las métricas: los resultados del 100% de JSON válido y 100% de NOOP se miden sobre la misma distribución que el entrenamiento, no sobre datos externos. El autor lo reconoce explícitamente en la model card. No se detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo RLHF o DPO; esa información no está disponible.

## Capacidades

- Gestión de memoria de agente: dado un conjunto de memorias existentes y el último turno de diálogo, emite operaciones ADD, UPDATE o DELETE en JSON compacto.
- Filtrado de ruido (NOOP): descarta charla trivial, traducciones puntuales, errores transitorios, discusiones hipotéticas e información consultada en nombre de terceros.
- Actualización de conocimiento: sustituye o invalida memorias previas cuando el usuario cambia una preferencia o corrige un hecho.
- Salida estructurada estricta: genera JSON válido conforme al esquema, con campos tipados (preference, fact, project, constraint) y confianza numérica.
- Ejecución en CPU: el modelo corre sin capas descargadas a GPU y sin coste de API externa.
- Integración MCP: el servidor memgate-mcp expone la memoria como herramienta MCP (stdio o HTTP) con recuperación híbrida BM25 más BGE.
- No soporta tool calling general, ni visión, ni audio, ni razonamiento multi-paso fuera de su tarea de compuerta de memoria.

## Casos de uso

- Memoria persistente de asistentes conversacionales: el modelo se intercala entre el diálogo y la base de datos de memoria para decidir qué guardar; con 8192 tokens de contexto puede procesar hasta diez memorias recuperadas más el turno reciente en una sola pasada.
- Filtrado anti-contaminación en pipelines RAG: al devolver NOOP para información efímera, evita que el almacén vectorial se llene de ruido y que la recuperación posterior devuelva fragmentos irrelevantes.
- Actualización de preferencias de usuario: cuando un usuario cambia de ciudad, de stack tecnológico o de restricciones de proyecto, el modelo emite UPDATE o DELETE sobre el identificador correspondiente en lugar de acumular entradas contradictorias.
- Servidor MCP local para agentes de escritorio: el binario memgate-mcp permite desplegar la memoria en local (stdio/HTTP) con deduplicación semántica y rollback auditado, sin depender de servicios en la nube.
- Agentes de bajo coste en hardware modesto: con Q4_K_M (510 MiB) y ejecución en CPU, el modelo cabe en portátiles y servidores pequeños; el autor mide 93,5 tok/s en CPU frente a 64,2 tok/s con Metal en un Apple M6.
- Consolidación por lotes de historiales: con 0,72 turnos/s en CPU, se pueden procesar conversaciones archivadas de forma secuencial para reconstruir memorias de usuario a partir de logs.
- Investigación sobre compuertas de memoria: sirve como referencia reproducible para comparar estrategias de memoria (append-only frente a compuerta selectiva) en experimentos tipo LongMemEval.

## Benchmarks y rendimiento

| Prueba | MemGate-0.8B | RAG append-only | Notas |
|---|---:|---:|---|
| JSON válido (200 muestras retenidas) | 100% | no aplica | Misma distribución que el entrenamiento |
| Intercepción NOOP (200 muestras) | 100% | no aplica | Anti-contaminación |
| target_id alucinado (200 muestras) | 0% | no aplica | Sobre la misma distribución |
| LongMemEval Oracle EN (30 preguntas) | 13/30 | 23/30 | Lector y juez: Qwen4-35B-A3B-FP8 |
| Actualizaciones de conocimiento (10 preguntas) | 1/10 | 7/10 | Subconjunto de la prueba anterior |
| Abstención en no respondibles (10 preguntas) | 10/10 | 10/10 | Ambos sistemas correctos |
| LongMemEval-S EN (30 preguntas, 15 update + 15 abstención) | 15/30 | 28/30 | 7 ventanas de 4003 devolvieron JSON inválido |
| Slice de actualización EN (50 preguntas) | 2/50 | 43/50 | 15 preguntas solapan con la prueba anterior |
| Slice exploratorio EN→ZH (6 preguntas) | 0/6 | 6/6 | Traducción al chino |

| Medición en CPU (Apple M6, 12 núcleos, 32 GiB, Q8_0, -ngl 0 -t 4 -c 8192) | Resultado |
|---|---:|
| Consolidación media | 1396,5 ms |
| Throughput secuencial | 0,72 turnos/s |
| Recuperación híbrida media (6 consultas, top 6) | 3,6 ms |
| RSS máximo de la compuerta | 1153,3 MiB |
| RSS del proceso Python (BGE, SQLite, intérprete) | 148,2 MiB |

El dato más importante para producción es que, en las pruebas de lectura final, el sistema con compuerta selectiva rinde peor que el RAG append-only (13/30 frente a 23/30 en Oracle; 15/30 frente a 28/30 en LongMemEval-S). El beneficio medido está en la reducción de tokens de entrada al lector (de 2854 a 227 de media), no en la calidad de respuesta final.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para ejecución en CPU con -ngl 0.
- Memoria RAM: el proceso de la compuerta alcanza un RSS máximo de 1153,3 MiB con Q8_0; el proceso Python auxiliar (BGE, SQLite) añade unos 148,2 MiB.
- GPU recomendadas: no aplica para el caso de uso de referencia; el autor observa que en Apple Silicon la ejecución en CPU es un 46% más rápida que con Metal a este tamaño (93,5 frente a 64,2 tok/s).
- Cabe en cualquier equipo consumer: 510 MiB (Q4_K_M) o 774 MiB (Q8_0) de pesos.
- Despliegue: llama.cpp mediante llama-server (comando de una línea con -hf suifei/MemGate-0.8B-GGUF:Q8_0), o descarga local del GGUF. El servidor MCP complementario se ejecuta en Python.
- Latencia y throughput: 1396,5 ms de consolidación media por turno y 0,72 turnos/s en secuencial sobre Apple M6; la recuperación híbrida tarda 3,6 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Formato |
|---|---:|---|---|---|---|
| MemGate-0.8B | 752 M | 8192 | Compuerta de memoria de agente | Apache 2.0 | GGUF |
| Qwen3.5-0.8B (base) | 752 M | no disponible | Generación general | no disponible | safetensors, GGUF |
| RAG append-only (línea base del autor) | no aplica | no aplica | Memoria por acumulación | no aplica | no aplica |

La comparativa con modelos de la misma categoría (compuertas de memoria especializadas) no está disponible en la información proporcionada. El autor solo compara contra la línea base append-only de su propio benchmark.

## Limitaciones y advertencias

- Las métricas del 100% de JSON válido, 100% de NOOP y 0% de target_id alucinado se midieron sobre 200 muestras extraídas del mismo pool de destilación que los 3.000 ejemplos de entrenamiento; no son evidencia de generalización fuera de esa distribución.
- En las pruebas de lectura final (LongMemEval Oracle y LongMemEval-S), el sistema con MemGate respondió correctamente menos preguntas que el RAG append-only (13/30 frente a 23/30 y 15/30 frente a 28/30), y las actualizaciones de conocimiento fueron notablemente peores (1/10 frente a 7/10; 2/50 frente a 43/50).
- El slice exploratorio de traducción al chino obtuvo 0/6 frente a 6/6 del RAG append-only; el rendimiento multilingüe no está caracterizado y los idiomas soportados no se declaran.
- El modelo devolvió JSON inválido en 7 de 4003 ventanas de historial en LongMemEval-S; esas escrituras fallaron y deben gestionarse con reintentos o validación en el pipeline.
- El contrato de inferencia exige un mensaje de sistema en chino con delimitadores y nombres de operación concretos; alterar el prompt o el esquema puede degradar la salida.
- Configuración de decodificación fija recomendada: temperature=0, max_tokens=384 y etiquetas think desactivadas; desviarse de ella no está validado.
- Riesgo de alucinación en target_id y en el contenido de las memorias: aunque el autor reporta 0% en su conjunto de validación, el modelo es pequeño y no se han publicado pruebas adversariales.
- Sesgos: no se documentan evaluaciones de sesgo demográfico, cultural o lingüístico.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones adicionales que conviene verificar antes de desplegar en producción.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/suifei/MemGate-0.8B-GGUF
- Modelo base: https://huggingface.co/suifei/MemGate-0.8B
- Repositorio del servidor MCP: https://github.com/suifei/memgate-mcp
- Resultados LongMemEval Oracle: https://github.com/suifei/memgate-mcp/blob/main/benchmarks/results/longmemeval_oracle.md
- Informe v1 y análisis de errores: https://github.com/suifei/memgate-mcp/blob/main/benchmarks/results/v1_report.md
- Perfil de CPU y reproducción: https://github.com/suifei/memgate-mcp/blob/main/benchmarks/results/cpu_profile.md
- Directorio de benchmarks: https://github.com/suifei/memgate-mcp/tree/main/benchmarks/results
- Implementación en tiempo de ejecución y esquema: https://github.com/suifei/memgate-mcp/blob/main/memory_mcp.py
