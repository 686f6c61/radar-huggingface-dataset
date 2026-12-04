# zjh3417/aivc-eval-formal-single-stage-v2

## Resumen

`zjh3417/aivc-eval-formal-single-stage-v2` no es un modelo de lenguaje, sino un repositorio de artefactos de evaluación del proyecto AIVC-Eval. Contiene ficheros preajustados (representaciones PCA numéricas y clasificadores de tarea) asociados a cohortes biológicas concretas: PBMC10K, Liver y Lung. Cada cohorte se identifica con un identificador de receta (SCA-R4619, SCA-R4620, SCA-R4621).

Los artefactos derivan de los datasets de CellFM publicados por Yuansong Zeng (2025) bajo licencia CC BY 4.0, y la contribución propia del proyecto se distribuye únicamente para uso académico bajo CC-BY-NC-4.0. El repositorio no incluye pesos de red neuronal de gran escala ni una arquitectura transformer: los ficheros son matrices `.npy` (componentes y media de PCA) y estados de clasificador en `.pt`.

Por su naturaleza, este repositorio no sirve para generación de texto ni para tareas de IA generativa. Su relevancia es acotada: proporciona material reproducible (con hashes SHA-256 verificables) para recetas de evaluación del catálogo AIVC-Eval sobre datos de biología celular. El tamaño total del repo es de 0,0 GB según Hugging Face, coherente con el reducido tamaño de los ficheros listados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (artefactos de evaluación: PCA y clasificador, no red neuronal de lenguaje) |
| Parametros totales | No disponible (no es un modelo con parámetros de lenguaje; los ficheros pesan entre 14 KB y 8 MB) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de contexto de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Other (contribución del proyecto CC-BY-NC-4.0; materiales de origen CC BY 4.0) |
| Formato de pesos | `.pt` (estado de clasificador) y `.npy` (componentes y media de PCA) |

## Arquitectura y entrenamiento

No hay una arquitectura de modelo de lenguaje. Los ficheros `components.npy` y `mean.npy` contienen los parámetros de una representación PCA ajustada a cada cohorte, y `classifier_state.pt` contiene el estado de un clasificador de tarea. La model card indica que la contribución del proyecto es una "representación PCA numérica ajustada al proyecto, estadísticas PCA o clasificador de tarea identificado por separado".

No se documenta el número de tokens, la composición del dataset de entrenamiento ni si hubo RLHF o DPO, porque no se trata de un modelo generativo. Los datos de origen son los datasets de CellFM (Zeng, 2025) para las cohortes PBMC10K, Liver y Lung.

## Capacidades

- No es un modelo generativo: no genera texto, código ni respuestas.
- Proporciona artefactos de evaluación reproducibles para recetas del catálogo AIVC-Eval.
- Incluye representaciones PCA ajustadas por cohorte (PBMC10K, Liver, Lung).
- Incluye clasificadores de tarea por cohorte.
- Verificación de integridad mediante SHA-256 por fichero.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reproducción de evaluaciones: usar los ficheros con los hashes indicados para replicar exactamente una receta del catálogo AIVC-Eval y garantizar comparabilidad entre ejecuciones.
- Verificación de integridad de artefactos: comprobar el SHA-256 de cada `.npy` y `.pt` antes de integrarlos en un pipeline de evaluación.
- Evaluación sobre datos de biología celular: aplicar la representación PCA y el clasificador de la cohorte correspondiente (PBMC10K, Liver o Lung) para tareas de clasificación asociadas a esa cohorte.
- Auditoría de licencias: revisar la cadena de atribución (CellFM, CC BY 4.0) y las restricciones de uso académico antes de incorporar los artefactos a un proyecto.
- Integración en pipelines académicos: cargar los estados `.pt` y matrices `.npy` en scripts de evaluación existentes del proyecto AIVC-Eval.
- Control de versiones de benchmarks: fijar la revisión del repositorio y el hash de cada fichero para congelar la versión del benchmark usada en un experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: mínima; los ficheros más grandes son de aproximadamente 8 MB (componentes PCA de la cohorte Liver), por lo que caben en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente, y la ejecución en CPU es viable.
- Cabe en GPU consumer: sí, en todas.
- Opciones de despliegue: carga directa con PyTorch (`.pt`) y NumPy (`.npy`); no aplican servidores de inferencia como vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (artefactos de evaluación de benchmarks biológicos).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe emplearse para generación de texto, código ni tareas conversacionales.
- Uso comercial restringido: la contribución del proyecto se libera solo para uso académico bajo CC-BY-NC-4.0.
- Obligación de conservar los avisos de atribución de los materiales de origen (CellFM, CC BY 4.0).
- Los artefactos están ligados a cohortes concretas (PBMC10K, Liver, Lung); no son generalizables a otros conjuntos de datos sin reajuste.
- Riesgo de resultados no comparables si no se fija la revisión del repositorio y se verifica el SHA-256 de cada fichero.
- No se documentan sesgos, pero al derivar de cohortes biológicas específicas, cualquier conclusión está limitada a esas poblaciones.
- El repositorio no incluye model card con métricas de rendimiento ni guía de uso detallada más allá de la tabla de ficheros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zjh3417/aivc-eval-formal-single-stage-v2
- Fuente upstream CellFM datasets (Zenodo): https://zenodo.org/records/15138665
- Licencia CC-BY-NC-4.0 (contribución del proyecto): https://creativecommons.org/licenses/by-nc/4.0/
