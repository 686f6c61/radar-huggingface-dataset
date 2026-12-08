# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic-GGUF

## Resumen

Este repositorio contiene una versión cuantizada en formato GGUF del modelo richardyoung/Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic, un derivado afinado del Mistral Small 3.2 24B Instruct de Mistral AI. El autor, richardyoung, aplica una técnica de "abliteration" (etiquetada como "heretic") sobre el modelo original, orientada a eliminar los mecanismos de rechazo y moderación del modelo base, junto con un ajuste adicional (MPOA) no documentado en la información disponible. El resultado es un modelo de 23.572.403.200 parámetros (unos 23,57 mil millones) publicado en cuantizaciones GGUF para su uso con llama.cpp y Ollama.

La relevancia de esta ficha radica en su carácter experimental: se trata de una variante "uncensored" de un modelo de tamaño medio-grande, pensada para investigación sobre alineamiento, comportamiento de rechazo y evaluación de salvaguardas. No es un modelo oficial de Mistral AI ni cuenta con el respaldo del desarrollador original. La licencia declarada es Apache 2.0, heredada presumiblemente del modelo base, aunque el acceso al repositorio está restringido y requiere aceptar condiciones en Hugging Face.

El modelo se distribuye exclusivamente en formato GGUF, con un tamaño de repositorio de 56,2 GB, lo que sugiere la inclusión de múltiples niveles de cuantización. Está etiquetado únicamente para inglés y no se dispone de información detallada sobre el proceso de entrenamiento, los datos utilizados ni los resultados de benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral Small 3.2 24B Instruct); detalles específicos no disponibles |
| Parametros totales | 23.572.403.200 (23,57 mil millones) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (múltiples niveles; repo de 56,2 GB sugiere varios quants, niveles exactos no disponibles) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Mistral Small 3.2 24B Instruct, un transformer denso de aproximadamente 24 mil millones de parámetros desarrollado por Mistral AI. Sobre esa base, el autor aplica una técnica de "abliteration" (denominada "heretic" en los tags) cuyo objetivo es eliminar o reducir los comportamientos de rechazo del modelo alineado, y un ajuste adicional etiquetado como "MPOA" cuyo significado y metodología no se detallan en la información disponible. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras.

La innovación técnica destacable es precisamente ese proceso de modificación del comportamiento de rechazo, que se apoya en el uso de imatrix (matrices de importancia) para la cuantización GGUF, según indican los tags. No hay información sobre decodificación especulativa, atención lineal u otras optimizaciones específicas más allá de las inherentes al modelo base. Tampoco se documenta el proceso de cuantización concreto (herramientas, calibración, niveles).

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Mistral Small 3.2 24B Instruct.
- Comportamiento "uncensored" o "abliterated": reducción deliberada de rechazos ante peticiones que el modelo original rechazaría, orientada a investigación.
- Razonamiento y generación de código presumiblemente heredados del modelo base, aunque no se documentan explícitamente en esta ficha.
- Soporte de tool calling / function calling: no confirmado en la información disponible para esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: limitadas al inglés según el tag de idioma declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre alineamiento y salvaguardas: el modelo permite estudiar cómo se comporta una variante abliterated frente a la original en tareas de rechazo, util para analizar la robustez de los mecanismos de moderación y el efecto de la eliminación de rechazos.
- Evaluación de riesgos en pipelines de moderación: sirve como caso adversario para probar clasificadores de contenido y sistemas de filtrado, comprobando si detectan respuestas que el modelo base habría rechazado.
- Experimentación local con llama.cpp u Ollama: al distribuirse en GGUF, permite ejecutar un modelo de ~24B en hardware de consumo con las cuantizaciones adecuadas, util para prototipado offline.
- Análisis de cuantización: el repositorio con múltiples quants e imatrix permite comparar la degradación de calidad entre niveles de cuantización sobre un mismo modelo base modificado.
- Estudio de sesgos y comportamiento lingüístico: al estar limitado al inglés, permite analizar cómo se comporta un modelo abliterated en tareas de generación libre y compararlo con variantes alineadas.
- Docencia y divulgación técnica: sirve para ilustrar en entornos controlados qué es la abliteration y cómo afecta al comportamiento de un LLM, sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de ~23,57 mil millones de parámetros en GGUF, una cuantización Q4_K_M requiere aproximadamente 14-16 GB de VRAM; Q5_K_M en torno a 17-19 GB; Q8_0 alrededor de 25-26 GB; FP16 superaría los 47 GB. Estas cifras son estimaciones por tamaño de parámetros, no datos publicados en la información disponible.
- GPU recomendadas: para cuantizaciones altas, GPU de 24 GB o más (RTX 3090, RTX 4090, A100 40/80 GB, H100). Para cuantizaciones Q4, GPU de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) podrían ser suficientes, con posible offload parcial a CPU.
- ¿Cabe en GPU de consumo? Sí, en cuantizaciones Q4/Q5 en GPUs de 16-24 GB; las cuantizaciones Q6/Q8 requieren 24 GB o más.
- Opciones de despliegue: llama.cpp, Ollama (tags explícitos), y potencialmente otros runners compatibles con GGUF. vLLM y TGI no se mencionan en la información disponible para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic-GGUF) | ~23,57B | No disponible | GGUF | Apache 2.0 | Variante abliterated, solo inglés, acceso restringido |
| Mistral Small 3.2 24B Instruct (original) | ~24B | No disponible en esta ficha | Safetensors, GGUF | Apache 2.0 | Modelo alineado oficial de Mistral AI |
| Variantes abliterated de Llama 3.x 8B/70B | 8B / 70B | Variable según versión | GGUF, Safetensors | Según modelo base | Alternativas de investigación con comportamiento similar |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Modelo experimental sin evaluación publicada: no hay benchmarks ni validación de calidad en la información disponible, por lo que su rendimiento real es incierto.
- Comportamiento "uncensored": la eliminación de rechazos implica que el modelo puede generar contenido dañino, ofensivo o inexacto sin las salvaguardas del modelo original; no es apto para producción orientada al usuario final sin filtros externos.
- Sesgos: al derivar de un modelo entrenado principalmente en inglés, hereda los sesgos del modelo base, potencialmente amplificados por el proceso de abliteration; no documentados.
- Riesgo de alucinación: no cuantificado; los modelos de ~24B presentan alucinaciones inherentes, agravadas por la falta de validación de esta variante.
- Limitación de idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- Licencia: Apache 2.0 declarada, pero el acceso está restringido (gated) y el modelo base es de Mistral AI; conviene verificar las condiciones de uso comercial y la cadena de licencias antes de desplegarlo.
- Longitud de contexto no documentada: no se puede asumir la ventana del modelo base sin confirmación.
- Origen no oficial: no es un modelo de Mistral AI; el autor es un tercero y la metodología MPOA no está documentada.
- Fecha de creación futura (2026-11-11): dato anómalo en los metadatos que conviene tener en cuenta al evaluar la fiabilidad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic-GGUF
- Modelo base (no cuantizado): https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-MPOA-heretic
- Mistral Small 3.2 24B Instruct (modelo original de Mistral AI): no disponible en la información proporcionada
- Paper, blog o repositorio adicional: no disponible en la información proporcionada
