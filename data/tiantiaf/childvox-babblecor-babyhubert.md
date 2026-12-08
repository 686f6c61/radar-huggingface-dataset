# tiantiaf/childvox-babblecor-babyhubert

## Resumen

ChildVox BabbleCor BabyHuBERT es un clasificador de audio derivado de BabyHuBERT, un modelo auto-supervisado multilingue disenado para segmentar hablantes en grabaciones largas centradas en el nino. Este checkpoint concreto ha sido ajustado por Tiantian Feng y colaboradores para clasificar la madurez de las vocalizaciones infantiles en cinco categorias: Canonical, Non-Canonical, Crying, Laughing y Junk. Forma parte del benchmark ChildVox, aceptado en EMNLP 2026 Main, que evalua modelos de voz, audio y modelos grandes de audio-lenguaje en la caracterizacion del sonido durante la infancia.

El modelo resuelve una tarea muy especifica dentro del procesamiento de habla infantil: distinguir silabas maduras con transicion consonante-vocal (Canonical) de vocalizaciones inmaduras como vocales o consonantes aisladas (Non-Canonical), separando ademas llanto, risa y segmentos que no son vocalizaciones del nino. Es relevante porque automatiza un paso critico en estudios de desarrollo del lenguaje a gran escala, donde el etiquetado manual de corpus como BabbleCor resulta inviable por volumen.

Tecnicamente es un ajuste fino de un backbone HuBERT (familia de modelos auto-supervisados para representaciones de voz) con una cabeza de clasificacion. El repo ocupa 1,9 GB y se distribuye en formato safetensors bajo licencia OpenRAIL, con cinco particiones (folds) de validacion cruzada. La entrada esperada son segmentos de 1 segundo, 16 kHz y canal mono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT (transformer auto-supervisado para voz) con cabeza de clasificacion; backbone BabyHuBERT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; la entrada se recorta a 1 segundo (16.000 muestras a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue (segun metadatos del modelo y el corpus de preentrenamiento de BabyHuBERT) |
| Licencia | OpenRAIL (con restriccion explicita de no uso comercial indicada por el autor) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre BabyHuBERT, un modelo auto-supervisado multilingue para segmentar hablantes en grabaciones largas centradas en el nino (Charlot et al., 2025). Sobre ese backbone se anade una cabeza de clasificacion supervisada que se ajusta con el corpus BabbleCor, un corpus a gran escala de vocalizaciones infantiles descrito en Cychosz et al. (2021). La tarea es de clasificacion de audio en cinco clases cerradas, con validacion cruzada en cinco folds (fold_idx de 1 a 5), lo que permite evaluar la robustez del ajuste con distintas particiones de los datos.

El pipeline de inferencia exige audio de 1 segundo, 16 kHz y mono; el wrapper `BabyHuBERTWrapper` devuelve logits y embeddings cuando se invoca con `return_feature=True`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en una tarea de clasificacion). Tampoco se detalla si el backbone se congela durante el ajuste o se actualiza completo.

## Capacidades

- Clasificacion de audio en cinco categorias de vocalizacion infantil: Canonical, Non-Canonical, Crying, Laughing y Junk.
- Distincion de silabas maduras con transicion consonante-vocal frente a vocalizaciones inmaduras (vocales o consonantes aisladas).
- Deteccion de segmentos que no son vocalizaciones del nino (ruido, habla adulta, audio ininteligible) mediante la clase Junk.
- Extraccion de embeddings intermedios ademas de los logits, util para analisis posteriores o aprendizaje por transferencia.
- Soporte multilingue heredado del backbone BabyHuBERT.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador de audio puro.
- No incluye vision, audio generativo ni modo thinking.

## Casos de uso

- Investigacion en desarrollo del lenguaje: procesar corpus de grabaciones infantiles y obtener automaticamente la proporcion de vocalizaciones canonicas frente a no canonicas, lo que permite medir la madurez vocal a escala de miles de horas sin etiquetado manual.
- Analisis de corpus naturalistas: integrar el clasificador en pipelines que segmentan grabaciones largas (day-long recordings) para filtrar primero vocalizaciones del nino y despues clasificar su madurez.
- Estudios longitudinales: aplicar el modelo fold a fold sobre cohortes distintas para estimar la evolucion de la madurez vocal por edad, aprovechando la validacion cruzada de cinco particiones.
- Filtrado de datos para otros modelos: usar la clase Junk para descartar ruido y habla adulta antes de entrenar modelos de reconocimiento de habla infantil, mejorando la calidad del dataset.
- Deteccion de llanto y risa: las clases Crying y Laughing permiten analisis de prosodia afectiva en interacciones nino-cuidador, por ejemplo para estudiar la respuesta contingente del adulto.
- Extraccion de embeddings para analisis exploratorio: los embeddings devueltos por `return_feature=True` sirven para agrupamiento, visualizacion (t-SNE/UMAP) o como features en modelos posteriores de investigacion.
- Evaluacion comparativa de modelos de audio: al formar parte del benchmark ChildVox, permite contrastar el rendimiento de distintos backbones en la misma tarea de madurez vocal.

## Benchmarks y rendimiento

La model card declara las metricas F1 y accuracy en sus metadatos, pero no se han publicado resultados numericos de benchmarks en la informacion disponible. No se debe asumir ningun valor concreto sin consultar el paper de ChildVox (arXiv:2605.29257).

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El repo ocupa 1,9 GB en safetensors, por lo que en FP32 la inferencia cabe holgadamente en GPUs de consumo; con precision reducida el consumo seria menor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM deberia bastar para inferencia en FP16; A100, H100 o RTX 4090 no son necesarias para esta tarea.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, dado el tamano reducido del checkpoint.
- Opciones de despliegue: el modelo se carga mediante el wrapper propio del repositorio `childvox-release` (PyTorch + `from_pretrained`); no hay confirmacion de soporte nativo en vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles. La entrada fija de 1 segundo de audio sugiere una latencia baja por segmento, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChildVox BabbleCor BabyHuBERT | Clasificacion de madurez vocal infantil (5 clases) | no disponible | 1 s de audio, 16 kHz | OpenRAIL (sin uso comercial) | Hugging Face |
| BabyHuBERT (MarvinLvn/BabyHuBERT) | Segmentacion de hablantes en grabaciones centradas en el nino | no disponible | no disponible | no disponible | Hugging Face |
| Otros clasificadores sobre BabbleCor | Clasificacion de vocalizaciones infantiles | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos numericos comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Uso fuera de alcance explicitamente vetado por el autor: aplicaciones clinicas o diagnosticas (cribado de trastornos del desarrollo o del lenguaje), evaluacion del desarrollo a nivel individual sin revision de un experto, vigilancia y aplicaciones invasivas de la privacidad.
- El autor indica "no commercial use": la licencia OpenRAIL incorpora restricciones de uso, pero la prohibicion comercial explicita debe respetarse en cualquier despliegue en produccion.
- Datos altamente sensibles: las grabaciones de voz infantil exigen consentimiento de las familias, aprobacion de un comite de etica/IRB y cumplimiento de la legislacion aplicable en cada jurisdiccion.
- Entrada restringida a 1 segundo: segmentos mas largos deben recortarse, lo que puede perder contexto prosodico relevante para distinguir clases.
- Riesgo de confusion entre clases: la frontera entre Non-Canonical y Junk puede ser difusa en audio ruidoso o con habla adulta solapada; no se documentan tasas de error por clase.
- Sesgos potenciales: el rendimiento puede variar segun el idioma, la edad del nino y la calidad de la grabacion; no se detallan analisis de sesgo en la informacion disponible.
- No es un modelo generativo: no admite prompts de texto, tool calling ni razonamiento; cualquier uso fuera de la clasificacion de audio es inadecuado.
- Solo hay 24 descargas y 1 like en Hugging Face, lo que indica una validacion comunitaria muy limitada hasta la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiantiaf/childvox-babblecor-babyhubert
- Repositorio GitHub de ChildVox: https://github.com/tiantiaf0627/childvox-release
- Paper ChildVox (EMNLP 2026 Main): https://arxiv.org/abs/2605.29257
- Paper BabyHuBERT: https://arxiv.org/abs/2509.15001
- Modelo base BabyHuBERT: https://huggingface.co/MarvinLvn/BabyHuBERT
- Paper del corpus BabbleCor (Cychosz et al., 2021): https://doi.org/10.1111/desc.13090
- Contacto del autor: tiantiaf@usc.edu
