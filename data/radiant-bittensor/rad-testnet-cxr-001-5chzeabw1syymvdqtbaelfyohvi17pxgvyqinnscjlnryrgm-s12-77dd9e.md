# radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s12-77dd9e

## Resumen

RADiant team miner weights (v1) es un modelo de cribado previo de radiografias de torax desarrollado por el equipo radiant-bittensor para el testnet de Bittensor (netuid 706). El modelo recibe una radiografia de torax y devuelve probabilidades independientes para tuberculosis, silicosis, neumonia y fibrosis pulmonar. Se trata de un sistema de investigacion y competicion, explicitamente no certificado como dispositivo medico.

Tecnicamente, el modelo reutiliza el backbone DenseNet-121 de torchxrayvision (`densenet121-res224-all`, Apache-2.0) sin modificaciones, convertido a safetensors, y le anade cabezas logisticas independientes entrenadas sobre caracteristicas pooled de 1024 dimensiones combinadas con los 18 logits de patologia de torchxrayvision. El repositorio almacena aproximadamente 7,05 millones de parametros en pesos.

Su relevancia radica en que ejemplifica un patron habitual en competiciones descentralizadas de IA: reutilizar un backbone publico de imagen medica y entrenar cabezas ligeras especificas para una tarea, con umbrales calibrados para F2 en validacion cruzada. No obstante, el modelo tiene cobertura muy limitada (solo radiografia de torax, un unico tamano de entrada de 224 px) y carece de datos para silicosis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN DenseNet-121 (backbone de torchxrayvision) con cabezas logisticas independientes por etiqueta |
| Parametros totales | 7.049.682 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precision original) |
| Idiomas soportados | no disponibles (modelo de imagen, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `heads.safetensors`) |

## Arquitectura y entrenamiento

El modelo es una red convolucional DenseNet-121 preentrenada como clasificador multi-patologia en torchxrayvision (`densenet121-res224-all`). Sobre las caracteristicas pooled de 1024 dimensiones del backbone, junto con los 18 logits de patologia que ya produce el modelo original, se entrena una cabeza logistica independiente por etiqueta (tuberculosis, silicosis, neumonia y fibrosis). Cada cabeza incluye estandarizacion de caracteristicas (`mu`, `sd`) y un sesgo desplazado para que la probabilidad 0,5 coincida con el umbral optimo para F2 obtenido fuera de muestra. En la version v1.1 los pesos y sesgos se dividen por una temperatura de 2,5 para reducir la saturacion tras el redondeo a tres decimales, sin alterar el ranking ni las decisiones.

Los datos de entrenamiento son el conjunto de tuberculosis de Shenzhen y Montgomery County (Jaeger et al., 2014) y NIH ChestX-ray14 (Wang et al., 2017) en una copia de 320 px. No se usaron imagenes de silicosis: la salida de silicosis es una combinacion fija de las salidas Fibrosis, Nodule y Mass del backbone. El preprocesado aplica una ventana de percentiles 0,5/99,5 por imagen y un tamano de entrada de 224 px.

## Capacidades

- Clasificacion multi-etiqueta de radiografias de torax con probabilidades independientes para tuberculosis, silicosis, neumonia y fibrosis.
- Salida de probabilidades calibradas con umbral 0,5 alineado con F2 optimo fuera de muestra.
- Preprocesado integrado documentado en `config.json` (ventana de percentiles por imagen, entrada 224 px).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision general: solo imagen radiografica de torax.

## Casos de uso

- Cribado previo de tuberculosis en entornos con recursos limitados: el modelo puede ejecutarse sobre radiografias de torax para priorizar casos sospechosos antes de la revision por un radiologo, aprovechando su AUROC de 0,886 en validacion leave-one-hospital-out.
- Investigacion en competiciones descentralizadas: sirve como referencia o punto de partida en el testnet de Bittensor (netuid 706) para comparar estrategias de mineria sobre un backbone publico.
- Analisis retrospectivo de cohortes NIH ChestX-ray14: permite obtener probabilidades de neumonia y fibrosis sobre el dataset con el que fue validado (AUROC 0,756 y 0,781 respectivamente).
- Prototipado de pipelines de triaje radiologico: al ser un modelo ligero de 7 millones de parametros, puede integrarse en scripts de investigacion que procesen lotes de imagenes DICOM convertidas a PNG.
- Evaluacion de tecnicas de calibracion de umbrales: el diseno de cabezas con sesgo desplazado a F2 optimo y temperatura 2,5 es un ejemplo reproducible para estudiar calibracion en clasificacion medica.
- Docencia y formacion en IA medica: el modelo ilustra como reutilizar un backbone de torchxrayvision y anadir cabezas ligeras con validacion agrupada por paciente y por hospital.

## Benchmarks y rendimiento

Resultados de validacion publicados por el autor (no son puntuaciones oficiales de RADiant):

| Etiqueta | Validacion | AUROC | F2 a 0,5 |
|---|---|---|---|
| Tuberculosis | leave-one-hospital-out (Montgomery 0,912; Shenzhen 0,860) | 0,886 | 0,815 |
| Neumonia | NIH, 5-fold agrupado por paciente | 0,756 | 0,512 |
| Fibrosis | NIH, 5-fold agrupado por paciente | 0,781 | 0,582 |
| Silicosis | sin datos etiquetados; cabeza proxy fija | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para 7,05 millones de parametros, mas el overhead de activaciones de DenseNet-121 a 224 px (tipicamente menos de 2 GB en total).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: carga directa con PyTorch y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo CNN de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RADiant miner v1 (este) | 7,05 M | Radiografia de torax: TB, silicosis, neumonia, fibrosis | Imagen 224 px | Apache-2.0 | Hugging Face |
| torchxrayvision `densenet121-res224-all` | ~7 M (DenseNet-121) | 18 patologias de torax | Imagen 224 px | Apache-2.0 | GitHub / PyPI |
| CheXpert / NIH baselines | no disponible | Multi-patologia de torax | Imagen 224-320 px | variable | literatura |

El modelo es esencialmente una capa de cabezas logisticas sobre `densenet121-res224-all`; la comparativa directa mas util es contra ese backbone original, que ofrece 18 patologias pero no probabilidades especificas calibradas para tuberculosis ni una salida dedicada a silicosis.

## Limitaciones y advertencias

- No es un dispositivo medico: el propio autor indica uso exclusivo en investigacion y competicion.
- La salida de silicosis no se entrena con imagenes de silicosis; es una combinacion fija de logits del backbone y no debe interpretarse como un clasificador validado.
- El rendimiento en neumonia y fibrosis es moderado (AUROC 0,756 y 0,781; F2 0,512 y 0,582), insuficiente para decisiones clinicas autonomas.
- Riesgo de sesgo por dominio: el modelo se entrena con Shenzhen, Montgomery y NIH, por lo que puede degradarse en equipos, poblaciones o protocolos de adquisicion distintos.
- Entrada restringida a 224 px y preprocesado especifico (ventana de percentiles 0,5/99,5); usar otra normalizacion invalida la calibracion.
- Sin informacion sobre idiomas ni componente de texto; no es un modelo multimodal general.
- La licencia Apache-2.0 permite uso comercial del codigo y pesos, pero el autor restringe explicitamente el uso a investigacion y competicion; conviene revisar esa restriccion antes de cualquier despliegue productivo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/radiant-bittensor/rad-testnet-cxr-001-5ChZeabW1syyMvDQtbaeLfYohvi17PxGVyQinNscjLnrYRgM-s12-77dd9e
- torchxrayvision (backbone): https://github.com/mlmed/torchxrayvision
- Dataset Shenzhen y Montgomery (Jaeger et al., 2014): no disponible como enlace en la informacion proporcionada
- Dataset NIH ChestX-ray14 (Wang et al., 2017): no disponible como enlace en la informacion proporcionada
