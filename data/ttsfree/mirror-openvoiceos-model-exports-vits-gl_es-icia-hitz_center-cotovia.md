# ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-icia-hitz_center-cotovia

## Resumen

`ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-icia-hitz_center-cotovia` es un espejo de los ficheros de ejecución del modelo de síntesis de voz (TTS) `OpenVoiceOS-Model-Exports/vits-gl_es-icia-hitz_center-cotovia`, mantenido por el proyecto TTSFree4U para que las voces sigan funcionando si el repositorio de origen se mueve o desaparece. El modelo subyacente es un VITS entrenado por HiTZ Center (Universidad del País Vasco) a partir del repositorio `HiTZ/TTS-gl_icia`, empaquetado en formato ONNX para la biblioteca `phoonnx` de OpenVoiceOS.

El modelo resuelve la síntesis de voz en gallego (`gl-ES`) con el sistema de pronunciación Cotovia de la Universidade de Santiago de Compostela. Su relevancia radica en ser un export ligero (alrededor de 60 MB en un único `model.onnx`) listo para ejecutarse en navegador o en dispositivos de recursos limitados dentro del ecosistema OpenVoiceOS/OVOS, con licencia Apache-2.0 y sin dependencias de GPUs de gran tamaño.

Al tratarse de un espejo, el repositorio no añade mejoras ni cambios sobre el original: reproduce los ficheros verificados por SHA-256 y hereda la licencia y la atribución del proyecto de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (texto-a-mel + vocoder neuronal de extremo a extremo) |
| Parametros totales | no disponible (tamaño del fichero `model.onnx`: 60 333 923 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; admite frases cortas de síntesis, longitud no especificada) |
| Tipos de cuantizacion | no disponible (export ONNX estándar) |
| Idiomas soportados | gallego (`gl-ES`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un bloque de atención y flujo normalizador para modelar la distribución de duraciones y espectrogramas mel, y un vocoder neuronal que genera la forma de onda final. En este caso el modelo consume fonemas generados por el fonemizador Cotovia (`scriptconv_copyleft.phonemizers.gl.CotoviaPhonemizer`) en lugar de texto ortográfico directo, lo que fija la entrada al alfabeto de fonemas de Cotovia.

El modelo procede de `HiTZ/TTS-gl_icia`, desarrollado por HiTZ Center con la voz `icia` para gallego. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o ajuste por preferencias (no aplica en el flujo clásico de VITS). El empaquetado para `phoonnx` añade la exportación a ONNX para inferencia en Python y en OVOS; el frontend de pronunciación se portó desde `pycotovia/Cotovia` (GPL-3.0-or-later).

## Capacidades

- Síntesis de voz (texto-a-voz) en gallego continuando el dialecto/pronunciación `gl-ES`.
- Conversión de texto a fonemas mediante el fonemizador Cotovia (requiere la extra `scriptconv[gl]`).
- Ejecución en navegador/entorno ONNX sin GPU (peso de fichero de ~60 MB).
- Integración con el ecosistema OpenVoiceOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Voz disponible bajo el identificador `hitz/gl_icia-vits`.
- No dispone de tool calling, razonamiento multi-paso, visión, audio de entrada ni capacidades multilingües más allá del gallego.

## Casos de uso

- Asistentes de voz en gallego dentro de OVOS: integrar el plugin `ovos-tts-plugin-phoonnx` seleccionando `hitz/gl_icia-vits` en `mycroft.conf` para respuestas habladas en gallego.
- Aplicaciones web con TTS en cliente: cargar el `model.onnx` junto con el fonemizador Cotovia para sintetizar frases en gallego en el navegador sin backend.
- Lectura de contenidos en gallego (noticias, avisos, accesibilidad): generar audio a partir de texto normalizado por `scriptconv`.
- Sistemas de megafonía o quioscos embebidos: el tamaño reducido (~60 MB) y la ausencia de GPU permiten desplegarlo en Raspberry Pi y dispositivos similares.
- Pruebas y evaluación de voces TTS: disponer de una copia estable y verificable por SHA-256 para reproducir resultados frente al repo original.
- Prototipado de asistentes conversacionales regionales: combinar el modelo con un LLM encargado del diálogo y usar este TTS para la salida de voz en gallego.
- Disponibilidad de servicio frente a cambios de repositorio: servir la voz desde este espejo si el repositorio de origen cambia de URL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo es ONNX de ~60 MB y puede ejecutarse en CPU.
- GPU recomendadas: ninguna imprescindible; funciona en CPU con latencias adecuadas para frases cortas (no se publican cifras).
- Cabe en GPU consumer (RTX 3050, RTX 4060, etc.) y en dispositivos sin GPU, incluidas Raspberry Pi, sin problema de memoria.
- Opciones de despliegue: runtime ONNX (Python con `phoonnx`), integración en OVOS (`ovos-tts-plugin-phoonnx`), inferencia en navegador (ONNX Web); no está pensado para vLLM, llama.cpp ni TGI (son runtimes de LLM).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Dependencias: `pip install --pre phoonnx "scriptconv[gl]"` (extra que instala `scriptconv_copyleft` con `CotoviaPhonemizer`).

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este espejo (`vits-gl_es-icia-hitz_center-cotovia`) | VITS (ONNX) | `gl-ES` | Apache-2.0 | Hugging Face (espejo de OpenVoiceOS-Model-Exports) |
| `HiTZ/TTS-gl_icia` (origen) | VITS | `gl-ES` | Apache-2.0 | Hugging Face |
| Otros VITS de la colección `Phoonnx/vits` | VITS (ONNX) | varios | según modelo | colección Hugging Face `Phoonnx/vits` |

Los tres comparten arquitectura VITS; las diferencias están en el idioma, la voz y el formato/empaquetado. No se dispone de datos comparativos de rendimiento entre ellos.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: no incorpora mejoras, correcciones ni reentrenamiento sobre el original.
- El modelo es monolingüe en gallego y depende de un frontend fonémico específico (Cotovia); texto fuera de ese esquema puede producir pronunciación incorrecta.
- El frontend `pycotovia/Cotovia` procede de código GPL-3.0-or-later: revisar implicaciones de licencia si se distribuye en productos combinados.
- Parte del contenido (normalización/fonemización) usa código con licencia copyleft aunque el modelo se declare Apache-2.0.
- Riesgo de artefactos de síntesis típicos de VITS en frases muy largas o con caracteres no estándar; conviene normalizar el texto con `scriptconv` antes de sintetizar.
- Sin datos de evaluación publicados sobre inteligibilidad/calidad (MOS ni benchmarks) en la información disponible.
- El repositorio espejo tiene 0 descargas y 0 likes en el momento de la consulta; su estado de mantenimiento futuro depende de TTSFree4U.
- La tarjeta original indica licencia Apache-2.0, pero al ser un espejo debe verificarse la cadena de atribución antes de uso comercial en producción.

## Enlaces

- Repositorio en Hugging Face (espejo): https://huggingface.co/ttsfree/mirror-openvoiceos-model-exports-vits-gl_es-icia-hitz_center-cotovia
- Repositorio de origen: https://huggingface.co/OpenVoiceOS-Model-Exports/vits-gl_es-icia-hitz_center-cotovia
- Modelo original HiTZ: https://huggingface.co/HiTZ/TTS-gl_icia
- Colección de modelos VITS de phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Biblioteca phoonnx: https://github.com/TigreGotico/phoonnx
- Biblioteca scriptconv: https://github.com/TigreGotico/scriptconv
- Servicio TTSFree4U: https://ttsfree4u.vercel.app
