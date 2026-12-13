# pipit-ai/parakeet-tdt-0.6b-v3-coreml

## Resumen

parakeet-tdt-0.6b-v3-coreml es la conversion a Core ML del modelo de reconocimiento automatico del habla (ASR) nvidia/parakeet-tdt-0.6b-v3, realizada por pipit-ai. Empaqueta un modelo FastConformer con decodificador TDT (Token Duration Transducer) de 0,6 mil millones de parametros en un formato que se ejecuta integramente en dispositivo sobre Apple Silicon, aprovechando la Neural Engine (ANE) y la CPU. El objetivo es ofrecer transcripcion multilingue offline, con baja latencia y sin llamadas de red una vez descargados los artefactos.

El modelo cubre 25 idiomas europeos (entre ellos espanol, ingles, frances, aleman, italiano, portugues, neerlandes, polaco, rumano, sueco y ucraniano) y esta pensado para transcripcion por lotes de ficheros completos, dictado local y ASR embebido en aplicaciones de produccion mediante el framework Swift FluidAudio. Su interes actual reside en que traslada un modelo ASR de referencia de NVIDIA al ecosistema Apple sin servidor, manteniendo un rendimiento declarado de aproximadamente 110x en tiempo real sobre un M4 Pro en modo por lotes.

La ficha describe la variante Core ML; el modelo original de NVIDIA se distribuye en formato NeMo/PyTorch y este repositorio contiene los artefactos convertidos junto con las instrucciones de integracion. La licencia del modelo base es CC-BY-4.0, mientras que la model card del repositorio Core ML menciona Apache 2.0 para el codigo de FluidAudio, una discrepancia que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token Duration Transducer) |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; entrada de audio a 16 kHz) |
| Tipos de cuantizacion | no disponible; la model card indica "mixed precision optimizada para Core ML (ANE/CPU)" |
| Idiomas soportados | 25 idiomas europeos: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC-BY-4.0 (modelo base); la model card del repositorio Core ML cita Apache 2.0 para FluidAudio |
| Formato de pesos | Core ML (artefactos .mlmodel/.mlpackage); modelo base en NeMo/PyTorch |

## Arquitectura y entrenamiento

El modelo base es Parakeet TDT v3 de NVIDIA, un sistema ASR end-to-end que combina un encoder FastConformer con un decodificador Transducer de tipo TDT (Token Duration Transducer). El encoder procesa audio mono a 16 kHz en Float32 PCM en el rango [-1, 1]; el decodificador TDT predice directamente tokens y duraciones, lo que simplifica el alineamiento frente a los transductores tradicionales. La variante aqui descrita es una conversion a Core ML con precision mixta, optimizada para ejecutarse en la Neural Engine y la CPU de Apple Silicon.

Los datos de entrenamiento del modelo original incluyen los conjuntos nvidia/Granary y nemo/asr-set-3.0, segun los metadatos del repositorio. No se detallan en la informacion disponible el numero exacto de horas de audio, la composicion del dataset ni si se aplicaron etapas de RLHF o ajuste fino supervisado adicional. La conversion a Core ML no reentrena el modelo: preserva los pesos del base y adapta el grafo para su ejecucion en el runtime de Apple.

## Capacidades

- Reconocimiento automatico del habla multilingue en 25 idiomas europeos, con cobertura destacada de espanol, ingles, frances, aleman, italiano, portugues y neerlandes.
- Transcripcion por lotes de ficheros de audio completos en macOS 14+ e iOS 17+.
- Ejecucion integramente en dispositivo (ANE/CPU), sin llamadas de red una vez descargados los modelos.
- Integracion mediante el framework Swift FluidAudio, que gestiona carga de modelos, preprocesado de audio y decodificacion.
- Entrada de audio estandarizada: 16 kHz, mono, Float32 PCM en [-1, 1].
- Uso como motor ASR embebido en aplicaciones de produccion y en pipelines de dictado local.
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion por lotes de reuniones y entrevistas en macOS: el modelo procesa ficheros completos con un rendimiento declarado de aproximadamente 110x en tiempo real sobre M4 Pro (1 minuto de audio en torno a 0,5 s), lo que permite transcribir horas de grabacion en minutos.
- Dictado local en aplicaciones de notas: al ejecutarse en la Neural Engine sin red, encaja en apps de toma de notas donde la privacidad y la latencia baja son requisitos, con soporte nativo de espanol e ingles.
- Subtitulado offline de contenido audiovisual: la cobertura de 25 idiomas europeos permite generar subtitulos en multiples lenguas sin depender de servicios en la nube, util para archivos y bibliotecas de video.
- ASR embebido en apps iOS de terceros: mediante FluidAudio, un desarrollador puede integrar transcripcion en una app de iOS 17+ sin gestionar infraestructura de servidores ni costes por minuto.
- Cumplimiento y privacidad en sectores regulados: entornos sanitarios, juridicos o financieros donde el audio no puede salir del dispositivo se benefician de la ejecucion 100% local.
- Investigacion en ASR multilingue: sirve como referencia reproducible en dispositivo para comparar calidad de transcripcion entre lenguas europeas y evaluar el impacto de la conversion a Core ML frente al modelo NeMo original.
- Preprocesado de voz para pipelines de analitica: transcripcion local de llamadas o grabaciones antes de enviar solo el texto a sistemas posteriores, reduciendo la exposicion de datos de audio.

## Benchmarks y rendimiento

La informacion disponible solo aporta metricas de rendimiento de inferencia, no resultados de calidad (WER) por idioma:

| Metrica | Valor | Contexto |
|---|---|---|
| Real-time factor (RTF) | ~110x | Modo por lotes sobre Apple M4 Pro (1 min de audio ~ 0,5 s) |
| Precision | Mixta | Optimizada para Core ML (ANE/CPU) |
| Plataformas | macOS 14+, iOS 17+ | Apple Silicon recomendado |

No se han publicado resultados de benchmarks de calidad (WER, MMLU u otros) en la informacion disponible. Los benchmarks de referencia del autor estan enlazados en el repositorio FluidAudio.

## Requisitos de hardware

- Ejecucion en dispositivo Apple: Neural Engine y CPU de Apple Silicon; no requiere GPU dedicada ni servidores.
- Plataformas soportadas: macOS 14 o superior (Apple Silicon recomendado) e iOS 17 o superior.
- VRAM estimada: no aplica en el sentido tradicional; el modelo reside en memoria unificada del SoC Apple. El repositorio ocupa 2,5 GB, lo que da una idea del espacio en disco necesario.
- Cabe en hardware de consumo Apple (Mac con M1 o superior, iPhone/iPad compatibles con iOS 17+); no esta pensado para GPU NVIDIA ni para ejecucion en servidores x86.
- Opciones de despliegue: framework Swift FluidAudio (recomendado), APIs directas de Core ML, o el script de conversion del repositorio mobius para regenerar los artefactos.
- Latencia y throughput: RTF de aproximadamente 110x en M4 Pro en modo por lotes; el rendimiento varia segun dispositivo, duracion del audio y unidades de computo (ANE/CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| parakeet-tdt-0.6b-v3-coreml (este) | 0,6B | 25 europeos | Core ML / Apple Silicon | CC-BY-4.0 (base) | Ejecucion en dispositivo, RTF ~110x en M4 Pro |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | 25 europeos | NeMo/PyTorch | CC-BY-4.0 | Modelo base; requiere GPU para inferencia |
| Whisper large-v3 (referencia de categoria) | ~1,55B | ~99 idiomas | PyTorch, GGUF, Core ML y otros | MIT | Mayor cobertura idiomatica; datos de WER no disponibles en esta ficha |
| Whisper small (referencia de tamano) | ~244M | ~99 idiomas | Multiples | MIT | Menor tamano; comparacion de calidad no disponible |

La comparacion de calidad (WER) entre estos modelos no esta disponible en la informacion proporcionada; solo se dispone de datos de rendimiento de inferencia para la variante Core ML.

## Limitaciones y advertencias

- Cobertura limitada a idiomas europeos: el rendimiento puede degradarse en lenguas no europeas, segun la propia model card.
- Modelo exclusivamente ASR: no genera texto libre, no razona, no soporta tool calling ni vision.
- Ambiguedad de licencia: el modelo base es CC-BY-4.0, pero la model card del repositorio Core ML menciona Apache 2.0 para FluidAudio; conviene aclarar que licencia aplica a los artefactos convertidos antes de un uso comercial.
- Dependencia del ecosistema Apple: no ejecutable en GPU NVIDIA ni en servidores x86, lo que limita su uso en infraestructura tradicional.
- Riesgo de errores de transcripcion en audio con ruido, acentos no cubiertos por el entrenamiento o solapamiento de hablantes; no se documentan tasas de error por idioma en la informacion disponible.
- Sin datos publicados sobre sesgos demograficos o acusticos en esta ficha; se recomienda evaluar con muestras propias antes de produccion.
- El rendimiento declarado (RTF ~110x) corresponde a un M4 Pro en modo por lotes; en dispositivos moviles o con audio en streaming la latencia puede ser mayor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pipit-ai/parakeet-tdt-0.6b-v3-coreml
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Script de conversion a Core ML: https://github.com/FluidInference/mobius/tree/main/models/stt/parakeet-tdt-v3-0.6b/coreml
- Benchmarks de FluidAudio: https://github.com/FluidInference/FluidAudio/blob/main/Documentation/Benchmarks.md#transcription
- Repositorio FluidAudio: https://github.com/FluidInference/FluidAudio
- Discord del proyecto: https://discord.gg/WNsvaCtmDe
