# yyuanuw/PEAR-LIBERO-RS-ext-lr3-rerun3-epoch2

## Resumen

PEAR-LIBERO-RS-ext-lr3-rerun3-epoch2 es un checkpoint de investigación publicado en Hugging Face por el usuario yyuanuw. Se trata de una exportación de pesos (sin estado del optimizador) de la ejecución `rsext_lr3_rep3`, correspondiente a la época 2, de una política PEAR-LIBERO afinada con pérdidas de predicción de observación y muestreo por rechazo (rejection sampling). Por los metadatos del Hub, el modelo se apoya en la arquitectura `qwen3_5` y almacena 27.356.728.560 parámetros en pesos, con un repositorio de 54,7 GB en formato safetensors.

El modelo resuelve, según la model card, tareas de manipulación robótica evaluadas con el arnés PEAR sobre los entornos LIBERO-Plus y LIBERO-PRO (configuración `ext3500_p3k`), y debe evaluarse con un nivel de esfuerzo de razonamiento bajo. Su relevancia es acotada: no es un modelo generalista de producción, sino un artefacto experimental reproducible para investigación en políticas robóticas; no hay pipeline, licencia ni idiomas declarados, ni cifras de rendimiento publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Qwen3.5 (etiqueta `qwen3_5` del Hub); política robótica PEAR-LIBERO derivada |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente BF16/FP16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint se apoya, según la etiqueta del Hub, en la familia Qwen3.5, con 27,36 mil millones de parámetros almacenados. La model card lo describe como una política PEAR-LIBERO afinada para ejecución robótica, no como un modelo de lenguaje general: se exporta únicamente con pesos y sin estado del optimizador, lo que indica un artefacto intermedio de experimentación.

El entrenamiento corresponde a la ejecución `rsext_lr3_rep3` hasta la época 2, con pérdidas de predicción de observación y rejection sampling como componentes del ajuste. No se proporcionan datos sobre número de tokens, composición del dataset, procesos RLHF/DPO ni innovaciones técnicas adicionales, por lo que cualquier detalle al respecto queda como no disponible.

## Capacidades

- Generación y predicción de acciones en entornos de manipulación robótica (LIBERO-Plus y LIBERO-PRO, configuración `ext3500_p3k`).
- Entrenamiento con objetivos auxiliares de predicción de observación, orientados a anticipar la evolución del entorno.
- Rejection sampling aplicado al proceso de ajuste, lo que sugiere filtrado de trayectorias o predicciones según criterios de calidad.
- Evaluación prevista con el arnés PEAR y un nivel de esfuerzo de razonamiento bajo.
- Soporte de tool calling, agentes, visión o multilingüismo: no disponible o no declarado.
- Capacidades generales de texto, código, matemáticas o modo de razonamiento (etiquetas think): no disponibles en la documentación.

## Casos de uso

- Reproducción de experimentos PEAR en LIBERO-PRO: el checkpoint permite repetir la época 2 de la ejecución `rsext_lr3_rep3` con el mismo arnés y la configuración `ext3500_p3k`, de modo que un investigador puede verificar resultados antes de continuar el ajuste.
- Comparación de variantes de entrenamiento: al conservar nombres de ejecución y épocas, sirve para contrastar el efecto del rejection sampling y de las pérdidas de predicción de observación frente a otras ejecuciones del proyecto PEAR.
- Ajuste posterior (fine-tuning) desde un punto intermedio: al ser un export de solo pesos, es adecuado como punto de partida para continuar el entrenamiento en LIBERO-Plus o en variantes con más tareas extendidas.
- Estudio de estrategias de muestreo: el checkpoint permite analizar cómo se comporta el modelo con distintos niveles de esfuerzo de razonamiento, especialmente el recomendado (bajo).
- Evaluación de políticas en entornos simulados de manipulación: puede integrarse en pipelines de evaluación automatizada que registren tasas de éxito por tarea y época.
- Diagnóstico de degradación por época: al tratarse de la época 2, sirve para medir si el ajuste prolongado mejora o degrada la política antes de elegir un checkpoint final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: 27,36 mil millones de parámetros equivalen a unos 54,7 GB en BF16/FP16 (coincide con el tamaño del repositorio), aproximadamente 27-28 GB en cuantización de 8 bits y del orden de 14-16 GB en 4 bits, más el estado del entorno y buffers del arnés PEAR.
- GPU recomendadas: A100 80 GB o H100 80 GB para ejecutar el checkpoint sin cuantizar; H100 96 GB o GPUs con 48-80 GB en caso de evaluación con lotes o entornos paralelos.
- Cabe en GPU de consumo: solo con cuantización agresiva (4 bits) en tarjetas de 16-24 GB (por ejemplo, RTX 4090 de 24 GB), con margen justo y sin garantía de que la cuantización sea compatible con el arnés PEAR.
- Opciones de despliegue: no disponible; la model card únicamente menciona el arnés PEAR para evaluación, y no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-RS-ext-lr3-rerun3-epoch2 | 27,36 mil millones | no disponible | no publicado | no disponible | Hugging Face (0 descargas, 0 likes) |
| Modelos comparables (misma categoría PEAR-LIBERO) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros checkpoints PEAR-LIBERO ni sobre políticas robóticas comparables en los datos proporcionados, por lo que la comparativa queda sin referencias verificables.

## Limitaciones y advertencias

- Es un checkpoint de investigación y época 2: no representa necesariamente el mejor punto de la ejecución `rsext_lr3_rep3` y no debe tratarse como artefacto final de producción.
- Licencia no declarada: sin licencia explícita, el uso comercial y la redistribución no están autorizados de forma clara.
- Sin idiomas, pipeline ni dominio declarados: cualquier integración fuera del arnés PEAR y de LIBERO-Plus/PRO debe verificarse previamente.
- El rendimiento solo es evaluable en el contexto documentado (arnés PEAR, esfuerzo de razonamiento bajo, configuración `ext3500_p3k`); fuera de él no hay garantías.
- Al ser un export de solo pesos no se puede reanudar el entrenamiento con el estado del optimizador original.
- Riesgo de alucinación y sesgos: no documentado; no hay información sobre datos de entrenamiento ni procedencia que permita evaluarlos.
- Tamaño de 54,7 GB en safetensors: la inferencia sin cuantización exige GPUs de数据中心 (A100/H100 80 GB o superiores).
- Descargas y likes en cero: no existe validación comunitaria ni trazabilidad de uso del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-RS-ext-lr3-rerun3-epoch2
- Paper, blog, repositorio o demo del proyecto PEAR: no disponible en la información proporcionada.
