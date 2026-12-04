# Yaajneshini/dlp-nppe2-whisper-verbatim

## Resumen

Whisper verbatimizer for Hindi es un ajuste fino de `openai/whisper-large-v3-turbo` desarrollado por el usuario Yaajneshini para la competicion DLP26T3 NPPE-2 (IIT Madras, Deep Learning Practice). El modelo no transcribe audio de forma convencional: recibe un clip de audio en hindi junto con su transcripcion limpia (sin muletillas) y devuelve la transcripcion verbatim, es decir, con las disfluencias como अं, हम्म o उम्म reinsertadas en las posiciones correctas.

La tarea aborda un problema poco habitual en ASR: la restauracion de disfluencias eliminadas durante un proceso previo de limpieza del corpus. El modelo congela el encoder de Whisper y ajusta unicamente el decoder, tratando la transcripcion limpia como prompt de generacion. Cuenta con 808,8 millones de parametros y un repositorio de 1,6 GB en formato safetensors.

Es relevante como ejemplo de adaptacion de un modelo ASR grande a una tarea de reescritura condicionada por texto, y por su enfoque de post-procesado determinista que garantiza la conservacion integra de las palabras del input limpio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), solo decoder ajustado |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (max_tokens de generacion: 448) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con atencion estandar. En este ajuste el encoder queda congelado y solo se entrena el decoder, de modo que el modelo aprende a mapear la representacion acustica mas el prompt de texto limpio hacia la secuencia verbatim. La generacion se configura con `num_beams=1`, `max_tokens=448` y decodificacion condicionada por `prompt_ids`.

El entrenamiento se realizo sobre las 900 clips de audio del conjunto de entrenamiento de la competicion (aproximadamente 2,4 horas de hindi), sin datos externos. Hiperparametros principales: learning rate 2e-05, 3 epocas, batch size 8 con acumulacion de gradiente 2, semilla 42, `k_inputs=4`, `copy_fraction=0.15` y `empty_upsample=1`. No se documenta el uso de RLHF ni DPO. La innovacion tecnica destacable es el modulo `disfluency_utils.py`, un post-procesado que conserva todas las palabras del input limpio y solo acepta inserciones completas de un unico tipo de muletilla por clip, ademas de reparar palabras danadas durante la limpieza del corpus.

## Capacidades

- Restauracion de disfluencias en hindi: inserta muletillas (अं, हम्म, उम्म) en transcripciones limpias a partir del audio correspondiente.
- Transcripcion condicionada por prompt de texto: usa la transcripcion limpia como `prompt_ids` para guiar la generacion.
- Conservacion integra del input: el post-procesado garantiza que ninguna palabra limpia se pierda en la salida.
- Reparacion de palabras danadas por el proceso de limpieza del corpus de la competicion.
- Manejo de filas vacias: modo `non_empty_rows_only` con umbral de confianza 0,7.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio mas alla del pipeline ASR.
- Multilingue: no, unicamente hindi.

## Casos de uso

- Restauracion de corpus ASR limpios: dado un dataset de transcripciones a las que se han eliminado muletillas, el modelo reconstruye la version verbatim usando el audio original como ancla acustica, util para recuperar fidelidad en corpus de investigacion linguisticas.
- Investigacion en disfluencias del hindi: permite estudiar la distribucion y posicion de muletillas en habla espontanea sin anotacion manual, partiendo de transcripciones limpias existentes.
- Evaluacion de pipelines de limpieza de texto: el modelo sirve como referencia para medir cuanto se pierde al limpiar un corpus, comparando la salida verbatim con el texto original.
- Generacion de datos de entrenamiento para ASR verbatim: las salidas del modelo, filtradas por el post-procesado, pueden alimentar el entrenamiento de sistemas ASR que preserven disfluencias.
- Reproduccion de la competicion DLP26T3 NPPE-2: el repositorio incluye `inference_config.json` y el notebook de inferencia, lo que permite replicar exactamente la metrica de la competicion.
- Prototipado de post-procesado determinista: el modulo `disfluency_utils.py` es reutilizable como plantilla para tareas donde se exige conservar integramente el input y aceptar solo ediciones controladas.
- Analisis de habla espontanea en hindi: integrable en pipelines de `transformers` con `WhisperProcessor` para procesar clips junto a sus transcripciones limpias en entornos de investigacion.

## Benchmarks y rendimiento

Resultados sobre el fold de validacion cruzada de 5 particiones agrupado por audio, usando la metrica de la competicion (mean row WER, menor es mejor):

| Pipeline | Mean row WER |
|---|---|
| Copiar el input y reparar (sin modelo) | 0.2101 |
| Salida del modelo sin post-procesado | 0.2855 |
| Este modelo + post-procesado | 0.2101 |

Metricas complementarias:

| Metrica | Valor |
|---|---|
| Corpus WER (suelo) | 0.0732 |
| Corpus WER (este modelo) | 0.0685 |
| WER de filas con input vacio | 0.9259 |
| WER de filas cortas (1-5 palabras) | 0.3737 |
| Precision de insercion de muletillas | 0.5 |
| Recall de insercion de muletillas | 0.1167 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6-2 GB de pesos mas overhead de activaciones y cache del decoder; en la practica cabe en GPUs consumer de 6-8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); para lotes grandes, A100 o H100.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: `transformers` (referencia oficial del repositorio), vLLM con soporte Whisper, TGI; llama.cpp y Ollama no estan documentados para este modelo.
- Latencia y throughput: no disponibles. La generacion usa `num_beams=1`, lo que reduce el coste frente a busqueda por haces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yaajneshini/dlp-nppe2-whisper-verbatim | 808,9 M | no disponible | Restauracion de disfluencias en hindi | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | 30 s de audio | ASR multilingue | MIT | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | 30 s de audio | ASR multilingue | MIT | Hugging Face |

La comparativa se limita al modelo base y a su variante grande, ya que no se dispone de informacion sobre otros ajustes verbatim para hindi. Frente al modelo base, este ajuste anade la tarea de reescritura condicionada por prompt, pero pierde la capacidad de transcripcion multilingue general.

## Limitaciones y advertencias

- Entrenado solo con el conjunto de la competicion (unas 2,4 horas de hindi); no evaluado en otro tipo de habla.
- El recall de insercion de muletillas es bajo (0,1167) y la precision es 0,5, por lo que muchas disfluencias no se recuperan y las que se insertan aciertan la mitad de las veces.
- El WER de filas con input vacio es muy alto (0,9259), lo que indica mal comportamiento cuando no hay transcripcion limpia de partida.
- El WER de filas cortas (1-5 palabras) es 0,3737, notablemente peor que el global.
- La salida sin post-procesado empeora el baseline de copia (0,2855 frente a 0,2101); el post-procesado es imprescindible para igualar el baseline, no para superarlo en la metrica principal.
- Depende de la lista de muletillas del fichero `unique_disfluencies.csv` de la competicion, que no se incluye en el repositorio.
- Solo soporta hindi; no es un modelo ASR general ni multilingue.
- Licencia MIT permite uso comercial, pero el autor declara que el modelo esta pensado para la competicion y no ha sido evaluado fuera de ella.
- Riesgo de alucinacion en la generacion del decoder no cuantificado en la model card; el post-procesado mitiga parcialmente las ediciones no deseadas.
- No se almacenan audio, transcripciones ni datos derivados de la competicion en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yaajneshini/dlp-nppe2-whisper-verbatim
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio de Whisper en GitHub: https://github.com/openai/whisper
- Documentacion de Whisper en transformers: https://huggingface.co/docs/transformers/model_doc/whisper
