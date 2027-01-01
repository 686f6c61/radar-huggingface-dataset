# yamamotoken/sheet-lora

## Resumen

sheet-lora es un adaptador LoRA de aproximadamente 25 MB en formato MLX, desarrollado por el usuario yamamotoken, que se aplica sobre el modelo base `lmstudio-community/gemma-4-E4B-it-MLX-4bit` (Gemma 4 E4B cuantizado a 4 bits). Su propósito es especializar el modelo base en dos tareas concretas sobre hojas de cálculo en japonés: convertir preguntas en lenguaje natural sobre una tabla en consultas SQLite, y traducir instrucciones de edición en un conjunto fijo de operaciones estructuradas. El adaptador se entrenó para manejar particularidades habituales de las hojas de cálculo japonesas, como ejercicios fiscales que empiezan en abril, fechas en era japonesa (wa-reki), marcas 〇× y filas de totales mezcladas con los datos.

El modelo es relevante para desarrolladores que necesitan añadir capacidades de text-to-SQL y edición estructurada sobre datos tabulares japoneses sin entrenar un modelo desde cero: el adaptador pesa unos 25 MB y se combina con un modelo base ya cuantizado para ejecutarse en Apple Silicon mediante `mlx-lm`. La model card reporta mejoras medibles en tablas con "peculiaridades" japonesas (de 58/89 a 76/89 en preguntas) a costa de una ligera regresión en libros contables convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre transformer Gemma 4 E4B; LoRA aplicado en las 16 capas posteriores, rank 8, scale 10 |
| Parametros totales | No disponible (adaptador de ~25 MB; el modelo base Gemma 4 E4B es un modelo de ~4B efectivos según la nomenclatura E4B, dato no confirmado en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (MLX 4bit); la model card evalua tambien una variante con MLP en 4 bits |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA); se carga sobre pesos MLX 4bit del modelo base |

## Arquitectura y entrenamiento

El adaptador LoRA se añade a las 16 capas posteriores del modelo base con rango 8 y escala 10, y se entrenó durante 600 pasos. El corpus de entrenamiento es sintético y generado por programa (no por un LLM): 900 ejemplos de preguntas y agregaciones sobre tablas ficticias, 600 ejemplos de edición y 1.500 ejemplos de tablas con peculiaridades japonesas. Se excluyeron del entrenamiento las frases y las tablas con encabezados idénticos a los del conjunto de evaluación.

El modelo base Gemma 4 E4B está cuantizado a 4 bits en formato MLX. La model card evalúa además una variante en la que la capa MLP (la de mayor coste computacional) se cuantiza también a 4 bits, reduciendo la memoria tras la carga de 4,29 GB a 2,64 GB en una aplicación que lee la tabla de embeddings (~1,6 GB) desde disco; con `mlx_lm` el consumo es mayor. El adaptador requiere el formato exacto de prompt que aparece en `example.py`; con instrucciones distintas, los resultados reportados no se mantienen.

## Capacidades

- Generación de consultas SQLite a partir de preguntas en lenguaje natural sobre hojas de cálculo en japonés.
- Traducción de instrucciones de edición en un conjunto fijo de operaciones estructuradas (por ejemplo, ordenación por columna).
- Manejo de peculiaridades de hojas de cálculo japonesas: ejercicios fiscales iniciados en abril, fechas en era japonesa, marcas 〇× y filas de totales intercaladas en los datos.
- Soporte de agregaciones (SUM, GROUP BY, filtros por rango de fechas).
- Solo japonés.
- No soporta tool calling ni function calling (no reportado).
- No soporta agentes ni razonamiento multi-paso más allá de la generación de SQL y operaciones de edición (no reportado).

## Casos de uso

- Traducción de preguntas a SQL sobre libros de contabilidad japoneses: el modelo convierte preguntas como "ventas totales por tienda en el primer semestre fiscal" en consultas SQLite con filtros de fecha correctos, gestionando ejercicios que empiezan en abril.
- Automatización de informes de ventas: a partir de una hoja con filas de totales intercaladas, el adaptador genera agregaciones por tienda o periodo sin contar doble las filas de totales.
- Edición asistida de hojas de cálculo: instrucciones como "ordenar por ventas con impuestos de mayor a menor" se traducen en operaciones estructuradas (`sort`) que la aplicación aplica sobre la tabla.
- Limpieza y transformación de datos con marcas 〇×: el adaptador reconoce símbolos japoneses de sí/no como valores de columna en filtros y agregaciones.
- Integración en aplicaciones locales de análisis de datos en Mac: al ser un LoRA de 25 MB sobre un base 4bit, se puede incluir en una app de escritorio que lea las tablas desde disco y ejecute las consultas con SQLite.
- Migración de hojas japonesas a bases de datos relacionales: generación de consultas SQLite para poblar y consultar tablas extraídas de Google Sheets.
- Procesamiento de fechas en era japonesa: normalización de fechas para filtros `BETWEEN` en consultas SQL.

## Benchmarks y rendimiento

Resultados publicados en la model card (test, 2027-01-01):

| Test | Base (sin LoRA) | LoRA | LoRA + MLP 4 bits |
|---|---|---|---|
| Preguntas sobre tablas con peculiaridades | 58/89 | 76/89 | 75/89 |
| Añadir columnas a tablas con peculiaridades | 10/14 | 12/14 | 11/14 |
| Preguntas y agregaciones sobre libros convencionales | 70/77 | 69/77 | 71/77 |
| Edición de libros convencionales | 47/48 | 46/48 | 46/48 |

Nota de la model card: al añadir solo el LoRA, el rendimiento en libros convencionales bajó una pregunta en cada categoría. La variante se seleccionó con los conjuntos dev y de confirmación, y el test se midió una sola vez después. Las métricas se obtuvieron a través de la aplicación no publicada `sheet-llm`, que se encarga de leer fechas en era japonesa y marcas △, ejecutar el SQL y reintentar en caso de fallo; sin esa aplicación los resultados son inferiores.

## Requisitos de hardware

- VRAM/memoria estimada: 4,29 GB tras la carga con el base 4bit; 2,64 GB con la variante que cuantiza también el MLP a 4 bits, en una aplicación que lee la tabla de embeddings (~1,6 GB) desde disco. Con `mlx_lm` el consumo es mayor (valor exacto no disponible).
- GPU recomendadas: Apple Silicon (Mac) es el entorno previsto, ya que el formato es MLX; no se reportan requisitos para GPU NVIDIA/AMD.
- Cabe en GPU de consumo: sí, en Mac con Apple Silicon; no hay datos para GPUs de consumo con CUDA.
- Opciones de despliegue: `mlx-lm` (carga con `load(..., adapter_path=...)`); se descarga con `hf download`. No hay soporte reportado para vLLM, llama.cpp, Ollama ni TGI (el formato MLX lo limita a Apple Silicon).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de la misma categoría (adaptadores LoRA de text-to-SQL sobre hojas de cálculo japonesas). Como referencia, el propio adaptador se compara contra su modelo base sin LoRA (Gemma 4 E4B 4bit MLX), con los resultados de la tabla de benchmarks. Comparativa con otros modelos: no disponible.

## Limitaciones y advertencias

- No puede resolver tablas con celdas combinadas que dejan en blanco la segunda fila (0/5 en test); en esos casos puede devolver sumas inferiores sin dar error.
- Se han observado errores como invertir "orden ascendente" por "orden descendente"; conviene verificar el contenido antes de aplicar ediciones.
- Los conjuntos de evaluación y de entrenamiento son tablas ficticias; no se ha medido el rendimiento sobre hojas de cálculo reales.
- El adaptador requiere el formato exacto de prompt de `example.py`; con otras instrucciones, los resultados publicados no se garantizan.
- Las métricas se obtuvieron con la aplicación no publicada `sheet-llm`; usar el modelo solo reduce la calidad.
- No se ha entrenado la tarea de selección de cuentas contables.
- Solo japonés; no hay soporte multilingüe reportado.
- Licencia Apache 2.0: permite uso comercial, pero se hereda la licencia y las condiciones del modelo base Gemma 4 E4B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; tamaño de repo reportado de 0,0 GB (los pesos del LoRA son ~25 MB según la model card).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yamamotoken/sheet-lora
- Modelo base: https://huggingface.co/lmstudio-community/gemma-4-E4B-it-MLX-4bit
- Dataset de evaluación: https://huggingface.co/datasets/yamamotoken/sheet-llm-bench
