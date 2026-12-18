# Shrideep/snap-extract-4b

## Resumen

snap-extract-4b es un modelo experimental de extracción estructurada de información, desarrollado por el usuario Shrideep y publicado en Hugging Face. Su objetivo es convertir documentos en JSON válido extrayendo valores concretos, una tarea crítica en pipelines de procesamiento documental, RAG y automatización de datos. El modelo se distribuye en formato MLX (4 bits) y está pensado para ejecutarse en hardware Apple Silicon, concretamente en un MacBook con chip M5 y 16 GB de RAM.

El modelo parte de Qwen3.5-4B como base, con el modo de razonamiento desactivado y decodificación determinista (temperatura 0). Sobre esa base se ha entrenado un primer adaptador LoRA de rango 8 en las últimas 8 capas, aunque el autor reconoce explícitamente que este adaptador no mejora la precisión de extracción del baseline, por lo que el estado actual debe considerarse una línea base más un experimento fallido. La relevancia actual reside en su enfoque práctico: métricas de evaluación transparentes (precisión de valores, tasa de validez de esquema JSON, fidelidad), análisis de errores detallado y un conjunto de datos de referencia (SOB) para medir extracción estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-4B) con adaptador LoRA de rango 8 en las últimas 8 capas |
| Parametros totales | 4B (modelo base Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; las entradas evaluadas tienen como máximo unos 3.000 tokens |
| Tipos de cuantizacion | MLX 4 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B en cuantización MLX de 4 bits, con el modo de razonamiento desactivado y temperatura 0 para extracción determinista. Sobre esta base se entrenó un adaptador LoRA de rango 8 aplicado a las últimas 8 capas, durante 800 iteraciones sobre el split de entrenamiento del dataset interfaze-ai/sob. El autor aplicó una separación estricta de datos: eliminó del entrenamiento y validación los registros que compartían record_id, source_id, pregunta o párrafo de contexto con los 100 registros de test utilizados para la evaluación.

No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset. El adaptador LoRA no mejora la precisión de valores respecto al baseline (0,724 frente a 0,755), aunque sí reduce ligeramente la latencia mediana (2,87 s frente a 3,49 s) y mejora la tasa de validez de esquema JSON (0,980 frente a 0,960). El autor lo describe como un primer intento sin mejora estadísticamente significativa.

## Capacidades

- Extracción de valores estructurados desde documentos de texto hacia JSON.
- Generación de salida conforme a un esquema JSON (structured output), con una tasa de validez de esquema del 96 % en el baseline.
- Extracción de campos con fidelidad al texto fuente (métrica de faithfulness de 0,831 en el baseline).
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de GPU dedicada.
- Decodificación determinista (temperatura 0) para resultados reproducibles.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Extracción de campos desde contratos y documentos legales: el modelo convierte párrafos en valores JSON concretos (por ejemplo, estado de propiedad o fechas), adecuado para pipelines de digitalización documental donde se requiere salida estructurada y reproducible.
- Procesamiento de formularios y expedientes en RAG: integrado como paso de extracción tras la recuperación de contexto, aprovechando su ventana de hasta ~3.000 tokens de entrada y su tasa de validez de esquema del 96 %.
- Automatización de ingesta de datos en bases de datos: el modelo genera JSON que se inserta directamente en tablas, reduciendo el trabajo manual de transcripción.
- Evaluación de calidad de extracción en investigación: el repositorio incluye métricas reproducibles (precisión de valores, fidelidad, tasa de esquema) y scripts de evaluación sobre el split de test de SOB, útil como referencia metodológica.
- Prototipado local en portátiles Apple Silicon: con 3,92 GB de memoria MLX pico y latencia mediana de 3,49 s por petición, es viable para pruebas de concepto sin infraestructura cloud.
- Extracción de respuestas de preguntas sobre documentos: el modelo responde a preguntas concretas extrayendo el fragmento exacto del contexto, útil en tareas de QA documental con salida estructurada.

## Benchmarks y rendimiento

Evaluación sobre 100 registros del split de test de SOB (semilla 42), en un MacBook con chip M5 y 16 GB de RAM:

| Metrica | Baseline (Qwen3.5-4B MLX 4-bit) | LoRA (run8) | Schematron-8B (referencia publicada) | Qwen3.5-35B-A3B (referencia publicada) |
|---|---:|---:|---:|---:|
| Precisión de valores | 0,755 (IC 95 %: 0,692-0,812) | 0,724 | 0,749 | 0,829 |
| Tasa de validez de esquema JSON | 0,960 | 0,980 | No disponible | No disponible |
| Fidelidad (faithfulness) | 0,831 | No disponible | No disponible | No disponible |
| Respuestas perfectas | 0,360 | No disponible | No disponible | No disponible |
| Latencia mediana de generación | 3,49 s | 2,87 s | No disponible | No disponible |
| Latencia p95 | 5,69 s | No disponible | No disponible | No disponible |
| Memoria MLX pico | 3,92 GB | No disponible | No disponible | No disponible |

El autor señala que, con solo 100 registros, su baseline y Schematron-8B no se pueden distinguir estadísticamente. El análisis de errores del baseline identifica 104 valores incorrectos en los registros que pasaron esquema y cobertura: 56 corresponden a "hecho correcto, span incorrecto", 38 a valor incorrecto (entidad, razonamiento o aritmética), y el resto a longitud u orden de arrays y a valores nulos no permitidos por el esquema (los 4 fallos de esquema).

## Requisitos de hardware

- VRAM/memoria estimada: 3,92 GB de memoria MLX pico en inferencia con cuantización de 4 bits.
- Hardware de referencia: MacBook con chip Apple M5 (chip base) y 16 GB de RAM unificada.
- Compatibilidad con GPU dedicadas: no documentada; el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 8 GB de memoria unificada (estimación basada en el pico de 3,92 GB).
- Opciones de despliegue: librería MLX de Apple; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: mediana de 3,49 s y p95 de 5,69 s por petición (prefill + decode) en M5, en peticiones individuales; el autor advierte que no es comparable con tiempos de leaderboards.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión de valores (SOB, 100 registros) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snap-extract-4b (baseline) | 4B | No disponible (~3.000 tokens evaluados) | 0,755 | Apache 2.0 | Hugging Face (MLX) |
| Schematron-8B | 8B | No disponible | 0,749 | No disponible | No disponible |
| Qwen3.5-35B-A3B | 35B (MoE, 3B activos) | No disponible | 0,829 | No disponible | No disponible |

El modelo de 4B iguala en precisión a Schematron-8B (diferencia dentro del ruido con 100 registros) con la mitad de parámetros, y queda por debajo de Qwen3.5-35B-A3B (0,829), que es un modelo mucho mayor.

## Limitaciones y advertencias

- El adaptador LoRA incluido no mejora la precisión de extracción respecto al baseline; el autor lo califica explícitamente como un primer intento sin mejora.
- La precisión de valores del baseline es del 75,5 %, con un 36 % de respuestas perfectas: no es adecuado para producción sin validación humana o reglas adicionales.
- El error más frecuente es devolver el span incorrecto (frase completa en lugar del valor exacto), lo que puede requerir post-procesado.
- Puede devolver valores nulos donde el esquema no los permite, causando fallos de validación JSON.
- El rendimiento en contexto largo no está probado; las entradas evaluadas son de hasta ~3.000 tokens.
- Solo soporta inglés.
- Las métricas provienen de 100 registros y de una sola máquina, por lo que la comparación con otros modelos tiene baja potencia estadística.
- No hay documentación de soporte para tool calling, agentes ni otras capacidades, y el pipeline no está especificado en la ficha de Hugging Face.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener sus propias condiciones que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shrideep/snap-extract-4b
- Dataset SOB: https://huggingface.co/datasets/interfaze-ai/sob
- Repositorio SOB: https://github.com/InterfazeAI/sob
- Resultados del LoRA (referenciado en la model card): RESULTS_LORA.md
- Resultados del baseline (referenciado en la model card): RESULTS.md
