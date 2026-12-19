# NeuroPlato/neuroplato-base

## Resumen

NeuroPlato es un modelo fundacional de decodificación y codificación cerebral desarrollado por el grupo de investigación de Dongyang Li, Fan Ye, Liyuan Wang y Xiaoxuan Jia en la Universidad de Tsinghua. Su objetivo es proyectar en un único espacio compartido tanto imágenes como registros de actividad cerebral de distintas modalidades (EEG, MEG, fMRI humanos y multi-unit activity y LFP de macaco), de modo que un mismo conjunto de pesos pueda reconocer qué imagen vio un sujeto, predecir la respuesta cerebral ante una imagen nueva y traducir registros entre modalidades, individuos e incluso especies.

El modelo tiene 91,7 millones de parámetros, se entrenó desde cero sobre 4,4 millones de ensayos humanos y de macaco procedentes de 12 conjuntos de datos, y se publica bajo licencia Apache 2.0. Su relevancia radica en que unifica tareas que tradicionalmente requerían modelos independientes por modalidad y por sujeto, y lo hace mediante tokenizadores sensibles a los sensores, lo que permite incorporar participantes nuevos sin reentrenamiento.

El checkpoint publicado corresponde al modelo base del artículo (arXiv v1) y se distribuye como extractor de características para investigación en neurociencia computacional y decodificación visual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional multimodal con tokenizadores sensibles a sensores; detalles en el paper) |
| Parámetros totales | 91,7 millones |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de procesamiento de señales cerebrales e imágenes, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 1,0 GB) |

## Arquitectura y entrenamiento

NeuroPlato se describe como un modelo fundacional multimodal que procesa registros cerebrales mediante tokenizadores sensibles a los sensores, lo que le permite ingerir señales heterogéneas (EEG, MEG, fMRI, multi-unit activity y LFP) sin un modelo específico por conjunto de datos. El modelo proyecta tanto imágenes como actividad cerebral a un espacio compartido, lo que habilita las tres tareas principales: decodificación (cerebro a imagen), codificación (imagen a cerebro) y conversión (cerebro a cerebro, incluso entre especies como MEG humano a macaco).

El entrenamiento se realizó desde cero sobre un corpus de 4,4 millones de ensayos humanos y de macaco provenientes de 12 conjuntos de datos. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. El checkpoint publicado es el modelo base del artículo (arXiv v1) y corresponde a una de las dos ejecuciones de entrenamiento cuyos resultados se reportan en el paper.

## Capacidades

- Decodificación cerebro a imagen: identifica la imagen vista entre candidatos (hasta 200 imágenes en los benchmarks reportados).
- Codificación imagen a cerebro: predice la respuesta cerebral ante una imagen nueva.
- Conversión cerebro a cerebro: traduce registros entre modalidades, individuos y especies (por ejemplo, MEG humano a multi-unit activity de macaco).
- Procesamiento de cinco señales cerebrales: EEG, MEG y fMRI humanos, y multi-unit activity y LFP de macaco.
- Generalización a individuos no vistos en entrenamiento mediante descripción por sensores (25,9% top-1 en EEG con participantes fuera del entrenamiento).
- Extracción de características en un espacio compartido imagen-cerebro.
- No es un modelo de generación de texto ni de lenguaje natural; no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica.

## Casos de uso

- Investigación en decodificación visual: recuperar qué imagen observó un sujeto a partir de su registro de EEG, MEG o fMRI, usando el modelo como extractor de características y comparando la representación obtenida con la galería de imágenes candidatas.
- Codificación predictiva de respuestas cerebrales: predecir la respuesta de un sujeto ante estímulos visuales nuevos para diseñar experimentos o validar hipótesis sobre representaciones neuronales.
- Traducción entre modalidades: convertir registros de MEG humano a actividad multi-unit de macaco para comparar dinámicas neuronales entre especies sin recolectar nuevos datos.
- Integración de participantes nuevos: incorporar datos de sujetos no incluidos en entrenamiento gracias a la descripción por sensores, útil en estudios con cohortes pequeñas.
- Análisis de neuroimagen multimodal: usar un único modelo para procesar datasets heterogéneos (EEG, MEG, fMRI) y reducir la fragmentación de pipelines de análisis.
- Evaluación de modelos de visión: comparar representaciones de imágenes con actividad cerebral para estudiar alineamiento entre modelos artificiales y biológicos.
- Docencia y demostraciones: el repositorio incluye nueve registros de ejemplo y una demo interactiva que permiten reproducir tareas de decodificación y codificación sin entrenar el modelo.

## Benchmarks y rendimiento

Recuperación de imagen sobre imágenes no vistas, para individuos incluidos en entrenamiento (Fig. 2b del paper):

| Benchmark | Señal | Individuos | Candidatas | Azar | Top-1 |
|---|---|---|---|---|---|
| THINGS-EEG2 | EEG humano | 10 | 200 | 0,5% | 96,3% |
| THINGS-MEG | MEG humano | 4 | 200 | 0,5% | 81,2% |
| THINGS-fMRI | fMRI humano | 3 | 100 | 1,0% | 90,8% |
| TVSD | Multi-unit activity de macaco | 2 | 100 | 1,0% | 99,5% |
| TVSD | LFP de macaco | 2 | 100 | 1,0% | 99,8% |

Resultados adicionales reportados: 34,0% top-1 con un único ensayo de EEG y 25,9% top-1 para participantes de EEG fuera del entrenamiento (azar 0,5%). Los resultados de ratón del paper provienen de modelos ajustados con datos de ratón que no forman parte de este checkpoint. El repositorio contiene una de las dos ejecuciones de entrenamiento, por lo que sus puntuaciones individuales pueden diferir ligeramente de la media reportada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 91,7 millones de parámetros y el repositorio pesa 1,0 GB, por lo que cabe holgadamente en GPUs de consumo; no se proporcionan cifras exactas de VRAM en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (91,7M de parámetros), aunque no se especifican modelos concretos.
- Opciones de despliegue: el modelo se usa mediante la librería `neuroplato` (`pip install "neuroplato[demo] @ git+https://github.com/NeuroPlato/NeuroPlato.git"`, Python 3.10+) y la API `NeuroPlato.from_pretrained()`; también ofrece una interfaz de línea de comandos (`neuroplato decode`, `neuroplato encode`, `neuroplato convert`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. NeuroPlato es un modelo fundacional específico de decodificación y codificación cerebral multimodal, una categoría en la que no se detallan alternativas en la documentación consultada.

## Limitaciones y advertencias

- Los resultados de ratón mencionados en el paper provienen de modelos ajustados con datos de ratón que no están incluidos en este checkpoint.
- El repositorio contiene una de las dos ejecuciones de entrenamiento del paper, por lo que las puntuaciones pueden diferir ligeramente de las medias reportadas.
- Las reconstrucciones de imagen mostradas en la documentación son ilustrativas y no forman parte de este checkpoint.
- El rendimiento cae notablemente en participantes de EEG fuera del entrenamiento (25,9% top-1 frente a 96,3% para individuos incluidos), lo que limita su uso directo en sujetos nuevos sin ajuste.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- No se dispone de información sobre sesgos, riesgo de alucinación en el sentido habitual de modelos generativos, ni sobre restricciones adicionales de licencia más allá de Apache 2.0.
- Para uso en producción en entornos clínicos o de neurotecnología, debe considerarse que se trata de un modelo de investigación (arXiv v1) y que no se documentan validaciones regulatorias ni clínicas.

## Enlaces

- Hugging Face: https://huggingface.co/NeuroPlato/neuroplato-base
- Paper: https://arxiv.org/abs/2612.24909
- Página del proyecto: https://neuroplato.github.io
- Código en GitHub: https://github.com/NeuroPlato/NeuroPlato
- Demo interactiva: https://huggingface.co/spaces/NeuroPlato/NeuroPlato
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
