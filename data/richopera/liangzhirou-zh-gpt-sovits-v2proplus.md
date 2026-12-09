# Richopera/LiangZhirou-zh-gpt-sovits-v2proplus

## Resumen

LiangZhirou-zh-gpt-sovits-v2proplus es un modelo de sintesis de voz (text-to-speech) en chino entrenado con el framework GPT-SoVITS en su version v2ProPlus. Lo desarrolla el usuario Richopera y reproduce la voz de Liang Zhirou (梁芷柔), personaje del videojuego *Migrant*, interpretada por la actriz de doblaje 酒儿. No es un modelo de lenguaje generativo: es un sistema TTS de clonacion de voz por few-shot que combina un modulo GPT (modelado de tokens semanticos) con un modulo SoVITS (sintesis acustica y vocoder), siguiendo la arquitectura del proyecto GPT-SoVITS de RVC-Boss.

El modelo se ha afinado sobre un conjunto de 2.224 clips de audio que suman 106 minutos y 59,146 segundos, compilados por jugadores a partir del material del juego. El entrenamiento se realizo con la configuracion por defecto de GPT-SoVITS v2ProPlus en una GPU de portatil (RTX 5070 Laptop, 8 GB), lo que da una idea de la ligereza del proceso de fine-tuning. El repositorio ocupa 0,8 GB e incluye dos checkpoints: el GPT (`梁芷柔-e15.ckpt`, 148 MiB, 15 epochs) y el SoVITS (`梁芷柔_e8_s4032.pth`, 165 MiB, 8 epochs, 4.032 pasos).

Su relevancia es acotada: se trata de un modelo de voz de personaje, no de un modelo fundacional. Resulta util para proyectos de doblaje no comercial, preservacion de voces de personajes y experimentacion con clonacion de voz en chino. La licencia propia (Richopera Voice Model License v2.0) restringe el uso a fines personales y no comerciales, y exige atribucion explicita al publicar audio generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS v2ProPlus (modulo GPT de modelado semantico + modulo SoVITS de sintesis acustica/vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el audio de referencia debe ser de 3 a 10 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh); hereda la capacidad nativa de sintesis cross-lingue de GPT-SoVITS |
| Licencia | Richopera Voice Model License v2.0 (uso personal y no comercial) |
| Formato de pesos | checkpoints PyTorch: `.ckpt` (GPT) y `.pth` (SoVITS) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-SoVITS, un sistema TTS de dos etapas. El modulo GPT predice tokens semanticos a partir del texto y de una referencia de audio con su transcripcion exacta; el modulo SoVITS convierte esos tokens en la forma de onda final, guiandose por el timbre de la referencia. Es un esquema de clonacion de voz few-shot: no se necesita un hablante nuevo en el entrenamiento, sino que en inferencia se aporta un clip limpio de 3 a 10 segundos para condicionar la salida. La version v2ProPlus es una iteracion del proyecto GPT-SoVITS que mejora la estabilidad y la fidelidad del timbre respecto a versiones anteriores.

El fine-tuning uso la configuracion por defecto de v2ProPlus sobre 2.224 clips (106 min 59,146 s) de voz en chino extraidos del juego y compilados por jugadores. El modulo GPT se entreno 15 epochs y el SoVITS 8 epochs hasta el paso 4.032. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; en GPT-SoVITS el ajuste es supervisado sobre pares audio-transcripcion. El hardware de entrenamiento fue una CPU Intel Core Ultra 9 275HX, 32 GB de RAM y una RTX 5070 Laptop de 8 GB.

## Capacidades

- Sintesis de voz en chino a partir de texto, condicionada por un clip de referencia de 3 a 10 segundos.
- Clonacion de timbre y estilo de diccion: la referencia guia el timbre y la interpretacion de la voz generada.
- Sintesis cross-lingue nativa heredada de GPT-SoVITS (el texto objetivo puede estar en otro idioma distinto al de la referencia).
- Uso de clips de referencia auxiliares para reforzar timbre y entrega.
- Generacion de audio a partir de frases completas, con resultados mas estables que con frases muy cortas.
- No soporta tool calling, function calling, agentes, vision ni audio de entrada mas alla del clip de referencia.

## Casos de uso

- Doblaje no comercial de contenido de fan: generar lineas de dialogo del personaje Liang Zhirou para videos, mods o cortos, usando un clip de referencia de 3 a 10 segundos y el texto objetivo. La licencia permite publicacion no comercial con atribucion.
- Preservation de voces de personajes: archivar la interpretacion de 酒儿 en un formato reproducible para proyectos de documentacion o preservacion de doblaje, siempre que se respeten los terminos de la licencia.
- Prototipado de experiencias interactivas: integrar el modelo en un WebUI de GPT-SoVITS para generar respuestas habladas de un personaje en demos o juegos experimentales no comerciales.
- Investigacion en clonacion de voz few-shot: usar el modelo como caso de estudio de fine-tuning con datasets pequenos (menos de 2 horas de audio) y de evaluacion de fidelidad de timbre.
- Generacion de audiolibros o narraciones con voz de personaje: sintetizar textos largos en chino por fragmentos de frase completa, manteniendo coherencia de timbre gracias a la referencia fija.
- Contenido educativo o divulgativo: producir material en chino con una voz consistente y reconocible, siempre con la atribucion exigida (actriz de voz y autor del modelo).
- Pruebas de integracion TTS en pipelines: validar flujos de sintesis en un entorno GPT-SoVITS v2ProPlus antes de escalar a otros modelos o voces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano de los checkpoints (148 MiB + 165 MiB) y la naturaleza del pipeline GPT-SoVITS, la inferencia es ligera y cabe en GPUs de consumo.
- GPU recomendadas: el entrenamiento se realizo en una RTX 5070 Laptop de 8 GB; para inferencia se espera que quepa en GPUs consumer con 8 GB o menos, aunque no se documenta el minimo exacto.
- Cabe en GPU consumer: si, segun el hardware de entrenamiento documentado (RTX 5070 Laptop, 8 GB).
- Opciones de despliegue: WebUI de GPT-SoVITS que soporte v2ProPlus; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Contexto/referencia | Disponibilidad |
|---|---|---|---|---|---|
| LiangZhirou-zh-gpt-sovits-v2proplus | TTS few-shot (GPT-SoVITS v2ProPlus) | zh | Richopera Voice Model License v2.0 (no comercial) | clip de 3-10 s | Hugging Face |
| GPT-SoVITS (base, RVC-Boss) | TTS few-shot | multi-idioma | MIT (proyecto base) | clip de referencia | GitHub / Hugging Face |
| Modelos TTS comerciales (p. ej., ElevenLabs) | TTS comercial | multi-idioma | propietaria | clonacion por API | API de pago |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo no oficial: no otorga derechos sobre las grabaciones originales, la imagen del personaje ni la interpretacion vocal.
- Licencia restrictiva: solo permite uso personal y no comercial, y publicacion no comercial de audio generado con atribucion; la redistribucion de pesos originales o derivados requiere permiso escrito previo.
- Atribucion obligatoria al publicar: debe mostrarse de forma destacada "Character voice actor: 酒儿" y "Voice model trained by: Richopera".
- Solo entrenado en chino: la calidad fuera de ese idioma depende de la capacidad cross-lingue del framework y no esta validada.
- Dependencia de la referencia: la calidad depende de un clip limpio, sin musica ni reverb, de un solo hablante y con transcripcion exacta; clips sucios degradan el resultado.
- Compatibilidad estricta de version: los checkpoints solo cargan en entornos GPT-SoVITS que soporten v2ProPlus; mezclarlos con versiones incompatibles provoca fallos.
- Riesgo de uso indebido de la voz: al ser clonacion de una actriz real, existe riesgo de suplantacion o deepfakes; la licencia no lo autoriza.
- Sin ejemplos de audio publicados ni benchmarks: no hay evidencia objetiva de calidad mas alla de la model card.
- No es un modelo de lenguaje: no genera texto, razonamiento, codigo ni soporta agentes o tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Richopera/LiangZhirou-zh-gpt-sovits-v2proplus
- Proyecto GPT-SoVITS: https://github.com/RVC-Boss/GPT-SoVITS
- Guia en chino de GPT-SoVITS: https://www.yuque.com/baicaigongchang1145haoyuangong/ib3g1e
- Dataset de voz: https://huggingface.co/datasets/Richopera/LiangZhirou-voice
- Modelo base: https://huggingface.co/lj1995/GPT-SoVITS-windows-package
- Pagina del juego *Migrant* en Steam: https://store.steampowered.com/app/1765350
- Perfil de 花儿不哭 en Bilibili: https://space.bilibili.com/5760446
- Perfil de 酒儿 en Bilibili: https://space.bilibili.com/207804
- Contacto: richopera@outlook.com
