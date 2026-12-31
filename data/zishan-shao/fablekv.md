# Zishan-Shao/FableKV

## Resumen

FableKV es un conjunto de parámetros de proyección de baja categoría (low-rank) para las proyecciones K/V de cada capa de Qwen3-8B, desarrollado por el usuario Zishan-Shao. No se trata de un modelo nuevo: es una técnica de compresión de KV cache que, dado un presupuesto de rango, selecciona un subespacio de baja dimensión para las claves y valores de cada capa. La calibración se realiza en modo offline alineando los estados ocultos posteriores a la última normalización con una trayectoria de razonamiento dada.

El repositorio publica parámetros de proyección (bases ortogonales, máscaras de selección de direcciones y configuración de ajuste) junto con registros de experimentos emparejados. Cada conjunto de parámetros conserva 36.352 de 73.728 direcciones (49,31 %) y ocupa aproximadamente 151 MB. Los pesos base de Qwen3-8B deben descargarse por separado.

Su relevancia radica en que evalúa la compresión de KV cache no solo por la coincidencia de la siguiente acción, sino por la capacidad del modelo de completar tareas multi-turno con llamadas a herramientas. En la comparativa con TraceKV Fixed y Palu, bajo el mismo presupuesto de rango, FableKV mejora la tasa de finalización de tareas BFCL en 11,11 puntos porcentuales en modo de interacción cerrada, aunque empeora en MATH-500 con el límite de longitud evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B) con proyecciones K/V de baja categoría |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende de Qwen3-8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | No disponible |
| Formato de pesos | No disponible (los archivos de proyección son `.pt`: `basis.pt`, `mask.pt`, `fit.json`) |
| Direcciones K/V conservadas | 36.352 / 73.728 (49,31 %) |
| Tamaño del repositorio | 4,8 GB |
| Tamaño por conjunto de parámetros | Aproximadamente 151 MB |

## Arquitectura y entrenamiento

FableKV no entrena un modelo desde cero ni hace fine-tuning de los pesos de Qwen3-8B. Su procedimiento consiste en una calibración offline por capa: para cada capa de atención, se calcula una base ortogonal de las proyecciones Key y Value y se selecciona un subconjunto de direcciones mediante una máscara, respetando un presupuesto de rango global. La selección de subespacios se guía por la coincidencia entre los estados ocultos posteriores a la última normalización del modelo comprimido y los del modelo original a lo largo de una trayectoria de inferencia concreta.

El repositorio compara tres métodos bajo el mismo presupuesto de rango (36.352 direcciones, 49,31 %) y con la misma asignación de rango por grupos de Palu: FableKV (calibrado sobre estados ocultos tras la última normalización), TraceKV Fixed (calibrado sobre la distribución de política del siguiente paso) y Palu (calibrado sobre la reconstrucción de K/V históricos). Se publican tres semillas de calibración (314, 315, 316). En el caso de FableKV y TraceKV Fixed se realizan 8 sondas aleatorias por semilla. La evaluación se lleva a cabo plegando las proyecciones de vuelta en pesos densos; el ahorro real de memoria de KV cache y la velocidad de inferencia dependen del backend de ejecución. Se recomienda usar una revisión fija de Qwen3-8B (`b968826d9c46dd6066d109eabc6255188de91218`) y aplicar la proyección una sola vez desde el modelo base original.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3-8B (el modelo no añade capacidades nuevas, sino que preserva las del base bajo compresión de KV cache).
- Llamada a herramientas (tool calling) y razonamiento multi-paso, evaluados mediante BFCL multi-turno.
- Interacción multiturno con herramientas en modo de bucle cerrado (el modelo decide y ejecuta acciones sucesivas hasta completar la tarea).
- Razonamiento matemático, evaluado en MATH-500 con límite de 16.384 tokens.
- Capacidades multilingües limitadas a chino e inglés según las etiquetas del repositorio.
- No se documentan capacidades de visión, audio ni modo de pensamiento extendido específicas de esta adaptación.

## Casos de uso

- Agentes con llamadas a herramientas en producción: el paquete reduce las direcciones K/V a la mitad con un coste mínimo en la coincidencia de la siguiente acción (208/279 frente a 206/279 de TraceKV Fixed), lo que permite desplegar agentes multi-turno con menor huella de KV cache en backends que admitan proyecciones plegadas.
- Flujos de automatización de tareas cerradas (búsqueda de recursos, reservas, operaciones encadenadas): FableKV completa 71/279 tareas BFCL frente a 40/279 de TraceKV Fixed, por lo que es adecuado cuando la métrica crítica es la finalización de la tarea y no la coincidencia paso a paso.
- Investigación en compresión de KV cache: el repositorio incluye registros paso a paso, resúmenes estadísticos emparejados y manifiestos SHA-256 que permiten reproducir y auditar la comparativa entre métodos de selección de subespacios.
- Evaluación comparativa de métodos de baja categoría bajo presupuesto de rango: al compartir la asignación de rango de Palu y las mismas 32 trayectorias OpenSeeker de calibración, sirve como banco de pruebas controlado para medir el impacto de la señal de calibración (estados ocultos frente a distribución de política frente a reconstrucción de K/V).
- Despliegue con requisitos de memoria estrictos en GPUs de consumo: al conservar el 49,31 % de las direcciones, permite reducir potencialmente la memoria de KV cache en contextos largos, siempre que el backend de inferencia soporte la aplicación de las proyecciones.
- Análisis de compromiso entre tareas de razonamiento y tareas agénticas: los datos publicados (FableKV 679/1.500 en MATH-500 frente a 796/1.500 de TraceKV Fixed) sirven para decidir en qué cargas de trabajo conviene priorizar una señal de calibración u otra.

## Benchmarks y rendimiento

| Benchmark | Metrica | TraceKV Fixed | FableKV | Diferencia |
|---|---|---:|---:|---:|
| BFCL multi-turno (93 tareas, 3 semillas) | Coincidencia de acción con prefijo fijo | 206/279 | 208/279 | +0,72 pp |
| BFCL multi-turno (93 tareas, 3 semillas) | Tarea completada en bucle cerrado | 40/279 | 71/279 | +11,11 pp |
| MATH-500 (límite 16.384 tokens) | Aciertos totales | 796/1.500 | 679/1.500 | No disponible el porcentaje exacto |
| MATH-500 (pares con final natural, 564 pares) | Aciertos | 548 | 548 | 0 |

Condiciones de evaluación: decodificación greedy, límite de 2.048 tokens por respuesta en los experimentos de BFCL, y MATH-500 con límite de 16.384 tokens. Los resultados solo cubren el subconjunto evaluado y la precisión sin límite de longitud es desconocida. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de Qwen3-8B y del backend, aunque la compresión reduce las direcciones K/V al 49,31 %.
- GPU recomendadas: no disponible explícitamente; el tamaño del modelo base (8.000 millones de parámetros) sugiere GPU con al menos 16 GB de VRAM para precisión reducida, pero no se documenta en el repositorio.
- ¿Cabe en GPU de consumo?: no disponible; no se especifican requisitos mínimos ni cuantizaciones compatibles.
- Opciones de despliegue: `benchmarks/run.py` del repositorio de código de FableKV con el parámetro `--fit` apuntando al directorio de proyección. No se listan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor indica que la velocidad de inferencia y el ahorro real de KV cache dependen del backend de ejecución.
- Descarga de parámetros: aproximadamente 151 MB por conjunto de proyección mediante `huggingface_hub`; los pesos base de Qwen3-8B se descargan aparte.

## Comparativa con modelos similares

| Método | Señal de calibración | Direcciones K/V conservadas | BFCL tarea completa | MATH-500 (16k) | Licencia |
|---|---|---:|---:|---:|---|
| FableKV | Estados ocultos tras última normalización | 36.352 / 73.728 (49,31 %) | 71/279 | 679/1.500 | No disponible |
| TraceKV Fixed | Distribución de política del siguiente paso | 36.352 / 73.728 (49,31 %) | 40/279 | 796/1.500 | No disponible |
| Palu | Reconstrucción de K/V históricos | 36.352 / 73.728 (49,31 %) | No disponible en la información | No disponible | No disponible |
| Qwen3-8B sin compresión (referencia) | No aplica | 73.728 (100 %) | No disponible | No disponible | No disponible |

Los tres métodos comparten la asignación de rango por grupos de Palu y las 32 trayectorias OpenSeeker de calibración. No se dispone de comparativas con otras técnicas externas de compresión de KV cache en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada en el repositorio: no se puede garantizar su uso comercial sin consultar al autor.
- No es un modelo independiente: requiere descargar los pesos base de Qwen3-8B y aplicar la proyección desde una revisión fija del modelo base; su licencia y restricciones dependen también de las de Qwen3-8B.
- El empeoramiento en MATH-500 con límite de 16.384 tokens (679 frente a 796 aciertos) indica que la compresión puede degradar el razonamiento matemático dependiente de longitud; la precisión sin límite de longitud es desconocida.
- Los resultados de BFCL cubren solo 93 tareas seleccionadas y 3 semillas; el autor advierte de que el comportamiento varía entre tareas.
- El ahorro efectivo de memoria y el rendimiento real dependen del backend de ejecución; la evaluación se realizó plegando las proyecciones en pesos densos.
- Riesgo de alucinación y sesgos inherentes a Qwen3-8B: no se documentan análisis específicos de sesgo ni tasas de alucinación en la información disponible.
- Idiomas soportados limitados a chino e inglés; no se documenta cobertura de otros idiomas.
- Repositorio con 0 descargas y 0 me gusta en el momento de la consulta: no hay evidencia pública de uso en producción ni revisión independiente.
- No se especifican tipos de cuantización compatibles; aplicar cuantización adicional sobre un modelo ya comprimido puede acumular degradación no medida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Zishan-Shao/FableKV
- Parámetros FableKV (semilla 314): https://huggingface.co/Zishan-Shao/FableKV/tree/main/models/Qwen3-8B/openseeker-r36352-v1/fablekv/seed-314
- Guía de carga y verificación (nueve conjuntos de parámetros): https://huggingface.co/Zishan-Shao/FableKV/blob/main/models/Qwen3-8B/openseeker-r36352-v1/README.md
- Trayectoria experimental y descripción de campos: https://huggingface.co/Zishan-Shao/FableKV/blob/main/motivations/fablekv-v1/README.md
- Estadísticas emparejadas: https://huggingface.co/Zishan-Shao/FableKV/blob/main/motivations/fablekv-v1/summary.json
- Registros de eventos paso a paso: https://huggingface.co/Zishan-Shao/FableKV/tree/main/motivations/fablekv-v1
- Manifiesto SHA-256 de los archivos de parámetros: https://huggingface.co/Zishan-Shao/FableKV/blob/main/models/Qwen3-8B/openseeker-r36352-v1/manifest.json
- Parámetros FableKV (directorio base): https://huggingface.co/Zishan-Shao/FableKV/tree/main/models/Qwen3-8B/openseeker-r36352-v1/fablekv
- Parámetros TraceKV Fixed: https://huggingface.co/Zishan-Shao/FableKV/tree/main/models/Qwen3-8B/openseeker-r36352-v1/tracekv
- Parámetros Palu: https://huggingface.co/Zishan-Shao/FableKV/tree/main/models/Qwen3-8B/openseeker-r36352-v1/palu
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Revisión fija de Qwen3-8B recomendada: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
