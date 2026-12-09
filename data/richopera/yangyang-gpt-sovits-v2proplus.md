# Richopera/Yangyang-gpt-sovits-v2proplus

## Resumen
Yangyang-gpt-sovits-v2proplus es un modelo de síntesis de voz (text-to-speech) basado en GPT-SoVITS v2ProPlus, entrenado por el usuario Richopera para reproducir la voz del personaje Yangyang (秧秧) del videojuego *Wuthering Waves*, tal y como suena en chino de la mano de la actriz de doblaje 虫虫. No se trata de un modelo de lenguaje generativo generalista, sino de un fine-tune de dos componentes (GPT y SoVITS) que hereda el pipeline de síntesis de voz por referencia de audio de GPT-SoVITS.

El modelo resuelve el problema de la clonación de voz few-shot en chino: en inferencia se le proporciona un clip de referencia de 3 a 10 segundos junto con su transcripción exacta, y el modelo usa ese audio para guiar el timbre y la dicción de la voz generada. Es relevante para creadores de contenido, doblaje y prototipado de personajes sintéticos, aunque su licencia restringe el uso comercial.

El entrenamiento se hizo con 1.773 clips (114 minutos y 10,498 segundos) de audio recopilado por jugadores, en una única ejecución de unos 45 minutos sobre una GPU de portátil RTX 5070 con 8 GB de VRAM. El repositorio ocupa 0,8 GB y contiene dos checkpoints: uno de GPT (148 MiB) y otro de SoVITS (165 MiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS v2ProPlus (componente GPT + componente SoVITS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del clip de referencia de 3-10 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh); capacidad de síntesis cruzada entre idiomas heredada de GPT-SoVITS |
| Licencia | Richopera Voice Model License v2.0 (uso personal y no comercial) |
| Formato de pesos | checkpoints `.ckpt` (GPT) y `.pth` (SoVITS) |
| Tamano del repositorio | 0,8 GB |
| Checkpoint GPT | `秧秧pro-e15.ckpt` (148 MiB, 15 epochs) |
| Checkpoint SoVITS | `秧秧pro_e8_s3480.pth` (165 MiB, 8 epochs, paso final 3.480) |
| Modelo base | lj1995/GPT-SoVITS-windows-package (finetune) |
| Dataset de entrenamiento | Richopera/Yangyang-voice (1.773 clips, 114 min 10,498 s) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura de GPT-SoVITS v2ProPlus, un sistema de síntesis de voz que combina un componente autorregresivo tipo GPT (encargado de modelar la secuencia de tokens semánticos) con un componente SoVITS (basado en VITS, que convierte esos tokens en forma de onda de audio). La inferencia es zero-shot con referencia: se condiciona la generación con un clip de audio de 3 a 10 segundos y su transcripción literal, sin necesidad de reentrenar.

El fine-tune se realizó con los ajustes por defecto de GPT-SoVITS v2ProPlus sobre un corpus de 1.773 clips en chino (114 minutos y 10,498 segundos) recopilados por jugadores. El componente GPT se entrenó 15 epochs y el SoVITS 8 epochs hasta el paso 3.480. La ejecución completa duró unos 45 minutos en un equipo con CPU Intel Core Ultra 9 275HX, 32 GB de RAM y una GPU NVIDIA RTX 5070 Laptop de 8 GB. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales; el procedimiento es el estándar de fine-tuning supervisado de GPT-SoVITS.

## Capacidades
- Síntesis de voz en chino con clonación de timbre a partir de un clip de referencia de 3 a 10 segundos y su transcripción exacta.
- Síntesis cruzada entre idiomas heredada de GPT-SoVITS (el texto objetivo y la referencia pueden estar en idiomas distintos), aunque el modelo está entrenado principalmente con voz en chino.
- Reproducción de un timbre concreto (el del personaje Yangyang) y de su estilo de dicción.
- Control de la entrega mediante clips de referencia auxiliares que refuerzan timbre y expresividad.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es exclusivamente un modelo de texto a voz.
- No dispone de modo de razonamiento (thinking), visión ni audio de entrada más allá del clip de referencia.

## Casos de uso
- Doblaje amateur de contenido de *Wuthering Waves*: creadores que quieran generar líneas de voz del personaje Yangyang para vídeos, fan films o mods no comerciales, usando un clip de referencia limpio del personaje para fijar el timbre.
- Prototipado de personajes sintéticos en proyectos de videojuego independientes: el modelo permite generar diálogos de prueba en chino con una voz consistente antes de contratar doblaje profesional.
- Audiolibros y narración en chino a pequeña escala: con clips de referencia de 3 a 10 segundos se puede generar narración continua, siempre que el uso sea personal y no comercial según la licencia.
- Accesibilidad y lectura de texto: conversión de texto a voz en chino para aplicaciones de lectura asistida en entornos personales o de investigación.
- Investigación en clonación de voz few-shot: el modelo sirve como caso de estudio de fine-tuning de GPT-SoVITS v2ProPlus con un corpus pequeño (114 minutos) y hardware de consumo.
- Generación de contenido para redes sociales: vídeos cortos con la voz del personaje, respetando la atribución obligatoria a la actriz de doblaje 虫虫 y a Richopera como entrenador del modelo.
- Pruebas de integración de pipelines TTS: validación de flujos de inferencia con GPT-SoVITS WebUI en entornos de desarrollo antes de escalar a modelos con licencia comercial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas (MOS, similitud de hablante, WER) ni comparaciones cuantitativas con otros sistemas TTS.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; el entrenamiento se completó con 8 GB de VRAM en una RTX 5070 Laptop, por lo que la inferencia debería caber holgadamente en GPUs de consumo con 6-8 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el entrenamiento se hizo en una RTX 5070 Laptop (8 GB). Para inferencia, una RTX 3060/4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, según el hardware de entrenamiento documentado (RTX 5070 Laptop, 8 GB).
- Opciones de despliegue: GPT-SoVITS WebUI que soporte checkpoints v2ProPlus; es imprescindible cargar ambos checkpoints (GPT y SoVITS) de la misma versión. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. El entrenamiento completo tardó unos 45 minutos; no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Contexto/referencia | Disponibilidad |
|---|---|---|---|---|---|
| Yangyang-gpt-sovits-v2proplus | Fine-tune TTS (GPT-SoVITS v2ProPlus) | zh (síntesis cruzada heredada) | Richopera Voice Model License v2.0 (no comercial) | Clip de referencia de 3-10 s | Hugging Face, 28 descargas |
| GPT-SoVITS base (lj1995/GPT-SoVITS-windows-package) | TTS zero-shot | Multilingüe | Según proyecto GPT-SoVITS | Clip de referencia | GitHub y Hugging Face |
| Modelos TTS comerciales (p. ej. APIs de síntesis) | TTS en la nube | Multilingüe | Comercial | Voz predefinida o clonación | APIs de pago |

No se dispone de datos de benchmarks que permitan comparar rendimiento objetivo con alternativas. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias
- Licencia restrictiva: la Richopera Voice Model License v2.0 permite uso personal y no comercial, y la publicación no comercial de audio generado con atribución. La redistribución de pesos originales o derivados requiere permiso escrito previo.
- La licencia no concede derechos sobre las grabaciones originales, la imagen del personaje ni la interpretación vocal; el modelo es no oficial y no está afiliado a Kuro Games ni a la actriz de doblaje.
- Riesgo de alucinación y artefactos: como todo sistema TTS, puede producir pronunciaciones incorrectas, ruido o inestabilidad, especialmente con clips de referencia con música, reverberación o varios hablantes.
- Dependencia de la referencia: la calidad del audio generado depende críticamente de la limpieza del clip de referencia y de que la transcripción coincida exactamente; frases completas dan resultados más estables que frases cortas.
- Limitación de idioma: entrenado con voz en chino; el rendimiento en otros idiomas no está validado, aunque herede la capacidad de síntesis cruzada de GPT-SoVITS.
- Compatibilidad estricta de checkpoints: no se deben mezclar con checkpoints de otras versiones de GPT-SoVITS; el WebUI debe soportar v2ProPlus.
- Atribución obligatoria al publicar audio generado: hay que mostrar de forma destacada "Character voice actor: 虫虫" y "Voice model trained by: Richopera".
- Uso responsable: la clonación de voz puede emplearse para suplantación; el autor no otorga derechos sobre la identidad vocal del personaje ni de la actriz.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Richopera/Yangyang-gpt-sovits-v2proplus
- Modelo base: https://huggingface.co/lj1995/GPT-SoVITS-windows-package
- Dataset de entrenamiento: https://huggingface.co/datasets/Richopera/Yangyang-voice
- Proyecto GPT-SoVITS: https://github.com/RVC-Boss/GPT-SoVITS
- Guía en chino de GPT-SoVITS: https://www.yuque.com/baicaigongchang1145haoyuangong/ib3g1e
- Wuthering Waves (Kuro Games): https://wutheringwaves.kurogames.com/en/main/
- Perfil de 花儿不哭 (Bilibili): https://space.bilibili.com/5760446
- Perfil de 虫虫 (Bilibili): https://space.bilibili.com/1981409
- Licencia (inglés): LICENSE_en.md en el repositorio
- Licencia (chino): LICENSE.md en el repositorio
- Contacto: richopera@outlook.com
