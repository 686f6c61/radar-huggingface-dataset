# Turiya33333/whisper-small-bengali-clean-3e6

## Resumen

whisper-small-bengali-clean-3e6 es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-small, publicado por el usuario Turiya33333 en Hugging Face. El modelo parte de la arquitectura encoder-decoder transformer de Whisper, con 241.734.912 parametros, y se ha entrenado para transcripcion de audio, presumiblemente en bengali segun indica el nombre del repositorio, aunque la model card no documenta explicitamente el idioma ni la composicion del dataset de entrenamiento.

El modelo resuelve la tarea de speech-to-text (ASR) mediante el pipeline automatic-speech-recognition de la libreria transformers. Su relevancia es limitada en el momento actual: cuenta con cero descargas y cero likes, la model card esta generada automaticamente por el Trainer y contiene multiples secciones marcadas como "More information needed", y los resultados declarados muestran un rendimiento muy deficiente (WER de 67,51 % y CER de 23,57 % sobre el conjunto de evaluacion).

Se trata, por tanto, de un experimento de ajuste fino con learning rate muy bajo (3e-6) y 10 epocas, cuyo valor practico en produccion es cuestionable dado el elevado error de transcripcion reportado por el propio autor. La licencia Apache 2.0 heredada facilita su reutilizacion, pero la falta de documentacion sobre datos, idioma y procedimiento limita seriamente su reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper-small procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el nombre del repositorio sugiere bengali) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI en su variante small: un transformer encoder-decoder con 241,7 millones de parametros que procesa espectrogramas Mel de audio en ventanas de 30 segundos y genera tokens de transcripcion. El ajuste fino se realizo con el Trainer de transformers (version 5.20.2) sobre PyTorch 2.11.0+cu130, con precision mixta nativa AMP.

Los hiperparametros declarados son: learning rate de 3e-6, batch de entrenamiento efectivo de 64 (32 x 2 pasos de acumulacion de gradientes), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal con 100 pasos de warmup, semilla 42 y 10 epocas completas (790 pasos totales). El dataset de entrenamiento no se especifica en la model card ("on the None dataset"), lo que impide conocer el volumen de horas de audio, la composicion del corpus ni si hubo limpieza o aumentacion de datos. No se documenta el uso de RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante el pipeline automatic-speech-recognition.
- Procesamiento de audio en ventanas de 30 segundos, caracteristico de la familia Whisper.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el nombre del modelo sugiere orientacion al bengali, pero no esta confirmado en la model card.
- No se documentan modos especiales (thinking mode, vision, audio adicional) mas alla del audio de entrada propio de ASR.

## Casos de uso

- Transcripcion experimental de audio en bengali: el modelo podria emplearse para explorar la transcripcion de grabaciones en dicho idioma, aunque el WER declarado del 67,51 % hace inviable su uso sin una revision humana exhaustiva.
- Base para un nuevo ajuste fino: dado que parte de openai/whisper-small, puede servir como punto de partida para experimentos posteriores con learning rates mas altos o datasets mejor documentados.
- Investigacion academica sobre fine-tuning de Whisper: util como caso de estudio de un ajuste con hiperparametros conservadores y su efecto en el WER.
- Generacion de subtitulos con post-edicion: en escenarios donde se tolere un alto indice de error y se disponga de un corrector posterior, podria generar borradores de subtitulos.
- Evaluacion comparativa de modelos ASR en bengali: sirve como referencia de linea base (aunque deficiente) frente a otros ajustes de Whisper.
- Pruebas de integracion del pipeline ASR de transformers: por su compatibilidad con endpoints y el formato safetensors, puede usarse para validar infraestructura de despliegue de modelos de audio.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en la model card (conjunto de evaluacion no especificado):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,2637 |
| WER | 67,5108 % |
| CER | 23,5661 % |

Evolucion del entrenamiento (extracto):

| Epoca | Paso | Validation loss | WER | CER |
|---|---|---|---|---|
| 1,2675 | 100 | 0,9582 | 97,0970 | 54,7394 |
| 3,8025 | 300 | 0,4364 | 75,0463 | 28,3457 |
| 6,3312 | 500 | 0,2751 | 70,0432 | 25,2667 |
| 10,0 | 790 | 0,2637 | 67,5108 | 23,5661 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El model-index oficial no contiene resultados.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1 GB (241,7 M de parametros); en FP16, alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior cubre holgadamente la inferencia. Para entrenamiento, una RTX 3090 o A100 acelera el proceso.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), endpoints de Hugging Face; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de texto, no a Whisper).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-bengali-clean-3e6 | 241,7 M | ventanas de 30 s | 67,51 % (eval. propio) | apache-2.0 | Hugging Face |
| openai/whisper-small | 241,7 M | ventanas de 30 s | no disponible en esta ficha | apache-2.0 | Hugging Face |
| openai/whisper-medium | 769 M | ventanas de 30 s | no disponible en esta ficha | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables en la informacion proporcionada para establecer una comparacion cuantitativa fiable con alternativas especificas de bengali.

## Limitaciones y advertencias

- Rendimiento deficiente: un WER del 67,51 % implica que mas de dos tercios de las palabras se transcriben incorrectamente en el conjunto de evaluacion; no es apto para produccion sin revision humana.
- Dataset de entrenamiento no documentado: la model card indica "on the None dataset", por lo que se desconoce la composicion, el idioma exacto y la calidad de los datos.
- Idioma no confirmado oficialmente: el nombre sugiere bengali, pero la model card no lo declara; el tag de idiomas esta vacio.
- Model card incompleta: multiples secciones marcadas como "More information needed"; el model-index no contiene resultados.
- Riesgo de alucinacion en transcripcion: como todos los modelos Whisper, puede generar texto no presente en el audio, especialmente con ruido o audio fuera de dominio.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no es posible evaluar sesgos de acento, genero o dialecto.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias sobre el rendimiento.
- Cero adopcion: sin descargas ni likes, no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Turiya33333/whisper-small-bengali-clean-3e6
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper en OpenAI: https://github.com/openai/whisper
