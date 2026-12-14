# Nisiy/Qwen3-asr

## Resumen

Nisiy/Qwen3-asr es un adaptador LoRA para reconocimiento automatico del habla (ASR) en lengua jemer (khmer). Lo desarrolla el usuario Nisiy y se construye sobre el modelo base seanghay/Qwen3-ASR-0.6B-Khmer, un modelo de 0,6 mil millones de parametros de la familia Qwen3 orientado a transcripcion de audio. El adaptador no es un modelo autonomo: requiere cargar el modelo base y aplicar los pesos LoRA para poder inferir.

El problema que resuelve es la transcripcion de audio en jemer, un idioma con recursos limitados en el ecosistema ASR. Mediante ajuste fino con PEFT/LoRA (rango 16, alpha 32, modulos de atencion q_proj, k_proj, v_proj, o_proj y out_proj) se adapta el modelo base al dominio del jemer sin reentrenar todos los parametros, lo que reduce coste de entrenamiento y tamano del artefacto (unos 26,7 MB de pesos de adaptador).

Es relevante ahora porque la mayoria de sistemas ASR comerciales cubren idiomas de altos recursos y el jemer queda fuera o con calidad pobre. Este adaptador ofrece un punto de partida abierto y ligero para integrar transcripcion en jemer en aplicaciones de voz, accesibilidad o procesamiento de audio. La informacion publicada es escasa: no hay datos de entrenamiento, evaluacion ni licencia explicitos, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base Qwen3-ASR-0.6B-Khmer (transformer orientado a ASR) |
| Parametros totales | Modelo base de 0,6B; adaptador LoRA de ~26,7 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Jemer (khmer) |
| Licencia | No disponible (la model card remite a la licencia del modelo base y a los terminos del dataset) |
| Formato de pesos | safetensors (adapter_model.safetensors, pesos PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen3-ASR-0.6B-Khmer. La arquitectura subyacente es la del modelo base Qwen3-ASR, un transformer de 0,6B de parametros especializado en convertir audio en texto. El adaptador introduce matrices de bajo rango en las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) y en out_proj, con rango 16 y alpha 32, manteniendo congelados los pesos originales.

El entrenamiento se realizo con PEFT sobre el framework de Hugging Face Transformers y la libreria Qwen3-ASR. No se han publicado detalles sobre el dataset (tamano, composicion, origen), el numero de tokens, ni sobre el uso de RLHF o DPO. Tampoco se especifican hiperparametros mas alla de LoRA, ni el hardware de entrenamiento. La unica innovacion documentada es el propio uso de LoRA para adaptar un modelo ASR multilingue al jemer con un artefacto de muy bajo peso.

## Capacidades

- Transcripcion de audio en jemer a texto escrito en jemer (speech-to-text).
- Procesamiento de audio de entrada para generar transcripciones.
- Integracion con la libreria Qwen3-ASR y PEFT para carga del adaptador.
- Uso como componente en pipelines de procesamiento de audio.
- Capacidad multilingue limitada: el adaptador esta especializado en jemer; no se documenta soporte de otros idiomas.
- No soporta tool calling, function calling ni razonamiento multi-paso de agentes (no es un modelo de lenguaje general).
- No incluye vision, audio generativo ni modo thinking documentado.

## Casos de uso

- Transcripcion de reuniones en jemer: el modelo convierte grabaciones de audio en actas de texto que luego se revisan manualmente, aprovechando su especializacion en el idioma.
- Subtitulado de video en jemer: se puede integrar en un pipeline que extrae el audio y genera subtitulos para plataformas educativas o divulgativas.
- Accesibilidad para personas con discapacidad auditiva: transcripcion en tiempo casi real de contenido hablado en jemer para generar texto de apoyo.
- Procesamiento de archivos de audio historicos o de archivo: transcripcion por lotes de grabaciones en jemer para su indexacion y busqueda.
- Asistentes de voz en jemer: como modulo de reconocimiento de voz dentro de un asistente que, tras la transcripcion, derive la consulta a otro componente de lenguaje.
- Investigacion linguistica: generacion de corpus transcritos en jemer para estudios de fonetica, lexico o analisis del habla.
- Digitalizacion de contenidos educativos: conversion de lecciones habladas en jemer a texto para materiales de estudio y plataformas de e-learning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados formales de evaluacion y que las metricas recomendadas serian Word Error Rate (WER) y Character Error Rate (CER), sin valores reportados.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 0,6B mas un adaptador de ~26,7 MB, la inferencia en precision completa requiere aproximadamente 2-3 GB de VRAM; en cuantizacion de 8 bits o 4 bits puede reducirse a 1-2 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) deberia ser suficiente; para produccion, A100 o H100 no son necesarias por el reducido tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer con 4 GB o mas de VRAM.
- Opciones de despliegue: Transformers con PEFT y la libreria Qwen3-ASR; el adaptador debe combinarse con el modelo base. No se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI para este adaptador especifico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nisiy/Qwen3-asr | 0,6B (base) + LoRA | No disponible | No disponible | Hugging Face (adaptador PEFT) |
| seanghay/Qwen3-ASR-0.6B-Khmer | 0,6B | No disponible | No disponible | Hugging Face (modelo base) |
| Whisper (OpenAI) | 0,039B a 1,55B segun variante | 30 s de audio por ventana | MIT (variantes abiertas) | Hugging Face, OpenAI |
| Alternativas ASR para jemer | No disponible | No disponible | No disponible | No disponible |

La comparacion con Whisper es orientativa: Whisper es un modelo ASR multilingue generico, mientras que este adaptador esta especializado en jemer sobre una base Qwen3-ASR. No hay datos de rendimiento comparables publicados.

## Limitaciones y advertencias

- La precision de transcripcion puede degradarse con ruido de fondo, baja calidad de grabacion, acentos y estilos de habla diversos, velocidad del habla y vocabulario poco comun o terminos tecnicos.
- El modelo no debe considerarse perfectamente preciso; se recomienda revision humana antes de usar las transcripciones en documentos o aplicaciones importantes.
- No esta disenado para identificacion o verificacion de hablantes, traduccion a otros idiomas, ni toma de decisiones medicas o legales sin verificacion humana.
- No se debe confiar en la salida sin supervision en situaciones sensibles.
- La licencia no esta explicitamente indicada; el uso comercial queda sujeto a la licencia del modelo base y a los terminos del dataset, que no se detallan.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluacion, lo que limita la evaluacion de riesgos en produccion.
- Es un adaptador, no un modelo autonomo: requiere el modelo base y librerias compatibles; la version de Qwen3-ASR y PEFT debe coincidir.
- El soporte de idiomas se limita al jemer segun la documentacion; no se garantiza un rendimiento multilingue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nisiy/Qwen3-asr
- Modelo base: https://huggingface.co/seanghay/Qwen3-ASR-0.6B-Khmer
- Demo (Space): https://huggingface.co/spaces/Nisiy/nisiy-khmer-asr-api
