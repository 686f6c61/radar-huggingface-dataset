# radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s10-998c7a

## Resumen

RADiant team miner weights (v1) es un paquete de pesos publicado por el usuario radiant-bittensor para una solución de precribado de radiografías de tórax dentro de la testnet de Bittensor (netuid 706). El modelo no es una red neuronal entrenada desde cero, sino un clasificador compuesto: un backbone DenseNet-121 preentrenado (el checkpoint `densenet121-res224-all` de torchxrayvision, convertido a safetensors) más unas cabezas logísticas independientes que producen probabilidades para tuberculosis, silicosis, neumonía y fibrosis.

El conjunto suma 7.049.682 parámetros y se distribuye en dos ficheros safetensors (`model.safetensors` y `heads.safetensors`) junto con un `config.json` que documenta el orden de etiquetas, el tamaño de entrada (224 px), el preprocesado y los datos de entrenamiento por etiqueta. Su relevancia es acotada: se trata de un artefacto de competición e investigación, con licencia Apache-2.0, sin descargas ni validación externa publicada, y con una etiqueta (silicosis) que no se entrenó con datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (backbone torchxrayvision) + cabezas logísticas por etiqueta |
| Parametros totales | 7.049.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `heads.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

El backbone es un DenseNet-121 idéntico al checkpoint `densenet121-res224-all` de torchxrayvision (Apache-2.0), convertido a safetensors sin cambios. Sobre las características pooled de 1024 dimensiones y los 18 logits de patología de torchxrayvision se ajusta una cabeza logística independiente por etiqueta (`W`, `b`), con estandarización de características (`mu`, `sd`). Cada sesgo se desplaza para que la probabilidad 0,5 coincida con el umbral óptimo en F2 calculado out-of-fold, y pesos y sesgos se dividen por una temperatura de 2,5 para reducir la saturación tras el redondeo a 3 decimales, sin alterar el ranking ni las decisiones.

Los datos de entrenamiento son NLM Shenzhen y Montgomery County (tuberculosis, Jaeger et al., 2014) y NIH ChestX-ray14 (Wang et al., 2017) a 320 px. No se usaron imágenes de silicosis: esa salida es una combinación fija de las salidas Fibrosis, Nodule y Mass del backbone. El preprocesado es una ventana por percentiles 0,5/99,5 por imagen y entrada de 224 px. No se documenta RLHF, DPO ni ajuste fino del backbone.

## Capacidades

- Clasificación multietiqueta de radiografías de tórax con probabilidades independientes para tuberculosis, silicosis, neumonía y fibrosis.
- Preprocesado integrado en `config.json`: ventana de percentiles 0,5/99,5 por imagen y redimensionado a 224 px.
- Umbrales calibrados en F2 por etiqueta (probabilidad 0,5 = umbral F2 óptimo out-of-fold).
- Salida de 18 logits de patología de torchxrayvision reutilizables como características intermedias.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Precribado de tuberculosis en programas de cribado poblacional: el modelo devuelve una probabilidad independiente por imagen que puede usarse para priorizar lecturas radiológicas en entornos con escasez de radiólogos, con umbral calibrado en F2 (AUROC 0,886 en validación leave-one-hospital-out).
- Triaje de neumonía en urgencias: la salida de probabilidad permite ordenar la cola de lectura de radiografías de tórax en un servicio de urgencias, aunque el AUROC de 0,756 en NIH obliga a revisión humana.
- Investigación en fibrosis pulmonar: la cabeza de fibrosis (AUROC 0,781 en NIH, 5-fold agrupado por paciente) sirve como etiquetador débil para construir conjuntos de datos o para seleccionar casos en estudios retrospectivos.
- Evaluación comparativa en la testnet de Bittensor (netuid 706): los pesos están pensados para participar en la competición de mineros de RADiant, donde se comparan soluciones de precribado de rayos X.
- Generación de características para modelos posteriores: los 1024-d pooled features y los 18 logits de patología pueden alimentar clasificadores o modelos de riesgo entrenados por terceros.
- Prototipado de pipelines de imagen médica: al estar en safetensors y con `config.json` explícito, se integra fácilmente en scripts de inferencia con PyTorch o en servicios de imagen.
- Auditoría de sesgo por hospital: la validación leave-one-hospital-out documentada permite reproducir análisis de generalización entre centros (Montgomery 0,912, Shenzhen 0,860 en tuberculosis).

## Benchmarks y rendimiento

Resultados de validación publicados por el autor (no son puntuaciones oficiales de RADiant):

| Etiqueta | Validación | AUROC | F2 a 0,5 |
|---|---|---|---|
| Tuberculosis | leave-one-hospital-out (Montgomery 0,912; Shenzhen 0,860) | 0,886 | 0,815 |
| Neumonía | NIH, 5-fold agrupado por paciente | 0,756 | 0,512 |
| Fibrosis | NIH, 5-fold agrupado por paciente | 0,781 | 0,582 |
| Silicosis | sin datos etiquetados; cabeza proxy fija | n/a | n/a |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5-1 GB en fp32 para 7,05 M de parámetros más activaciones de DenseNet-121 a 224 px; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3060, RTX 4090, A100, H100); el modelo no aprovecha GPU de gama alta.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch con torchxrayvision para cargar el backbone, o inferencia directa con safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant v1 (este) | 7,05 M | imagen 224x224 | TB AUROC 0,886; neumonía 0,756; fibrosis 0,781 | Apache-2.0 | Hugging Face, 0 descargas |
| torchxrayvision `densenet121-res224-all` | ~7 M | imagen 224x224 | 18 patologías; referencia del backbone | Apache-2.0 | GitHub mlmed/torchxrayvision |
| RADiant v1.1 | 7,05 M | imagen 224x224 | cabezas divididas por temperatura 2,5 | Apache-2.0 | misma familia, no publicado aquí |
| RADiant v2 | 7,05 M | imagen 224x224 | cabeza TB = mezcla de logits y features, solo Shenzhen+Montgomery | Apache-2.0 | misma familia, no publicado aquí |

## Limitaciones y advertencias

- No es un dispositivo médico: el propio autor indica "research and competition use only; not a medical device".
- La salida de silicosis no se entrenó con imágenes etiquetadas; es una combinación fija de Fibrosis, Nodule y Mass del backbone y no debe interpretarse como detección real de silicosis.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos: el F2 de neumonía a 0,5 es 0,512, lo que implica un rendimiento moderado en producción.
- Sesgo por centro hospitalario: la validación leave-one-hospital-out muestra variación entre Montgomery (0,912) y Shenzhen (0,860) en tuberculosis.
- Sin datos de idiomas ni de texto: no es un modelo de lenguaje y no debe usarse para tareas fuera de clasificación de imagen.
- Licencia Apache-2.0 permite uso comercial, pero la advertencia del autor restringe el uso clínico; verificar requisitos regulatorios antes de cualquier despliegue sanitario.
- Artefacto de competición con 0 descargas y 0 likes: no hay evidencia de validación independiente.
- El redondeo a 3 decimales y la temperatura 2,5 reducen la saturación, pero pueden limitar la resolución de probabilidades en la cola alta.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s10-998c7a
- torchxrayvision (backbone): https://github.com/mlmed/torchxrayvision
- NLM Shenzhen y Montgomery (Jaeger et al., 2014): no disponible en la información proporcionada
- NIH ChestX-ray14 (Wang et al., 2017): no disponible en la información proporcionada
- Testnet Bittensor netuid 706: no disponible en la información proporcionada
