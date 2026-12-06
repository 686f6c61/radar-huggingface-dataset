# teyfikoz/clauseguard-contract-model

## Resumen

ClauseGuard Contract Model v1.0.0 es un modelo de clasificación de cláusulas contractuales desarrollado por el usuario teyfikoz y publicado en Hugging Face bajo licencia MIT. Se trata de un modelo especializado en el análisis de contratos legales que clasifica fragmentos de texto en ocho tipos de cláusula (ley aplicable, terminación, limitación de responsabilidad, confidencialidad, propiedad intelectual, pago, renovación y resolución de disputas) y, adicionalmente, asigna un nivel de riesgo (bajo, medio o alto) a cada cláusula.

El modelo se ha entrenado sobre datos reales del dataset CUAD v1 (Contract Understanding Atticus Dataset), compuesto por 510 contratos, con un total de 1959 muestras de entrenamiento. Se distribuye en formato ONNX y se consume a través de la librería propia `clauseguard`, lo que sugiere un enfoque orientado al despliegue ligero y a la integración en pipelines de procesamiento documental más que a la generación de texto libre.

La relevancia de este modelo radica en su carácter vertical: frente a los grandes modelos generativos de propósito general, ClauseGuard apuesta por una tarea acotada de clasificación con métricas declaradas altas (88,4 % de precisión en tipo de cláusula y 99,7 % en nivel de riesgo). No obstante, la información pública disponible es muy limitada: el repositorio tiene 0 GB, no se especifican parámetros, arquitectura base ni idiomas soportados, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se distribuye como modelo ONNX; no se detalla la arquitectura base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX, habitualmente compatible con cuantización int8 en runtime) |
| Idiomas soportados | no disponible (el dataset CUAD está en inglés; no se declara soporte multilingüe) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Lo único verificable es que se distribuye en formato ONNX y que se consume mediante la librería `clauseguard`, lo que apunta a un modelo de clasificación de secuencias (probablemente un encoder tipo transformer o un clasificador ligero) optimizado para inferencia. No se especifica el número de parámetros, la longitud máxima de secuencia ni la arquitectura base.

En cuanto al entrenamiento, el autor declara el uso de datos reales de CUAD v1 (510 contratos, obtenidos de Kaggle), con 1959 muestras de entrenamiento. La tarea es doble: clasificación de tipo de cláusula en 8 clases y clasificación de nivel de riesgo en 3 clases. No se documenta si hubo aumento de datos, validación cruzada, técnicas de regularización ni el proceso de etiquetado del nivel de riesgo (que no forma parte del dataset CUAD original y, por tanto, parece haber sido anotado o derivado por el autor).

## Capacidades

- Clasificación de fragmentos contractuales en 8 tipos de cláusula: `governing_law`, `termination`, `limitation_liability`, `confidentiality`, `ip_ownership`, `payment`, `renewal` y `dispute_resolution`.
- Asignación de nivel de riesgo en 3 categorías: bajo, medio y alto.
- Análisis de texto contractual en inglés (derivado del dataset CUAD).
- Integración mediante API Python a través de la librería `clauseguard`.
- Despliegue en formato ONNX, apto para runtimes de inferencia ligeros.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No se declara capacidad multilingüe.

## Casos de uso

- Triaje de contratos en despachos jurídicos: el modelo permite clasificar automáticamente cláusulas de un contrato y priorizar la revisión humana en aquellas marcadas como riesgo alto, reduciendo el tiempo de primera lectura.
- Extracción estructurada en pipelines de gestión documental: integrado vía ONNX, puede procesar lotes de contratos y etiquetar cada fragmento por tipo de cláusula para alimentar un índice de búsqueda o un repositorio legal.
- Revisión de cumplimiento en cláusulas de confidencialidad y propiedad intelectual: al detectar específicamente estas categorías, facilita auditorías de NDA y acuerdos de cesión de derechos.
- Control de riesgo en contratos de proveedores: la clasificación de nivel de riesgo permite generar alertas automáticas cuando aparecen cláusulas de limitación de responsabilidad o terminación consideradas de riesgo alto.
- Automatización de la renovación y terminación: la detección de cláusulas de `renewal` y `termination` ayuda a construir calendarios de vencimientos y avisos contractuales.
- Análisis de resolución de disputas y ley aplicable: útil en departamentos legales internacionales para identificar jurisdicción y mecanismo de resolución antes de escalar un contrato.
- Enriquecimiento de bases de conocimiento legales: las etiquetas generadas pueden usarse para entrenar o validar otros modelos de clasificación o para construir datasets anotados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión en tipo de cláusula (8 clases) | 88,4 % |
| Precisión en nivel de riesgo (3 clases) | 99,7 % |
| Muestras de entrenamiento | 1959 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con modelos similares. Las métricas anteriores son las declaradas por el autor en la model card y no se especifica el conjunto de evaluación ni si corresponden a validación o test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio figura como 0,0 GB y no se detalla el número de parámetros).
- GPU recomendadas: no disponible; al ser un modelo ONNX de clasificación, es probable que funcione en CPU, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; por el formato ONNX y la tarea de clasificación, es plausible que quepa en GPUs de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: ONNX Runtime a través de la librería `clauseguard`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de clasificación de cláusulas contractuales ni con modelos legales de referencia, y no se dispone de datos suficientes (parámetros, contexto, benchmarks) para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan arquitectura, parámetros, contexto ni proceso de evaluación, lo que dificulta la reproducibilidad.
- Las métricas declaradas (88,4 % y 99,7 %) no especifican el conjunto de evaluación ni el método de cálculo; deben tomarse con cautela.
- El nivel de riesgo no forma parte del dataset CUAD original, por lo que su etiquetado parece derivado por el autor y no está documentado.
- El modelo está entrenado sobre contratos en inglés (CUAD); no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinación y error de clasificación inherente a cualquier modelo supervisado; no debe usarse como sustituto de revisión legal profesional.
- Posibles sesgos derivados de la composición de CUAD (contratos de un contexto jurídico concreto, mayoritariamente estadounidense).
- Licencia MIT: permite uso comercial, pero no se ofrece garantía ni se documenta un proceso de validación en producción.
- El repositorio figura con 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.
- La fecha de creación indicada (2026-12-06) es futura respecto a la información habitual disponible; conviene verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teyfikoz/clauseguard-contract-model
- Dataset CUAD (Contract Understanding Atticus Dataset): https://www.atticusprojectai.org/cuad
- Dataset en Hugging Face: https://huggingface.co/datasets/theatticusproject/cuad
