# shenasa/fastconformer-fa-persian-colloquial

## Resumen

FastConformer FA Persian Colloquial es un modelo de reconocimiento automatico del habla (ASR) para persa coloquial, desarrollado por el autor de Hugging Face `shenasa` como ajuste fino completo de `nvidia/stt_fa_fastconformer_hybrid_large`. Se trata de un modelo de arquitectura FastConformer con cabecera hibrida RNN-T/CTC de 115 millones de parametros, orientado a transcribir habla persa conversacional y locucion de radio, un registro que los corpus al uso (como Common Voice) cubren de forma limitada.

El modelo se publica como acompanante del articulo *Prompt Leakage, Verified Radio Data and Orthography: Adapting Multilingual Speech Models to Colloquial Persian* (Akhavanpour y Mahdi, en preparacion). Su relevancia es doble: por un lado, aporta un punto de partida ligero (0,9 GB de repo) para ASR en persa coloquial; por otro, documenta de forma transparente el efecto del volumen de datos de preentrenamiento frente al ajuste fino, ya que el propio autor reconoce que otros modelos de la misma familia entrenados con mas corpus persa obtienen mejores resultados.

Es un lanzamiento de investigacion, con licencia CC BY 4.0, sin garantias para produccion y con un conjunto de evaluacion de lectura muy reducido (30 enunciados). No dispone de descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabecera hibrida RNN-T/CTC |
| Parametros totales | 115 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persa (fa) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.nemo` (NeMo), fichero `fastconformer_fa_colloquial.nemo` |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/stt_fa_fastconformer_hybrid_large`, un FastConformer con decodificador hibrido RNN-T/CTC de 115 M de parametros. El ajuste fino es completo (no LoRA ni adaptadores) con AdamW, tasa de aprendizaje 1e-4, scheduler coseno y tamano de lote 16. La evaluacion reportada se realiza con el decodificador RNN-T.

Los datos de entrenamiento combinan 130 enunciados leidos en registro coloquial (particion de prompts no vistos, repetidos cinco veces) con habla de radio verificada por consenso procedente del corpus Hamtech (`shenasa/persian-radio-verified-asr`). La revision `main` anade 15,8 horas de radio; la rama `ours-plus-5h` anade 5 horas. El modelo base fue entrenado con Persian Common Voice, por lo que las puntuaciones sobre ese corpus no son una medida limpia de generalizacion. Las etiquetas de radio estan verificadas de forma automatica (6,9 % de WER frente a correccion humana en 300 clips), no por transcripcion humana directa.

## Capacidades

- Transcripcion de voz a texto en persa, con enfasis en registro coloquial y locucion de radio.
- Decodificacion hibrida RNN-T/CTC, con puntuaciones reportadas usando la cabecera RNN-T.
- Normalizacion ortografica evaluada en dos variantes (basica y estandar), segun la metodologia del articulo.
- Procesamiento por ficheros de audio mediante la API `transcribe` de NeMo.
- No se documenta soporte de tool calling, agentes, vision ni audio mas alla de ASR.
- Capacidad multilingue limitada al persa; no se reportan otros idiomas.

## Casos de uso

- Transcripcion de archivos de radio en persa: el modelo se entreno especificamente con 15,8 h de locucion radiofonica verificada, por lo que es adecuado para digitalizar y buscar contenido de emisoras persas con WER en torno al 23-24 % en la particion de radio.
- Subtitulado de entrevistas y conversaciones coloquiales: el ajuste sobre 130 enunciados leidos en registro coloquial permite abordar habla informal, aunque con calidad limitada en conversacion espontanea (no evaluado en ese conjunto).
- Prototipado de asistentes de voz en persa: su tamano de 115 M y repo de 0,9 GB permiten desplegarlo en entornos con recursos modestos para validar pipelines ASR antes de invertir en modelos mayores.
- Investigacion en adaptacion de modelos multilingues: sirve como caso de estudio reproducible del articulo sobre fuga de prompts, datos de radio verificados y ortografia en persa coloquial.
- Generacion de transcripciones para anotacion asistida: las salidas pueden usarse como preanotacion en herramientas de etiquetado humano, con revision posterior dado el WER reportado.
- Benchmarking interno de ASR en persa: util como linea base ligera para comparar frente a los modelos Shenava de la misma familia, que segun el autor obtienen mejores resultados.

## Benchmarks y rendimiento

WER en porcentaje (normalizacion basica / estandar), segun la model card:

| Revision | Lectura | Radio | Common Voice |
|---|---|---|---|
| main (propia + 15,8 h) | 17,6 / 17,5 | 24,1 / 23,2 | 23,8* |
| ours-plus-5h | 21,6 / 21,5 | 28,3 / 27,0 | 22,2* |

El asterisco indica que Common Voice forma parte del entrenamiento del modelo base y, por tanto, la puntuacion no es limpia. El conjunto de lectura consta de 30 enunciados de hablantes y prompts no vistos; el de radio, 300 clips; el espontaneo (40 grabaciones telefonicas, 46 minutos) no fue evaluado. No se publican resultados de MMLU, HumanEval ni GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 115 M de parametros el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; una RTX 3060 o superior es suficiente para inferencia por lotes.
- Cabe en GPU de consumo: si, practicamente en cualquier modelo con al menos 4-6 GB de VRAM.
- Opciones de despliegue: NeMo (`nemo.collections.asr`), con `restore_from` sobre el fichero `.nemo`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shenasa/fastconformer-fa-persian-colloquial | 115 M | no aplica | 17,6 / 24,1 (lectura / radio) | CC BY 4.0 | Hugging Face |
| nvidia/stt_fa_fastconformer_hybrid_large | 115 M | no aplica | no disponible | no disponible | Hugging Face (modelo base) |
| Modelos Shenava de la misma familia | no disponible | no aplica | mejores que este segun el autor | no disponible | no disponible |

El autor senala que los modelos Shenava, ajustados desde la misma familia sobre un corpus persa grande, obtienen resultados notablemente mejores, lo que sugiere que el volumen de preentrenamiento pesa mas que este ajuste fino. No se dispone de cifras concretas de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con aproximadamente 16 h de radio mas 130 enunciados leidos; en conversacion espontanea queda por detras de modelos con corpus persas mucho mayores y no fue evaluado en ese conjunto.
- El conjunto de test de lectura es muy pequeno (30 enunciados), por lo que los intervalos de confianza son amplios.
- Las etiquetas de radio son verificadas por maquina (6,9 % de WER frente a correccion humana en 300 clips), no transcripciones humanas.
- Las puntuaciones de Common Voice estan contaminadas porque ese corpus forma parte del entrenamiento del modelo base.
- Lanzamiento de investigacion sin garantias para produccion; requiere validacion propia antes de uso real.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base NVIDIA y del corpus Hamtech.
- Riesgo de alucinacion y errores de ortografia en registros no representados en el entrenamiento; no se documentan sesgos especificos.
- Solo soporta persa; no hay capacidades multilingues ni de otro tipo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shenasa/fastconformer-fa-persian-colloquial
- Modelo base: https://huggingface.co/nvidia/stt_fa_fastconformer_hybrid_large
- Dataset de radio verificado: https://huggingface.co/datasets/shenasa/persian-radio-verified-asr
