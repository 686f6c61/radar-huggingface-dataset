# TheStageAI/wake-word

## Resumen

TheStageAI/wake-word es un detector de palabra de activación (wake word) para el agente de voz de TheStage, empaquetado por TheStage AI. No es un modelo de lenguaje generativo, sino un clasificador de audio que reconoce una frase fija concreta y permite que un agente de voz permanezca en estado de espera (`sleeping`) hasta que se pronuncia dicha frase. Sigue el diseño de openWakeWord, del que es un derivado empaquetado y optimizado para ejecución en dispositivo.

El pipeline completo ocupa aproximadamente 3 MB y se compone de tres etapas: un espectrograma mel, un modelo de embeddings de voz y un clasificador pequeño entrenado para una única frase. La entrada es audio mono a 16 kHz y la salida es una probabilidad de detección entre 0 y 1, con umbral por defecto de 0,5. Se ejecuta en CPU o NPU, con builds específicos para Android (CPU portable y NPU Hexagon de Qualcomm Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5) y una exportación Core ML para el SDK de Apple.

Su relevancia es práctica: cubre el caso de uso de activación por voz en dispositivos móviles con inferencia totalmente local, sin enviar audio a la nube. El repositorio es el bundle de ejemplo que usan las apps de prueba del SDK; para una frase propia, el autor indica que debe entrenarse un clasificador con openWakeWord y pasar ese bundle en su lugar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: espectrograma mel + modelo de embeddings de voz + clasificador pequeño (diseño openWakeWord) |
| Parametros totales | no disponible (el pipeline completo ocupa aproximadamente 3 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de audio, no modelo de secuencia de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (depende de la frase entrenada; el bundle de ejemplo no especifica idioma) |
| Licencia | no disponible en la model card; se remite a las condiciones de licencia de openWakeWord |
| Formato de pesos | ONNX (melspectrogram.onnx, embedding_model.onnx, classifier.onnx); builds empaquetados por plataforma y Core ML para Apple |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de openWakeWord: primero se calcula un espectrograma mel a partir de audio mono a 16 kHz; después un modelo de embeddings de voz transforma esa representación en un embedding; finalmente un clasificador pequeño, entrenado para una frase concreta, produce una probabilidad de detección. Cada clasificador reconoce una única frase fija, por lo que no es un modelo generalista de reconocimiento de voz ni de clasificación de audio abierta.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables en este tipo de clasificador). El autor remite explícitamente al proyecto openWakeWord para los términos de licencia y para el procedimiento de entrenamiento de clasificadores propios. Los motores incluidos en el repositorio están cifrados y se descargan, cachean y abren a través del SDK; no están pensados para cargarse directamente.

## Capacidades

- Detección de palabra de activación para una frase fija por clasificador, con salida de probabilidad entre 0 y 1.
- Umbral de detección configurable (por defecto 0,5) para ajustar sensibilidad y falsos positivos.
- Ejecución totalmente en dispositivo, en CPU o NPU, sin dependencia de la nube para la inferencia.
- Integración con el agente de voz del SDK de Android mediante el campo `wake_word`, que habilita el estado de espera `sleeping`.
- Modos de inicio de turno: `VAD_WAKE_WORD` (la palabra de activación despierta al agente) y `VAD_SPEAKER_ID_WAKE_WORD` (solo se acepta la palabra de activación del hablante enrolado).
- Emisión de un evento `wake_word` con la probabilidad `prob` en cada detección.
- Builds optimizados para NPU Hexagon de Qualcomm Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5, además de CPU portable para Android.
- Exportación Core ML para el SDK de Apple, aunque la palabra de activación no forma parte de la versión actual de dicho SDK.
- No incluye generación de texto, razonamiento, código, matemáticas, visión ni tool calling: es exclusivamente un clasificador de audio.

## Casos de uso

- Activación manos libres de un agente de voz en apps Android: el agente permanece en estado `sleeping` y solo comienza a escuchar tras detectar la frase, lo que reduce consumo y evita capturar audio continuo.
- Asistentes de voz en dispositivos móviles con procesamiento local: al ejecutarse en CPU o NPU del propio teléfono, el audio no sale del dispositivo durante la fase de activación, lo que simplifica el cumplimiento de privacidad.
- Integración en apps Flutter mediante el SDK de Android: basta con configurar `'wake_word': 'TheStageAI/wake-word'` y ajustar el umbral para habilitar la activación por voz en la interfaz.
- Control por voz de bajo consumo en dispositivos con Snapdragon: los builds para Hexagon NPU permiten delegar la detección en hardware especializado y reservar la CPU para otras tareas.
- Filtrado previo en pipelines de voz: como etapa de gatekeeping antes de un reconocedor de voz o un modelo de lenguaje, evita activar componentes más costosos hasta que se pronuncia la frase.
- Prototipado y pruebas de integración del SDK: al ser el bundle de ejemplo que usan las apps de prueba de TheStage, sirve para validar el flujo completo de agente de voz antes de entrenar una frase propia.
- Escenarios de activación restringida por hablante: con el modo `VAD_SPEAKER_ID_WAKE_WORD`, solo el hablante enrolado puede despertar al agente, útil en dispositivos compartidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el pipeline completo ocupa aproximadamente 3 MB y está diseñado para ejecutarse en CPU o NPU de dispositivos móviles.
- GPU recomendadas: no aplica; no se menciona soporte de GPU en la model card.
- NPU soportadas: Hexagon de Qualcomm Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5, mediante builds específicos (`qualcomm_sm8550` a `qualcomm_sm8850`, `hexrt`).
- Apple: exportación Core ML para macOS/iOS en `subscription/macos_ios`, aunque la palabra de activación no forma parte de la versión actual del SDK de Apple.
- Cabe en cualquier dispositivo móvil moderno; no requiere GPU de escritorio ni aceleradores dedicados.
- Opciones de despliegue: SDK de Android de TheStage (builds CPU y NPU), SDK de Apple (Core ML) y los tres modelos ONNX fuente. Los motores del repositorio están cifrados y deben abrirse a través del SDK con un token de acceso de app.thestage.ai.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Frase | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TheStageAI/wake-word | Detector de wake word on-device (openWakeWord empaquetado) | Pipeline de aproximadamente 3 MB | Fija por clasificador | no disponible (remite a openWakeWord) | Hugging Face, acceso mediante SDK con token |
| openWakeWord | Detector de wake word on-device | no disponible en la información proporcionada | Fija por clasificador | Según el proyecto original | Código y modelos en GitHub |
| Alternativas comerciales de wake word | Detectores propietarios integrados en plataformas de voz | no disponible | Configurable por proveedor | Propietaria | Sujetas a contrato con el proveedor |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Cada clasificador reconoce una única frase fija; el bundle de ejemplo no es un detector genérico ni configurable a otra frase sin reentrenar.
- Los motores incluidos están cifrados y no están pensados para cargarse directamente; requieren el SDK y un token de acceso obtenido en app.thestage.ai.
- La licencia no está especificada en la model card; el autor remite a los términos de openWakeWord, por lo que debe verificarse antes de un uso comercial.
- La exportación Core ML existe, pero la palabra de activación no forma parte de la versión actual del SDK de Apple, lo que limita su uso en iOS/macOS por ahora.
- El umbral por defecto de 0,5 debe ajustarse por modelo y entorno; no se documentan tasas de falsos positivos ni de falsos negativos.
- No se detallan sesgos, comportamiento multilingüe ni robustez ante ruido, acentos o micrófonos distintos.
- Al ser un clasificador de audio, no ofrece generación de texto ni razonamiento; cualquier expectativa en ese sentido es un error de categoría.
- No se han publicado benchmarks en la información disponible, por lo que no puede compararse su precisión con alternativas de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheStageAI/wake-word
- Proyecto original openWakeWord: https://github.com/dscripka/openWakeWord
- Plataforma TheStage: https://app.thestage.ai
- SDK de Apple: https://github.com/TheStageAI/AppleSDK
- SDK de Android: https://github.com/TheStageAI/AndroidSDK
- Documentación: https://docs.thestage.ai
- Colección de modelos on-device iOS/Android: https://huggingface.co/collections/TheStageAI/ios-android-sdk-69a17f4744db23e25ab48be5
- TheStage AI en X: https://x.com/TheStageAI
- Contacto: contact@thestage.ai
