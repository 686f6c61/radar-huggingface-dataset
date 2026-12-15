# radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s16-8706f7

## Resumen

RADiant es una solución de pre-detección de patologías en radiografías de tórax presentada por el equipo `radiant-bittensor` en el contexto de la testnet de Bittensor (netuid 706). El repositorio contiene los pesos de un clasificador multi-etiqueta que emite probabilidades independientes para tuberculosis, silicosis, neumonía y fibrosis pulmonar a partir de una radiografía de tórax en escala de grises.

Técnicamente, el modelo no es una red entrenada de cero: reutiliza el backbone DenseNet-121 de `torchxrayvision` (`densenet121-res224-all`, Apache-2.0) sin modificar y añade cabezas logísticas ligeras sobre características pooled de 1024 dimensiones más los 18 logits de patología del backbone. El total de parámetros asciende a 7.049.682, lo que sitúa al modelo en la categoría de visión por computador compacta, apta para inferencia en CPU.

Su relevancia radica en dos aspectos: por un lado, demuestra un patrón de reutilización eficiente de backbones médicos públicos con cabezas ajustadas para umbrales F2-óptimos; por otro, incluye una ruta de cuantización INT8 completa (pesos de 7 bits por canal, activaciones uint8) que reduce el tamaño de carga a 7,7 MB y acelera la inferencia en CPU unas 2 veces. Es un artefacto de investigación y competición, no un dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN DenseNet-121 (backbone de torchxrayvision) + cabezas logísticas lineales |
| Parámetros totales | 7.049.682 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantización | Float32, INT8 (activaciones uint8, pesos 7 bits por canal) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `heads.safetensors`, `quant.safetensors`, `model_q8.safetensors`) |

## Arquitectura y entrenamiento

El modelo emplea el backbone DenseNet-121 preentrenado de `torchxrayvision` (`densenet121-res224-all`) sin cambios, convertido a safetensors. Sobre las características pooled de 1024 dimensiones del backbone y los 18 logits de patología que este produce, se entrenan cabezas logísticas independientes, una por etiqueta, con estandarización previa de características (`mu`, `sd`). Cada sesgo se desplaza para que la probabilidad 0,5 coincida con el umbral F2-óptimo obtenido fuera de pliegue. Los pesos y sesgos de las cabezas se dividen por una temperatura de 2,5 para reducir la saturación tras el redondeo a tres decimales, sin alterar el ranking ni las decisiones.

Los datos de entrenamiento proceden de los conjuntos de tuberculosis de Shenzhen y Montgomery County (Jaeger et al., 2014) y de NIH ChestX-ray14 (Wang et al., 2017) en una copia de 320 px. No se usaron imágenes de silicosis: esa salida es una combinación fija de las salidas Fibrosis, Nodule y Mass del backbone. La versión v2 de la cabeza de tuberculosis combina una cabeza basada en logits de patología con otra basada en características completas, entrenada solo con Shenzhen y Montgomery para mejorar la generalización a hospitales no vistos. La cuantización INT8 se calibró sobre 800 miniaturas de tórax de NLM, midiendo rangos de activación, rangos de ecualización por canal en cada concatenación de bloque denso y el desplazamiento medio de logits de cabeza (`head_delta`) frente a la red en coma flotante.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax con probabilidades independientes para tuberculosis, silicosis, neumonía y fibrosis.
- Preprocesamiento integrado definido en `config.json`: ventana de percentiles 0,5/99,5 por imagen y tamaño de entrada 224.
- Inferencia en coma flotante y en INT8 completamente cuantizado (activaciones uint8, pesos 7 bits por canal).
- Carga rápida mediante `model_q8.safetensors`, que evita cuantizar en tiempo de carga (7,7 MB frente a 28 MB).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: salida de silicosis mediante cabeza proxy fija sin datos etiquetados propios; sin modo de razonamiento ni visión general más allá de radiografía de tórax.

## Casos de uso

- Triaje de tuberculosis en entornos con recursos limitados: el modelo emite una probabilidad calibrada con umbral F2-óptimo y AUROC de 0,886 en validación leave-one-hospital-out, adecuado para priorizar lecturas en programas de cribado con radiografía de tórax.
- Investigación en cribado de neumonía y fibrosis sobre NIH ChestX-ray14: las cabezas alcanzan AUROC de 0,756 y 0,781 respectivamente en validación agrupada por paciente, útiles como línea base en estudios comparativos.
- Despliegue en CPU para pre-filtrado en centros sin GPU: la ruta INT8 es unas 2 veces más rápida en CPU y mantiene correlaciones de 0,993-0,999 con la red en coma flotante, lo que permite ejecutar el modelo en equipos modestos.
- Integración en pipelines de competición Bittensor: el formato safetensors y los ficheros separados de pesos y cabezas facilitan el versionado y la carga dentro de mineros de la testnet netuid 706.
- Evaluación de cuantización en modelos médicos: los ficheros `quant.safetensors` y `model_q8.safetensors` sirven como caso de estudio reproducible de calibración INT8 con ecualización por canal en DenseNet.
- Prototipado de clasificadores multi-etiqueta sobre backbones públicos: la separación entre backbone congelado y cabezas logísticas permite sustituir etiquetas o reentrenar cabezas sin tocar la red convolucional.
- Auditoría de umbrales operativos: el desplazamiento de sesgos para situar 0,5 en el umbral F2-óptimo facilita comparar decisiones a distintos puntos de operación en estudios de sensibilidad.

## Benchmarks y rendimiento

Resultados de validación publicados por el autor (no son puntuaciones oficiales de RADiant):

| Etiqueta | Validación | AUROC | F2 a 0,5 |
|---|---|---|---|
| Tuberculosis | leave-one-hospital-out (Montgomery 0,912; Shenzhen 0,860) | 0,886 | 0,815 |
| Neumonía | NIH, 5 pliegues agrupados por paciente | 0,756 | 0,512 |
| Fibrosis | NIH, 5 pliegues agrupados por paciente | 0,781 | 0,582 |
| Silicosis | sin datos etiquetados; cabeza proxy fija | n/a | n/a |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7,05 M de parámetros en Float32 el modelo ocupa aproximadamente 28 MB, y en INT8 unos 7,7 MB, por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU con al menos unos cientos de MB libres; el modelo es lo bastante pequeño para ejecutarse en GPUs de gama de entrada.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en iGPU con memoria suficiente.
- Opciones de despliegue: no se especifican servidores de inferencia (vLLM, TGI, Ollama, llama.cpp no aplican a este tipo de modelo); el autor indica ejecución en CPU con la ruta INT8 y carga directa de safetensors.
- Latencia y throughput estimados: el autor señala que la versión INT8 es aproximadamente 2 veces más rápida en CPU que la versión en coma flotante; no se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant (este modelo) | 7,05 M | imagen 224x224 | TB AUROC 0,886; neumonía 0,756; fibrosis 0,781 | Apache-2.0 | Hugging Face, safetensors |
| torchxrayvision `densenet121-res224-all` | no disponible en la información | imagen 224x224 | no disponible en la información | Apache-2.0 | GitHub mlmed/torchxrayvision |
| Otros clasificadores de tórax | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al backbone de origen, ya que no se han proporcionado datos de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- El propio autor indica que es un artefacto de investigación y competición, no un dispositivo médico; no debe usarse para decisiones clínicas.
- La salida de silicosis no se entrenó con datos etiquetados: es una combinación fija de salidas del backbone (Fibrosis, Nodule, Mass) y no debe interpretarse como un detector validado.
- El rendimiento en neumonía y fibrosis es moderado (AUROC 0,756 y 0,781; F2 a 0,5 de 0,512 y 0,582), con falsos negativos y positivos relevantes en umbrales operativos.
- La tuberculosis se validó con solo dos hospitales (Montgomery y Shenzhen); la generalización a otras poblaciones y equipos de rayos X no está garantizada.
- La cuantización INT8 introduce un desplazamiento medio de logits de cabeza (`head_delta`) que se corrige, pero las probabilidades pueden diferir ligeramente de la versión en coma flotante.
- El modelo solo procesa radiografías de tórax en escala de grises con un preprocesamiento específico (ventana de percentiles 0,5/99,5 y entrada 224); otras modalidades o resoluciones requieren adaptación.
- No hay información sobre sesgos demográficos ni sobre composición étnica o de edad de los conjuntos de entrenamiento.
- Aunque la licencia es Apache-2.0, la reutilización del backbone de torchxrayvision mantiene las obligaciones de atribución de dicha licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0,0 GB, lo que sugiere que los ficheros pueden no estar completamente subidos o indexados.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s16-8706f7
- Backbone de origen (torchxrayvision): https://github.com/mlmed/torchxrayvision
- Conjuntos de tuberculosis Shenzhen y Montgomery (Jaeger et al., 2014): no disponible como enlace en la información proporcionada
- NIH ChestX-ray14 (Wang et al., 2017): no disponible como enlace en la información proporcionada
