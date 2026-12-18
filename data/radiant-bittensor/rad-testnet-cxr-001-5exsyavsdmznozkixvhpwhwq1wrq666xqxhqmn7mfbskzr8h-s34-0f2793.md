# radiant-bittensor/rad-testnet-cxr-001-5EXSyavsdmznoZKiXvHPWHwQ1WRQ666xQXhQmN7MfBskzr8h-s34-0f2793

## Resumen

RADiant team miner weights es un paquete de pesos publicado por radiant-bittensor para una solución de cribado (pre-screening) de radiografías de tórax en el contexto de RADiant, un subred testnet de Bittensor (netuid 706). El modelo no es una red neuronal entrenada de cero, sino un ensamblado sobre un backbone DenseNet-121 preentrenado de torchxrayvision (`densenet121-res224-all`, Apache-2.0) al que se le añaden cabezas logísticas independientes para cuatro patologías: tuberculosis, silicosis, neumonía y fibrosis.

La arquitectura resultante es un clasificador multi-etiqueta de 7.049.682 parámetros totales que opera sobre imágenes de 224x224 píxeles con un preprocesado de ventana de percentiles 0,5/99,5 por imagen. Cada cabeza logística combina características DenseNet agrupadas (1024 dimensiones) con los 18 logits de patología de torchxrayvision, y los sesgos están desplazados para que la probabilidad 0,5 coincida con el umbral óptimo de F2 calculado out-of-fold. El paquete incluye además una versión cuantizada a INT8 (`model_q8.safetensors`) con calibración específica.

Su relevancia es acotada: se trata de un artefacto de competición y de investigación, con 0 descargas y 0 likes en el Hub en el momento de la consulta, y el propio autor lo declara explícitamente como no apto para uso clínico ("not a medical device").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (backbone torchxrayvision `densenet121-res224-all`) + cabezas logísticas por etiqueta |
| Parametros totales | 7.049.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | INT8 (activaciones uint8, pesos 7 bits por canal) en `model_q8.safetensors`; pesos en punto flotante en `model.safetensors` |
| Idiomas soportados | no disponible (no aplica; modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `heads.safetensors`, `quant.safetensors`, `model_q8.safetensors`) |

## Arquitectura y entrenamiento

El backbone es un DenseNet-121 sin modificar respecto a `densenet121-res224-all` de torchxrayvision, convertido a safetensors. Sobre las características agrupadas (1024 dimensiones) y los 18 logits de patología que produce ese backbone, el autor entrena una cabeza logística independiente por etiqueta, con estandarización de características (`mu`, `sd`) almacenada en `heads.safetensors`. Los sesgos se desplazan para alinear la probabilidad 0,5 con el umbral F2-óptimo obtenido out-of-fold, y pesos y sesgos se dividen por una temperatura de 2,5 para reducir la saturación tras el redondeo a 3 decimales (el ranking y las decisiones no cambian).

Los datos de entrenamiento declarados son: NLM Shenzhen y Montgomery County (radiografías de tuberculosis, Jaeger et al., 2014) y NIH ChestX-ray14 (Wang et al., 2017) a través de una copia de 320 px. No se usaron imágenes de silicosis: esa salida es una combinación fija de las salidas Fibrosis, Nodule y Mass del backbone. La cabeza de tuberculosis de la versión v2 mezcla una cabeza sobre logits de patología y otra sobre características completas, entrenada solo con Shenzhen + Montgomery para mejorar en hospitales no vistos. La calibración INT8 (`quant.safetensors`) se midió sobre 800 miniaturas de tórax del NLM, con rangos de activación, rangos de ecualización por canal para cada mapa de características que entra en un concat de bloque denso, y un desplazamiento medio de logit de cabeza (`head_delta`) frente a la red en coma flotante.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en cuatro patologías: tuberculosis, silicosis, neumonía y fibrosis, con probabilidades independientes por etiqueta.
- Preprocesado integrado en `config.json`: tamaño de entrada 224 y ventana de percentiles 0,5/99,5 por imagen.
- Inferencia en coma flotante o completamente cuantizada a INT8 (uint8 en activaciones, 7 bits por canal en pesos), con aproximadamente 2x de velocidad en CPU según el autor.
- Carga rápida mediante `model_q8.safetensors` (7,7 MB frente a 28 MB), sin cuantización en tiempo de carga.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica (modelo de imagen).
- Modo de razonamiento explícito, visión general, audio: no disponible.

## Casos de uso

- Cribado experimental de tuberculosis en investigación epidemiológica: el modelo produce una probabilidad calibrada con umbral F2-óptimo, adecuado para priorizar radiografías en estudios retrospectivos con grandes volúmenes de imágenes.
- Evaluación comparativa de soluciones en la subred Bittensor RADiant (netuid 706): los pesos están pensados para participar en la competición del testnet, donde se comparan propuestas de cribado de rayos X.
- Docencia y prototipado en visión médica: sirve como línea base reproducible (DenseNet-121 + cabezas logísticas) para estudiantes que quieran medir el efecto de añadir cabezas propias sobre un backbone público.
- Despliegue en CPU con requisitos mínimos: la versión INT8 de 7,7 MB permite ejecutar inferencia en máquinas sin GPU, útil en entornos de laboratorio o en nodos de la red con recursos limitados.
- Validación de pipelines de cuantización: el paquete incluye calibración (`quant.safetensors`) y una red ya cuantizada (`model_q8.safetensors`), lo que lo convierte en un caso de estudio para comparar correlación de salidas float frente a INT8 (0,993-0,999 según el autor).
- Filtrado previo en conjuntos de datos públicos: para descartar o etiquetar de forma aproximada radiografías de NIH ChestX-ray14 o NLM antes de un análisis más costoso.
- Detección de neumonía y fibrosis en investigación con ChestX-ray14: con AUROC de 0,756 y 0,781 respectivamente en validación agrupada por paciente, es utilizable como señal débil, no como diagnóstico.

## Benchmarks y rendimiento

Resultados de validación publicados por el autor (no son puntuaciones oficiales de RADiant):

| Etiqueta | Validación | AUROC | F2 a 0,5 |
|---|---|---|---|
| Tuberculosis | leave-one-hospital-out (Montgomery 0,912; Shenzhen 0,860) | 0,886 | 0,815 |
| Neumonía | NIH, 5-fold agrupado por paciente | 0,756 | 0,512 |
| Fibrosis | NIH, 5-fold agrupado por paciente | 0,781 | 0,582 |
| Silicosis | sin datos etiquetados; cabeza proxy fija | n/a | n/a |

En la versión INT8, el autor reporta que las probabilidades de las cabezas correlacionan entre 0,993 y 0,999 con la red en coma flotante sobre imágenes held-out, y que el AUROC de tuberculosis no cambia.

## Requisitos de hardware

- VRAM estimada: muy baja. El backbone DenseNet-121 de 7,05 M de parámetros ocupa del orden de decenas de MB en coma flotante; el fichero cuantizado `model_q8.safetensors` pesa 7,7 MB y el conjunto de pesos float alrededor de 28 MB. Cualquier GPU con 2 GB o más es suficiente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090) es sobrada para inferencia por lotes.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en GPUs integradas.
- Opciones de despliegue: carga directa con PyTorch/safetensors; el autor no documenta integración con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen). Sería necesario un servidor propio tipo FastAPI o TorchServe.
- Latencia y throughput: el autor indica aproximadamente 2x de velocidad en CPU con la versión INT8 frente a la float; no se publican cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant cxr-001 (este modelo) | 7,05 M (DenseNet-121 + cabezas) | 224x224 | no aplica | Apache-2.0 | Hugging Face, 0 descargas |
| torchxrayvision `densenet121-res224-all` | ~7 M (DenseNet-121) | 224x224 | no aplica | Apache-2.0 | GitHub mlmed/torchxrayvision |
| torchxrayvision `densenet121-res224-nih` | ~7 M | 224x224 | no aplica | Apache-2.0 | GitHub mlmed/torchxrayvision |
| CheXNet (referencia histórica) | ~7 M (DenseNet-121) | 224x224 | no aplica | uso académico | pesos no siempre redistribuidos |

La diferencia clave frente a `densenet121-res224-all` es que este paquete sustituye la salida de 18 patologías por cuatro cabezas logísticas calibradas a umbral F2, con una cabeza de tuberculosis específica entrenada en Shenzhen + Montgomery y una versión INT8 lista para usar. No se dispone de comparativas de rendimiento frente a otros modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor lo declara explícitamente para investigación y competición. No debe usarse para decisiones clínicas.
- La salida de silicosis no se entrenó con imágenes etiquetadas: es una combinación fija de las salidas Fibrosis, Nodule y Mass del backbone, por lo que su fiabilidad es desconocida.
- Los AUROC de neumonía (0,756) y fibrosis (0,781) son moderados; el F2 a 0,5 de neumonía es 0,512, lo que indica un equilibrio precisión-recall pobre.
- Riesgo de sesgo por los conjuntos de entrenamiento: NLM Shenzhen/Montgomery y NIH ChestX-ray14 tienen distribuciones demográficas y de equipos concretas; el rendimiento puede degradarse en otros hospitales o poblaciones.
- La tuberculosis se validó con leave-one-hospital-out, pero solo con dos hospitales (Montgomery y Shenzhen), por lo que la generalización a otros entornos no está demostrada.
- El modelo no procesa texto ni tiene capacidades de razonamiento, tool calling ni agentes; cualquier uso conversacional requiere un componente externo.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño reportado es 0,0 GB: es un artefacto de testnet reciente (creado el 2026-12-15), sin comunidad ni soporte.
- La licencia Apache-2.0 permite uso comercial, pero la naturaleza médica del dominio y la advertencia del autor desaconsejan cualquier despliegue clínico.
- El redondeo de probabilidades a 3 decimales y la temperatura 2,5 alteran la escala de las salidas; los umbrales deben recalibrarse si se integra en un pipeline propio.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5EXSyavsdmznoZKiXvHPWHwQ1WRQ666xQXhQmN7MfBskzr8h-s34-0f2793
- torchxrayvision (backbone y pesos originales): https://github.com/mlmed/torchxrayvision
- NLM Shenzhen y Montgomery (Jaeger et al., 2014): no disponible (sin URL en la información proporcionada)
- NIH ChestX-ray14 (Wang et al., 2017): no disponible (sin URL en la información proporcionada)
- Subred RADiant en Bittensor (netuid 706): no disponible (sin URL en la información proporcionada)
