# TheStageAI/neutts-multilingual

## Resumen

NeuTTS Multilingual es un modelo de síntesis de voz (text-to-speech) multilingüe diseñado para inferencia completamente en dispositivo (on-device). Lo desarrolla TheStage AI como un empaquetado comprimido y optimizado de la familia de modelos NeuTTS de Neuphonic, y se distribuye a través de los SDK de TheStage para Android y Apple. No es un release oficial de Neuphonic: TheStage AI actúa como integrador que comprime y adapta los pesos originales para ejecutarlos sobre aceleradores móviles.

El modelo resuelve el problema de generar voz natural en tiempo real sin depender de la nube, lo que resulta crítico para aplicaciones móviles con requisitos de privacidad, latencia baja o funcionamiento sin conectividad. Genera audio PCM mono a 24 000 Hz y soporta nueve idiomas: inglés, francés, alemán, español, portugués, japonés, coreano, chino y urdu.

Este es el mayor de los dos modelos multilingües de NeuTTS en los SDK de TheStage; el más pequeño y rápido es `neutts-nano-multilingual`, que es el que cargan las aplicaciones de ejemplo. Los motores están cifrados y solo pueden abrirse mediante el SDK con un token de acceso, por lo que no están pensados para carga directa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS de la familia NeuTTS de Neuphonic; detalles de arquitectura interna no publicados en la información disponible) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los motores se distribuyen comprimidos y optimizados por TheStage AI para NPU de Qualcomm Hexagon y Core ML) |
| Idiomas soportados | Inglés, francés, alemán, español, portugués, japonés, coreano, chino y urdu |
| Licencia | No disponible explícitamente; se indica que aplican los términos de licencia de los modelos NeuTTS de Neuphonic, que deben consultarse antes de uso comercial |
| Formato de pesos | Motores cifrados empaquetados para el SDK (builds por plataforma: `subscription/android/qualcomm_sm8550`…`qualcomm_sm8850`, `subscription/android/hexrt`, `subscription/macos_ios`); no son safetensors ni GGUF de carga directa |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original NeuTTS, el número de parámetros, los datos de entrenamiento ni si hubo etapas de RLHF o ajuste por preferencias. Lo que sí se documenta es la capa de empaquetado de TheStage AI: los pesos se comprimen y se empaquetan en motores cifrados con builds específicos por plataforma y por chip.

Los builds de Android están dirigidos a la NPU Hexagon de Qualcomm, con variantes para Snapdragon 8 Gen 2 (SM8550), 8 Gen 3, 8 Elite y 8 Elite Gen 5, además de un build unificado `hexrt` para todos esos chips. Existe también un build `macos_ios` basado en una exportación Core ML anterior, que no lo carga el SDK de Apple actual. La salida es audio PCM mono a 24 kHz y el modelo soporta voice packs (paquetes de voces) y métricas de duración, tokens por segundo y RTF (real-time factor).

## Capacidades

- Síntesis de voz multilingüe en nueve idiomas: inglés, francés, alemán, español, portugués, japonés, coreano, chino y urdu.
- Generación de audio PCM mono a 24 000 Hz.
- Selección de voz mediante `voice_id` a partir de los voice packs incluidos (por ejemplo, `paul`).
- Selección de idioma independiente de la voz: el parámetro `language` permite fijar el idioma de síntesis; si no se especifica, se usa el idioma propio de la voz.
- Control de reproducibilidad mediante semilla (`seed`) opcional para audio repetible.
- Streaming de audio mediante `infer_stream` en el SDK de Android.
- Soporte de agente de voz (voice agent) según la documentación del SDK de Android.
- Ejecución totalmente en dispositivo, sin llamadas a la nube durante la inferencia.
- Integración mediante SDK nativo para Android (Kotlin) y Flutter, y SDK para Apple.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni procesamiento de visión o audio de entrada; es exclusivamente un modelo de texto a voz.

## Casos de uso

- Asistentes de voz offline en aplicaciones móviles: el modelo sintetiza respuestas habladas enteramente en el dispositivo, lo que permite asistentes funcionales sin conectividad y sin enviar texto del usuario a servidores externos.
- Lectura de contenido en aplicaciones de accesibilidad: integración en lectores de pantalla o apps de lectura que conviertan artículos y notificaciones en audio en el idioma del usuario, con latencia baja gracias a la ejecución en NPU.
- Audiolibros y podcasts generados en el dispositivo: uso de voice packs para mantener una voz consistente a lo largo de capítulos largos y del parámetro `seed` para reproducibilidad entre sesiones.
- Navegación y avisos en tiempo real: síntesis de instrucciones de conducción o alertas con RTF bajo, adecuado para escenarios donde la latencia de red sería inaceptable.
- Aprendizaje de idiomas: generación de pronunciaciones en los nueve idiomas soportados para ejercicios de escucha y repetición, con la posibilidad de cambiar el idioma de síntesis manteniendo una voz concreta.
- Atención al cliente en apps móviles: respuestas de voz pregrabadas dinámicamente para flujos de IVR o soporte dentro de la app, sin coste de inferencia en servidor y con privacidad de los datos del usuario.
- Localización de aplicaciones: un único modelo cubre nueve idiomas, lo que simplifica la generación de locuciones para versiones regionales de una app sin empaquetar varios motores TTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo está diseñado para ejecutarse en aceleradores móviles, no en GPU de escritorio: los builds de Android apuntan a la NPU Hexagon de Qualcomm en Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5.
- Existe un build `macos_ios` basado en Core ML, aunque no lo carga el SDK de Apple actual; para Apple se recomienda `neutts-nano-multilingual`.
- No se dispone de estimaciones de VRAM para GPU de escritorio (A100, H100, RTX 4090) porque el paquete no está orientado a ese tipo de despliegue.
- No se indica si cabe en GPU de consumo; la ejecución documentada es en NPU móvil y Apple Silicon mediante Core ML.
- Despliegue: exclusivamente a través del SDK de TheStage (Android en Kotlin o Flutter, y Apple SDK). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y los motores cifrados no están pensados para carga directa.
- Se requiere un token de acceso creado en `app.thestage.ai`, que se pasa a `initialize` una vez por arranque de la aplicación.
- Latencia y throughput: el modelo expone métricas de `duration`, `tokens_per_second` y `rtf` en la salida, pero no se publican valores concretos en la información disponible.

## Comparativa con modelos similares

| Modelo | Desarrollador | Idiomas | Salida | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NeuTTS Multilingual | TheStage AI (sobre NeuTTS de Neuphonic) | 9 | PCM mono 24 kHz | Android (NPU Hexagon), Core ML | Términos de Neuphonic; no detallados | SDK de TheStage con token |
| neutts-nano-multilingual | TheStage AI (sobre NeuTTS de Neuphonic) | Multilingüe (no detallado) | No disponible | Android y Apple SDK actual | Términos de Neuphonic | SDK de TheStage; cargado en apps de ejemplo |
| NeuTTS (original) | Neuphonic | No disponible en la información | No disponible | No disponible | Términos de Neuphonic | Hugging Face (neuphonic) |

No se dispone de datos de benchmarks ni de especificaciones de parámetros que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los motores están cifrados y solo pueden abrirse mediante el SDK de TheStage con un token de acceso; no es posible cargarlos directamente con herramientas estándar de inferencia.
- La licencia no está detallada en la ficha: se remite a los términos de los modelos NeuTTS de Neuphonic, que deben revisarse antes de cualquier uso comercial.
- No es un release oficial de Neuphonic; TheStage AI es el empaquetador, lo que implica que las actualizaciones y el soporte dependen de TheStage.
- El build de Apple incluido en este repositorio no lo carga el SDK de Apple actual; para iOS y macOS se recomienda el modelo nano.
- La ejecución está limitada a los chips Snapdragon documentados (8 Gen 2 en adelante) y a las plataformas cubiertas por el SDK; no se documenta soporte para GPU de escritorio ni servidores.
- No se publican datos sobre sesgos, riesgo de alucinación acústica ni calidad de pronunciación por idioma; el urdu y otros idiomas menos representados podrían tener un rendimiento inferior, aunque no hay datos que lo confirmen.
- No se documentan límites de longitud de texto de entrada ni de contexto.
- El uso en producción requiere gestionar tokens de acceso y la integración con un SDK propietario, lo que introduce dependencia de un proveedor externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheStageAI/neutts-multilingual
- Modelo nano multilingüe: https://huggingface.co/TheStageAI/neutts-nano-multilingual
- Modelos originales NeuTTS (Neuphonic): https://huggingface.co/neuphonic
- Plataforma TheStage: https://app.thestage.ai
- SDK de Apple: https://github.com/TheStageAI/AppleSDK
- SDK de Android: https://github.com/TheStageAI/AndroidSDK
- Documentación: https://docs.thestage.ai
- Colección de modelos on-device: https://huggingface.co/collections/TheStageAI/ios-android-sdk-69a17f4744db23e25ab48be5
- X de TheStage AI: https://x.com/TheStageAI
- Contacto: contact@thestage.ai
