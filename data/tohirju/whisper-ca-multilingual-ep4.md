# Tohirju/whisper-ca-multilingual-ep4

## Resumen

Tohirju/whisper-ca-multilingual-ep4 es un modelo de reconocimiento automatico del habla (ASR) derivado de la familia Whisper de OpenAI, publicado por el usuario Tohirju en Hugging Face. El identificador sugiere un ajuste fino orientado al catalan ("ca") con capacidad multilingue, entrenado durante 4 epocas ("ep4"). El modelo cuenta con 1.543.490.560 parametros, lo que lo situa en el rango de Whisper large, y se distribuye en formato safetensors con un repositorio de 6,2 GB.

La relevancia de este modelo radica en su posible especializacion en catalan dentro de un marco multilingue, un nicho con relativamente pocas alternativas abiertas de calidad. Sin embargo, la informacion publica disponible es muy limitada: no se especifica la arquitectura exacta, el dataset de entrenamiento, los idiomas soportados ni los resultados de evaluacion. El acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

Se trata, por tanto, de un modelo de interes para investigadores que trabajen en ASR en lenguas minorizadas de la Peninsula Iberica, pero que debe evaluarse con cautela dada la ausencia de documentacion tecnica y de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), variante no especificada |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper estandar: ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el nombre sugiere catalan y capacidad multilingue) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Whisper, una arquitectura transformer encoder-decoder disenada para transcripcion de audio a texto. Con 1.543 millones de parametros, el tamano coincide practicamente con Whisper large-v2/v3 (1.550 millones), lo que sugiere que se trata de un ajuste fino de uno de esos checkpoints. Whisper procesa audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel y genera texto de forma autorregresiva.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o horas de audio utilizadas, la composicion linguistica del corpus, ni si se aplicaron tecnicas de RLHF, DPO o aumentacion de datos. El sufijo "ep4" indica 4 epocas de entrenamiento, pero se desconoce la tasa de aprendizaje, el tamano de batch y otros hiperparametros. Tampoco hay documentacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Transcripcion de voz a texto (ASR) en catalan presumiblemente, con posible soporte multilingue segun el nombre del modelo.
- Traduccion de voz a texto (capacidad nativa de Whisper, no confirmada en este ajuste).
- Deteccion de idioma y marcas temporales a nivel de segmento (herencia de Whisper, no verificada).
- Procesamiento de audio de hasta 30 segundos por ventana, con concatenacion para audios mas largos.
- No hay evidencia de soporte de tool calling, function calling ni capacidades de agente.
- No se ha documentado modo de razonamiento, vision ni audio mas alla del ASR estandar.

## Casos de uso

- Transcripcion de reuniones y actas en catalan: el modelo puede convertir grabaciones de reuniones en texto para generar actas, aprovechando su posible especializacion en catalan frente a Whisper generico.
- Subtitulado automatico de contenido audiovisual en catalan: generacion de subtitulos para videos, podcasts o material educativo en lengua catalana, con marcas temporales si el checkpoint las conserva.
- Accesibilidad para personas con discapacidad auditiva: transcripcion en tiempo casi real de conferencias o clases en catalan, integrándose en pipelines de streaming por segmentos de 30 s.
- Investigacion en linguistica computacional: corpus de habla catalana para estudios foneticos, analisis de dialectos o creacion de datasets etiquetados.
- Atencion al ciudadano en administraciones catalanas: transcripcion de llamadas o mensajes de voz en catalan para su procesamiento posterior en sistemas de gestion documental.
- Archivado y busqueda de contenido oral: indexacion de archivos de audio historicos o periodisticos en catalan para permitir busqueda textual sobre ellos.
- Preprocesamiento para pipelines de NLP: conversion de audio a texto como paso previo a resumen, analisis de sentimiento o extraccion de entidades en catalan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y buffers de audio; en la practica, unos 4-6 GB.
- VRAM estimada en cuantizacion int8: alrededor de 1,6 GB de pesos, con un total practico de 2-3 GB.
- GPU recomendadas: NVIDIA A100 o H100 para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX A6000 para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (RTX 3060, RTX 4060, etc.), especialmente con cuantizacion.
- Opciones de despliegue: transformers (pipeline de ASR), faster-whisper (CTranslate2), whisper.cpp, vLLM (soporte limitado para Whisper), Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles; en Whisper large se suele observar un factor de tiempo real (RTF) de 0,1-0,3 en GPU modernas, pero no hay datos especificos para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tohirju/whisper-ca-multilingual-ep4 | 1.543 M | 30 s por ventana | no disponible | other (gated) | Restringida |
| openai/whisper-large-v3 | 1.550 M | 30 s por ventana | ~99 idiomas | MIT | Abierta |
| openai/whisper-large-v2 | 1.550 M | 30 s por ventana | ~99 idiomas | MIT | Abierta |
| Projecte AINA whisper (catalan) | variable | 30 s por ventana | catalan | variable | Abierta |

La comparativa se basa en caracteristicas generales de la familia Whisper; no hay datos de rendimiento especificos de este checkpoint que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no hay model card detallada, dataset, hiperparametros ni evaluacion.
- Licencia "other" y acceso restringido: es imprescindible revisar las condiciones en Hugging Face antes de cualquier uso, especialmente comercial.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto no presente en el audio en segmentos con silencio, ruido o habla solapada.
- Ventana de audio limitada a 30 segundos por inferencia; audios largos requieren segmentacion y pueden acumular errores.
- Idiomas soportados no confirmados: el nombre sugiere catalan y multilingue, pero no hay garantia de cobertura.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no se pueden evaluar sesgos dialectales, de genero o de edad.
- Solo 22 descargas y 0 likes: escasa validacion por parte de la comunidad, lo que aumenta el riesgo de comportamientos no verificados.
- No apto para produccion sin una evaluacion previa con datos propios del dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Tohirju/whisper-ca-multilingual-ep4
- Repositorio Whisper de OpenAI (referencia de la arquitectura base): https://github.com/openai/whisper
- Paper Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- faster-whisper (implementacion optimizada): https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
