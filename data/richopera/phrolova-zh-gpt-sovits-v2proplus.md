# Richopera/Phrolova-zh-gpt-sovits-v2proplus

## Resumen

Phrolova-zh-gpt-sovits-v2proplus es un modelo de síntesis de voz (text-to-speech) en chino mandarín que reproduce la voz del personaje Phrolova (弗洛洛) del videojuego *Wuthering Waves*, tal como la interpreta la actriz de doblaje 张琦. Lo desarrolla Richopera como un fine-tune del paquete GPT-SoVITS para Windows de lj1995, sobre el flujo de trabajo v2ProPlus. No es un modelo de lenguaje general: es un checkpoint de voz que se carga en el entorno GPT-SoVITS para generar audio a partir de texto y un clip de referencia.

El modelo resuelve un problema muy concreto: la clonación y reproducción fiel de una voz de personaje con pocos minutos de audio etiquetado. Hereda la capacidad nativa de síntesis entre idiomas de GPT-SoVITS, de modo que, aunque se entrenó solo con habla china, puede generar texto en otros idiomas usando la referencia para fijar el timbre y la dicción. El repositorio incluye dos generaciones de checkpoints: la primera (junio de 2026, 278 clips, 19 minutos y 29 segundos) y la versión pro (septiembre de 2026, 874 clips, 53 minutos y 41 segundos), que es la recomendada.

Es relevante ahora porque demuestra un flujo de fine-tuning de TTS de personaje reproducible en hardware de consumo (una RTX 5070 Laptop de 8 GB), con un dataset ampliado y transcripciones verificadas por ASR. El repositorio ocupa 1,1 GB y acumula 22 descargas en el momento de la consulta. La licencia es propia y restrictiva (Richopera Voice Model License v2.0), limitada a uso personal no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS v2ProPlus (checkpoints GPT + SoVITS; TTS zero-shot con referencia) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (referencia de audio de 3-10 s) |
| Tipos de cuantizacion | no disponible (checkpoints .ckpt y .pth) |
| Idiomas soportados | chino (entrenamiento); síntesis entre idiomas heredada de GPT-SoVITS |
| Licencia | richopera-voice-model-license-v2.0 (uso personal no comercial) |
| Formato de pesos | .ckpt (GPT) y .pth (SoVITS) |
| Tamano del repositorio | 1,1 GB |
| Dataset de entrenamiento | Richopera/Phrolova-zh-voice (874 clips pro; 278 primera generación) |
| Modelo base | lj1995/GPT-SoVITS-windows-package (fine-tune) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-SoVITS en su variante v2ProPlus, que combina un módulo GPT autorregresivo para la predicción de tokens semánticos de audio con un modelo SoVITS (basado en VITS) que convierte esos tokens en forma de onda. La inferencia es zero-shot con referencia: se aporta un clip limpio de 3 a 10 segundos de un único hablante junto con su transcripción exacta, y el modelo usa ese par para fijar timbre y estilo de dicción antes de sintetizar el texto objetivo. No se han publicado detalles sobre el número de parámetros ni sobre la composición exacta del corpus base de GPT-SoVITS en la información disponible.

El entrenamiento se hizo con el flujo estándar de GPT-SoVITS v2ProPlus y ajustes por defecto. Ambas generaciones usaron 15 épocas de GPT y 8 épocas de SoVITS; la diferencia está en el dataset, que condiciona el número de pasos finales de SoVITS (560 en la primera generación frente a 1.720 en la pro). La primera generación se compiló con 278 clips de gameplay grabado por jugadores y vídeos oficiales de Bilibili (19 min 29,140 s). La versión pro amplía a 874 clips y 53 min 41 s, cubriendo casi todas las líneas de voz del personaje disponibles en ese momento; las transcripciones se verificaron de forma automática cruzando el texto oficial con la salida de ASR. Todo el entrenamiento se ejecutó en un Intel Core Ultra 9 275HX a 2,70 GHz, 32 GB de RAM y una NVIDIA GeForce RTX 5070 Laptop con 8 GB de VRAM. No se documenta uso de RLHF ni de DPO, algo esperable en un fine-tune de TTS.

## Capacidades

- Síntesis de voz en chino mandarín a partir de texto, con control de timbre y estilo mediante clip de referencia.
- Síntesis entre idiomas (cross-lingual): los ejemplos publicados incluyen texto en inglés y en japonés generado con la misma voz, aunque el entrenamiento sea solo en chino.
- Clonación de voz zero-shot con 3 a 10 segundos de audio limpio y seco de un único hablante.
- Reproducción de distintos registros interpretativos del personaje, gracias a la variedad del dataset pro (diálogo, narración, frases sueltas).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de TTS, no un LLM.
- No incluye visión, audio de entrada más allá de la referencia ni modo de pensamiento.
- Capacidad multilingüe limitada a la transferencia de timbre; la calidad fuera del chino depende del clip de referencia y del texto objetivo.

## Casos de uso

- Doblaje de contenido de fans sobre *Wuthering Waves*: generar líneas nuevas del personaje para vídeos, cómics doblados o mods narrativos, usando la versión pro por su mayor cobertura de registros.
- Producción de audiolibros o ficción sonora no comercial: el modelo mantiene un timbre consistente entre capítulos si se reutiliza el mismo clip de referencia y su transcripción.
- Pruebas de localización: verificar cómo suena un guion traducido al chino (o generado en inglés o japonés con la misma voz) antes de contratar doblaje profesional.
- Creación de demos de personaje para proyectos amateur: prototipar diálogos de un personaje antes de tener acceso a la actriz original.
- Investigación en clonación de voz de pocos recursos: el repositorio documenta el efecto del tamaño y la limpieza del dataset (278 frente a 874 clips) sobre el resultado, lo que sirve como caso de estudio reproducible.
- Generación de avisos y locuciones cortas en chino para vídeos de fans o contenido educativo, siempre que se respete la licencia no comercial y se atribuya correctamente.
- Comparación auditiva de checkpoints: el repositorio incluye ambas generaciones para evaluar por oído la mejora del dataset pro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (MOS, WER, similitud de hablante) ni comparaciones numéricas; solo ofrece once ejemplos de audio generados con la primera generación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se completó con 8 GB de VRAM, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU de entrenamiento documentada: NVIDIA GeForce RTX 5070 Laptop (8 GB), Intel Core Ultra 9 275HX, 32 GB de RAM.
- GPU recomendadas para inferencia: cualquier GPU consumer con 6-8 GB o más (RTX 3060, 4060, 5070 y superiores); también es viable en CPU, aunque con mayor latencia.
- Cabe en GPU de consumo: sí, según el hardware de entrenamiento reportado.
- Opciones de despliegue: WebUI de GPT-SoVITS que soporte checkpoints v2ProPlus; el proyecto base es el paquete GPT-SoVITS para Windows de lj1995. No se documenta soporte de vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Phrolova-zh-gpt-sovits-v2proplus | Fine-tune TTS de personaje (GPT-SoVITS v2ProPlus) | zh (cross-lingual heredado) | Richopera Voice Model License v2.0 (no comercial) | Hugging Face, 22 descargas | Dos generaciones de checkpoints; dataset de 53 min |
| GPT-SoVITS (lj1995) | Framework TTS zero-shot | Multiidioma | Según proyecto original | GitHub y paquete Windows | Modelo base; requiere fine-tune para una voz concreta |
| Phrolova RVC v2 (Richopera) | Conversión de voz (RVC) | No aplica (conversión) | No disponible en la información | Hugging Face | Convierte voces existentes en lugar de generar desde texto |

No se dispone de datos de benchmarks ni de otros fine-tunes comparables de la misma voz en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: solo permite uso personal no comercial y publicación no comercial del audio generado con atribución; la redistribución de pesos originales o derivados exige permiso escrito previo.
- La licencia no concede derechos sobre las grabaciones originales, la imagen del personaje ni la interpretación vocal; es un modelo no oficial sin afiliación con Kuro Games ni con la actriz de doblaje.
- Riesgo de alucinación acústica: como todo TTS, puede producir artefactos, prosodia incorrecta o pronunciaciones erróneas, especialmente en texto fuera del chino.
- La calidad depende críticamente del clip de referencia: audio con música, reverberación o varios hablantes degrada el resultado; se recomienda voz seca y limpia de 3 a 10 segundos.
- No se deben mezclar checkpoints GPT y SoVITS de generaciones distintas; hacerlo provoca fallos de carga o resultados incoherentes.
- Cobertura limitada al chino en entrenamiento; el rendimiento cross-lingual en inglés y japonés no está cuantificado.
- Uso comercial prohibido sin permiso; para producción comercial es necesario contactar con el autor y evaluar los derechos del personaje y de la actriz.
- Al publicar audio generado hay que mostrar de forma destacada la atribución indicada: actriz de voz 张琦 y modelo entrenado por Richopera.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Richopera/Phrolova-zh-gpt-sovits-v2proplus
- Dataset de voz: https://huggingface.co/datasets/Richopera/Phrolova-zh-voice
- Modelo RVC del mismo autor: https://huggingface.co/Richopera/phrolova-rvc-v2
- Proyecto GPT-SoVITS: https://github.com/RVC-Boss/GPT-SoVITS
- Guía en chino de GPT-SoVITS: https://www.yuque.com/baicaigongchang1145haoyuangong/ib3g1e
- Modelo base: https://huggingface.co/lj1995/GPT-SoVITS-windows-package
- Licencia (inglés): https://huggingface.co/Richopera/Phrolova-zh-gpt-sovits-v2proplus/blob/main/LICENSE_en.md
- Licencia (chino): https://huggingface.co/Richopera/Phrolova-zh-gpt-sovits-v2proplus/blob/main/LICENSE.md
- Ejemplos de audio: https://u.fukit.cn/kg3KGnBqk, https://u.fukit.cn/NFFCoP1Cw, https://u.fukit.cn/gllmWolwu, https://u.fukit.cn/v3soSOvHu, https://u.fukit.cn/dqGbvjMDa, https://u.fukit.cn/B9FQGYlIU, https://u.fukit.cn/afnTN4NPd, https://u.fukit.cn/xZJgbED2X, https://u.fukit.cn/v3ERh25YW, https://u.fukit.cn/JF650v0Kd, https://u.fukit.cn/9hYBoi1WE
- Web oficial de *Wuthering Waves*: https://wutheringwaves.kurogames.com/en/main/
