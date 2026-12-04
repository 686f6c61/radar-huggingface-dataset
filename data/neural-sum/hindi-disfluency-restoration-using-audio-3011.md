# neural-sum/hindi-disfluency-restoration-using-audio-3011

## Resumen

El modelo `neural-sum/hindi-disfluency-restoration-using-audio-3011` es un adaptador LoRA entrenado sobre Maya Transcribe (que a su vez deriva de Qwen3-ASR-0.6B) para la tarea de restauracion de disfluencias en hindi a partir de audio y transcripciones limpias. Lo desarrolla el usuario `neural-sum` en el contexto de la competicion de Kaggle "Automatic Disfluency Restoration", y su proposito es tomar una transcripcion con muletillas, repeticiones y falsos arranques y devolver una version fluida, apoyandose en la senal acustica original para desambiguar.

La relevancia practica esta en el preprocesado de corpus orales: la restauracion automatica de disfluencias es un paso previo habitual en la creacion de datasets de ASR limpios, en subtitulado y en la normalizacion de transcripciones de entrevistas o reuniones. El modelo es pequeno (el backbone Qwen3-ASR-0.6B ronda los 600 millones de parametros), lo que lo hace desplegable en hardware modesto, y se distribuye como adaptador PEFT sobre el modelo base.

Se trata de un artefacto de investigacion muy especifico: repositorio de 1,6 GB, sin descargas ni likes en el momento de la consulta, licencia Apache 2.0 y soporte unicamente para hindi. No hay model card con detalles de entrenamiento, benchmarks ni instrucciones de inferencia mas alla de la configuracion LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Maya Transcribe (derivado de Qwen3-ASR-0.6B, encoder-decoder para ASR) |
| Parametros totales | No disponible (el backbone Qwen3-ASR-0.6B declara 0,6 mil millones; el adaptador LoRA con rank 16 sobre q_proj y v_proj anade una fraccion muy pequena) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion dependeria del modelo base) |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el repositorio incluye `base/` con el modelo original y `adapter/` con el adaptador y el processor |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16, alpha 32 y dropout 0,05 aplicado sobre las proyecciones `q_proj` y `v_proj` del modelo Maya Transcribe, que a su vez es un fine-tuning de Qwen3-ASR-0.6B orientado a transcripcion. La tarea es multimodal en el sentido de que consume simultaneamente audio y texto: la transcripcion cruda con disfluencias y la senal acustica se combinan para producir una transcripcion restaurada. El repositorio separa explicitamente el modelo base (`base/`) del adaptador entrenado (`adapter/`), de modo que la inferencia requiere cargar ambos.

No se han publicado en la informacion disponible datos sobre el volumen de entrenamiento, la composicion del dataset, el numero de tokens o si se aplicaron tecnicas de RLHF/DPO. El unico contexto de entrenamiento documentado es su origen como participante en la competicion de Kaggle "Automatic Disfluency Restoration", lo que sugiere un ajuste supervisado sobre pares (audio + transcripcion disfluente, transcripcion limpia) del corpus de la competicion.

## Capacidades

- Restauracion de disfluencias en hindi: elimina repeticiones, muletillas, falsos arranques y reformulaciones de una transcripcion, usando el audio como referencia.
- Procesamiento multimodal audio + texto: combina la senal acustica con la transcripcion para decidir que fragmentos eliminar o reescribir.
- Transcripcion ASR heredada del backbone Maya Transcribe / Qwen3-ASR-0.6B (capacidad del modelo base, no especifica del adaptador).
- Ajuste eficiente mediante PEFT: el adaptador puede combinarse con el modelo base sin reentrenar los pesos completos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a hindi segun la model card.
- Modo thinking, vision o audio generativo: no disponible.

## Casos de uso

- Limpieza de corpus orales para ASR: el modelo toma transcripciones de entrevistas o grabaciones en hindi con disfluencias y devuelve texto fluido, util para construir datasets de entrenamiento de reconocimiento de voz.
- Subtitulado y transcripcion de medios: en pipelines de subtitulado en hindi, el adaptador normaliza las transcripciones automaticas antes de publicarlas, usando el audio para resolver ambiguedades.
- Actas de reuniones y notas de voz: conversion de grabaciones de reuniones en hindi en actas legibles, eliminando repeticiones y arranques fallidos tipicos del habla espontanea.
- Investigacion en linguistica de corpus: analisis de fenomenos de disfluencia comparando la transcripcion cruda con la restaurada, ya que el modelo expone ambos extremos del proceso.
- Preprocesado para traduccion automatica: las transcripciones limpias en hindi se traducen mejor que las disfluentes, por lo que este paso previo reduce ruido en sistemas de traduccion.
- Prototipado en entornos con hardware limitado: al ser un adaptador sobre un backbone de 0,6 mil millones de parametros, puede ejecutarse en una GPU de consumo para pruebas de concepto.
- Reproduccion de la competicion de Kaggle: sirve como linea base o referencia para participantes que quieran comparar su solucion de restauracion de disfluencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, un backbone de 0,6 mil millones de parametros en precision fp16 ocupa aproximadamente 1,2 GB de pesos, a lo que hay que sumar el adaptador LoRA y el estado de inferencia del encoder de audio.
- GPU recomendadas: no disponible. Por tamano, una RTX 3060 de 12 GB o superior deberia ser suficiente para inferencia en fp16; A100/H100 no son necesarias salvo para procesamiento por lotes a gran escala.
- GPU de consumo: si, previsiblemente cualquier GPU con 8 GB o mas de VRAM, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con `transformers` y `peft`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La cuantizacion a GGUF no esta disponible para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Maya Transcribe / Qwen3-ASR-0.6B) | ~0,6 mil millones (backbone) | No disponible | Restauracion de disfluencias en hindi | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-ASR-0.6B | 0,6 mil millones | No disponible | ASR multilingue | No disponible en la informacion | Hugging Face |
| Maya Transcribe | No disponible | No disponible | ASR (fine-tuning de Qwen3-ASR) | No disponible en la informacion | Hugging Face |
| Whisper large-v3 | 1,55 mil millones | 30 s de audio | ASR multilingue | MIT | OpenAI / Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Especifico de hindi: la model card declara unicamente `hi` como idioma; su uso en otros idiomas no esta validado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, lo que dificulta justificar su adopcion en produccion.
- Artefacto de competicion: fue desarrollado para un reto de Kaggle y no se documentan procesos de evaluacion independientes ni pruebas de robustez.
- Dependencia del modelo base: requiere cargar Maya Transcribe (y este, a su vez, Qwen3-ASR-0.6B); los terminos de licencia del modelo base deben respetarse ademas de la Apache 2.0 del adaptador.
- Riesgo de alucinacion o sobre-restauracion: al reescribir texto, puede eliminar contenido legitimo o introducir palabras no presentes en el audio; no se documentan mitigaciones.
- Sesgos: no disponibles; no se describe la composicion del dataset de entrenamiento, por lo que se desconocen sesgos dialectales, de genero o de registro.
- Sin pipeline declarado en Hugging Face: la integracion automatica con `transformers` puede requerir configuracion manual del processor y del adaptador.
- Sin adopcion verificable: cero descargas y cero likes en el momento de la consulta, sin mantenimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neural-sum/hindi-disfluency-restoration-using-audio-3011
- Modelo base Maya Transcribe: https://huggingface.co/maya-research/maya-transcribe
- Modelo del que deriva el base (Qwen3-ASR-0.6B): https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
