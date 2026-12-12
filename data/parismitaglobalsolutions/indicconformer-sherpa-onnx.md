# parismitaglobalsolutions/indicconformer-sherpa-onnx

## Resumen

IndicConformer-sherpa-onnx es un paquete de modelos de reconocimiento automático del habla (ASR) exportados a ONNX y cuantizados, diseñados para inferencia en dispositivo con la librería sherpa-onnx. Lo publica el usuario parismitaglobalsolutions y no es un modelo entrenado desde cero, sino una reempaquetado de checkpoints existentes: los modelos IndicConformer de AI4Bharat para las 22 lenguas oficiales de la India, un fast-conformer CTC de NeMo para inglés, los fine-tunes Whisper-Hindi2Hinglish de Oriserve para hinglish y dos exportaciones multilingües de Whisper de OpenAI que cubren 13 lenguas del mundo.

El problema que resuelve es de despliegue: los checkpoints originales están pensados para PyTorch en servidor y no son prácticos dentro de una app móvil. Este repositorio ofrece ficheros ONNX cuantizados de aproximadamente 150-190 MB por lengua india, sin necesidad de servidor, clave de API ni conexión una vez descargados, y compatibles con la API Kotlin/Java de sherpa-onnx en Android o su API Python en cualquier otra plataforma.

Es relevante ahora porque cubre un hueco poco atendido: ASR multilingüe indio y con cambio de código hindi-inglés, ejecutable en hardware Android económico. Los ficheros se usan en producción en la app AI Subtitle Generator, que genera subtítulos en 36 lenguas más hinglish en el propio teléfono. La licencia del repositorio es Apache 2.0, aunque las licencias de origen varían por familia de modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer CTC (IndicConformer, NeMo fast-conformer) y Whisper encoder-decoder (variantes hinglish y multilingües) |
| Parámetros totales | Variable por familia: Whisper Large-V3 Turbo con decodificador podado 807M (hinglish apex); Whisper-base 72,6M (hinglish swift); resto no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (cuantización aplicada a los exports; no se detallan otros formatos) |
| Idiomas soportados | 22 lenguas oficiales de la India, inglés, hinglish y 13 lenguas del mundo (chino, neerlandés, francés, alemán, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, turco) |
| Licencia | Apache 2.0 para el repositorio; MIT para IndicConformer (AI4Bharat) y Whisper turbo; CC-BY-4.0 para NeMo; Apache 2.0 para Whisper small y Oriserve |
| Formato de pesos | ONNX cuantizado, con `tokens.txt` compartido por familia |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: exporta y cuantiza checkpoints preexistentes. La familia india emplea IndicConformer de AI4Bharat, un Conformer con cabeza CTC, un modelo por lengua, exportado a ONNX con cuantización int8 y un vocabulario compartido del que se extrae la porción correspondiente a cada lengua. El inglés usa el modelo `sherpa-onnx-nemo-fast-conformer-ctc-en-24500` de sherpa-onnx con cuantización int8. Las variantes hinglish parten de los fine-tunes Whisper-Hindi2Hinglish de Oriserve, con dos tamaños: apex, basado en Whisper Large-V3 Turbo con decodificador podado (807M parámetros), y swift, basado en Whisper-base (72,6M). Las lenguas del mundo usan dos checkpoints oficiales de OpenAI exportados una sola vez y compartidos: el idioma se selecciona en tiempo de decodificación mediante el parámetro `language`.

La innovación técnica destacable está en el reexportado de las variantes multilingües de Whisper para que devuelvan marcas de tiempo reales por token, algo que los exports convencionales no ofrecen de forma fiable. No hay información sobre el volumen de tokens de entrenamiento, la composición del dataset ni sobre etapas de RLHF o DPO, ya que el trabajo es de conversión de formato y cuantización, no de entrenamiento. Tampoco se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Transcripción de voz a texto en las 22 lenguas del Eighth Schedule indio, incluidas escrituras menos habituales: cachemir en perso-árabe (RTL), sindhi en devanagari, manipuri en meetei mayek y santali en ol chiki.
- Reconocimiento de inglés mediante un fast-conformer CTC.
- Reconocimiento de habla con cambio de código hindi-inglés (hinglish), con salida en texto romanizado en lugar de devanagari.
- Transcripción en 13 lenguas del mundo con un único checkpoint multilingüe compartido, seleccionando idioma en decodificación.
- Generación de marcas de tiempo por token en las variantes multilingües de Whisper, útiles para subtítulos sincronizados.
- Ejecución totalmente en dispositivo, sin servidor, sin clave de API y sin conexión tras la descarga.
- Integración con las APIs Kotlin/Java de sherpa-onnx en Android y con la API Python en otras plataformas.
- Descarga bajo demanda de cada modelo en tiempo de ejecución, lo que mantiene pequeño el tamaño de instalación de la app.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso, por tratarse de un modelo ASR.

## Casos de uso

- Generación de subtítulos en el teléfono: la app AI Subtitle Generator usa estos ficheros para producir subtítulos en 36 lenguas más hinglish, con marcas de tiempo por token que permiten sincronizar cada segmento con el audio sin pasar por un servidor.
- Accesibilidad para personas sordas o con hipoacusia en contextos multilingües indios: transcripción en tiempo real de conversaciones que mezclan hindi e inglés, gracias a las variantes hinglish que devuelven texto romanizado directamente.
- Asistentes de voz sin conexión: un asistente Android para zonas con conectividad intermitente puede transcribir órdenes en cualquiera de las 22 lenguas indias descargando solo el modelo de ~190 MB de la lengua del usuario.
- Documentación y actas de reuniones: transcripción de audio grabado en reuniones con participantes de varias regiones de la India, usando el modelo por lengua o el multilingüe cuando haya mezcla.
- Subtitulado de contenido audiovisual para plataformas locales: el modelo multilingüe de Whisper permite procesar vídeo en español, francés, alemán u otras 10 lenguas con un único checkpoint descargado de ~360 MB o ~990 MB según variante.
- Aplicaciones de aprendizaje de idiomas: evaluación de pronunciación y transcripción de práctica oral en lenguas indias poco cubiertas por servicios comerciales, sin coste por petición ni envío de audio a terceros.
- Herramientas de campo y ONG: captura de testimonios o entrevistas en zonas rurales con hardware Android económico, sin infraestructura de red, con modelos que caben en almacenamiento y memoria modesta.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden a las variantes hinglish, medidos en WER:

| Variante | Base | Parámetros | Common Voice WER | FLEURS WER | Indic-Voices WER | Tamaño int8 |
|---|---|---|---|---|---|---|
| hi-hinglish-apex | Whisper Large-V3 Turbo (decodificador podado) | 807M | 36,0% | 29,8% | 47,6% | ~1,0 GB |
| hi-hinglish-swift | Whisper-base | 72,6M | 38,7% | 35,1% | 65,2% | ~150 MB |

Apex es más preciso, sobre todo en audio conversacional ruidoso (Indic-Voices), a cambio de una descarga mucho mayor; swift es más pequeño y rápido. El autor indica que ambos se validaron también a oído con audio hinglish real. No se han publicado resultados de benchmarks para las familias india, inglesa ni multilingüe en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de fichero, las variantes indias e inglesas (~170-190 MB int8) caben holgadamente en memoria de dispositivos móviles, mientras que hinglish apex (~1,0 GB) y Whisper multilingüe apex (~990 MB) requieren bastante más.
- GPU recomendadas: el destino principal es CPU de Android; en servidor se puede usar cualquier GPU con soporte ONNX Runtime, aunque no se detallan modelos concretos (A100, H100, RTX 4090) en la documentación.
- Cabe en GPU de consumo: sí, todas las variantes por tamaño, aunque no se publican requisitos mínimos verificados.
- Opciones de despliegue: sherpa-onnx (API Kotlin/Java en Android, API Python en otras plataformas); al ser ONNX, también es desplegable con ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicConformer-sherpa-onnx (este) | Variable por familia (72,6M-807M) | No disponible | 22 indias + inglés + hinglish + 13 mundiales | Apache 2.0 (repo); MIT/CC-BY-4.0/Apache según origen | Hugging Face, ONNX |
| AI4Bharat IndicConformer original | No disponible | No disponible | 22 indias | MIT | Hugging Face, PyTorch |
| OpenAI Whisper (original) | 39M-1,55B según variante | 30 s de audio por ventana | ~99 lenguas | MIT / Apache 2.0 según variante | Hugging Face, PyTorch |
| NeMo fast-conformer CTC (NVIDIA) | No disponible | No disponible | Inglés | CC-BY-4.0 | NGC / Hugging Face |

La diferencia principal frente a los originales es el formato: ONNX cuantizado int8 listo para móvil, frente a checkpoints PyTorch orientados a servidor. Frente a Whisper original, este paquete añade marcas de tiempo por token fiables en las variantes multilingües y cubre lenguas indias con modelos específicos por lengua.

## Limitaciones y advertencias

- No es un modelo único: es una colección de exports con arquitecturas, tamaños y licencias distintas; hay que elegir la carpeta adecuada y respetar la licencia de cada familia de origen (MIT, CC-BY-4.0 o Apache 2.0).
- Los WER publicados para hinglish son altos (36-65% según conjunto y variante), lo que limita su uso en producción donde se exija transcripción precisa.
- Solo se publican benchmarks para hinglish; el rendimiento real de las 22 lenguas indias y de las 13 mundiales no está cuantificado en la información disponible.
- Riesgo de errores en escrituras poco comunes: el autor advierte que cachemir y urdu son RTL y que manipuri (meetei mayek) y santali (ol chiki) requieren fuentes específicas en la plataforma; un renderizado incorrecto puede degradar la experiencia aunque la transcripción sea correcta.
- Sindhi se emite en devanagari, no en perso-árabe, lo que puede sorprender a usuarios que esperen la escritura habitual.
- No hay información sobre sesgos, robustez ante acentos no representados en entrenamiento ni comportamiento con audio de baja calidad.
- El modelo hinglish devuelve texto romanizado, no devanagari; las aplicaciones que esperen la escritura nativa deben aplicar conversión adicional.
- El repositorio tiene 0 descargas en el momento de la ficha y 6 likes: es un esfuerzo comunitario con poca validación externa todavía.
- La licencia Apache 2.0 del repositorio no sustituye las licencias de los checkpoints de origen; conviene revisar cada una antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/parismitaglobalsolutions/indicconformer-sherpa-onnx
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
- AI4Bharat en Hugging Face: https://huggingface.co/ai4bharat
- Oriserve en Hugging Face: https://huggingface.co/Oriserve
- App AI Subtitle Generator: https://parismitaglobalsolutions.com/apps/ai_subtitle_generator/
- Google Play de la app: https://play.google.com/store/apps/details?id=com.parismitaglobalsolutions.aisubtitlegenerator
