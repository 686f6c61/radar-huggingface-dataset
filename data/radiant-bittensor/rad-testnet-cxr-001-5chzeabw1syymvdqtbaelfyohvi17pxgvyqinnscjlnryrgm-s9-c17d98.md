# radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s9-c17d98

## Resumen

RADiant team miner weights (v1) es un conjunto de pesos publicado por el usuario radiant-bittensor en Hugging Face, asociado a una solución de pre-detección de patologías en radiografías de tórax para la testnet de Bittensor (netuid 706). El modelo no es una red entrenada de cero: reutiliza el backbone DenseNet-121 de torchxrayvision (`densenet121-res224-all`, Apache-2.0) y añade cabezas logísticas ligeras que producen probabilidades independientes para tuberculosis, silicosis, neumonía y fibrosis.

El interés principal es que documenta de forma explícita el proceso de ajuste de las cabezas (estandarización de características, umbral F2 óptimo fuera de pliegue, división por temperatura 2.5 para evitar saturación tras redondeo a 3 decimales) y reporta métricas de validación agrupadas por paciente o por hospital. Se trata de un artefacto de investigación y competición, no de un dispositivo médico, y no incluye datos de silicosis etiquetados: esa salida es un proxy fijo combinando logits de Fibrosis, Nódulo y Masa del backbone.

El repositorio ocupa 0,0 GB según los metadatos del Hub, tiene 0 descargas y 0 likes en el momento de la consulta, y no declara pipeline ni idiomas. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (backbone torchxrayvision `densenet121-res224-all`) + cabezas logísticas por etiqueta |
| Parametros totales | 7.049.682 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de imagen, sin salida de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `heads.safetensors`) |

## Arquitectura y entrenamiento

El modelo usa un backbone convolucional DenseNet-121 tomado sin cambios de torchxrayvision (`densenet121-res224-all`), convertido a safetensors. Sobre las características pooled de 1024 dimensiones del backbone y los 18 logits de patología de torchxrayvision se aplica una estandarización (`mu`, `sd`) y una cabeza logística por etiqueta (`W`, `b`). Cada sesgo se desplaza para que la probabilidad 0,5 corresponda al umbral óptimo en F2 calculado fuera de pliegue, y pesos y sesgos se dividen por una temperatura de 2,5 para reducir la saturación tras el redondeo a 3 decimales; según la model card, el ranking y las decisiones no cambian.

Los datos de entrenamiento citados son los conjuntos de tuberculosis de Shenzhen y Montgomery County (Jaeger et al., 2014) y NIH ChestX-ray14 (Wang et al., 2017) mediante una copia a 320 px. No se usaron imágenes de silicosis: la salida de silicosis es una combinación fija de las salidas Fibrosis, Nódulo y Masa del backbone. El preprocesado indicado en `config.json` es una ventana de percentiles 0,5/99,5 por imagen y entrada de 224 px. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax con probabilidades independientes para tuberculosis, silicosis, neumonía y fibrosis.
- Salida de probabilidades calibradas por umbral F2 (probabilidad 0,5 = umbral F2 fuera de pliegue).
- Preprocesado integrado en configuración: ventana de percentiles 0,5/99,5 por imagen y redimensionado a 224 px.
- Reutilización de los 18 logits de patología de torchxrayvision como características de entrada a las cabezas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones.
- No dispone de modo thinking, visión general, audio ni capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Triaje de tuberculosis en programas de cribado: el modelo asigna una probabilidad por imagen con AUROC de validación de 0,886 en leave-one-hospital-out (Montgomery 0,912, Shenzhen 0,860), adecuado para priorizar lecturas en entornos con radiología escasa.
- Investigación comparativa de soluciones en la testnet de Bittensor (netuid 706): sirve como referencia reproducible de pesos y protocolo de ajuste de cabezas para otros mineros.
- Auditoría de umbrales en F2: al fijar la probabilidad 0,5 en el umbral F2 óptimo fuera de pliegue, facilita estudios de sensibilidad y especificidad sin recalibrar.
- Detección preliminar de neumonía y fibrosis sobre NIH ChestX-ray14: AUROC de 0,756 y 0,781 respectivamente en validación cruzada de 5 pliegues agrupada por paciente.
- Estudio de proxies para silicosis: la salida de silicosis, aunque no entrenada con datos etiquetados, permite analizar la combinación fija de logits de Fibrosis, Nódulo y Masa como línea base.
- Docencia y validación de pipelines de imagen médica: el repositorio separa backbone (`model.safetensors`) y cabezas (`heads.safetensors`) con `config.json`, lo que simplifica reproducir el preprocesado y el ajuste.
- Integración en prototipos de pre-screening: el tamaño de 7,05 M de parámetros permite ejecutar inferencia en CPU o GPU de gama baja para pruebas de concepto.

## Benchmarks y rendimiento

Resultados de validación reportados por el autor (no son puntuaciones de RADiant):

| Etiqueta | Validación | AUROC | F2 a 0,5 |
|---|---|---|---|
| Tuberculosis | leave-one-hospital-out (Montgomery 0,912; Shenzhen 0,860) | 0,886 | 0,815 |
| Neumonía | NIH, 5 pliegues agrupados por paciente | 0,756 | 0,512 |
| Fibrosis | NIH, 5 pliegues agrupados por paciente | 0,781 | 0,582 |
| Silicosis | sin datos etiquetados; cabeza proxy fija | n/a | n/a |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 7,05 M de parámetros en fp32 el peso ronda los 28 MB, por lo que la inferencia cabe en cualquier GPU consumer y previsiblemente en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, por el tamaño del modelo.
- Opciones de despliegue: no se indican en la model card; al ser safetensors con backbone DenseNet-121 de torchxrayvision, el despliegue natural es PyTorch/torchxrayvision. No hay mención a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant team miner weights v1 | 7,05 M | imagen 224x224 | AUROC TB 0,886; neumonía 0,756; fibrosis 0,781 | Apache-2.0 | Hugging Face (0 descargas) |
| torchxrayvision `densenet121-res224-all` | no disponible en la información | imagen 224x224 | 18 logits de patología; sin métricas específicas aquí | Apache-2.0 | GitHub mlmed/torchxrayvision |
| Modelos comparables adicionales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un dispositivo médico: la model card lo restringe a investigación y competición.
- La salida de silicosis no está entrenada con imágenes etiquetadas; es un proxy fijo y no debe interpretarse como detección validada.
- Las métricas son de validación propia del autor, no puntuaciones oficiales de RADiant.
- El modelo no declara idiomas ni pipeline en el Hub; no genera texto.
- Sesgos conocidos: no disponibles explícitamente; los conjuntos de entrenamiento (Shenzhen, Montgomery, NIH) condicionan la generalización a otras poblaciones y equipos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y negativos en la clasificación, con F2 de 0,512 en neumonía y 0,582 en fibrosis.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la naturaleza médica del artefacto exige validación regulatoria antes de cualquier uso clínico.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes, tamaño 0,0 GB en metadatos y fue creado y actualizado en el mismo instante (2026-12-15), lo que sugiere un artefacto de testnet sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s9-c17d98
- torchxrayvision (backbone): https://github.com/mlmed/torchxrayvision
- Conjuntos Shenzhen y Montgomery (Jaeger et al., 2014): no disponible como enlace en la información proporcionada
- NIH ChestX-ray14 (Wang et al., 2017): no disponible como enlace en la información proporcionada
