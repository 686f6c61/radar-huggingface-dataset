# zenvex-hf/gemma-head-surgeon

## Resumen

`gemma-head-surgeon` es un artefacto de cirugía estructural de modelos publicado por el usuario zenvex-hf. No es un modelo de lenguaje generativo, sino un conjunto de puntuaciones de importancia de cabezas de atención y máscaras binarias de poda para modelos de la familia Gemma. Permite identificar cabezas de atención de bajo impacto para podarlas o ablacionarlas y así reducir latencia y memoria de la caché KV.

El repositorio almacena únicamente metadatos y tensores de puntuaciones y máscaras en fp32, sin pesos base del modelo. Esto simplifica la integración en flujos de compresión de modelos ya entrenados. La generación de máscaras se presenta como determinista y reproducible, con verificación de formas.

Con 67 descargas y 1 me gusta en el momento de la consulta, es un proyecto muy reciente (creado el 29 de diciembre de 2026), con documentación mínima y sin resultados publicados de benchmarks ni especificaciones de tamaño o contexto, por ser un artefacto auxiliar y no un checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (artefacto de puntuaciones y máscaras para las cabezas de atención de transformers de la familia Gemma) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensores PyTorch (puntuaciones de importancia de cabezas y máscaras); no incluye pesos base |

## Arquitectura y entrenamiento

El artefacto actúa sobre modelos decoder-only de la familia Gemma, en concreto sobre sus cabezas de atención multi-cabeza. La documentación indica que genera máscaras binarias o con puntuación explícita por cabeza, es decir, poda estructurada por cabezas en lugar de dispersidad no estructurada, lo que permite eliminar cabezas completas sin reconstruir los tensores dispersos.

El repositorio declara calibración determinista con verificación de formas y almacena solo puntuaciones, máscaras y metadatos en precisión fp32. No se detalla el método de estimación de importancia (gradientes, magnitud, ablación), el tamaño del conjunto de calibración, el número de tokens de calibración ni si hubo fases de ajuste tras la poda. Tampoco se especifican los modelos Gemma concretos para los que se generaron las máscaras.

## Capacidades

- Generación de máscaras binarias de poda de cabezas de atención para modelos Gemma.
- Generación de puntuaciones de importancia por cabeza en fp32.
- Poda estructurada reproducible con verificación de formas de las máscaras.
- Posible uso para ablaciones controladas de cabezas y análisis de la contribución de cada cabeza.
- No incluye generación de texto, razonamiento, código, visión, tool calling, capacidades de agentes ni multilingüismo propios.
- No se documentan modos de razonamiento ni etiquetas think.
- No se documenta soporte para otras familias de modelos distintas de Gemma.

## Casos de uso

- Reducción de memoria de la caché KV en producción: al podar cabezas de atención de bajo impacto se disminuye el número de proyecciones K y V activas, con el consiguiente ahorro de memoria por token de contexto en servicios de inferencia con muchos usuarios concurrentes.
- Optimización de latencia en despliegues con SLA estrictos: eliminar cabezas redundantes reduce el coste de atención por capa, adecuado para endpoints con alto volumen de peticiones y restricciones de tiempo de respuesta.
- Compresión de modelos Gemma para GPUs de gama consumer: las máscaras permiten reducir el coste computacional antes de cuantizar, combinando poda estructurada y cuantización en un mismo pipeline.
- Investigación sobre interpretabilidad de cabezas de atención: el uso de puntuaciones de importancia facilita experimentos de ablación sistemática para estudiar la función de cada cabeza en tareas concretas.
- Pipeline de ajuste fino posterior a la poda: generar las máscaras y aplicar una fase de recuperación con datos de dominio para compensar la pérdida de rendimiento, un flujo habitual en compresión de modelos.
- Análisis de robustez frente a fallos de componentes: las máscaras permiten simular la pérdida de cabezas específicas y evaluar hasta qué punto un modelo Gemma degrada su rendimiento en tareas de clasificación o generación.
- Integración en herramientas de evaluación de modelos: al ser un artefacto ligero con metadatos y tensores, puede cargarse dentro de scripts de análisis para comparar perfiles de importancia entre distintos checkpoints de Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de perplejidad, MMLU, HumanEval ni curvas de degradación tras la poda, ni especificaciones de latencia o throughput medidos.

## Requisitos de hardware

- El repositorio tiene un tamaño de 0,0 GB, por lo que cabe ampliamente en cualquier GPU, CPU o incluso en memoria principal de sistemas de gama baja para el propio artefacto.
- El uso real requiere cargar el modelo Gemma base al que se aplican las máscaras, cuyos requisitos no se detallan en la información disponible.
- GPUs recomendadas: no disponibles para el modelo objetivo, al no especificarse qué variantes de Gemma son compatibles.
- Compatibilidad con GPU consumer: el artefacto de máscaras es compatible con cualquier entorno; el modelo objetivo dependerá de su tamaño, no disponible.
- Opciones de despliegue: el artefacto se descarga con `hf download` y se trabaja desde PyTorch. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no hay medidas publicadas del impacto de la poda.

## Comparativa con modelos similares

| Modelo / herramienta | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gemma-head-surgeon | Artefacto de puntuaciones y máscaras de poda de cabezas (Gemma) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face, 67 descargas |
| Alternativas de poda de cabezas para transformers | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre herramientas comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El artefacto no es un modelo utilizable de forma autónoma: requiere un modelo Gemma base compatible, cuya versión exacta no se especifica.
- No se detalla el método de estimación de importancia ni el conjunto de calibración, lo que impide evaluar la reproducibilidad fuera del entorno del autor.
- No hay benchmarks publicados, por lo que se desconoce la degradación real de calidad tras aplicar las máscaras.
- La poda de cabezas puede afectar de forma desigual a tareas específicas; la falta de evaluación por tarea impide garantizar el rendimiento en dominios concretos.
- La licencia Apache 2.0 es permisiva, pero las máscaras derivadas deberían revisarse junto con la licencia del modelo Gemma base que se utilice.
- La documentación es mínima (tamaño del repo 0,0 GB, sin pipeline declarado, sin idiomas declarados) y el proyecto es muy reciente, con 1 me gusta y 67 descargas.
- No se documenta soporte para modelos de familias distintas de Gemma ni para arquitecturas MoE o de estado recurrente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zenvex-hf/gemma-head-surgeon
