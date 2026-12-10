# Richopera/nanpiao-gpt-sovits-v2proplus

## Resumen

nanpiao-gpt-sovits-v2proplus es un modelo de síntesis de voz (text-to-speech) entrenado con GPT-SoVITS v2ProPlus por el usuario Richopera para reproducir la voz del personaje masculino Rover (男漂泊者) del videojuego *Wuthering Waves*, tal y como suena en chino en la interpretación del actor de doblaje Ma Yang (马洋). No es un modelo de lenguaje general: es un checkpoint de voz que se carga junto al pipeline GPT-SoVITS para clonar un timbre concreto a partir de un clip de referencia.

El modelo se distribuye como dos checkpoints complementarios (GPT y SoVITS) que deben cargarse conjuntamente en un entorno GPT-SoVITS compatible con la versión v2ProPlus. El entrenamiento se realizó sobre 1.817 clips de audio de calidad compilados por jugadores, con un total de 96 minutos y 27,451 segundos de voz en chino, en una única ejecución de unos 48 minutos sobre una GPU de portátil con 8 GB de VRAM.

Su relevancia es acotada: se trata de un fine-tune de nicho, con 18 descargas y sin ejemplos de audio publicados, orientado a creadores que quieran generar diálogos con esa voz concreta bajo una licencia restrictiva que solo permite uso personal no comercial. No aporta innovaciones arquitectónicas propias; hereda las capacidades de síntesis multilingüe de GPT-SoVITS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS v2ProPlus (checkpoints GPT + SoVITS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la referencia de audio recomendada es de 3-10 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh); capacidad nativa de síntesis cruzada entre idiomas heredada de GPT-SoVITS |
| Licencia | Richopera Voice Model License v2.0 (uso personal no comercial) |
| Formato de pesos | checkpoints `.ckpt` (GPT) y `.pth` (SoVITS) |
| Tamano del repositorio | 0,8 GB |
| Checkpoint GPT | `男漂泊者pro-e15.ckpt` (~148 MiB) |
| Checkpoint SoVITS | `男漂泊者pro_e8_s3416.pth` (~165 MiB) |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de GPT-SoVITS v2ProPlus, un sistema de síntesis de voz que combina un componente autorregresivo tipo GPT para modelar la secuencia de tokens acústicos y un componente SoVITS (variante de VITS) para la generación del waveform condicionada por el timbre de referencia. La inferencia requiere siempre un clip de referencia con su transcripción exacta, que actúa como guía de timbre y estilo; no es un modelo de voz fija sin condicionamiento.

El entrenamiento empleó la configuración por defecto de GPT-SoVITS v2ProPlus. El componente GPT se entrenó durante 15 épocas (paso final no registrado) y el SoVITS durante 8 épocas hasta el paso 3.416. El conjunto de datos, `Richopera/nanpiao-voice`, contiene 1.817 clips de audio de alta calidad recopilados por jugadores, con una duración total de 96 minutos y 27,451 segundos. La ejecución se realizó el 21 de septiembre de 2026 entre las 09:38 y las 10:26 (unos 48 minutos) sobre un Intel Core Ultra 9 275HX a 2,70 GHz, 32 GB de RAM y una NVIDIA GeForce RTX 5070 Laptop GPU de 8 GB. No se documenta uso de RLHF, DPO ni innovaciones técnicas adicionales más allá de las propias de la versión v2ProPlus del proyecto base.

## Capacidades

- Síntesis de voz a partir de texto en chino, con clonación de timbre guiada por un clip de referencia de 3 a 10 segundos.
- Reproducción del timbre y la dicción del personaje masculino Rover tal y como suena en chino.
- Síntesis cruzada entre idiomas: se puede indicar el idioma de la transcripción de referencia y el del texto objetivo de forma independiente, aprovechando la capacidad nativa de GPT-SoVITS.
- Uso de clips de referencia auxiliares para reforzar timbre y estilo de entrega.
- Mejor estabilidad con frases completas que con locuciones cortas.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un modelo exclusivamente de texto a voz.
- No dispone de modo de razonamiento, visión ni audio de entrada más allá del clip de referencia.

## Casos de uso

- Doblaje amateur de contenido de *Wuthering Waves*: generar líneas de diálogo del personaje Rover para vídeos de fans, usando un clip limpio del personaje como referencia y el texto del guion como entrada.
- Creación de audiolibros o ficciones sonoras de fans: el modelo mantiene un timbre consistente entre pasajes siempre que se reutilice el mismo clip de referencia y se trabaje con frases completas.
- Mods y doblajes de comunidad para el juego: sustituir o ampliar líneas de voz en proyectos no comerciales, respetando la obligación de atribución al actor y al entrenador del modelo.
- Pruebas de concepto de clonación de voz: comparar la fidelidad del fine-tune frente al modelo base GPT-SoVITS en un timbre concreto y documentar la calidad subjetiva.
- Generación de avisos o narraciones en chino para vídeos cortos de temática anime o videojuego, con la salvedad de que la licencia solo cubre publicación no comercial con atribución.
- Investigación sobre síntesis de voz de bajo recurso: el caso sirve para estudiar qué calidad se alcanza con 96 minutos de audio y 8 épocas de SoVITS en hardware de consumo.
- Demostraciones técnicas de integración de GPT-SoVITS v2ProPlus en un WebUI, verificando la carga conjunta de los dos checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (MOS, similitud de hablante, WER) ni ejemplos de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el entrenamiento se completó con 8 GB de VRAM en una RTX 5070 Laptop, por lo que la inferencia debería caber holgadamente en GPUs de consumo con 6-8 GB.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 6-8 GB de VRAM; el propio autor entrenó en una RTX 5070 Laptop. Para lotes grandes o mayor throughput, una RTX 4090 o una A100 aportarían margen.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4070, RTX 5070 y superiores; no hay datos oficiales de VRAM mínima.
- Opciones de despliegue: WebUI de GPT-SoVITS compatible con checkpoints v2ProPlus; el proyecto base es https://github.com/RVC-Boss/GPT-SoVITS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto/referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanpiao-gpt-sovits-v2proplus | Fine-tune de voz GPT-SoVITS v2ProPlus | zh (síntesis cruzada heredada) | Clip de referencia de 3-10 s | Richopera Voice Model License v2.0 (no comercial) | Hugging Face, 18 descargas |
| GPT-SoVITS v2ProPlus (base, lj1995) | Modelo base TTS | Multilingüe | Clip de referencia | Según proyecto GPT-SoVITS | GitHub y Hugging Face |
| Otros fine-tunes de personaje sobre GPT-SoVITS | Fine-tunes de voz | Variable | Clip de referencia | Variable, a menudo no comercial | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la Richopera Voice Model License v2.0 solo permite uso personal no comercial y publicación no comercial del audio generado con atribución; la redistribución de pesos originales o derivados requiere permiso escrito previo.
- El modelo es no oficial y no está afiliado a Kuro Games, al actor de doblaje ni a otros titulares de derechos; la licencia no concede derechos sobre las grabaciones originales, la imagen del personaje ni la interpretación vocal.
- Obligación de atribución al publicar: debe mostrarse de forma destacada "Character voice actor: 马洋" y "Voice model trained by: Richopera".
- Riesgo de alucinación acústica y artefactos: como todo TTS condicionado por referencia, puede producir pronunciaciones erróneas, ruido o inestabilidad, especialmente con frases cortas o referencias con música, reverberación o varios hablantes.
- Dependencia de la referencia: la calidad depende críticamente de un clip limpio, seco y de un solo hablante de 3 a 10 segundos, con transcripción exacta; una referencia deficiente degrada la salida.
- Compatibilidad estricta de versión: los checkpoints solo funcionan en entornos GPT-SoVITS que soporten v2ProPlus y no deben mezclarse con checkpoints de otras versiones.
- Cobertura lingüística limitada en los datos: el entrenamiento es exclusivamente en chino, aunque herede la síntesis cruzada del modelo base; el rendimiento en otros idiomas no está documentado.
- Sin ejemplos de audio ni métricas publicadas: no hay evidencia objetiva de calidad ni de similitud con la voz original.
- Sesgos y uso indebido: la clonación de voz de un actor real plantea riesgos de suplantación y de uso comercial no autorizado; conviene no emplearla en contextos que sugieran respaldo oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Richopera/nanpiao-gpt-sovits-v2proplus
- Dataset de voz: https://huggingface.co/datasets/Richopera/nanpiao-voice
- Proyecto GPT-SoVITS: https://github.com/RVC-Boss/GPT-SoVITS
- Guía en chino de GPT-SoVITS: https://www.yuque.com/baicaigongchang1145haoyuangong/ib3g1e
- Modelo base: https://huggingface.co/lj1995/GPT-SoVITS-windows-package
- *Wuthering Waves* (Kuro Games): https://wutheringwaves.kurogames.com/en/main/
- Licencia (chino): LICENSE.md en el repositorio del modelo
- Licencia (inglés): LICENSE_en.md en el repositorio del modelo
- DOI: https://doi.org/10.57967/hf/11760
- Contacto del autor: richopera@outlook.com
