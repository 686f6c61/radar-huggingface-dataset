# yyuanuw/PEAR-LIBERO-RS-ext-lr3-epoch4

## Resumen
PEAR-LIBERO-RS-ext-lr3-epoch4 es un checkpoint de investigación publicado en Hugging Face por el usuario yyuanuw. Según la model card, se trata de la exportación de un run de entrenamiento (`rsext_lr3`, época 4) de una política PEAR para el benchmark LIBERO, ajustada con pérdidas de predicción de observaciones (observation-prediction losses) y rejection sampling. El objetivo declarado es su evaluación con el arnés (harness) de PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (variante ext3500_p3k).

El checkpoint contiene únicamente pesos, sin estado del optimizador, y ocupa 54,7 GB en el repositorio. Los metadatos del Hub apuntan a 27.356.728.560 parámetros (unos 27,4 mil millones) en formato safetensors y con arquitectura etiquetada como `qwen3_5`. La información pública es mínima: no se declara licencia, idiomas, pipeline ni datos de entrenamiento más allá de la propia model card.

Su relevancia es acotada y muy específica: es un artefacto de investigación orientado a tareas de manipulación robótica (policy learning) evaluadas en LIBERO, no un modelo de propósito general listo para producción. No hay descargas ni likes al momento de la consulta, y no se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (etiqueta de arquitectura del Hub); política PEAR para LIBERO según la model card |
| Parametros totales | 27.356.728.560 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (32; repo de 54,7 GB) |

## Arquitectura y entrenamiento
El modelo se etiqueta en el Hub con la arquitectura `qwen3_5` y, según la model card, es una política PEAR para el benchmark LIBERO (visión-lenguaje-acción) ajustada con pérdidas de predicción de observaciones y rejection sampling. No se proporcionan detalles sobre la composición del dataset, el número de tokens vistos o el uso de RLHF/DPO; la única referencia al entrenamiento es la identificación del run (`rsext_lr3`) y la época (4).

Tampoco se describen innovaciones técnicas más allá de las mencionadas (losses de predicción de observaciones, rejection sampling y evaluación con un arnés propio de PEAR a bajo esfuerzo de razonamiento). No hay información sobre decodificación especulativa, mecanismos de atención alternativos u optimizaciones de inferencia.

## Capacidades
No se han documentado capacidades de forma explícita en la información disponible. A partir de la model card se puede inferir únicamente:
- Ejecución de políticas para tareas robóticas evaluadas en LIBERO-Plus/PRO (variante ext3500_p3k) usando el arnés de PEAR.
- Modo de razonamiento a "bajo esfuerzo" durante la evaluación (así lo indica el autor).
- Resto de capacidades (generación de texto, tool calling, agentes, multilingüismo, visión, audio, thinking mode): no disponible.

## Casos de uso
- Evaluación reproducible de investigación en LIBERO: usar el checkpoint con el arnés de PEAR en LIBERO-Plus/PRO (ext3500_p3k) a bajo esfuerzo de razonamiento para reproducir o comparar resultados del run `rsext_lr3` (época 4) frente a otras épocas o configuraciones.
- Estudio del efecto de las pérdidas de predicción de observaciones: comparar este checkpoint con variantes entrenadas sin dichas pérdidas para medir su impacto en las métricas de LIBERO.
- Análisis de ablaciones de rejection sampling: integrar el checkpoint en una tubería experimental que varíe la intensidad del muestreo por rechazo y compare tasas de éxito en tareas de manipulación simulada.
- Punto de partida para fine-tuning posterior: cargar los pesos safetensors (27,4 B de parámetros) como inicialización para experimentos de ajuste en tareas robóticas relacionadas.
- Investigación sobre esfuerzo de razonamiento: ejecutar evaluaciones con distintos niveles de esfuerzo de razonamiento (bajo, medio, alto) usando el mismo checkpoint para medir el compromiso entre precisión y coste computacional.
- Reproducción de artefactos académicos: verificar resultados de un paper o informe técnico interno comparando el comportamiento del checkpoint con las cifras publicadas del run original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. Como referencia orientativa basada en el tamaño de parámetros (27,4 B) y del repositorio (54,7 GB en safetensors), el despliegue en precisión nativa requeriría cantidades de VRAM en el orden de decenas de GB; no se dispone de cifras oficiales ni de configuraciones de cuantización validadas por el autor.
- GPU recomendadas: no disponible (no hay indicaciones del autor).
- Cabida en GPU de consumo: no disponible; no se han probado configuraciones de cuantización que permitan confirmarlo.
- Opciones de despliegue: no disponible. El autor menciona únicamente el arnés de PEAR para evaluación; no se especifica compatibilidad con vLLM, llama.cpp, Ollama, TGI u otros.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. No se describen modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Checkpoint de investigación: la model card lo etiqueta explícitamente como "Research checkpoint", no como un modelo listo para producción.
- Contiene solo pesos: no se incluye estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde este punto.
- Licencia no disponible: no se ha declarado ningún tipo de licencia, por lo que no puede asumirse permiso para uso comercial ni redistribución.
- Idiomas y dominio no especificados: no hay declaración de idiomas soportados ni de aplicaciones fuera del dominio LIBERO.
- Sin datos de benchmarks ni evaluación reportada: no existe evidencia pública de rendimiento fuera del contexto del propio arnés de PEAR.
- Sesgos y riesgo de alucinación: no se ha documentado información al respecto; dado su propósito robótico, estas consideraciones no aplican igual que en modelos de lenguaje generales, pero tampoco se han caracterizado.
- Adopción nula en el Hub (0 descargas, 0 likes) y sin pipeline declarado, lo que limita la fiabilidad de la documentación disponible para terceros.

## Enlaces
- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-RS-ext-lr3-epoch4
