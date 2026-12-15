# radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s15-1aab06

## Resumen

RADiant team miner weights (v1) es un conjunto de pesos publicado por el usuario `radiant-bittensor` para una solución de pre-detección de patologías en radiografías de tórax, desarrollada en el contexto de la testnet de Bittensor (netuid 706). El modelo no es una red neuronal entrenada desde cero: combina el backbone DenseNet-121 preentrenado de `torchxrayvision` (`densenet121-res224-all`, Apache-2.0) con cabeceras logísticas entrenadas específicamente para emitir probabilidades independientes de tuberculosis, silicosis, neumonía y fibrosis.

El conjunto tiene 7.049.682 parámetros en total (según los metadatos del Hub) y se distribuye en dos ficheros `safetensors` separados: el backbone y las cabeceras. Su relevancia radica en que ilustra un patrón habitual en competiciones descentralizadas de minería de modelos: reutilizar un backbone médico consolidado y añadir cabeceras ligeras ajustadas con datos públicos etiquetados (Shenzhen, Montgomery y NIH ChestX-ray14) para obtener un clasificador multi-etiqueta operativo con muy bajo coste de entrenamiento.

Se trata de un modelo de investigación y competición, no de un dispositivo médico, y su model card lo declara explícitamente. La información disponible sobre arquitectura interna, datos de entrenamiento y validación proviene únicamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (backbone `torchxrayvision/densenet121-res224-all`) + cabeceras logísticas por etiqueta sobre features pooled de 1024 dimensiones y 18 logits de patología |
| Parametros totales | 7.049.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` para el backbone y `heads.safetensors` para las cabeceras) |

## Arquitectura y entrenamiento

El backbone es un DenseNet-121 idéntico al de `torchxrayvision` `densenet121-res224-all`, convertido a safetensors sin cambios. Sobre las características pooled de 1024 dimensiones del backbone, junto con los 18 logits de patología que este ya produce, se entrenan cabeceras logísticas independientes (una por etiqueta) con parámetros `W` y `b`. Las cabeceras incluyen estandarización de features (`mu`, `sd`) y un desplazamiento del sesgo de modo que la probabilidad 0,5 coincide con el umbral óptimo en F2 calculado fuera de pliegue (out-of-fold). En la versión v1.1 los pesos y sesgos se dividen por una temperatura de 2,5 para reducir la saturación tras el redondeo a tres decimales, sin alterar el ranking ni las decisiones.

El preprocesado especificado en `config.json` aplica una ventana de percentiles 0,5/99,5 por imagen y un tamaño de entrada de 224. Los datos de entrenamiento son NLM Shenzhen y Montgomery County para tuberculosis (Jaeger et al., 2014) y NIH ChestX-ray14 (Wang et al., 2017) mediante una copia a 320 px. No se usaron imágenes de silicosis: esa salida es una combinación fija de las salidas de Fibrosis, Nodule y Mass del backbone. No se documenta RLHF, DPO ni un proceso de entrenamiento del backbone más allá de su origen en `torchxrayvision`.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax con probabilidades independientes para tuberculosis, silicosis, neumonía y fibrosis.
- Pre-detección (pre-screening) orientada a priorizar casos, no a diagnóstico definitivo.
- Extracción de características de 1024 dimensiones y 18 logits de patología reutilizables por otras cabeceras.
- Umbral calibrado para F2 (prioriza recall sobre precisión) mediante desplazamiento de sesgo en cada cabecera.
- No dispone de generación de texto, tool calling, capacidades de agente, multilingüismo ni modos de razonamiento.

## Casos de uso

- Pre-detección de tuberculosis en programas de cribado: el modelo emite una probabilidad independiente por imagen que puede usarse para priorizar lecturas radiológicas en entornos con volumen alto y pocos radiólogos, aprovechando que la cabecera de tuberculosis se entrenó con datos de Shenzhen y Montgomery.
- Triaje de neumonía en urgencias: la salida de neumonía, entrenada sobre NIH ChestX-ray14 con partición agrupada por paciente, sirve para ordenar estudios en una cola de revisión, no para sustituir la lectura del especialista.
- Investigación en minería de Bittensor: el repositorio sirve como referencia de cómo empaquetar un backbone de `torchxrayvision` con cabeceras ligeras y configuración reproducible para participar en la testnet netuid 706.
- Reutilización del backbone como extractor de features: los 1024 valores pooled y los 18 logits pueden alimentar clasificadores propios para otras patologías sin reentrenar DenseNet-121.
- Validación de pipelines de preprocesado médico: el `config.json` documenta la ventana de percentiles 0,5/99,5 y el tamaño 224, útil para reproducir el pipeline en otros conjuntos.
- Prototipado académico de clasificación multi-etiqueta en radiografía de tórax con bajo coste computacional, dado que solo se entrenan cabeceras logísticas sobre features precalculadas.

## Benchmarks y rendimiento

Resultados de validación publicados por el autor en la model card (no son puntuaciones oficiales de RADiant):

| Etiqueta | Validación | AUROC | F2 a 0,5 |
|---|---|---|---|
| Tuberculosis | Leave-one-hospital-out (Montgomery 0,912; Shenzhen 0,860) | 0,886 | 0,815 |
| Neumonía | NIH, 5-fold agrupado por paciente | 0,756 | 0,512 |
| Fibrosis | NIH, 5-fold agrupado por paciente | 0,781 | 0,582 |
| Silicosis | Sin datos etiquetados; cabecera proxy fija | n/a | n/a |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable en un modelo de visión médica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 7,05 M de parámetros en fp32 el peso ronda los 28 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer; la cifra exacta de VRAM con activaciones no está publicada.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con al menos 4 GB de VRAM es suficiente; GPU de datacenter (A100, H100) no son necesarias.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX o equivalente, aunque el autor no lo confirma.
- Opciones de despliegue: no documentadas. Al ser un DenseNet-121 en safetensors, es desplegable con PyTorch o con `torchxrayvision`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant team miner weights v1 (este modelo) | 7.049.682 | Imagen 224x224 | AUROC 0,886 TB; 0,756 neumonía; 0,781 fibrosis (validación del autor) | Apache-2.0 | Hugging Face |
| `torchxrayvision` `densenet121-res224-all` | no disponible en la información | Imagen 224x224 | no disponible en la información | Apache-2.0 | GitHub mlmed/torchxrayvision |
| Alternativas comparables adicionales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más pertinente es con el backbone original de `torchxrayvision`, del que este modelo hereda los pesos y añade cabeceras específicas para cuatro etiquetas. No se dispone de datos de otros modelos de la misma competición ni de clasificadores médicos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: la model card lo restringe a investigación y competición.
- La salida de silicosis no está entrenada con imágenes de silicosis; es una combinación fija de las salidas Fibrosis, Nodule y Mass del backbone y no debe interpretarse como una predicción validada.
- El rendimiento en neumonía y fibrosis es moderado (AUROC 0,756 y 0,781; F2 0,512 y 0,582), insuficiente para uso clínico sin revisión humana.
- La validación de tuberculosis es leave-one-hospital-out, pero el resto de etiquetas se evalúan sobre NIH con partición agrupada por paciente; la generalización a hospitales no vistos fuera de ese esquema no está documentada.
- Riesgo de sesgo por los conjuntos de entrenamiento (Shenzhen, Montgomery, NIH ChestX-ray14), con distribuciones demográficas y de equipos limitadas; no se documenta análisis de sesgo.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos: el umbral está optimizado para F2, lo que favorece el recall a costa de precisión.
- El redondeo a tres decimales y la división por temperatura 2,5 alteran la escala de las probabilidades; el autor indica que el ranking y las decisiones no cambian, pero la calibración absoluta debe verificarse antes de usar los valores como probabilidades.
- No hay información sobre cuantización, latencia, throughput ni despliegue en producción.
- Las descargas y likes del repositorio son cero en el momento de la consulta, lo que sugiere que el modelo no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s15-1aab06
- Repositorio `torchxrayvision`: https://github.com/mlmed/torchxrayvision
- Conjuntos NLM Shenzhen y Montgomery (Jaeger et al., 2014): no se proporciona URL en la información disponible
- NIH ChestX-ray14 (Wang et al., 2017): no se proporciona URL en la información disponible
- Bittensor testnet netuid 706: no se proporciona URL en la información disponible
