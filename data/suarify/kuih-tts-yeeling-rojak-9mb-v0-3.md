# Suarify/kuih-tts-yeeling-rojak-9mb-v0.3

## Resumen

kuih-tts-yeeling-rojak-9mb-v0.3 es un modelo de sintesis de voz (TTS) desarrollado por Suarify, publicado en Hugging Face bajo licencia Apache-2.0. Se trata de la version 0.3 de la voz de referencia "Yeeling", disenada para generar habla en un registro "rojak", es decir, mezclando ingles (EN), malayo/bahasa Melayu (BM) y chino mandarin (ZH) dentro de una misma frase. La entrega principal es un grafo ONNX cuantizado en int8 de 9,27 MB, con controles de tono embebidos en el propio grafo.

La relevancia de este modelo reside en su eficiencia y su enfoque en codigo mezclado: con apenas 9,27 MB en int8 y una velocidad de sintesis de aproximadamente 18-27x tiempo real en un solo hilo de CPU, puede embeberse en aplicaciones locales, moviles o entornos sin GPU. La v0.3 mantiene el modelo de voz de la v0.2 (entrenado sobre grabaciones reales de la voz de referencia) y anade dos controles de prosodia: `pitch` (semitones, con valor por defecto +1) y `range` (recorrido de la curva melodica, con valor por defecto 1).

No se dispone de informacion sobre el numero de parametros del modelo, la longitud de contexto ni la composicion exacta del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz exportada a ONNX (arquitectura interna no detallada; el grafo se describe como "sound stage" entrenado con grabaciones reales de la voz de referencia) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (entrada `input_ids` int64 [1,T], donde T es la longitud de la secuencia de fonemas/ids) |
| Tipos de cuantizacion | int8 (ONNX, 9,27 MB) |
| Idiomas soportados | Ingles (EN), malayo/bahasa Melayu (BM) y chino mandarin (ZH), con soporte de codigo mezclado ("rojak") en una misma frase |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo se distribuye como un grafo ONNX cuantizado en int8 de 9,27 MB. La model card indica que la "sound stage" se entrena sobre grabaciones reales de la voz de referencia (Yeeling), y que la v0.3 reutiliza el mismo modelo de voz que la v0.2 anadiendo dos controles dentro del grafo ONNX: `pitch` (float32 [1], en semitonos, con valor por defecto +1) y `range` (float32 [1], recorrido de la curva melodica; 1 es normal, 0.5 mas plano/calmado y 1.5 mas vivaz). El pitch se aplica antes de la etapa de sonido, de modo que la voz se renderiza directamente a la nueva altura y no mediante un efecto de pitch-shift; los sonidos no sonoros no se ven afectados. Con `pitch 0` y `range 1` el resultado es identico a la v0.2.

Las entradas del grafo son `input_ids` (int64 [1,T], ids del vocabulario v1.1 tras una capa local), `speed` (float32 [1]; 1 es normal, >1 mas rapido), `pitch` (float32 [1]; semitonos arriba/abajo, por defecto +1) y `range` (float32 [1]). La salida es audio mono a 24 kHz. No se especifica en la informacion disponible la arquitectura interna concreta (transformer, difusion, flow matching, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles, malayo/bahasa Melayu y chino mandarin, incluyendo mezcla de los tres idiomas ("rojak") dentro de una misma frase.
- Control de velocidad mediante la entrada `speed` (1 = normal, >1 = mas rapido).
- Control de tono mediante la entrada `pitch` en semitonos, con valor por defecto +1; los sonidos no sonoros no se modifican.
- Control de la curva melodica mediante la entrada `range` (1 = normal, 0.5 = mas plano/calmado, 1.5 = mas vivaz).
- Renderizado del pitch antes de la etapa de sonido, sin efecto de pitch-shift.
- Ejecucion en ONNX Runtime sobre CPU, con salida de audio mono a 24 kHz.
- Procesamiento de texto de entrada con herramientas de segmentacion y fonemizacion (la model card menciona `misaki==0.9.4`, segmentacion mandarin y herramientas de fonemas mandarin).
- No se mencionan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Sintesis de voz local en aplicaciones de escritorio o movil: el grafo ONNX int8 de 9,27 MB puede embeberse y ejecutarse en CPU sin GPU, con una velocidad reportada de 18-27x tiempo real en un solo hilo, adecuado para asistentes offline.
- Atencion al cliente multilingue en Malasia o Singapur: el modelo esta disenado para frases mezcladas EN/BM/ZH, lo que permite generar respuestas habladas que alternan idiomas como lo hace un hablante real (por ejemplo, "...check一下, kalau boleh, I call you back later lah").
- Locuciones para IVR y avisos telefonicos en entornos con recursos limitados: la salida a 24 kHz mono y la baja huella de memoria facilitan el despliegue en servidores modestos o dispositivos embebidos.
- Accesibilidad (lectura de texto en voz alta): el control de `speed` permite adaptar la velocidad de lectura y el control de `pitch`/`range` ajustar la prosodia para distintos usuarios o preferencias.
- Generacion de contenido y doblaje de prototipos: el control de `range` (0.5 mas calmo, 1.5 mas vivaz) y `pitch` (hasta aproximadamente +/-4 semitonos para mantener el timbre de la voz de referencia) permiten variar la interpretacion de un mismo guion sin reentrenar.
- Pruebas de integracion y CI: al ser un grafo ONNX autocontenido con dependencias ligeras (`onnxruntime`, `soundfile`, `numpy`), puede ejecutarse en pipelines automatizados para validar textos y prosodia antes de generar audios finales.
- Investigacion en TTS de bajo coste y code-switching: el modelo sirve como referencia para estudiar sintesis de voz multilingue en modelos de menos de 10 MB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es que el modelo genera audio a aproximadamente 18-27 veces tiempo real en un solo hilo de CPU, con salida a 24 kHz mono y pesos int8 de 9,27 MB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un ONNX int8 de 9,27 MB, la huella de memoria es muy reducida y no requiere GPU.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque no es necesario; funciona tambien en CPU.
- Opciones de despliegue: ONNX Runtime (dependencias indicadas en la model card: `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4` y herramientas de segmentacion/fonemas mandarin). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS ONNX.
- Latencia y throughput estimados: aproximadamente 18-27x tiempo real en un solo hilo de CPU (dato proporcionado por el autor).
- Salida de audio: 24 kHz mono.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la informacion proporcionada para realizar una comparativa rigurosa con otros modelos TTS. Se indica "no disponible".

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kuih-tts-yeeling-rojak-9mb-v0.3 | no disponible | no disponible | EN, BM, ZH (code-switching) | Apache-2.0 | ONNX int8 (9,27 MB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte que el pitch debe mantenerse dentro de aproximadamente +/-4 semitonos para conservar el timbre de la voz de referencia; fuera de ese rango la voz puede degradarse.
- El valor por defecto de `pitch` es +1 semitono, lo que implica que con los ajustes por defecto la voz no es identica a la v0.2; para reproducir la v0.2 hay que usar `pitch 0` y `range 1`.
- La model card no detalla sesgos conocidos, tasas de alucinacion ni limitaciones de contexto; no hay informacion disponible al respecto.
- La licencia es Apache-2.0 para pesos y codigo de ejecucion, pero la model card indica que pueden aplicarse licencias upstream adicionales (por ejemplo, CC BY-SA 4.0 para lexicos de Wiktionary o hokkien, o CC BY 4.0 para fuentes cantonenses); los terminos completos y creditos estan en el repositorio GitHub `suarify/kuih-tts` (ficheros `LICENSE` y `NOTICE`).
- El modelo se ofrece "AS IS", sin garantia de ningun tipo, expresa o implicita, y Suarify no asume responsabilidad por ningun uso del mismo.
- No se especifica la arquitectura interna, el numero de parametros ni el dataset de entrenamiento, lo que limita la evaluacion tecnica detallada.
- El repo aparece con 0 descargas y 1 like en el momento de la consulta, y el tamano del repo se informa como 0.0 GB, lo que puede reflejar datos de metadatos incompletos.
- El pipeline de Hugging Face aparece como "no disponible" y los idiomas como "no disponibles" en los metadatos, aunque la model card si describe EN/BM/ZH.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-9mb-v0.3
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-9mb-v0.3/resolve/main/samples/L1.wav (y el resto de muestras L1, M2, N1-N5, X2, X6, Z1 en la carpeta `samples/` del repositorio)
