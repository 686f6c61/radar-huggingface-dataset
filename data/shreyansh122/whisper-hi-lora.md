# Shreyansh122/whisper-hi-lora

## Resumen

`whisper-hi-lora` es un adaptador LoRA publicado por el usuario Shreyansh122 sobre el modelo base `openai/whisper-small`, orientado a transcripcion automatica del habla en hindi (segun sugiere el sufijo `hi` del identificador). El repositorio contiene unicamente los pesos del adaptador en formato PEFT/safetensors, con un tamano total de 0,2 GB, y se distribuye bajo licencia Apache 2.0. El autor lo publica con una model card generada automaticamente por el Trainer de Hugging Face, sin descripcion funcional ni documentacion adicional.

El modelo resuelve un caso de ajuste fino de bajo coste: especializar un reconocedor de voz ya entrenado por OpenAI para un idioma concreto sin reentrenar los pesos completos. Es relevante para desarrolladores que necesitan un ASR en hindi desplegable sobre hardware modesto, ya que `whisper-small` tiene ~244 millones de parametros y el adaptador anade solo una fraccion minima de parametros entrenables.

Las unicas metricas publicadas son la perdida de entrenamiento y de validacion (0,2036 al final del ajuste, tras 2000 pasos y 3,2 epocas). No hay evaluaciones de WER, ni benchmarks estandar, ni informacion sobre el conjunto de datos empleado, lo que limita seriamente la evaluacion objetiva del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-small (transformer encoder-decoder) con adaptadores LoRA (PEFT) |
| Parametros totales | ~244 M en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper-small soporta ventanas de audio de 30 s en el modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el sufijo `hi` sugiere hindi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA sobre `openai/whisper-small`) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `openai/whisper-small`, un transformer encoder-decoder para transcripcion automatica del habla que procesa espectrogramas mel de 80 canales en ventanas de 30 segundos. El ajuste se realizo con LoRA mediante la libreria PEFT 0.21.2 y Transformers 5.20.2, congelando los pesos originales de Whisper y entrenando unicamente las matrices de baja rango insertadas.

Los hiperparametros publicados son: learning rate 0,0005, batch de entrenamiento de 8 con acumulacion de gradiente de 2 (batch efectivo de 16), optimizador AdamW fusionado con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con 100 pasos de warmup, 2000 pasos de entrenamiento en precision mixta nativa y semilla 42. La perdida de validacion evoluciona de 0,3249 en el paso 250 a 0,2036 en los pasos 1750 y 2000, lo que indica convergencia estable con sobreajuste moderado al final. No se indica el dataset de entrenamiento ni si se aplico algun tipo de RLHF o DPO, algo por otra parte poco habitual en modelos ASR.

## Capacidades

- Transcripcion automatica del habla (ASR) en el dominio y el idioma para el que fue ajustado, presumiblemente hindi.
- Reconocimiento de audio en ventanas de hasta 30 segundos, heredado de Whisper-small.
- Generacion de transcripciones con marcas de tiempo a nivel de segmento, si el pipeline de Whisper lo habilita.
- Capacidad multilingue del modelo base (Whisper-small cubre decenas de idiomas), aunque el ajuste probablemente degrada el rendimiento en idiomas distintos del objetivo.
- No se documentan soporte de tool calling, capacidades de agente, razonamiento multi-paso ni capacidades de vision.
- No se documenta un modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y llamadas en hindi: el adaptador puede integrarse en un pipeline de Whisper para transcribir audio de hasta 30 segundos por ventana, lo que lo hace adecuado para reuniones segmentadas y actas automaticas.
- Subtitulado de contenido audiovisual en hindi: generacion de transcripciones con marcas de tiempo para videos, con un coste de computo bajo al tratarse de un modelo pequeno.
- Asistentes de voz para atencion al cliente: el bajo consumo de recursos permite desplegar el adaptador en servidores modestos para reconocimiento de consultas en hindi antes de pasar el texto a un LLM.
- Investigacion de ajuste fino con LoRA: el repositorio sirve como ejemplo reproducible de fine-tuning PEFT sobre Whisper con hiperparametros documentados y curva de perdida, util como linea base en experimentos academicos.
- Prototipos de aplicaciones de transcripcion local: al ser un adaptador ligero (0,2 GB), puede cargarse en estaciones de trabajo con GPU de consumo para pruebas de concepto.
- Pipeline de generacion de datos etiquetados: transcripcion masiva de audio en hindi para construir datasets de texto asociados a locucion, reutilizables en entrenamientos posteriores.

## Benchmarks y rendimiento

El autor unicamente declara la perdida de validacion final de 0,2036 sobre un conjunto de evaluacion no especificado. No se han publicado resultados de benchmarks en la informacion disponible (ni WER, ni MMLU, ni HumanEval, ni GSM8K).

| Metrica | Valor | Conjunto |
|---|---|---|
| Validation loss | 0,2036 | No especificado |
| WER | No disponible | No disponible |
| Benchmarks estandar | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada: el modelo base Whisper-small en precision FP32 ocupa aproximadamente 1 GB; el adaptador LoRA anade decenas de MB. En FP16 la inferencia requiere del orden de 1-2 GB de VRAM, incluyendo buffers de activacion para ventanas de 30 s.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM, como RTX 3060, RTX 4060, RTX 4090, A10G, A100 o H100; no requiere aceleradores de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: Transformers con PEFT para cargar el adaptador, pipeline de ASR de Hugging Face, o conversion a GGUF si se fusiona el adaptador con el modelo base para usar en whisper.cpp/Ollama en escenarios locales.
- Latencia y throughput: no disponibles; no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| whisper-hi-lora (este) | ~244 M base + adaptador LoRA | 30 s por ventana (heredado) | Apache 2.0 | Hugging Face, PEFT |
| openai/whisper-small | ~244 M | 30 s por ventana | Apache 2.0 | Hugging Face, transformers.js |
| openai/whisper-medium | ~769 M | 30 s por ventana | Apache 2.0 | Hugging Face |
| whisper-small-hindi adapters comunitarios (varios) | ~244 M base + LoRA | 30 s por ventana | variable | Hugging Face |

Este adaptador se diferencia de `openai/whisper-small` unicamente por el ajuste LoRA especifico sobre datos en hindi, pero sin metricas publicadas no es posible verificar si mejora al modelo base en WER para ese idioma. Frente a `whisper-medium`, ofrece un coste computacional aproximadamente tres veces menor a cambio de capacidad de reconocimiento inferior. Los adaptadores comunitarios similares requieren comparacion directa en un conjunto de test comun, algo que no esta disponible en este repositorio.

## Limitaciones y advertencias

- La model card es un esqueleto generado automaticamente: no documenta dataset, procedimiento de evaluacion ni uso previsto.
- No hay metricas de WER ni evaluacion en un conjunto de test independiente; no es posible afirmar que el adaptador mejore la transcripcion en hindi frente al modelo base.
- El conjunto de evaluacion no esta identificado, por lo que la perdida de 0,2036 no es interpretable ni comparable.
- Al tratarse de un adaptador LoRA, su uso requiere cargar `openai/whisper-small` y aplicar los pesos PEFT; no es un checkpoint autonomo.
- Sesgos conocidos: no documentados; el modelo base Whisper presenta sesgos de idioma, acento y dominio que el ajuste no mitiga necesariamente.
- Riesgo de alucinacion en transcripciones: Whisper puede generar texto inventado en segmentos de silencio o audio ruidoso, y el ajuste LoRA no elimina este comportamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; el autor no anade restricciones, pero conviene verificar la licencia del dataset no documentado.
- Repositorio con 0 descargas y 0 likes y publicado en diciembre de 2026: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Shreyansh122/whisper-hi-lora
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Repositorio de Whisper de OpenAI: https://github.com/openai/whisper
