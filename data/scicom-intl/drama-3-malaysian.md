# Scicom-intl/Drama-3-Malaysian

## Resumen

Drama-3-Malaysian es un modelo de texto a voz (TTS) expresivo desarrollado por Scicom-intl mediante ajuste fino del modelo base fishaudio/drama-3. Su objetivo es generar voz natural en malayo, manglish (mezcla de malayo e ingles) y ingles malasio, con control explicito de la emocion y el estilo mediante etiquetas entre corchetes en el propio texto de entrada.

El modelo incorpora dos voces integradas, una masculina y una femenina, que no requieren clip de referencia, lo que simplifica su despliegue en produccion. La ficha tecnica de Hugging Face lo etiqueta como fine-tune de fishaudio/drama-3, con un repositorio de 81,8 GB en formato safetensors y una licencia comunitaria de Fish Audio que restringe el uso a investigacion y fines no comerciales.

Su relevancia actual radica en que cubre un nicho poco atendido por los modelos TTS comerciales: la locucion expresiva en malayo y sus variantes coloquiales, con marcas de estilo como risa, suspiro o aclaracion de garganta insertadas directamente en el guion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta bsgemm-moe en el repositorio; no se detalla la arquitectura del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | malayo (ms), ingles (en) |
| Licencia | fish-audio-community-license (uso de investigacion y no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se publica informacion detallada sobre la arquitectura interna del modelo en la informacion disponible. El repositorio incluye la etiqueta `bsgemm-moe`, lo que sugiere el uso de componentes de mezcla de expertos (MoE) con kernels de multiplicacion de matrices agrupadas, aunque el autor no documenta la estructura exacta ni el numero de parametros. El modelo es un ajuste fino (finetune) del modelo base fishaudio/drama-3, tambien de Fish Audio, sobre el que se ha especializado en malayo, manglish e ingles malasio.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card si describe el mecanismo de control de estilo: el prompt incluye etiquetas de hablante (`<|speaker:0|>` para voz masculina y `<|speaker:1|>` para voz femenina) y etiquetas de estilo entre corchetes al inicio de la linea, como `[happy, Malaysian accent]`, ademas de marcas de sonido no verbal (`[sighs]`, `[laughs softly]`, `[clears throat]`) insertadas en el punto del texto donde deben producirse.

## Capacidades

- Sintesis de voz expresiva en malayo, manglish e ingles malasio.
- Control de emocion y estilo mediante etiquetas entre corchetes: angry, annoyed, apologetic, cheerful, crying, curious, happy, excited, whisper, nervous, sad, sarcastic, scared, laughing, warm, surprised, entre otras.
- Dos voces integradas (masculina y femenina) sin necesidad de clip de referencia.
- Insercion de sonidos no verbales en cualquier punto del texto: suspiros, risas suaves, aclaracion de garganta.
- Acento malasio configurable en la etiqueta de estilo (`[happy, Malaysian accent]`).
- Soporte de codigo de cambio de idioma dentro de una misma frase (malayo e ingles mezclados).
- Normalizacion de numeros: el usuario debe escribir los numeros como palabras (`dua puluh ringgit` en lugar de `RM20`).
- Capacidad de voz susurrada y de risa cantada o hablada segun las etiquetas de estilo.

## Casos de uso

- Atencion al cliente automatizada en Malasia: el modelo puede generar respuestas de voz con tono calido (`[warm]`) o apologetico (`[apologetic]`) en malayo e ingles malasio, cubriendo los dos idiomas habituales de los centros de llamadas del pais sin necesidad de grabar locuciones por escenario.
- Audiolibros y narracion de ficcion: la combinacion de dos voces y etiquetas de emocion permite interpretar dialogos y narracion con cambios de registro (susurro, risa, tristeza) sin intervencion manual de un locutor.
- Generacion de anuncios y piezas de marketing locales: el tono `[excited]` o `[cheerful]` con acento malasio encaja en campanas dirigidas al publico malasio, incluida la mezcla de malayo e ingles propia del manglish.
- Prototipado de asistentes de voz para aplicaciones moviles: al no requerir clip de referencia, el modelo se puede integrar en un pipeline de TTS para generar respuestas de un asistente conversacional en malayo con latencia baja en entornos de investigacion.
- Doblaje y localizacion de contenido audiovisual: permite generar voces en malayo o ingles malasio para videos, tutoriales o material formativo sin contratar locutores, controlando el estilo con etiquetas.
- Accesibilidad y lectura de textos: conversion de articulos, noticias o documentos a audio en malayo con entonacion natural y control de ritmo mediante las etiquetas de estilo.
- Generacion de datos sinteticos para entrenamiento de modelos de reconocimiento de voz (ASR) en malayo y manglish, aprovechando la variabilidad emocional y de acento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye una tabla de demostraciones de audio comparando el modelo base Drama 3 con Drama-3-Malaysian en doce estilos distintos (happy, excited, whisper, nervous, annoyed, sad, sarcastic, angry, scared, laughing, warm, surprised), pero no aporta metricas objetivas como MOS, WER ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 81,8 GB en safetensors, pero el autor no indica el tamano real de los pesos ni la VRAM necesaria; la etiqueta de parametros del repositorio no esta verificada y no se debe inferir el tamano a partir de ella.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la informacion disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama-3-Malaysian | no disponible | no disponible | ms, en | fish-audio-community-license (no comercial) | Hugging Face |
| fishaudio/drama-3 (modelo base) | no disponible | no disponible | no disponible | licencia de Fish Audio | Hugging Face |
| Otros modelos TTS en malayo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar parametros, contexto o rendimiento con alternativas de la misma categoria. El unico punto de comparacion documentado es el modelo base fishaudio/drama-3, del que este es un ajuste fino especializado en malayo y manglish.

## Limitaciones y advertencias

- Licencia restrictiva: la fish-audio-community-license limita el uso a investigacion y fines no comerciales; cualquier despliegue comercial requiere autorizacion expresa de Fish Audio.
- El modelo no es un producto oficial de Fish Audio, sino un ajuste fino de terceros (Scicom-intl), por lo que no cuenta con el respaldo ni las garantias del autor original.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no aplica en el mismo sentido que en modelos de lenguaje, pero si existe riesgo de pronunciacion incorrecta o de entonacion inadecuada en textos fuera del dominio de entrenamiento.
- Limitaciones de idioma: solo cubre malayo e ingles malasio/manglish; no se documenta soporte para otros idiomas.
- Normalizacion de numeros: el modelo no convierte cifras automaticamente; el texto debe escribirse con numeros en palabras.
- El repositorio tiene un tamano de 81,8 GB, lo que puede dificultar su descarga y despliegue en entornos con almacenamiento limitado.
- No se documentan requisitos de hardware ni opciones de cuantizacion, lo que complica la planificacion de recursos en produccion.
- El modelo tiene un numero muy bajo de descargas (2) y likes (0) en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Scicom-intl/Drama-3-Malaysian
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Muestras de audio: https://huggingface.co/Scicom-intl/Drama-3-Malaysian/resolve/main/samples/demo01_base.mp3 (y sucesivas hasta demo12_finetuned.mp3)
- Licencia: https://huggingface.co/Scicom-intl/Drama-3-Malaysian/blob/main/LICENSE
