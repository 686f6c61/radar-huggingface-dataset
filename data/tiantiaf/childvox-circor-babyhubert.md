# tiantiaf/childvox-circor-babyhubert

## Resumen

ChildVox Circor BabyHuBERT es un modelo de clasificacion de audio especializado en la deteccion de soplos cardiacos (heart murmurs) en poblacion infantil y juvenil. Lo desarrolla Tiantian Feng y colaboradores en el marco del proyecto ChildVox, un benchmark de habla, audio y modelos de audio-lenguaje centrado en la caracterizacion del sonido durante la infancia, presentado en EMNLP 2026. El modelo se obtiene mediante fine-tuning del encoder auto-supervisado MarvinLvn/BabyHuBERT sobre el dataset CirCor, que contiene grabaciones de fonocardiograma (digiScope) de 1568 sujetos de entre 0 y 21 anos tomadas en las cuatro localizaciones de auscultacion principales.

El problema que aborda es la clasificacion automatica de fonocardiogramas infantiles en tres clases: "Absent" (ausencia de soplo), "Unknown" (incierto) y "Present" (soplo presente). Se trata de una tarea de audio-classification con senales fisiologicas de alta sensibilidad, donde el modelo actua como extractor de representaciones y clasificador sobre segmentos de audio de 10 segundos a 16 kHz mono.

Su relevancia actual reside en que aplica un encoder disenado especificamente para audio centrado en la infancia (BabyHuBERT, entrenado con auto-supervision multilingue para segmentar hablantes en grabaciones longitudinales infantiles) a una tarea clinica de auscultacion pediatrica, un dominio tradicionalmente dominado por modelos de audio para adultos. El repositorio ocupa 1,9 GB y se distribuye con pesos en safetensors bajo licencia OpenRAIL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BabyHuBERT, auto-supervisado) con cabeza de clasificacion; wrapper `BabyHuBERTWrapper` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 segundos de audio (160 000 muestras a 16 kHz), truncado/rellenado a esa longitud |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | multilingual (heredado del encoder base; la tarea es no linguistica: sonidos fisiologicos) |
| Licencia | openrail (OpenRAIL; la model card indica "no commercial use") |
| Formato de pesos | safetensors (libreria transformers, `model_hub_mixin`) |

## Arquitectura y entrenamiento

El modelo parte de MarvinLvn/BabyHuBERT, un encoder transformer entrenado con aprendizaje auto-supervisado multilingue para segmentar hablantes en grabaciones longitudinales centradas en el nino (paper arXiv:2509.15001). Sobre ese encoder se anade una cabeza de clasificacion y se realiza fine-tuning supervisado sobre el dataset CirCor, compuesto por grabaciones de fonocardiograma digiScope recogidas en cuatro puntos de auscultacion de 1568 sujetos de 0 a 21 anos. Las grabaciones originales a 8 kHz se re-muestrean a 16 kHz y los segmentos se limitan a 10 segundos (160 000 muestras) en mono.

El entrenamiento se organiza en cinco folds (el wrapper acepta `fold_idx` de 1 a 5), lo que sugiere una validacion cruzada de 5 particiones sobre el conjunto CirCor. La model card no detalla el numero de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF/DPO (no aplicables en una tarea de clasificacion). La innovacion principal es el uso de un encoder especializado en audio infantil para una tarea fisiologica pediatrica, en lugar de encoders genericos de audio para adultos.

## Capacidades

- Clasificacion de fonocardiogramas en tres clases: "Absent", "Unknown" y "Present".
- Extraccion de embeddings: la llamada `model(data, return_feature=True)` devuelve logits y representaciones latentes, utiles para analisis posterior o clasificadores aguas abajo.
- Procesamiento de audio mono a 16 kHz con ventana fija de 10 segundos.
- Soporte de inferencia en CPU y GPU (seleccion automatica de dispositivo via `torch.cuda.is_available()`).
- Capacidades multilingues heredadas del encoder base, aunque no relevantes para la tarea fisiologica.
- No soporta tool calling, function calling, agentes, vision, audio-lenguaje ni modos de razonamiento extendido: es un clasificador de audio puro.

## Casos de uso

- Investigacion en auscultacion pediatrica: el modelo permite clasificar automaticamente grandes volumenes de fonocardiogramas de CirCor para estudios epidemiologicos sobre prevalencia de soplos en poblacion de 0 a 21 anos, aprovechando los cinco folds para validacion cruzada.
- Herramienta de triaje asistido en entornos de investigacion: integrado en un pipeline que procese grabaciones digiScope de 10 segundos, el modelo puede priorizar segmentos con clase "Present" para revision por parte de cardiologos pediatras, siempre con supervision humana.
- Benchmarking de encoders de audio infantil: sirve como referencia para comparar el rendimiento de encoders auto-supervisados (BabyHuBERT frente a wav2vec2 o HuBERT estandar) en tareas fisiologicas pediatricas.
- Extraccion de features para modelos aguas abajo: los embeddings devueltos por `return_feature=True` pueden alimentar clasificadores ligeros o tecnicas de clustering para analisis no supervisado de sonidos cardiacos.
- Validacion de tecnicas de aumento de datos y re-muestreo: al trabajar con audio de 8 kHz re-muestreado a 16 kHz, el modelo es util para estudiar el impacto del upsampling en la clasificacion de senales fisiologicas.
- Docencia y formacion en procesamiento de audio biomedico: el wrapper y el repositorio childvox-release ofrecen un ejemplo reproducible de fine-tuning de un encoder SSL sobre un dataset clinico pediatrico.

## Benchmarks y rendimiento

La model card declara las metricas `f1` y `accuracy` en los metadatos, pero no publica los valores numericos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision al no conocerse el numero de parametros; el repositorio de 1,9 GB sugiere un modelo de tamanio moderado (orden de cientos de millones de parametros), por lo que la inferencia en FP32 probablemente quepa en GPUs de 8-16 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA; para lotes grandes se recomiendan A100, H100 o RTX 4090; para inferencia unitaria basta una RTX 3060 o superior.
- Cabe en consumer GPU: previsiblemente si, dado el tamanio del repositorio, aunque el dato exacto de parametros no esta disponible.
- Opciones de despliegue: el modelo se carga via `transformers` con el wrapper `BabyHuBERTWrapper` del repositorio childvox-release; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador de audio de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiantiaf/childvox-circor-babyhubert | Clasificacion de soplos cardiacos (3 clases) | no disponible | 10 s de audio a 16 kHz | OpenRAIL (no comercial) | Hugging Face |
| MarvinLvn/BabyHuBERT | Segmentacion de hablantes en audio infantil (SSL) | no disponible | no disponible | no disponible | Hugging Face |
| Encoders de audio genericos (p. ej. wav2vec2/HuBERT base) | Representaciones de audio para multiples tareas | ~95 M (variantes base) | variable | variable (MIT/Apache en muchos casos) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Uso fuera de alcance explicitamente prohibido por el autor: aplicaciones clinicas o diagnosticas (incluido cribado de trastornos del desarrollo o del lenguaje), evaluacion individual del desarrollo sin revision humana experta, vigilancia y aplicaciones invasivas de la privacidad.
- La model card indica "no commercial use", aunque la licencia declarada sea OpenRAIL; conviene verificar las condiciones exactas antes de cualquier uso en produccion.
- Riesgo de alucinacion: al ser un clasificador, el riesgo se traduce en falsos positivos y falsos negativos en la deteccion de soplos, especialmente en la clase "Unknown", que refleja incertidumbre diagnostica.
- Sesgos potenciales: el dataset CirCor procede de una poblacion concreta de 1568 sujetos de 0 a 21 anos; el rendimiento puede degradarse en otras demografias, calidades de grabacion o dispositivos distintos al digiScope.
- Limitacion de contexto: la ventana fija de 10 segundos puede truncar soplos cuya manifestacion se extienda mas alla de ese intervalo o requerir informacion de multiples puntos de auscultacion.
- Sensibilidad de los datos: los sonidos fisiologicos infantiles son datos altamente sensibles; se requiere consentimiento, aprobacion etica/IRB y cumplimiento normativo en la jurisdiccion de uso.
- El modelo no es un dispositivo medico y no sustituye la auscultacion ni el juicio de un profesional sanitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiantiaf/childvox-circor-babyhubert
- Repositorio childvox-release: https://github.com/tiantiaf0627/childvox-release
- Paper ChildVox (EMNLP 2026): https://arxiv.org/abs/2605.29257
- Paper BabyHuBERT: https://arxiv.org/abs/2509.15001
- Modelo base BabyHuBERT: https://huggingface.co/MarvinLvn/BabyHuBERT
- Contacto del autor: tiantiaf@usc.edu
