# TheStageAI/neutts

## Resumen

TheStageAI/neutts es un paquete de motores de síntesis de voz (text-to-speech) para inferencia en dispositivo, derivado del modelo NeuTTS Nano de Neuphonic y comprimido por TheStage AI. No se trata de un modelo entrenado desde cero, sino de una exportación cuantizada y empaquetada del modelo base `neuphonic/neutts-nano`, orientada a su ejecución local en teléfonos Android con NPU Hexagon (Qualcomm Snapdragon) y, en una build anterior, en Apple Silicon mediante Core ML. El paquete se distribuye cifrado y se consume exclusivamente a través de los SDK propietarios de TheStage AI, no mediante librerías de inferencia estándar.

El modelo resuelve el problema de generar voz en inglés con latencia baja y sin conexión, manteniendo los datos de audio en el dispositivo. Es la variante monolingüe en inglés y basada en fonemas de la familia NeuTTS; para nueve idiomas y packs de voces existe una variante separada, `neutts-nano-multilingual`. La salida es PCM mono a 24 000 Hz.

Es relevante ahora porque el despliegue de TTS en móvil exige compromisos duros entre calidad, consumo energético y privacidad, y este paquete ofrece builds específicos por SoC (Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5) más una build genérica `hexrt` para la NPU Hexagon. La licencia no es abierta: se hereda de NeuTTS Nano y el acceso requiere un token de la plataforma TheStage.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base NeuTTS Nano de Neuphonic, basado en fonemas; detalles internos no publicados en esta ficha) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el paquete se describe como "comprimido"; no se detalla el esquema) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other`, heredada de NeuTTS Nano (`neutts-nano`); consultar la página del modelo original antes de uso comercial |
| Formato de pesos | Motores cifrados propietarios (no safetensors ni GGUF); builds por plataforma en `subscription/android/*` y `subscription/macos_ios` |
| Frecuencia de salida | 24 000 Hz, PCM mono |
| Voces | Packs de voz incluidos en el bundle (por ejemplo, `dave`); no se admiten packs de voz externos |
| Plataformas | Android (NPU Hexagon: SM8550, SM8650, SM8750, SM8850 y build `hexrt`); Apple (build Core ML anterior, no incluida en la release actual del SDK Apple) |
| Tamaño del repositorio | 18,8 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna en la documentación proporcionada. El modelo base es NeuTTS Nano de Neuphonic, descrito en esta ficha como un TTS basado en fonemas, lo que implica una etapa de conversión de texto a fonemas previa a la síntesis acústica. No se detallan el número de parámetros, la composición del dataset, el número de tokens de entrenamiento ni si hubo ajuste por RLHF o DPO.

La innovación de esta distribución no está en el entrenamiento, sino en la compilación y el empaquetado: TheStage AI genera builds específicos para la NPU Hexagon de Qualcomm y para Core ML en Apple Silicon, de modo que el SDK selecciona automáticamente la build adecuada para el dispositivo. Los motores están cifrados y se descargan, cachean y abren a través del SDK; no están pensados para cargarse directamente con herramientas de inferencia convencionales.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con salida PCM mono a 24 kHz.
- Síntesis basada en fonemas, lo que facilita un control predecible de la pronunciación en inglés.
- Inferencia completamente local en el dispositivo, sin envío de texto ni audio a servidores.
- Selección automática de build según el SoC del teléfono (Snapdragon 8 Gen 2 a 8 Elite Gen 5) o build genérica para NPU Hexagon.
- Voces predefinidas incluidas en el bundle (por ejemplo, `dave`); no admite packs de voz externos.
- Integración mediante API Kotlin (`NeuTTS`, `generate`, `prefetch_model`) en el SDK Android de TheStage AI.
- No se documentan capacidades de clonación de voz, control de emoción, SSML, tool calling ni razonamiento multi-paso.

## Casos de uso

- Lectura de notificaciones y mensajes en aplicaciones Android: el motor se ejecuta en la NPU Hexagon con una latencia baja y sin conexión, adecuado para leer contenido entrante en segundo plano sin consumir la CPU principal.
- Asistentes de voz sin conexión: al procesarse todo en el dispositivo, permite construir asistentes que funcionan en modo avión o en entornos con conectividad limitada, sin exponer el texto del usuario a un servidor.
- Accesibilidad para personas con discapacidad visual: lectura de pantalla y de documentos con una voz natural en inglés, manteniendo la privacidad del contenido leído.
- Aplicaciones de aprendizaje de idiomas: reproducción de frases en inglés con pronunciación consistente gracias al enfoque basado en fonemas, útil para ejercicios de escucha y repetición.
- Audioguías y contenido turístico offline: generación de narraciones en inglés dentro de una app móvil sin depender de una API en la nube, con coste marginal por inferencia nulo.
- Prototipado de interfaces conversacionales en móvil: integración rápida mediante el SDK Android para validar flujos de voz antes de invertir en infraestructura de TTS en servidor.
- Privacidad en entornos regulados: aplicaciones que no pueden enviar audio o texto a terceros pueden generar voz localmente, aunque deben verificarse los términos de licencia antes de un despliegue comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en NPU móvil y en Apple Silicon, no en GPU de escritorio.
- Android: builds para Qualcomm Snapdragon 8 Gen 2 (SM8550), 8 Gen 3 (SM8650), 8 Elite (SM8750) y 8 Elite Gen 5 (SM8850), ejecutando en la NPU Hexagon; build `hexrt` única para todos estos chips.
- Apple: build Core ML anterior en `subscription/macos_ios`; la release actual del SDK Apple distribuye en su lugar `neutts-nano-multilingual`.
- GPU de escritorio (A100, H100, RTX 4090): no soportadas por este paquete; los motores son específicos de plataforma y están cifrados.
- Opciones de despliegue: exclusivamente los SDK de TheStage AI (Android SDK en Kotlin, Apple SDK); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la documentación proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Despliegue | Licencia | Contexto / parámetros | Notas |
|---|---|---|---|---|---|
| TheStageAI/neutts | Inglés | NPU Hexagon (Android), Core ML (Apple) | `other` (NeuTTS Nano) | No disponible | Paquete cifrado, solo vía SDK TheStage |
| TheStageAI/neutts-nano-multilingual | Nueve idiomas | NPU Hexagon (Android), Core ML (Apple) | `other` (NeuTTS Nano) | No disponible | Variante multilingüe con packs de voz |
| neuphonic/neutts-nano | Inglés | Genérico (según model card original) | `neutts-nano` | No disponible | Modelo base sin compilar; requiere revisar su model card |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; para otros idiomas es necesario usar `neutts-nano-multilingual`.
- No admite packs de voz externos: las voces vienen fijadas en el bundle, lo que limita la personalización.
- Los motores están cifrados y no pueden cargarse directamente; el uso está atado a los SDK de TheStage AI y a un token de acceso de `app.thestage.ai`.
- La licencia es `other` y hereda los términos de NeuTTS Nano; es imprescindible leer la licencia del modelo original antes de cualquier uso comercial.
- No es una release oficial de Neuphonic; el paquete lo produce TheStage AI.
- No hay información pública sobre sesgos, tasas de alucinación o calidad subjetiva de la voz en esta ficha.
- La build para Apple no forma parte de la release actual del SDK Apple, por lo que en macOS/iOS debe usarse la variante multilingüe.
- El repositorio ocupa 18,8 GB, lo que implica un coste de descarga y almacenamiento considerable para una app móvil.
- No se documentan requisitos mínimos de memoria RAM del dispositivo más allá del SoC soportado.

## Enlaces

- [TheStageAI/neutts en Hugging Face](https://huggingface.co/TheStageAI/neutts)
- [Modelo base neuphonic/neutts-nano](https://huggingface.co/neuphonic/neutts-nano)
- [Variante multilingüe TheStageAI/neutts-nano-multilingual](https://huggingface.co/TheStageAI/neutts-nano-multilingual)
- [TheStage Android SDK](https://github.com/TheStageAI/AndroidSDK)
- [TheStage Apple SDK](https://github.com/TheStageAI/AppleSDK)
- [Documentación de TheStage AI](https://docs.thestage.ai)
- [Plataforma y tokens de acceso](https://app.thestage.ai)
- [Colección iOS_Android_SDK](https://huggingface.co/collections/TheStageAI/ios-android-sdk-69a17f4744db23e25ab48be5)
- [TheStageAI en X](https://x.com/TheStageAI)
- Contacto: contact@thestage.ai
