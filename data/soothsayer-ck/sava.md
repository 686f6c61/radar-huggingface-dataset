# Soothsayer-CK/sava

## Resumen
SAVA es un detector de actividad de voz (voice-activity-detection, VAD) desarrollado originalmente por Inworld (inworld/sava) y redistribuido aqui en formato GGUF por el usuario Soothsayer-CK. El modelo resuelve el problema de segmentar audio y determinar que fragmentos contienen voz humana frente a silencio, ruido o audio no vocal, una tarea previa habitual en pipelines de reconocimiento automatico del habla (ASR), diarizacion de hablantes y agentes conversacionales por voz.

Esta copia concreta es una conversion a GGUF en precision de 16 bits (fichero sava-F16.gguf, 45,2 MB) pensada para ser consumida por el proyecto Soothsayer Saga, que la descarga directamente desde este repositorio. Se presenta como alternativa a Silero VAD. El modelo base tiene 22.394.162 parametros segun los metadatos del Hub y la licencia es Apache-2.0, heredada del original.

La relevancia actual radica en que los detectores de voz ligeros son componentes criticos en aplicaciones de voz en tiempo real: permiten activar o detener la escucha de un asistente, reducir el coste de transcripcion descartando audio no vocal y mejorar la latencia percibida. Al estar en GGUF, puede integrarse en runtimes de inferencia locales con C/C++ o Python sin depender de frameworks pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de deteccion de actividad de voz; arquitectura interna no especificada en la model card) |
| Parametros totales | 22.394.162 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (16-bit float) en el fichero proporcionado; no se listan otras cuantizaciones |
| Idiomas soportados | no disponible (deteccion de voz, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna del modelo base inworld/sava ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico documentado es el proceso de conversion realizado por el autor de esta copia: transformacion a formato GGUF en precision de 16 bits, con un unico fichero de 45,2 MB y un fichero SHA256SUMS para verificacion de integridad.

El pipeline declarado es voice-activity-detection, lo que indica que el modelo emite predicciones de actividad vocal sobre fragmentos de audio, no transcripciones ni texto. No se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa ni similares) en la informacion disponible.

## Capacidades
- Deteccion de actividad de voz: clasifica fragmentos de audio como voz o no voz.
- Segmentacion de audio: util para delimitar turnos de habla y silencios.
- Preprocesado para pipelines ASR: filtra audio no vocal antes de la transcripcion.
- Integracion en runtimes GGUF: compatible con herramientas que cargan este formato.
- Uso en agentes conversacionales: alternativa a Silero VAD para activacion por voz.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo generativo de texto).
- Capacidades multilingues: no aplicables; la deteccion de voz no depende del idioma.
- Capacidades especiales (vision, audio generativo, thinking mode): no disponibles.

## Casos de uso
- Activacion de asistentes de voz: el modelo detecta cuando el usuario empieza a hablar y dispara la grabacion, evitando procesar silencio o ruido de fondo y reduciendo el consumo de CPU y de cuota de transcripcion.
- Preprocesado de pipelines ASR: se inserta antes del motor de reconocimiento (por ejemplo Whisper) para recortar segmentos sin voz y disminuir el coste computacional y las alucinaciones del ASR sobre silencios.
- Diarizacion y segmentacion de reuniones: combinado con un motor de diarizacion, delimita turnos de habla en grabaciones largas antes de asignar hablantes.
- Agentes conversacionales por voz en local: al estar en GGUF y pesar 45,2 MB, puede desplegarse en dispositivos con recursos limitados para gestionar la escucha continua de un asistente.
- Telefonia y atencion al cliente automatizada: filtra llamadas o tramos sin voz antes de enviar audio a un sistema de transcripcion o a un agente de IA, ahorrando ancho de banda y computo.
- Control de calidad de grabaciones: deteccion automatica de fragmentos con voz en archivos de audio para indexacion, busqueda o recorte de contenido.
- Integracion en Soothsayer Saga: uso previsto por el propio autor como segundo VAD junto a Silero dentro de su proyecto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el fichero GGUF F16 ocupa 45,2 MB, por lo que la huella de memoria es minima (decenas de MB, muy por debajo de 1 GB incluyendo buffers de audio).
- GPU recomendadas: no se requieren GPU; el modelo es lo bastante pequeno para ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es sobrada si se desea aceleracion.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en Raspberry Pi o dispositivos embebidos.
- Opciones de despliegue: runtimes compatibles con GGUF (llama.cpp y derivados); no se documentan integraciones especificas con vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soothsayer-CK/sava (esta copia) | 22.394.162 | no disponible | VAD | Apache-2.0 | GGUF en Hugging Face |
| inworld/sava (original) | 22.394.162 (segun metadatos de esta copia) | no disponible | VAD | Apache-2.0 | Hugging Face |
| Silero VAD | no disponible | no disponible | VAD | no disponible en esta ficha | Referenciado en la model card como alternativa |

El unico comparable mencionado explicitamente en la model card es Silero VAD, que el autor presenta como el detector de voz principal y SAVA como segundo detector. No se dispone de datos de parametros, contexto ni rendimiento de Silero en la informacion proporcionada.

## Limitaciones y advertencias
- Esta copia no es trabajo de Soothsayer Saga ni cuenta con el aval de Inworld; el autor original no respalda esta redistribucion.
- Solo se ofrece una cuantizacion F16; no hay variantes Q4, Q5 u otras que reduzcan aun mas el tamano.
- No se documentan sesgos conocidos, tasas de alucinacion ni umbrales de decision recomendados.
- No se especifican condiciones de audio (frecuencia de muestreo, duracion de ventana, nivel de ruido) bajo las que el modelo fue entrenado o evaluado.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar el fichero LICENSE incluido y las condiciones del modelo base original.
- Al ser un modelo de deteccion de voz, no genera texto ni mantiene contexto conversacional; no debe emplearse para tareas generativas.
- La informacion disponible es escasa: faltan datos de arquitectura, entrenamiento y evaluacion, lo que limita la confianza para produccion sin una validacion propia.

## Enlaces
- Repositorio de esta copia: https://huggingface.co/Soothsayer-CK/sava
- Modelo base original: https://huggingface.co/inworld/sava
