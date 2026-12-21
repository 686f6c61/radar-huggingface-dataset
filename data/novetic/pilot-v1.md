# novetic/pilot-v1

## Resumen

Pilot V1 es una red acústica experimental de 183.664 parámetros desarrollada por novetic que clasifica comandos de voz en inglés a partir de un segundo de audio mono a 16 kHz. No es un modelo de lenguaje ni un sistema de reconocimiento de voz general: mapea directamente la señal de audio a ocho clases de acción (SCROLL_UP, SCROLL_DOWN, PAN_LEFT, PAN_RIGHT, START, STOP, YES, NO) sin transcripción intermedia, sin inferencia en la nube y sin LLM.

El modelo está pensado para ejecutarse en CPU de forma local y se acompaña de una demo de escritorio para Windows que traduce las predicciones en mensajes de rueda de ratón vertical y horizontal. La clasificación es independiente de la demo opcional de voz conversacional, que delega en un modelo externo (LiquidAI LFM2.5-Audio-1.5B) y que el propio autor describe como experimental e inestable.

Su relevancia es acotada pero clara: demuestra que un clasificador de palabras clave de menos de 200.000 parámetros puede alcanzar un 97,3 % de top-1 en evaluación speaker-disjoint sobre Google mini Speech Commands, con un umbral de abstención a 0,85 que eleva la precisión al 99,2 % en los clips aceptados. Es un caso de estudio útil sobre keywording spotting de bajo coste, no un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red acústica (detalle de capas no disponible) |
| Parametros totales | 183.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 1 segundo a 16 kHz mono (entradas de 0,1 a 1 segundo, rellenadas por la derecha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors, PyTorch |
| Pipeline | audio-classification |
| Clases de salida | 8 (SCROLL_UP, SCROLL_DOWN, PAN_LEFT, PAN_RIGHT, START, STOP, YES, NO) |
| Dataset de entrenamiento | google/speech_commands (mini Speech Commands) |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

La model card describe Pilot V1 como una red acústica de 183.664 parámetros que mapea directamente un segundo de audio mono a 16 kHz a ocho clases de acción. No se especifica en la información disponible el tipo de capas (convolucionales, recurrentes o híbridas), ni la composición exacta del dataset más allá de la referencia a Google mini Speech Commands.

El entrenamiento utilizó 6.315 clips de 1.394 hablantes, con selección de la época 20 sobre 760 clips de validación. El conjunto de test es speaker-disjoint y contiene 187 hablantes distintos. El autor indica que se eliminaron duplicados exactos durante el entrenamiento, aunque el detalle completo del preprocesado no está disponible. No se menciona uso de RLHF, DPO ni ajuste por refuerzo. El modelo no incorpora clase de "palabra desconocida" aprendida; la abstención se implementa en tiempo de ejecución mediante un umbral sobre la puntuación softmax (0,85) y un filtro de señales muy silenciosas.

## Capacidades

- Clasificación de comandos de voz en inglés sobre audio mono de 16 kHz, 16 bits PCM, con clips de 0,1 a 1 segundo (rellenado por la derecha si son más cortos).
- Ocho clases de acción: SCROLL_UP, SCROLL_DOWN, PAN_LEFT, PAN_RIGHT, START, STOP, YES y NO.
- Inferencia local en CPU sin transcripción intermedia, sin nube y sin LLM.
- Abstención por umbral: el runtime descarta señales muy silenciosas o predicciones con puntuación superior a 0,85.
- Demo de escritorio en Windows que traduce predicciones en mensajes de rueda de ratón vertical y horizontal, con disparo manual mediante F8 y cancelación con Esc.
- Captura de micrófono de hasta 1,4 segundos con parada temprana tras unos 140 ms de silencio y selección del segundo más energético.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni capacidades multilingües.
- La respuesta de voz opcional (speech-to-speech) no forma parte del checkpoint: se delega en LiquidAI LFM2.5-Audio-1.5B y el autor la califica de experimental e inestable.

## Casos de uso

- Control por voz de desplazamiento en escritorio Windows: la demo `desktop.py` convierte "up", "down", "left" y "right" en mensajes de rueda de ratón vertical y horizontal sobre la ventana en primer plano. Es adecuado por su latencia baja en CPU y su huella de 183.664 parámetros, aunque el propio autor advierte de que algunos programas ignoran esos mensajes.
- Prototipado de keyword spotting en investigación: el modelo sirve como línea base reproducible (script `train.py`, dataset mini Speech Commands con checksum verificado) para comparar arquitecturas acústicas pequeñas en evaluación speaker-disjoint.
- Activación de acciones puntuales en aplicaciones de accesibilidad: comandos "go", "stop", "yes" y "no" pueden mapearse a arranque, parada o confirmación de un flujo controlado, siempre con el umbral de abstención a 0,85 y sin uso desatendido.
- Filtro de disparo en pipelines de automatización local: el modelo puede actuar como primera etapa que decide si una captura contiene una palabra clave antes de invocar un componente más costoso, dado que la inferencia cabe en CPU y no requiere red.
- Evaluación de robustez acústica en entornos sintéticos: el repositorio incluye `synthetic-tests.json` con 24 clips de comando y 24 de palabras no relacionadas generadas con tres voces de Windows, útil para medir tasas de falsa activación antes de desplegar.
- Docencia y demostración de clasificación de audio con SafeTensors: el ejemplo `Pilot().predict(read_pcm("command.wav"))` muestra un flujo mínimo de carga local de pesos sin código remoto, adecuado para talleres de audio con PyTorch.
- Integración como módulo de voz en asistentes de escritorio experimentales: el checkpoint puede alimentar un enrutador de acciones discretas (scroll, pan, start, stop) mientras un modelo de lenguaje separado gestiona el diálogo, ya que el autor separa explícitamente ambas responsabilidades.

## Benchmarks y rendimiento

Evaluación speaker-disjoint sobre Google mini Speech Commands, con 6.315 clips de entrenamiento (1.394 hablantes), 760 clips de validación (época 20 seleccionada) y un test de 187 hablantes separados:

| Medida | Resultado |
|---|---:|
| Top-1 antes de abstención | 874/898 (97,3 %) |
| Clips con puntuación ≥ 0,85 | 853/898 (95,0 %) |
| Correctos entre los clips aceptados | 846/853 (99,2 %) |

Prueba sintética adicional con tres voces de Windows, cada comando y ocho palabras no relacionadas por voz:

| Medida | Resultado |
|---|---:|
| Clips de comando con acción correcta | 24/24 |
| Clips no relacionados con falsa activación | 7/24 |

El autor advierte de que esta prueba sintética es demasiado pequeña para establecer una tasa de falsa activación en el mundo real y que no se reclama cobertura de acentos, robustez frente a ruido ni certificación de seguridad. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU. Con 183.664 parámetros, la huella de pesos es del orden de cientos de kilobytes en safetensors, aunque el tamaño exacto no está disponible.
- GPU recomendadas: no disponibles; no se documenta soporte GPU ni requisitos de VRAM.
- Compatibilidad con GPU de consumo: no se indica; el caso de uso declarado es CPU local.
- Opciones de despliegue: ejecución directa con Python 3.11 o 3.12 mediante `pilot.py` y `desktop.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La demo de micrófono captura hasta 1,4 segundos con parada temprana tras unos 140 ms de silencio, pero no se publican cifras de latencia de inferencia.
- La demo de voz opcional requiere Windows x64 con WSL Ubuntu-24.04, una unidad local accesible bajo `/mnt` y aproximadamente 1,1 GB de descargas para los cuatro componentes Q4_0 y el runner de Ubuntu x64.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, el propio autor cita LiquidAI LFM2.5-Audio-1.5B como modelo externo para la respuesta de voz opcional, pero no se ofrecen datos comparativos de rendimiento, parámetros ni licencia frente a Pilot V1.

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| novetic/pilot-v1 | 183.664 | 1 s de audio a 16 kHz | Clasificación de 8 comandos de voz | no disponible | Hugging Face |
| LiquidAI LFM2.5-Audio-1.5B | 1,5 B (según nombre) | no disponible | Speech-to-speech | Licencia Liquid (enlazada en el repo upstream) | Hugging Face (GGUF) |
| Alternativas de keyword spotting | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue productivo.
- El score softmax no está calibrado y no existe una clase aprendida de palabra desconocida: otras palabras, conversación y ruido pueden activar comandos.
- En la prueba sintética, 7 de 24 clips no relacionados produjeron una predicción de acción falsa; el autor indica que tres clips sintéticos no relacionados provocaron predicciones direccionales.
- No es apto para escucha continua ni uso desatendido; el propio autor lo desaconseja explícitamente.
- El comando de parada por voz no debe usarse como control de seguridad.
- "Yes" y "no" no deben emplearse para conceder permisos.
- La demo de escritorio solo emite mensajes de rueda vertical y horizontal; algunos programas los ignoran, los cambios de foco y las ventanas no relacionadas bajo el puntero bloquean el envío, y un mensaje ya entregado no se puede deshacer automáticamente.
- La respuesta de voz opcional es experimental e inestable: el autor informa de que la prueba Q4 produjo ruido casi silencioso pese a un texto correcto.
- Solo soporta inglés y no se ha evaluado la cobertura de acentos ni la robustez frente a ruido.
- El modelo no entiende tareas de escritorio arbitrarias, no interpreta capturas de pantalla ni pulsa botones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja una adopción nula y ausencia de validación externa.
- El contenido de la model card aparece truncado en la información disponible ("Training removed exact duplica..."), por lo que el detalle completo del preprocesado no puede verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/novetic/pilot-v1
- Dataset mini Speech Commands (TensorFlow): https://www.tensorflow.org/tutorials/audio/simple_audio
- Dataset Speech Commands (ZIP): https://storage.googleapis.com/download.tensorflow.org/data/mini_speech_commands.zip
- Paper Speech Commands (arXiv:1804.03209): https://arxiv.org/abs/1804.03209
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
- Modelo upstream de voz (LiquidAI LFM2.5-Audio-1.5B-GGUF): https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B-GGUF
- Licencia Liquid: https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B-GGUF/blob/main/LICENSE
