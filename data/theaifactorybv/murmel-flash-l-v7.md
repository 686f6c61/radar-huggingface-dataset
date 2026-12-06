# theaifactorybv/murmel-flash-l-v7

## Resumen

Murmel-flash-l-v7 es un modelo de reconocimiento automatico del habla (ASR) desarrollado por The AI Factory BV, orientado a transcripcion de audio en neerlandes e ingles. Emplea una arquitectura FastConformer con cabecera CTC, un diseno habitual en la familia NVIDIA NeMo que combina convoluciones depthwise con atencion de largo alcance para procesar secuencias de audio de forma eficiente. El modelo tiene 397.326.848 parametros (aproximadamente 397 millones) y se distribuye en formato safetensors dentro de un repositorio de 1,6 GB.

La propuesta del modelo se centra en transcripcion rapida y ligera para dos idiomas concretos, con soporte declarado de puntuacion y marcas de tiempo (timestamps) en la salida. Esto lo situa en el segmento de modelos ASR de tamano medio, pensados para despliegue en produccion sin requerir infraestructura de gran escala. La libreria asociada es `murmel-flash`, propietaria del autor, lo que implica un ecosistema de inferencia especifico en lugar de los runners estandar de Hugging Face Transformers.

El acceso al modelo esta restringido: requiere aceptar condiciones en Hugging Face y la licencia es `murmel-commercial`, de tipo propietario. No se han publicado resultados de benchmarks ni detalles de entrenamiento en la informacion disponible, y el repositorio no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabecera CTC (attention + convolucion) |
| Parametros totales | 397.326.848 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | neerlandes (nl), ingles (en) |
| Licencia | murmel-commercial (propietaria, acceso restringido) |
| Formato de pesos | safetensors |
| Libreria de inferencia | murmel-flash |
| Pipeline | automatic-speech-recognition |
| Tamano del repositorio | 1,6 GB |
| Acceso | gated (requiere aceptar condiciones) |

## Arquitectura y entrenamiento

La arquitectura es FastConformer, una variante del Conformer que reduce el coste computacional mediante subsampling de las secuencias de entrada y modulos convolucionales depthwise, manteniendo atencion global para capturar dependencias de largo alcance en el audio. La cabecera es CTC (Connectionist Temporal Classification), lo que permite decodificacion sin alineamientos forzados y facilita la integracion con decodificadores externos o modelos de lenguaje. El modelo incorpora modulos de atencion y esta etiquetado con capacidades de puntuacion y timestamps, lo que sugiere una salida enriquecida mas alla de la simple secuencia de tokens.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el uso de tecnicas de aumento de datos, ni si se aplicaron etapas de ajuste fino supervisado o decodificacion con shallow fusion. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. Todos estos datos deben considerarse no disponibles en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla en neerlandes e ingles.
- Salida con puntuacion, segun los tags del modelo.
- Generacion de timestamps a nivel de segmento o palabra (declarado en los tags, sin detalle de granularidad).
- Decodificacion CTC, compatible con estrategias greedy o beam search.
- Procesamiento de audio con arquitectura FastConformer, adecuada para secuencias largas.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo thinking, vision ni audio mas alla de la entrada ASR.
- Capacidades multilingues limitadas a los dos idiomas declarados.

## Casos de uso

- Transcripcion de reuniones y llamadas en neerlandes e ingles: el modelo puede convertir audio de reuniones en texto con puntuacion, lo que reduce el postprocesado necesario para generar actas o resumenes automaticos.
- Subtitulado y generacion de subtitulos con marcas de tiempo: los timestamps declarados permiten alinear el texto con el audio para plataformas de video o sistemas de accesibilidad.
- Atencion al cliente: transcripcion de llamadas de soporte en tiempo casi real para alimentar sistemas de analitica, busqueda o cumplimiento normativo, aprovechando el tamano contenido del modelo para despliegue en servidores modestos.
- Indexacion y busqueda de archivos de audio: conversion de archivos de audio de archivo (podcasts, grabaciones) a texto indexable, con soporte de dos idiomas en un unico modelo.
- Generacion de actas y notas en entornos corporativos neerlandeses: el soporte nativo del neerlandes evita depender de modelos multilingues grandes y reduce costes de inferencia.
- Preprocesado para pipelines de NLP: transcripcion como primer paso para analisis de sentimiento, extraccion de entidades o resumen en ingles y neerlandes.
- Transcripcion en dispositivos o entornos con recursos limitados: con 397 millones de parametros, es viable en GPUs de gama media o incluso CPU con la libreria adecuada, aunque el rendimiento exacto no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB de pesos, mas overhead de activaciones y decodificacion; en la practica, entre 2 y 4 GB segun el lote y la longitud del audio.
- VRAM estimada en fp16/bf16: alrededor de 0,8 GB de pesos, con overhead adicional.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en precision reducida; A100, H100, L40S o RTX 4090 para alto throughput por lotes.
- Cabe en GPUs de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: la libreria propietaria `murmel-flash`; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, que ademas estan orientados a modelos de lenguaje y no a ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| murmel-flash-l-v7 | 397 M | no disponible | nl, en | murmel-commercial | gated |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s de audio | multilingue | MIT | abierta |
| Whisper medium (OpenAI) | 769 M | 30 s de audio | multilingue | MIT | abierta |
| NVIDIA Parakeet CTC (NeMo) | ~120 M (variantes) | no disponible | principalmente en | Apache 2.0 (segun variante) | abierta |

La comparativa es orientativa: no hay datos de rendimiento publicados para murmel-flash-l-v7, por lo que no puede establecerse una comparacion cuantitativa con Whisper o Parakeet. La principal diferencia es la licencia propietaria y el acceso restringido frente a alternativas de pesos abiertos.

## Limitaciones y advertencias

- Solo cubre neerlandes e ingles; no se declaran otros idiomas.
- Licencia propietaria (`murmel-commercial`) con acceso gated: es necesario aceptar condiciones y revisar los terminos para uso comercial antes de desplegar.
- No hay benchmarks publicados, por lo que el rendimiento real frente a alternativas abiertas es desconocido.
- La libreria de inferencia `murmel-flash` es especifica del autor; no se confirma compatibilidad con herramientas estandar del ecosistema ASR.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, acentos marcados o vocabulario tecnico, sin datos que permitan cuantificarlo.
- Sin informacion sobre sesgos demograficos o de acento en los datos de entrenamiento.
- El repositorio no registra descargas ni uso comunitario, lo que limita la validacion independiente.
- La fecha de creacion indicada (2026-12-06) es futura respecto a la informacion habitual de catalogos; conviene verificar el estado real del repositorio antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theaifactorybv/murmel-flash-l-v7
