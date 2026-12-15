# radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s7-1179ee

## Resumen

RADiant team miner weights (v1) es un conjunto de pesos publicado por el usuario radiant-bittensor en Hugging Face, asociado a una solución de pre-detección de patologías en radiografías de tórax para la testnet de Bittensor (netuid 706). El modelo no es un modelo de lenguaje ni un transformer generativo: es un clasificador de imagen médica compuesto por un backbone DenseNet-121 preentrenado en torchxrayvision (`densenet121-res224-all`) más cabezas logísticas independientes que producen probabilidades para tuberculosis, silicosis, neumonía y fibrosis.

El repositorio contiene dos ficheros de pesos en formato safetensors: `model.safetensors` (el backbone DenseNet-121, sin cambios respecto al original de torchxrayvision) y `heads.safetensors` (estandarización de características y una cabeza logística por etiqueta sobre características pooled de 1024 dimensiones más los 18 logits de patología de torchxrayvision). El sesgo de cada cabeza está desplazado para que la probabilidad 0,5 corresponda al umbral óptimo en F2 encontrado out-of-fold, y los pesos se dividen por una temperatura de 2,5 para reducir la saturación tras el redondeo a 3 decimales.

Es relevante ahora porque documenta un enfoque de reutilización de un backbone médico público (Apache-2.0) con cabezas ligeras entrenadas sobre datos etiquetados de tuberculosis y neumonía, orientado a competición e investigación, no a uso clínico. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (backbone de torchxrayvision) + cabezas logísticas por etiqueta |
| Parametros totales | 7.049.682 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `heads.safetensors`) |

## Arquitectura y entrenamiento

El modelo emplea un backbone DenseNet-121 idéntico al de torchxrayvision `densenet121-res224-all` (Apache-2.0), convertido a safetensors. Sobre las características pooled de 1024 dimensiones del backbone y los 18 logits de patología de torchxrayvision, se añade una estandarización de características (`mu`, `sd`) y una cabeza logística independiente por etiqueta (`W`, `b`) para tuberculosis, silicosis, neumonía y fibrosis. Cada sesgo se desplaza para situar la probabilidad 0,5 en el umbral óptimo en F2 obtenido out-of-fold, y los pesos y sesgos se dividen por una temperatura de 2,5 para que menos salidas saturen tras el redondeo a 3 decimales, sin alterar el ranking ni las decisiones.

Los datos de entrenamiento son: los conjuntos de radiografías de tórax de tuberculosis NLM Shenzhen y Montgomery County (Jaeger et al., 2014) y NIH ChestX-ray14 (Wang et al., 2017) mediante una copia de 320 px. No se usaron imágenes de silicosis: la salida de silicosis es una combinación fija de las salidas Fibrosis, Nodule y Mass del backbone. El preprocesado indicado en `config.json` es un tamaño de entrada de 224 y una ventana por imagen de percentiles 0,5/99,5. El modelo card describe versiones v1 (una cabeza logística por etiqueta), v1.1 (cabezas divididas por temperatura 2,5) y v2 (cabeza de tuberculosis como mezcla de una cabeza sobre logits de patología y una cabeza sobre características completas, entrenada solo con Shenzhen + Montgomery).

## Capacidades

- Clasificación de radiografías de tórax con probabilidades independientes para tuberculosis, silicosis, neumonía y fibrosis.
- Salida de probabilidad calibrada por etiqueta, con umbral 0,5 alineado con el óptimo en F2 out-of-fold.
- Preprocesado integrado en config: redimensionado a 224 y ventana de percentiles 0,5/99,5 por imagen.
- Reutilización de características y logits de patología de torchxrayvision (18 logits) como entrada de las cabezas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, audio ni otras modalidades.

## Casos de uso

- Investigación en detección de tuberculosis: el modelo produce una probabilidad independiente de tuberculosis entrenada con los conjuntos Shenzhen y Montgomery, útil para estudios comparativos de clasificación binaria en radiografía de tórax.
- Competición en Bittensor (testnet netuid 706): los pesos están publicados como solución de pre-detección para la testnet, por lo que se usarían como punto de partida o referencia en la competición.
- Evaluación de pre-detección en neumonía y fibrosis: las cabezas entrenadas sobre NIH ChestX-ray14 con validación cruzada agrupada por paciente permiten medir AUROC y F2 en esos etiquetados.
- Prototipado de pipelines de triaje con umbral ajustable: al estar la probabilidad 0,5 alineada con el umbral óptimo en F2, el modelo se puede integrar en un pipeline que aplique un umbral fijo sin recalibración adicional.
- Estudio de reutilización de backbones médicos públicos: el repositorio sirve como ejemplo reproducible de cómo añadir cabezas ligeras sobre DenseNet-121 de torchxrayvision y convertir los pesos a safetensors.
- Análisis de sensibilidad a la temperatura de salida: la versión v1.1 divide las cabezas por 2,5 para reducir la saturación tras el redondeo a 3 decimales, lo que permite estudiar el efecto del redondeo en las decisiones.
- Referencia para validación leave-one-hospital-out: los resultados de tuberculosis (Montgomery 0,912, Shenzhen 0,860) permiten usar el modelo como baseline en evaluaciones de generalización entre hospitales.

## Benchmarks y rendimiento

Resultados de validación propios del autor (no son puntuaciones de RADiant):

| Etiqueta | Validación | AUROC | F2 a 0,5 |
|---|---|---|---|
| Tuberculosis | leave-one-hospital-out (Montgomery 0,912, Shenzhen 0,860) | 0,886 | 0,815 |
| Neumonía | NIH, 5-fold agrupado por paciente | 0,756 | 0,512 |
| Fibrosis | NIH, 5-fold agrupado por paciente | 0,781 | 0,582 |
| Silicosis | sin datos etiquetados; cabeza proxy fija | n/a | n/a |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7.049.682 parámetros en safetensors, el backbone DenseNet-121 y las cabezas caben con holgura en GPU consumer de gama media.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente para inferencia en float32.
- Cabe en GPU consumer: sí, por el tamaño de parámetros (7 M) y el formato safetensors; no se especifican modelos concretos.
- Opciones de despliegue: no disponibles en la información proporcionada; los pesos están en safetensors y el backbone procede de torchxrayvision, por lo que el despliegue natural sería con PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant team miner weights (v1) | 7.049.682 | no disponible (visión) | AUROC 0,886 tuberculosis; 0,756 neumonía; 0,781 fibrosis | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| torchxrayvision `densenet121-res224-all` | no disponible en la información | no disponible (visión) | no disponible en la información | Apache-2.0 | GitHub mlmed/torchxrayvision |
| Alternativas adicionales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un dispositivo médico: el modelo card indica explícitamente "Research and competition use only; not a medical device".
- La salida de silicosis no tiene datos etiquetados: es una combinación fija de las salidas Fibrosis, Nodule y Mass del backbone, sin validación propia.
- El rendimiento en neumonía y fibrosis es moderado (AUROC 0,756 y 0,781; F2 a 0,5 de 0,512 y 0,582), lo que limita su uso en escenarios de alta exigencia.
- Los resultados de tuberculosis provienen de validación leave-one-hospital-out sobre Montgomery y Shenzhen; la generalización a otros hospitales o poblaciones no está garantizada.
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB en los metadatos del Hub, lo que puede indicar que los ficheros no están disponibles o que los metadatos están incompletos.
- No se especifican sesgos conocidos, riesgos de alucinación (no aplica a un clasificador), limitaciones de idioma ni restricciones adicionales de licencia más allá de Apache-2.0.
- El redondeo de salidas a 3 decimales y la división por temperatura 2,5 son decisiones de diseño documentadas que afectan a la calibración de las probabilidades.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s7-1179ee
- torchxrayvision (GitHub): https://github.com/mlmed/torchxrayvision
- Referencia NLM Shenzhen y Montgomery County (Jaeger et al., 2014): no disponible como enlace en la información proporcionada
- Referencia NIH ChestX-ray14 (Wang et al., 2017): no disponible como enlace en la información proporcionada
