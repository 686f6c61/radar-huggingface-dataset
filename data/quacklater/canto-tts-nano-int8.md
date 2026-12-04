# quacklater/canto-tts-nano-int8

## Resumen

canto-tts-nano-int8 es una conversión cuantizada a 8 bits del modelo de síntesis de voz typangaa/canto-tts-nano, un TTS open source especializado en cantonés de Hong Kong y afinado a partir de MOSS-TTS-Nano de OpenMOSS. Lo publica el usuario quacklater como un artefacto derivado que no altera ni la arquitectura ni el comportamiento del original: solo cambia el formato numérico de los pesos para reducir tamaño y latencia en dispositivos móviles. El resultado ocupa aproximadamente un tercio del espacio del modelo fp32 (233 MB frente a 716 MB para los ficheros necesarios en síntesis) y corre cerca del doble de rápido en CPU de teléfono.

El modelo resuelve un problema muy concreto: ejecutar TTS cantonés de calidad aceptable en hardware de consumo sin GPU, donde el modelo completo resulta demasiado grande o demasiado lento. Para ello se distribuye en formato ONNX con cuantización dinámica int8 de los grafos de prefill y decodificación, manteniendo el códec de audio (MOSS-Audio-Tokenizer-Nano-ONNX) en precisión completa tal y como lo publicó el repositorio original.

Es relevante ahora porque los modelos TTS ligeros para lenguas de baja representación como el cantonés son escasos, y las variantes cuantizadas listas para on-device (navegador, móvil, edge) permiten integrar síntesis de voz sin depender de servicios en la nube. La entrada no es texto libre sino tokens fonéticos en jyutping, que deben generarse previamente con una herramienta G2P como canto-hk-g2p del SDK canto-tts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal basado en MOSS-TTS-Nano (grafos ONNX de prefill, decode step y decodificación de frames) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica (pesos int8 con signo, per channel, en MatMul, Gemm y Gather; activaciones cuantizadas en tiempo de ejecución) |
| Idiomas soportados | yue (cantonés de Hong Kong), en (código mezclado) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos con ficheros .onnx y .onnx.data), tokenizer en formato SentencePiece (tokenizer.model) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MOSS-TTS-Nano, un sistema de síntesis de voz neuronal que opera en dos etapas: un modelo generativo que produce tokens de audio a partir de tokens fonéticos de entrada y un códec de audio (MOSS-Audio-Tokenizer-Nano) que reconstruye la forma de onda. En esta variante concreta, los grafos `moss_tts_prefill`, `moss_tts_decode_step` y `moss_tts_local_fixed_sampled_frame` se han cuantizado dinámicamente con ONNX Runtime 1.32, mientras que el códec se mantiene en precisión completa. No se ha reentrenado ni ajustado nada: los pesos son los mismos que en typangaa/canto-tts-nano, solo que en int8.

El pipeline de inferencia es el del camino de muestreo "fixed" del modelo original: una pasada de prefill por frase, y después, por cada frame de audio (a 12,5 frames por segundo), una pasada por `local_fixed_sampled_frame` y `decode_step`, para finalmente aplicar `decode_full` sobre los frames generados. El repositorio incluye el manifiesto y los metadatos sin cambios, de modo que las herramientas del SDK canto-tts pueden reutilizarse. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Síntesis de voz en cantonés de Hong Kong a partir de tokens fonéticos en jyutping, no de texto libre directo.
- Cambio de código cantonés-inglés dentro de una misma frase, según el comportamiento heredado del modelo original.
- Una única voz integrada (definida en el manifiesto mediante prompt codes); no incluye clonación de voz, ya que el codificador del códec no se distribuye en este repositorio.
- Generación de audio por frames a 12,5 frames por segundo, adecuada para streaming o reproducción progresiva.
- Ejecución en CPU sin GPU, con ONNX Runtime, pensada para on-device (móvil, navegador, edge).
- No soporta tool calling, agentes, razonamiento multi-step ni otras capacidades de los LLM: es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de noticias y artículos en cantonés en aplicaciones móviles: el modelo sintetiza frases cortas con una latencia de 2,45 veces tiempo real en un iPhone 12 Pro Max, suficiente para reproducir mientras se carga el siguiente fragmento.
- Asistentes de voz on-device para dispositivos de consumo: al ocupar 233 MB y funcionar en CPU, cabe en el almacenamiento de un teléfono o un dispositivo empotrado sin depender de la nube.
- Accesibilidad para personas con discapacidad visual que consumen contenido en cantonés: el TTS puede integrarse en lectores de pantalla o apps de lectura que conviertan texto a jyutping y luego a voz.
- Aprendizaje de cantonés: generación de pronunciaciones de frases de ejemplo para aplicaciones de idiomas, con la ventaja de que el input fonético en jyutping obliga a una representación explícita de los tonos.
- Prototipos en navegador: el repositorio incluye un manifiesto `browser_poc_manifest.json` y grafos ONNX que pueden ejecutarse con ONNX Runtime Web, lo que permite demos de TTS sin backend.
- Sistemas de anuncios o megafonía en comercios de Hong Kong: síntesis local de mensajes pregrabados o dinámicos en cantonés con código mezclado en inglés, sin coste por llamada a API.
- Integración en pipelines de subtitulado o doblaje de bajo coste: conversión de transcripciones a jyutping y síntesis por frases, aceptando la pérdida de calidad en los tonos frente al modelo fp32.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la model card son medidas de velocidad y tamaño, no benchmarks de calidad objetiva:

| Metrica | Original (fp32) | Este repo (int8) |
|---|---|---|
| Descarga de ficheros necesarios para síntesis | 716 MB | 233 MB |
| iPhone 12 Pro Max (A14), ONNX Runtime CPU, prueba de 30 min | 1,2–1,6× tiempo real, estado térmico "serious" | 2,45× tiempo real sostenido, estado térmico "fair" |
| Apple silicon Mac, ONNX Runtime CPU | 6,1× tiempo real | 7,6–8,1× tiempo real |

No se han publicado resultados de benchmarks de calidad (MOS, WER, similitud de hablante) en la información disponible. La valoración cualitativa del autor es que los tonos se mantienen aceptablemente para escucha cotidiana, pero recomienda el modelo original si la fidelidad tonal es prioritaria.

## Requisitos de hardware

- VRAM: no aplica, el modelo está pensado para CPU; no se publican requisitos de VRAM para GPU.
- Almacenamiento: 233 MB para los ficheros necesarios en síntesis (frente a 716 MB del original).
- GPU recomendadas: no disponibles; el modelo se distribuye y valida para ONNX Runtime CPU.
- Cabe en cualquier dispositivo de consumo con al menos ~250 MB libres; validado en iPhone 12 Pro Max (A14) y en Mac con Apple silicon.
- Opciones de despliegue: ONNX Runtime (CPU y presumiblemente Web), con el bucle de referencia `ort_cpu_runtime.py` del SDK canto-tts. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 2,45× tiempo real en iPhone 12 Pro Max y 7,6–8,1× tiempo real en Mac con Apple silicon, según la model card.
- Recomendaciones de ejecución del autor: desactivar el memory arena y los memory patterns de CPU (la caché key/value cambia de tamaño en cada paso) y desactivar el weight prepacking en los grafos que se ejecutan una vez por frase (prefill y códec); los grafos por frame funcionan más rápido con 1–2 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| canto-tts-nano-int8 (este) | no disponible | no disponible | ONNX int8 | Apache 2.0 | Hugging Face, 0 descargas |
| typangaa/canto-tts-nano (original) | no disponible | no disponible | ONNX fp32 | Apache 2.0 | Hugging Face |
| MOSS-TTS-Nano (OpenMOSS) | no disponible | no disponible | no disponible | no disponible | GitHub |

No se dispone de datos de benchmarks que permitan comparar la calidad de estos modelos entre sí, ni de otras alternativas TTS en cantonés con cifras verificables en la información proporcionada.

## Limitaciones y advertencias

- La calidad tonal es inferior a la del modelo fp32; el propio autor recomienda usar el original cuando los tonos sean críticos.
- El muestreo es aleatorio: dos ejecuciones de la misma frase no suenan exactamente igual, con este modelo ni con el original.
- No acepta texto libre: requiere convertir previamente el texto a tokens fonéticos en jyutping con una herramienta G2P como canto-hk-g2p.
- Solo incluye una voz integrada; no hay clonación de voz porque el codificador del códec no se distribuye.
- El manifiesto y los metadatos se copian sin cambios y siguen listando ficheros que no están incluidos (codificador del códec y variantes de grafo no usadas por el camino "fixed"), lo que puede confundir a herramientas que los lean literalmente.
- Los grafos localizan sus ficheros de pesos por ruta relativa: hay que mantener la estructura de carpetas tal cual.
- No es un modelo afiliado ni respaldado por los autores de los modelos originales; es una conversión de terceros.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE para cumplir con la atribución a typangaa y OpenMOSS.
- Riesgo de alucinación no aplica en el sentido de los LLM, pero sí puede producir prosodia incorrecta o pronunciaciones erróneas en frases ambiguas o con jyutping mal generado.

## Enlaces

- Hugging Face: https://huggingface.co/quacklater/canto-tts-nano-int8
- Modelo base: https://huggingface.co/typangaa/canto-tts-nano
- Repositorio MOSS-TTS (OpenMOSS): https://github.com/OpenMOSS/MOSS-TTS
- SDK canto-tts: https://github.com/typangaa/canto-tts
- Herramienta G2P canto-hk-g2p: https://github.com/typangaa/canto-hk-g2p
