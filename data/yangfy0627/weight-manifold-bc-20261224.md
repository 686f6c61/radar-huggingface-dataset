# yangfy0627/weight-manifold-bc-20261224

## Resumen

weight-manifold-bc es un repositorio de checkpoints de investigación publicado por el usuario yangfy0627 en Hugging Face, orientado al estudio de la evolución de los pesos durante el reentrenamiento de políticas de behavior cloning (BC) en robótica. El proyecto combina behavior cloning con flow matching e implementación en JAX, y su objetivo declarado es analizar cómo se mueven los pesos a lo largo del entrenamiento y localizar las políticas con alta tasa de éxito dentro del espacio de parámetros.

El repositorio no contiene un modelo final empaquetado, sino una trayectoria completa de checkpoints: cada run se entrena durante 1000 epochs, guardando cada 50 epochs tanto los pesos EMA (con estadísticas de BatchNorm) como los pesos live no EMA, acompañados de ficheros JSON de metadatos, hashes SHA256, métricas y configuraciones resueltas. Los datos cubren tres tareas de manipulación robótica (Can, Transport y DrawerCleanup) con tres variantes de datos (Focused, Diverse y Mixed), con un plan de 18 runs en total.

El estado a 24 de diciembre de 2026 es de entrenamiento en curso y trabajo de investigación sin revisión por pares. Las runs se suben únicamente tras completar los 1000 epochs y verificar los hashes. No se proporcionan parámetros del modelo, longitud de contexto ni resultados de benchmarks, por lo que la ficha refleja exclusivamente la información disponible en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política de behavior cloning con flow matching, implementada en JAX; detalles de la red no especificados) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoints en formato pickle de Python, sin cuantización declarada) |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas declaradas) |
| Licencia | No disponible |
| Formato de pesos | Python pickle (`.pkl`) con pesos EMA y live; metadatos en JSON |

## Arquitectura y entrenamiento

La model card describe un pipeline de behavior cloning con flow matching sobre JAX, orientado a tareas de manipulación robótica. El repositorio no documenta la arquitectura concreta de la red (número de capas, dimensiones, mecanismo de atención o diseño del módulo de flow matching), pero sí detalla el esquema de entrenamiento: cada run se entrena durante 1000 epochs, con guardado cada 50 epochs y un guardado adicional más frecuente en la fase inicial. En cada punto de guardado se almacenan tanto los pesos EMA con estadísticas de BatchNorm (`checkpoints/epoch_*.pkl`) como los pesos live no EMA (`live/epoch_*.pkl`), lo que permite comparar la trayectoria de ambos.

Los datos de entrenamiento corresponden a tres tareas (Can, Transport y DrawerCleanup) con tres composiciones de dataset (Focused, Diverse y Mixed) y un plan de 18 runs: 9 para Can, 6 para Transport y 3 para DrawerCleanup. Los nombres de run codifican tres semillas independientes: inicialización (`i`), orden de datos (`o`) y ruido (`n`). Cada run incluye `metrics.jsonl`, `weights.jsonl`, `normalizer.json`, `split.json`, `resolved_config.json`, `status.json` y `SHA256SUMS`, además de un campo `frozen_sources` en `resolved_config.json` y en los JSON por epoch con nombres de fichero y sha256 del código de entrenamiento, que no se distribuye en este repositorio.

## Capacidades

- Generación de políticas de control robótico mediante behavior cloning con flow matching, para tareas de manipulación (Can, Transport, DrawerCleanup).
- Producción de trayectorias completas de entrenamiento (pesos EMA y live cada 50 epochs) orientadas al análisis del espacio de parámetros.
- Suministro de metadatos de reproducibilidad: configuraciones resueltas, splits de datos, normalizadores y sumas de verificación SHA256 por run.
- Trazabilidad de versiones de código de entrenamiento mediante `frozen_sources` (nombres y hashes de los ficheros fuente).
- No se declaran capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling ni agentes.

## Casos de uso

- Análisis de trayectorias de pesos: comparar los checkpoints EMA y live de cada run para estudiar cómo evolucionan los parámetros a lo largo de 1000 epochs y en qué puntos del entrenamiento aparecen las políticas de mayor tasa de éxito.
- Estudio de la relación entre composición de datos y éxito: contrastar las variantes Focused, Diverse y Mixed en las tareas Can, Transport y DrawerCleanup para determinar qué mezcla de datos produce políticas más robustas.
- Reproducibilidad de experimentos de BC: reconstruir un run concreto a partir de `resolved_config.json`, `split.json`, `normalizer.json` y los hashes de `frozen_sources`, verificando la integridad con `SHA256SUMS`.
- Investigación sobre interpolación y geometría del espacio de pesos: las runs con el mismo esquema de normalización permiten estudiar distancias y trayectorias entre checkpoints, siempre que no se mezclen datasets con normalizaciones distintas.
- Evaluación de políticas intermedias: cargar los `checkpoints/epoch_*.pkl` en un entorno de simulación robótica para medir la tasa de éxito en distintos momentos del entrenamiento, sin necesidad de reentrenar.
- Selección de puntos de guardado para entrenamiento posterior: usar los pesos EMA de un epoch concreto como inicialización o referencia en experimentos de fine-tuning sobre las mismas tareas.
- Auditoría de integridad de checkpoints: validar mediante SHA256 que los ficheros descargados corresponden exactamente a los generados en el entrenamiento original, un requisito habitual en flujos de investigación reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el entrenamiento está en curso, que las runs se suben solo tras completar 1000 epochs y verificar hashes, y que se trata de investigación no revisada por pares; no incluye tablas de métricas de éxito ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parámetros totales ni tamaño de los checkpoints).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no son aplicables a checkpoints `.pkl` de políticas robóticas en JAX); la carga se realiza en Python mediante pickle.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| weight-manifold-bc | Checkpoints de BC con flow matching (JAX) | No disponible | No disponible | No disponible | Hugging Face, runs parciales |
| Alternativas de behavior cloning robótico con flow matching | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría; la model card no cita modelos comparables ni métricas cruzadas.

## Limitaciones y advertencias

- Licencia no especificada: no hay autorización explícita para uso comercial ni condiciones de redistribución.
- Estado experimental: entrenamiento en curso a 2026-12-24 y trabajo sin revisión por pares; los resultados pueden cambiar y no deben tratarse como validados.
- Riesgo de seguridad al cargar `*.pkl`: la propia model card advierte de que los ficheros pickle solo deben cargarse desde fuentes de confianza, dado que pueden ejecutar código arbitrario al deserializarse.
- Incompatibilidad entre datasets: las runs de distintos datasets emplean normalizaciones de acciones diferentes, por lo que sus pesos no se pueden restar ni interpolar directamente.
- Código de entrenamiento ausente: `frozen_sources` solo aporta nombres y hashes de los ficheros fuente, no el código, lo que limita la reproducción completa.
- Cobertura parcial: el plan de 18 runs (9 Can, 6 Transport, 3 DrawerCleanup) no está necesariamente completado en el momento de escribir esta ficha; los resultados son representativos únicamente de las runs presentes en el repositorio.
- Sin datos de parámetros, contexto, idiomas ni benchmarks: imposible estimar requisitos de despliegue, latencia o calidad de las políticas sin consultar los ficheros de métricas de cada run.
- Sesgos y alucinación: no aplican en el sentido de modelos de lenguaje, pero no hay información sobre sesgos de las políticas robóticas ni sobre comportamientos fuera de distribución en las tareas evaluadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yangfy0627/weight-manifold-bc
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
