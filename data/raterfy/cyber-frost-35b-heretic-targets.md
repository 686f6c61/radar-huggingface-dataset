# Raterfy/Cyber-Frost-35B-Heretic-targets

## Resumen

Cyber-Frost-35B-Heretic-targets es un repositorio de tensores intermedios publicado por el usuario Raterfy como parte de un proceso de "abliteration" (eliminación selectiva de direcciones de rechazo en los pesos) sobre el modelo base Blackfrost-AI/Cyber-Frost-35B. No se trata de un modelo utilizable por sí mismo: el autor lo indica de forma explícita en la model card, y su función es servir de entrada al cuaderno de construcción del GGUF Raterfy/Cyber-Frost-35B-Heretic-GGUF, que lee los tensores modificados desde una revisión fijada con comprobaciones SHA-256 y los escribe sobre una copia del GGUF de origen.

El repositorio contiene, en la carpeta `strict-v2/`, los tensores `targets_original` y `targets_final` (pesos de salida de atención, atención lineal y expertos compartidos, antes y después de la abliteración), `experts_changed` (proyecciones down de expertos enrutados), el informe y el log de Optuna, las respuestas generadas durante la búsqueda, los cuadernos de construcción y `hf_job_runner.py`. El tamaño del repositorio es de 18,0 GB.

Su relevancia es acotada pero técnica: documenta de forma reproducible qué tensores concretos se modificaron y con qué hiperparámetros se buscaron las direcciones de abliteración, lo que permite auditar o reproducir el proceso sobre el modelo base. Los metadatos indican que el modelo base es un modelo de mezcla de expertos (MoE), dado que se mencionan "expertos compartidos" y "expertos enrutados", con 35B en el nombre, pero no se publican especificaciones detalladas del modelo resultante en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base usa mezcla de expertos, segun la referencia a expertos compartidos y enrutados en la model card) |
| Parametros totales | no disponible (el nombre del modelo indica 35B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio no contiene pesos cuantizados; el GGUF se publica en Raterfy/Cyber-Frost-35B-Heretic-GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | tensores intermedios sin formato de inferencia declarado; el GGUF derivado se distribuye en el repositorio Cyber-Frost-35B-Heretic-GGUF |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado desde cero, sino artefactos de un proceso de abliteración aplicado sobre Blackfrost-AI/Cyber-Frost-35B. La model card indica que se modifican los pesos de salida de la atención, de la atención lineal y de los expertos compartidos, además de las proyecciones down de los expertos enrutados. La presencia de atención lineal y de expertos enrutados y compartidos confirma que el modelo base es un transformer híbrido con mezcla de expertos, aunque no se detallan el número de capas, la dimensión oculta ni el número de expertos.

El proceso de búsqueda de direcciones de abliteración se realizó con Optuna, y el repositorio incluye el informe y el log de la búsqueda, así como las respuestas generadas durante la misma. No se proporcionan datos sobre el corpus de entrenamiento del modelo base, el número de tokens, ni si hubo fases de RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional más allá del propio procedimiento de abliteración y de la verificación por SHA-256 de los tensores al construir el GGUF.

## Capacidades

- No disponible como modelo autónomo: la model card indica explícitamente que estos tensores no constituyen un modelo utilizable por sí mismos.
- Las capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes y multilingüismo corresponden al modelo base Blackfrost-AI/Cyber-Frost-35B y al GGUF derivado, no a este repositorio, y no se detallan en la información disponible.
- El repositorio sí permite reproducir y auditar el proceso de abliteración: incluye los tensores antes y después, los expertos modificados, el informe de Optuna, las respuestas de la búsqueda y los cuadernos de construcción.

## Casos de uso

- Auditoría del proceso de abliteración: un investigador puede comparar `targets_original` y `targets_final` para identificar exactamente qué pesos de atención, atención lineal y expertos compartidos se modificaron y en qué magnitud, lo que permite evaluar el impacto del procedimiento sobre el comportamiento del modelo.
- Reproducción del GGUF derivado: el cuaderno de construcción lee los tensores desde una revisión fijada con comprobaciones SHA-256 y los escribe sobre una copia del GGUF de origen, de modo que cualquiera puede regenerar Raterfy/Cyber-Frost-35B-Heretic-GGUF de forma determinista.
- Estudio de métodos de abliteración: el informe y el log de Optuna documentan la búsqueda de hiperparámetros, lo que sirve como referencia para comparar estrategias de búsqueda de direcciones de rechazo en modelos MoE.
- Análisis de robustez de salvaguardas: los tensores modificados permiten estudiar qué componentes (atención, atención lineal, expertos compartidos o proyecciones down de expertos enrutados) concentran la capacidad de rechazo del modelo base.
- Integración en pipelines de cuantización: los tensores pueden alimentar flujos de trabajo que generen variantes cuantizadas del GGUF (por ejemplo, distintos niveles de cuantización) sin necesidad de repetir la búsqueda de direcciones.
- Docencia y divulgación técnica: el repositorio, con sus cuadernos y su registro de respuestas durante la búsqueda, sirve como material didáctico para explicar el funcionamiento interno de la abliteración en arquitecturas MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Este repositorio no es ejecutable: no contiene pesos en formato de inferencia, por lo que no tiene requisitos de VRAM propios.
- El repositorio ocupa 18,0 GB en disco, lo que debe tenerse en cuenta para almacenarlo y para ejecutar los cuadernos de construcción.
- La inferencia corresponde al GGUF derivado (Raterfy/Cyber-Frost-35B-Heretic-GGUF), cuyos requisitos de VRAM no se detallan en la información proporcionada.
- No se dispone de datos sobre GPU recomendadas, latencia, throughput ni opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) para este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raterfy/Cyber-Frost-35B-Heretic-targets | no disponible (nombre indica 35B) | no disponible | no disponible | Apache 2.0 | tensores intermedios, no ejecutable |
| Blackfrost-AI/Cyber-Frost-35B | no disponible | no disponible | no disponible | no disponible | modelo base |
| Raterfy/Cyber-Frost-35B-Heretic-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF derivado con los tensores aplicados |

No se dispone de información suficiente para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no es un modelo utilizable: la model card indica que los tensores no funcionan por sí solos y que solo tienen sentido como entrada del cuaderno de construcción del GGUF.
- La abliteración elimina direcciones de rechazo del modelo base, lo que puede reducir las salvaguardas del modelo derivado; debe evaluarse antes de cualquier uso en producción.
- No se detallan sesgos conocidos, riesgo de alucinación, limitaciones de contexto o de idioma del modelo base ni del derivado.
- La licencia Apache 2.0 se declara en los metadatos del repositorio, pero no se especifican restricciones adicionales ni condiciones de uso comercial más allá de las de dicha licencia.
- Los tensores se leen en una revisión fijada con comprobaciones SHA-256; modificar el repositorio o usar otra revisión puede romper la reproducibilidad del GGUF.
- No hay información sobre el pipeline de inferencia, los idiomas soportados ni el formato de pesos de inferencia en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Raterfy/Cyber-Frost-35B-Heretic-targets
- GGUF derivado: https://huggingface.co/Raterfy/Cyber-Frost-35B-Heretic-GGUF
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
