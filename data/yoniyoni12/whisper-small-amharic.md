# yoniyoni12/whisper-small-amharic

## Resumen

yoniyoni12/whisper-small-amharic es un modelo de reconocimiento automatico del habla (ASR) publicado en Hugging Face por el usuario yoniyoni12. Se trata de un fine-tuning de la arquitectura Whisper en su variante "small", orientado especificamente al idioma amharico, segun indica el propio nombre del repositorio. El modelo cuenta con 241.734.912 parametros, un tamano coherente con la version small de Whisper (aproximadamente 244 millones de parametros en su configuracion original).

La relevancia de este tipo de modelos radica en la escasez de sistemas ASR de calidad para lenguas de bajos recursos como el amharico, idioma semitico hablado principalmente en Etiopia por mas de 30 millones de personas. Un fine-tuning sobre Whisper small permite obtener transcripciones en amharico con requisitos de hardware moderados, lo que facilita su despliegue en entornos con recursos limitados.

No obstante, la informacion publica disponible es muy escasa: no se especifican la licencia, los idiomas soportados de forma oficial, el pipeline ni los resultados de evaluacion. El repositorio ocupa 11,6 GB, un tamano desproporcionado respecto a los parametros del modelo, lo que sugiere la presencia de multiples checkpoints o artefactos de entrenamiento ademas de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), variante small |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper small original: ventana de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible oficialmente; orientado a amharico por nombre del repositorio |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper, un transformer encoder-decoder disenado para reconocimiento automatico del habla que procesa espectrogramas mel de audio en ventanas de 30 segundos y genera texto de forma autorregresiva. La variante small de Whisper emplea 12 capas en encoder y decoder, con una dimension oculta de 768 y 12 cabezas de atencion, lo que resulta en los aproximadamente 242 millones de parametros reportados.

No se dispone de informacion sobre el proceso de entrenamiento: no se especifican el numero de horas de audio utilizadas, la composicion del dataset, si se aplicaron tecnicas de aumento de datos, ni si hubo etapas de fine-tuning supervisado adicionales o ajuste con RLHF. Tampoco se documenta ninguna innovacion tecnica mas alla de la arquitectura base de Whisper.

## Capacidades

- Transcripcion de audio a texto en amharico (presumiblemente, segun el nombre del repositorio; no confirmado en la model card).
- Reconocimiento automatico del habla sobre ventanas de audio de hasta 30 segundos, limitacion inherente a la arquitectura Whisper.
- Posible deteccion de idioma y traduccion al ingles heredadas de Whisper, aunque no confirmadas para este fine-tuning.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no confirmadas; el fine-tuning probablemente reduce el rendimiento en otros idiomas respecto al Whisper original.

## Casos de uso

- Transcripcion de reuniones y entrevistas en amharico: el modelo puede convertir grabaciones de audio en texto para documentacion interna, aprovechando la ventana de 30 segundos de Whisper procesando el audio por segmentos.
- Subtitulado automatico de contenido audiovisual en amharico: integrable en pipelines de postproduccion para generar subtitulos preliminares que despues se revisan manualmente.
- Digitalizacion de archivos orales: transcripcion de grabaciones historicas o entrevistas etnograficas en amharico para su inclusion en bases de datos textuales consultables.
- Atencion al cliente en centros de llamadas: transcripcion de conversaciones telefonicas en amharico para analisis de calidad y extraccion de metricas, con el modelo desplegado en servidores modestos.
- Investigacion linguistica: generacion de corpus transcritos de amharico para estudios foneticos, morfologicos o de analisis del discurso.
- Accesibilidad: conversion de audio a texto en amharico para personas con discapacidad auditiva, en aplicaciones de mensajeria o plataformas de video.
- Prototipado rapido de asistentes de voz: al ser un modelo small, permite iterar en desarrollo con una sola GPU consumer antes de escalar a variantes mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,5 GB para los pesos, mas memoria para activaciones y buffers de audio; en la practica, menos de 2 GB.
- VRAM estimada en cuantizacion int8: aproximadamente 0,25 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sobradamente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU con latencia aceptable para uso no interactivo.
- Opciones de despliegue: transformers (Hugging Face), faster-whisper, whisper.cpp, vLLM (soporte ASR limitado), Ollama (soporte Whisper variable).
- Latencia y throughput estimados: no disponibles; para un modelo small en GPU moderna se espera un factor de tiempo real inferior a 0,1 en fp16, aunque no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yoniyoni12/whisper-small-amharic | 241,7 M | 30 s de audio | Amharico (presunto) | no disponible | Hugging Face |
| openai/whisper-small | 244 M | 30 s de audio | Multilingue (99 idiomas) | Apache 2.0 | Hugging Face |
| openai/whisper-small.en | 244 M | 30 s de audio | Ingles | Apache 2.0 | Hugging Face |
| whisper-medium | 769 M | 30 s de audio | Multilingue | Apache 2.0 | Hugging Face |

El modelo se posiciona como una especializacion del Whisper small original para amharico, con un coste computacional identico pero con la ventaja potencial de un mejor rendimiento en ese idioma y la desventaja de una cobertura multilingue presumiblemente degradada. La ausencia de licencia explicita es un factor diferencial negativo frente a los checkpoints oficiales de OpenAI.

## Limitaciones y advertencias

- No se especifica la licencia, lo que impide determinar si el uso comercial esta permitido; es imprescindible contactar con el autor antes de un despliegue en produccion.
- No hay model card detallada ni resultados de evaluacion que permitan verificar la calidad real del fine-tuning en amharico.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en segmentos de silencio o audio ruidoso, donde pueden generar texto inventado.
- Ventana de contexto limitada a 30 segundos de audio por inferencia, lo que requiere segmentacion para audios largos.
- Posible degradacion del rendimiento en otros idiomas distintos del amharico tras el fine-tuning.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no puede evaluarse la representatividad de acentos, generos o registros.
- El tamano del repositorio (11,6 GB) sugiere artefactos adicionales que pueden complicar la descarga y el despliegue; conviene inspeccionar los archivos antes de usarlo.
- Sin garantias de mantenimiento ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoniyoni12/whisper-small-amharic
- Repositorio original de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Checkpoint base Whisper small: https://huggingface.co/openai/whisper-small
