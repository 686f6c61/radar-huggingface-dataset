# Serkan007/Kokoro-82M-GGUF

## Resumen

Kokoro-82M-GGUF es la conversión al formato GGUF del modelo de síntesis de voz Kokoro-82M de hexgrad, una arquitectura StyleTTS2/ISTFTNet de 97,3 millones de parámetros orientada a text-to-speech multilingüe. El paquete, publicado por Serkan007, integra en un único archivo todo lo necesario para la inferencia: los pesos, las 54 voces predefinidas y el front-end de conversión grafema-fonema (CMUdict para inglés US/GB y un KG2P neuronal), eliminando la dependencia de Python, PyTorch y `espeak-ng` que requiere el modelo original.

La relevancia de esta versión radica en su portabilidad: al ejecutarse mediante `llama-voice.cpp` (runtime nativo en C++20), el modelo sintetiza voz a 24 kHz en hardware de consumo, incluidos iGPU como la AMD Radeon 780M, con un rendimiento declarado de 13,5x tiempo real. El repositorio ocupa 0,4 GB y ofrece dos cuantizaciones (F16 y Q8_0), lo que lo hace adecuado para asistentes de voz locales, dispositivos IoT y aplicaciones de escritorio sin stack de Python.

La licencia Apache-2.0 del modelo base se mantiene en esta conversión, lo que permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 / ISTFTNet (TTS neuronal, no transformer) |
| Parametros totales | 97.325.144 (~82M nominales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | F16 y Q8_0 |
| Idiomas soportados | 9 idiomas (segun model card; lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Kokoro-82M de hexgrad, construido sobre la arquitectura StyleTTS2 con decodificador ISTFTNet, un diseño específico para síntesis de voz que combina un generador de estilo con un vocoder neuronal de dominio de frecuencia. No se trata de un transformer de lenguaje: es un modelo TTS dedicado que convierte texto en audio a 24 kHz.

La conversión a GGUF empaqueta los pesos del modelo, las 54 voces predefinidas y el front-end de fonemización (CMUdict para inglés estadounidense y británico, más un KG2P neuronal) en un único archivo autocontenido. El runtime `llama-voice.cpp` ejecuta la inferencia en C++20 sin dependencias de Python ni `espeak-ng`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Síntesis de voz (text-to-speech) a 24 kHz de frecuencia de muestreo.
- 54 voces predefinidas incluidas en el propio GGUF, con voces para inglés US/GB y otros idiomas (por ejemplo, `ef_dora` para español).
- Soporte multilingüe declarado para 9 idiomas (la lista completa no está detallada en la información disponible).
- Front-end de fonemización integrado: CMUdict para inglés y KG2P neuronal, sin necesidad de `espeak-ng`.
- Ejecución nativa en C++20 mediante `llama-voice.cpp`, sin Python ni PyTorch.
- Rendimiento declarado de 13,5x tiempo real en hardware de consumo (iGPU AMD Radeon 780M).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo TTS.
- No incluye clonación de voz zero-shot (el autor recomienda modelos hermanos como OmniVoice-GGUF o Breeze-TTS-2-GGUF para ese caso).

## Casos de uso

- Asistentes de voz locales en escritorio: el modelo puede integrarse en aplicaciones nativas C++ que necesiten síntesis de voz sin desplegar un stack de Python/PyTorch, gracias al runtime `llama-voice.cpp` y a los 162 MiB del GGUF Q8_0.
- Dispositivos IoT y smart-home hubs: con 97M de parámetros y cuantización Q8_0, cabe en hardware con recursos limitados y permite respuestas habladas en local sin conexión a la nube.
- Lectura de contenido en aplicaciones de accesibilidad: conversión de texto a voz en 9 idiomas con 54 voces predefinidas, adecuada para lectores de pantalla o narración de documentos en tiempo real (13,5x tiempo real).
- Generación de audio para prototipos y demos: síntesis rápida de locuciones en inglés US/GB o español para pruebas de producto, vídeos internos o maquetas, sin necesidad de servicios externos.
- Pipelines de narración por lotes: el rendimiento de 13,5x tiempo real permite procesar grandes volúmenes de texto a audio en un portátil o servidor modesto, con un único archivo GGUF como dependencia.
- Integración en aplicaciones comerciales: la licencia Apache-2.0 permite incorporar el modelo en productos comerciales sin restricciones de licencia conocidas, siempre que se respete la atribución.
- Educación y aprendizaje de idiomas: las voces multilingües (incluida `ef_dora` en español) permiten generar ejercicios de pronunciación y dictados en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento proporcionado es el throughput declarado de 13,5x tiempo real en una iGPU AMD Radeon 780M con el archivo F16, sin métricas comparativas de calidad (MOS, WER) ni comparaciones frente a otros modelos TTS.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en ambos formatos (F16: 216 MiB; Q8_0: 162,2 MiB de archivo), más el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor demuestra ejecución en iGPU AMD Radeon 780M.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en iGPU; también es viable en CPU.
- Opciones de despliegue: `llama-voice.cpp` (runtime nativo C++20, con `llama-voice-cli`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 13,5x tiempo real declarado en iGPU Radeon 780M con F16; no se proporcionan cifras de latencia por utterance ni de throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M-GGUF (este) | 97,3M | No aplica (TTS) | 13,5x RT en iGPU 780M | Apache-2.0 | GGUF, runtime C++ |
| Kokoro-82M original (hexgrad) | ~82M | No aplica (TTS) | No disponible | Apache-2.0 | PyTorch, requiere Python y espeak-ng |
| OmniVoice-GGUF | No disponible | No disponible | No disponible | No disponible | GGUF (clonación zero-shot) |
| Breeze-TTS-2-GGUF | No disponible | No disponible | No disponible | No disponible | GGUF (clonación zero-shot) |

La ventaja diferencial de esta versión frente al Kokoro-82M original es la ausencia de dependencias de Python, PyTorch y `espeak-ng`, además del empaquetado de las 54 voces y el front-end de fonemización en un único archivo. Frente a OmniVoice-GGUF y Breeze-TTS-2-GGUF, el autor posiciona Kokoro como la opción para TTS rápido y fiable con voces predefinidas, reservando los modelos hermanos para clonación de voz zero-shot.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Su único propósito es la síntesis de voz.
- No incluye clonación de voz zero-shot; para esa funcionalidad el autor remite a modelos hermanos.
- La lista completa de los 9 idiomas soportados no está detallada en la información disponible; conviene verificar la cobertura real antes de usarlo en producción multilingüe.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en la misma fecha (2026-12-20): es una publicación muy reciente sin validación comunitaria extensa.
- El runtime `llama-voice.cpp` es un proyecto de ArifiLabs; la estabilidad y el soporte a largo plazo del runtime no están documentados en la información disponible.
- No se han publicado métricas de calidad (MOS, inteligibilidad, WER) ni benchmarks comparativos, por lo que la calidad subjetiva de la voz no puede evaluarse con datos objetivos.
- Riesgo de errores de pronunciación en palabras fuera del diccionario CMUdict o en idiomas distintos del inglés, dependiente del front-end KG2P neuronal.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la atribución requerida tanto al modelo base (hexgrad) como a la conversión (Serkan007/ArifiLabs).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Serkan007/Kokoro-82M-GGUF
- Modelo base original: https://huggingface.co/hexgrad/Kokoro-82M
- Runtime nativo C++20: https://github.com/ArifiLabs/llama-voice.cpp
- Colección de voces GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
