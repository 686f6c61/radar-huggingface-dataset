# radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s8-fcb816

## Resumen

RADiant team miner weights (v1) es un conjunto de pesos publicado por el usuario `radiant-bittensor` para una solución de pre-detección de patologías en radiografías de tórax dentro del testnet de Bittensor (netuid 706). El modelo no es una red neuronal entrenada de cero, sino un ensamblaje sobre el backbone DenseNet-121 de `torchxrayvision` (`densenet121-res224-all`, Apache-2.0) al que se añaden cabezas logísticas independientes para cuatro etiquetas: tuberculosis, silicosis, neumonía y fibrosis.

El conjunto pesa aproximadamente 7,05 millones de parámetros (coincidiendo con el backbone DenseNet-121) y se distribuye en dos ficheros safetensors: uno con el backbone convertido y otro con las cabezas, los parámetros de estandarización de características y los umbrales calibrados. El contexto de uso declarado es investigación y competición; el autor indica explícitamente que no es un dispositivo médico.

Su relevancia radica en que documenta un patrón habitual en competiciones descentralizadas de Bittensor: reutilizar un backbone público preentrenado en radiología y ajustar cabezas ligeras por etiqueta con calibración de umbrales orientada a F2, en lugar de entrenar una red completa. La ficha técnica resulta útil para evaluar si este enfoque es reproducible y qué rendimiento cabe esperar en datos fuera de distribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN DenseNet-121 (backbone de `torchxrayvision`, `densenet121-res224-all`) con cabezas logísticas por etiqueta |
| Parámetros totales | 7.049.682 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de imagen; etiquetas en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `heads.safetensors`) |

## Arquitectura y entrenamiento

El backbone es DenseNet-121 en su variante `densenet121-res224-all` de `torchxrayvision`, sin modificar y convertido a safetensors. Sobre las características pooled de 1024 dimensiones del backbone y los 18 logits de patologías de `torchxrayvision` se entrenan cuatro cabezas logísticas independientes (una por etiqueta: tuberculosis, silicosis, neumonía y fibrosis). El fichero `heads.safetensors` incluye además los parámetros de estandarización (`mu`, `sd`) de las características y los sesgos `W` y `b` de cada cabeza.

Cada sesgo se desplaza para que la probabilidad 0,5 coincida con el umbral óptimo en F2 obtenido out-of-fold. En la versión v1.1 los pesos y sesgos se dividen por una temperatura de 2,5 para reducir la saturación tras el redondeo a tres decimales, sin alterar el ranking ni las decisiones. El preprocesado declarado en `config.json` es una ventana por imagen entre los percentiles 0,5 y 99,5, con tamaño de entrada 224.

Los datos de entrenamiento son NLM Shenzhen y Montgomery County (tuberculosis, Jaeger et al., 2014) y NIH ChestX-ray14 (Wang et al., 2017) a 320 px. No se usaron imágenes de silicosis: esa salida es una combinación fija de las salidas Fibrosis, Nodule y Mass del backbone. La versión v2 descrita en la model card sustituye la cabeza de tuberculosis por una mezcla de una cabeza sobre logits de patología y otra sobre características completas, entrenada solo con Shenzhen y Montgomery.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax con probabilidades independientes para tuberculosis, silicosis, neumonía y fibrosis.
- Preprocesado de imagen integrado en la configuración (ventana de percentiles 0,5/99,5, redimensionado a 224).
- Umbrales calibrados por etiqueta para optimizar F2, con probabilidad 0,5 alineada con el umbral operativo.
- Extracción de características pooled de 1024 dimensiones y 18 logits de patología del backbone `torchxrayvision` utilizables como base para cabezas adicionales.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Triaje de tuberculosis en entornos con recursos limitados: el modelo devuelve una probabilidad calibrada por etiqueta con umbral orientado a F2, lo que permite priorizar radiografías para revisión radiológica humana cuando la sensibilidad importa más que la precisión.
- Investigación en competiciones Bittensor: sirve como referencia reproducible de un minero del testnet netuid 706, con configuración y pesos separados para auditar el ajuste de cabezas.
- Evaluación de generalización entre hospitales: la validación leave-one-hospital-out (Montgomery 0,912, Shenzhen 0,860 de AUROC) permite usar el modelo como línea base al comparar estrategias de adaptación a dominios nuevos.
- Extracción de características para modelos aguas abajo: las 1024 dimensiones pooled y los 18 logits de patología del backbone pueden alimentar clasificadores adicionales o análisis de cohortes sin reentrenar la CNN.
- Filtrado previo en estudios retrospectivos de ChestX-ray14: la salida de neumonía y fibrosis (AUROC 0,756 y 0,781 en validación agrupada por paciente) permite descartar casos negativos antes de una revisión manual.
- Docencia y benchmarking metodológico: el diseño (backbone congelado más cabezas logísticas con calibración de umbral) es un ejemplo didáctico de ajuste ligero sobre modelos médicos preentrenados.

## Benchmarks y rendimiento

Resultados de validación declarados por el autor (no son puntuaciones oficiales de RADiant):

| Etiqueta | Validación | AUROC | F2 a 0,5 |
|---|---|---|---|
| Tuberculosis | leave-one-hospital-out (Montgomery 0,912; Shenzhen 0,860) | 0,886 | 0,815 |
| Neumonía | NIH, 5-fold agrupado por paciente | 0,756 | 0,512 |
| Fibrosis | NIH, 5-fold agrupado por paciente | 0,781 | 0,582 |
| Silicosis | sin datos etiquetados; cabeza proxy fija | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 7,05 millones de parámetros; alrededor de 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo y en CPU; el cuello de botella será el preprocesado de imágenes, no los pesos.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch; el backbone puede obtenerse también vía `torchxrayvision`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant team miner weights v1 | 7,05 M | imagen 224x224 | AUROC 0,886 TB; 0,756 neumonía; 0,781 fibrosis | Apache-2.0 | Hugging Face |
| `densenet121-res224-all` (torchxrayvision) | 7,05 M | imagen 224x224 | 18 logits de patología; sin umbrales calibrados por etiqueta | Apache-2.0 | GitHub / PyPI |
| Cabezas logísticas sobre features + logits | no disponible | no aplica | no disponible | no disponible | no disponible |

La comparativa se limita al backbone del que deriva, ya que no se han identificado en la información proporcionada otros modelos de la misma competición ni alternativas con las mismas cuatro etiquetas y calibración F2.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es solo para investigación y competición, y que no es un dispositivo médico.
- La salida de silicosis no se entrenó con imágenes etiquetadas: es una combinación fija de salidas del backbone y no debe interpretarse como un detector validado.
- El rendimiento en neumonía y fibrosis es moderado (AUROC 0,756 y 0,781; F2 0,512 y 0,582), lo que limita su uso como cribado autónomo.
- La validación de tuberculosis es leave-one-hospital-out, pero el resto de etiquetas se evaluó con particiones agrupadas por paciente sobre NIH; no hay evaluación externa multi-centro para neumonía o fibrosis.
- El repositorio figura con 0 GB de tamaño y 0 descargas, lo que sugiere que los ficheros pueden no estar materializados o que el artefacto es de testnet; conviene verificar la integridad antes de usarlo.
- No se documentan sesgos demográficos, calibración por subgrupos ni análisis de equidad.
- La licencia Apache-2.0 permite uso comercial, pero la model card restringe el uso a investigación y competición; esa contradicción debe resolverse antes de cualquier despliegue productivo.
- No se especifican requisitos de cuantización ni formatos alternativos (GGUF, ONNX), lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s8-fcb816
- Repositorio torchxrayvision: https://github.com/mlmed/torchxrayvision
- Conjuntos NLM Shenzhen y Montgomery County (Jaeger et al., 2014): no disponible como enlace en la información proporcionada
- NIH ChestX-ray14 (Wang et al., 2017): no disponible como enlace en la información proporcionada
- Testnet Bittensor netuid 706: no disponible como enlace en la información proporcionada
