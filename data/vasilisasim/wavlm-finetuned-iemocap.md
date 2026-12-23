# VasilisAsim/wavlm-finetuned-IEMOCAP

## Resumen

wavlm-finetuned-IEMOCAP es un modelo de clasificacion de audio obtenido mediante fine-tuning de microsoft/wavlm-base-plus, el checkpoint base de la familia WavLM de Microsoft Research orientado a tareas de habla. El autor, VasilisAsim, lo publica en Hugging Face con el pipeline audio-classification y, por el nombre del repositorio, el ajuste se ha realizado sobre el corpus IEMOCAP, un conjunto de referencia para reconocimiento de emociones en habla.

El modelo cuenta con aproximadamente 94,6 millones de parametros y un tamano de repositorio de 1,5 GB en formato safetensors. La model card es auto-generada por el Trainer de Hugging Face y apenas aporta documentacion: no especifica el dataset exacto, el numero de clases ni la licencia. El unico resultado declarado es una accuracy de 0,4972 y una loss de validacion de 1,4042 tras cinco epocas de entrenamiento.

Su relevancia es limitada y de caracter experimental: se trata de un fine-tuning pequeno (batch total de 16, 2010 pasos) publicado sin documentacion ni benchmarks comparativos, util como punto de partida para quien quiera reproducir o extender un clasificador de emociones sobre WavLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM (transformer para habla, encoder tipo HuBERT con modelado de enmascaramiento y prediccion de habla denoised) |
| Parametros totales | 94.579.828 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; WavLM-base-plus procesa ventanas de audio de hasta ~10-30 s segun configuracion, no especificado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | microsoft/wavlm-base-plus |
| Pipeline | audio-classification |
| Libreria | transformers |
| Tamano del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

El modelo parte de microsoft/wavlm-base-plus, un encoder transformer preentrenado por Microsoft Research sobre audio de habla con objetivos de modelado enmascarado y prediccion de habla denoised. WavLM-base-plus tiene 12 capas y unos 94,6 millones de parametros; procesa la senal de audio en bruto mediante un extractor de caracteristicas convolucional y devuelve representaciones contextuales por frame, que en esta tarea se agregan para la clasificacion.

El fine-tuning se realizo con el Trainer de Hugging Face usando los siguientes hiperparametros: learning rate 3e-5, train batch size 4 con 4 pasos de acumulacion (batch total 16), eval batch size 8, seed 42, optimizador AdamW fused con betas (0,9, 0,999) y epsilon 1e-8, scheduler lineal con warmup del 10 %, 5 epocas y precision mixta nativa (AMP). El entrenamiento completo consta de 2010 pasos. No se documenta el dataset de entrenamiento ni si hubo tecnicas adicionales como data augmentation o balanceo de clases.

La evolucion del entrenamiento muestra una mejora monotona: la loss de validacion baja de 1,7019 (epoca 1) a 1,4042 (epoca 5) y la accuracy sube de 0,3292 a 0,4972. La loss de entrenamiento parte de 6,8687 y termina en 5,2812, valores altos que sugieren que la cabeza de clasificacion no ha convergido plenamente en cinco epocas.

## Capacidades

- Clasificacion de audio a nivel de clip: asigna una etiqueta a cada segmento de audio de entrada, presumiblemente una emocion (el nombre del repositorio apunta a IEMOCAP, aunque el numero y la lista de clases no estan documentados).
- Extraccion de representaciones de habla: al derivar de WavLM-base-plus, puede usarse como encoder de caracteristicas para otras tareas de audio si se le anade una cabeza nueva.
- Procesamiento de audio en bruto: no requiere transcripcion previa ni features manuales; el extractor convolucional de WavLM consume la forma de onda.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo thinking.
- Capacidades multilingues: no disponibles; la model card no indica idiomas de entrenamiento.

## Casos de uso

- Prototipado de reconocimiento de emociones en habla: el modelo puede clasificar segmentos de audio en una de las categorias de emocion aprendidas, sirviendo como linea base rapida para experimentos academicos sobre IEMOCAP o corpus similares.
- Investigacion comparativa de fine-tuning: al estar publicado con hiperparametros y curva de entrenamiento completos, es util como referencia reproducible para comparar estrategias de ajuste sobre WavLM.
- Extraccion de embeddings para analisis: las representaciones del encoder pueden alimentar clasificadores propios (SVM, regresion logistica) en tareas de paralinguistica como deteccion de estres o fatiga.
- Analisis de interacciones en call centers: con una accuracy cercana al 50 % solo es adecuado para estudios exploratorios o etiquetado asistido, no para decisiones automatizadas.
- Docencia y demos de Hugging Face: el modelo es pequeno (94,6 M de parametros) y puede cargarse con transformers en una GPU consumer para ilustrar el pipeline audio-classification.
- Base para fine-tuning adicional: un equipo con un corpus propio de emociones puede partir de estos pesos en lugar de wavlm-base-plus si su dominio se parece a IEMOCAP.
- Analisis de UX en pruebas de usuario: clasificacion aproximada de reacciones emocionales en grabaciones de entrevistas, siempre con revision humana posterior.

## Benchmarks y rendimiento

La model card declara un unico resultado de evaluacion, sin comparativa con otros modelos ni desglose por clase:

| Metrica | Valor |
|---|---|
| Accuracy (evaluacion) | 0,4972 |
| Loss de evaluacion | 1,4042 |
| Loss de entrenamiento (epoca 5) | 5,2812 |

Evolucion por epoca declarada por el autor:

| Epoca | Training loss | Validation loss | Accuracy |
|---|---|---|---|
| 1 | 6,8687 | 1,7019 | 0,3292 |
| 2 | 6,5214 | 1,6125 | 0,3671 |
| 3 | 5,9374 | 1,5022 | 0,4493 |
| 4 | 5,4183 | 1,4527 | 0,4798 |
| 5 | 5,2812 | 1,4042 | 0,4972 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque no aplican a un modelo de clasificacion de audio. El model-index del repositorio contiene una entrada con lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB de pesos (94,6 M de parametros), mas activaciones; en la practica cabe con holgura en cualquier GPU con 2 GB o mas.
- GPU recomendadas: no requiere hardware de datacenter; cualquier RTX 3060, RTX 4090, A100 o incluso CPU es suficiente para inferencia.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU para audio de pocos segundos.
- Opciones de despliegue: transformers (pipeline audio-classification), endpoints de Hugging Face (el tag endpoints_compatible esta presente); no se documenta soporte GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; no hay datos publicados. Con 94,6 M de parametros se espera inferencia en decenas de milisegundos por clip en GPU, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Accuracy declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VasilisAsim/wavlm-finetuned-IEMOCAP | 94,6 M | Clasificacion de emociones en habla | 0,4972 | no disponible | Hugging Face, 18 descargas |
| microsoft/wavlm-base-plus | 94,6 M | Encoder de habla (preentrenamiento) | no aplica | MIT (licencia del modelo base en Hugging Face) | Hugging Face, ampliamente usado |
| Modelos fine-tuned sobre IEMOCAP con wav2vec2 o HuBERT | ~95 M | Clasificacion de emociones | no disponible en esta ficha | varian | Hugging Face |

La comparativa se limita al modelo base y a alternativas genericas porque no se dispone de datos verificados de otros fine-tunings concretos en la informacion proporcionada. Frente a wavlm-base-plus, este modelo anade una cabeza de clasificacion entrenada, pero pierde la versatilidad del encoder original y no documenta su licencia.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card es auto-generada y deja como "More information needed" la descripcion, los usos previstos y los datos de entrenamiento, incluido el numero de clases.
- Accuracy del 49,72 %: es baja para produccion; en un problema de 4 clases es solo ligeramente superior al azar (25 %) y muy lejos de los resultados tipicos de la literatura en IEMOCAP (que suelen superar el 60-70 % con modelos mejor ajustados).
- Loss de entrenamiento alta (5,28) frente a la de validacion (1,40): sugiere posible sobreajuste o una cabeza de clasificacion mal calibrada; conviene revisar antes de reutilizar los pesos.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor; ademas, la licencia del modelo base (MIT para wavlm-base-plus) no cubre automaticamente los pesos derivados si el autor impone otras condiciones.
- Sesgos desconocidos: el dataset IEMOCAP esta formado por actores en un entorno controlado, por lo que el modelo probablemente generaliza mal a habla espontanea, ruido real o idiomas distintos del ingles.
- Riesgo de alucinacion de etiquetas: al ser un clasificador, siempre asigna una de las clases disponibles aunque el audio no exprese emocion clara; no hay umbral de confianza documentado.
- Sin datos de cuantizacion ni de despliegue optimizado: no hay pesos GGUF ni recetas de cuantizacion publicadas.
- El nombre del repositorio sugiere IEMOCAP, pero no se confirma en la model card; el dataset real de entrenamiento es "unknown dataset" segun el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VasilisAsim/wavlm-finetuned-IEMOCAP
- Modelo base: https://huggingface.co/microsoft/wavlm-base-plus
- Paper de WavLM: https://arxiv.org/abs/2110.13900
- Repositorio oficial de WavLM (Microsoft): https://github.com/microsoft/unilm/tree/master/wavlm
- Dataset IEMOCAP (referencia): https://sail.usc.edu/iemocap/
