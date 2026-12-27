# ttsfree/mirror-kittenml-kitten-tts-2-pico

## Resumen

Kitten TTS 2 Pico es un modelo de síntesis de voz (text-to-speech) ultraligero desarrollado por KittenML. Con tan solo 7,2 millones de parámetros por modelo de idioma, es capaz de generar audio a 24 kHz en 8 idiomas distintos (inglés, alemán, español, italiano, portugués, ruso, hindi y francés) con un total de 30 voces disponibles.

Su relevancia radica en la eficiencia extrema: los pesos cuantizados en ONNX ocupan apenas 8,0 MB por idioma en int8 y 4,0 MB en int4, lo que permite ejecutar inferencia completamente en CPU sin necesidad de PyTorch. Esto lo hace idóneo para despliegues en dispositivos con recursos muy limitados, aplicaciones web en el navegador, sistemas embebidos o entornos serverless donde el consumo de memoria es crítico.

El repositorio analizado es un espejo no modificado publicado por el usuario ttsfree, que replica los ficheros de runtime del repositorio original KittenML/kitten-tts-2-pico con verificación SHA-256, para garantizar la disponibilidad de las voces si el repositorio origen se mueve. La licencia Apache 2.0 se mantiene íntegra y no se añaden restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo TTS neuronal exportado a ONNX (detalles internos no disponibles) |
| Parámetros totales | 7,2 M por modelo de idioma |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (8,0 MB por idioma), int4 (4,0 MB por idioma), float32 PyTorch |
| Idiomas soportados | en, de, es, it, pt, ru, hi, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8/int4) y safetensors/PyTorch (float32) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de indicar que se trata de un modelo de síntesis de voz neuronal con 7,2 millones de parámetros por idioma, exportado a formato ONNX para inferencia en CPU. El pipeline declarado en la model card original es `text-to-speech` y la librería asociada es `onnx`.

No se han publicado en la información disponible datos sobre el número de tokens o horas de audio de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otros métodos de alineación. Tampoco se detallan innovaciones técnicas específicas como decodificación especulativa o mecanismos de atención concretos. Los ficheros de voces se distribuyen como archivos `.npz` (aproximadamente 2,09 MB cada uno), lo que sugiere embeddings de voz precomputados por idioma.

## Capacidades

- Generación de voz a partir de texto en 8 idiomas: inglés, alemán, español, italiano, portugués, ruso, hindi y francés.
- 30 voces predefinidas en total, con nombres y descripciones accesibles mediante la API (`m.voices("de")` devuelve nombre y descripción de cada voz).
- Control de velocidad mediante el parámetro `speed` (por ejemplo, `speed=1.1`).
- Selección de idioma explícita o implícita a través de la voz elegida (la voz determina el idioma).
- Salida de audio a 24 kHz, escribible directamente a WAV con `soundfile`.
- Ejecución en CPU sin dependencia de PyTorch cuando se usan los pesos ONNX int8 o int4.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni otras capacidades adicionales, al tratarse de un modelo puramente TTS.

## Casos de uso

- Síntesis de voz en navegador o aplicaciones web: con pesos int4 de 4,0 MB por idioma y ejecución en CPU vía ONNX, el modelo puede cargarse en el cliente sin servidor de inferencia dedicado, reduciendo costes y latencia de red.
- Asistentes de voz embebidos en dispositivos IoT o Raspberry Pi: el reducido tamaño (7,2 M de parámetros) y la ausencia de dependencia de PyTorch permiten integrar TTS en hardware con memoria limitada.
- Lectura de notificaciones y accesibilidad: generación de audio para lectores de pantalla o avisos en aplicaciones móviles y de escritorio, con múltiples voces por idioma para personalización.
- Sistemas de atención telefónica o IVR en entornos sin GPU: el modelo puede generar respuestas habladas en tiempo real en servidores CPU-only, usando las voces en español, alemán, italiano, portugués, ruso, hindi, francés o inglés.
- Generación de audio para contenido educativo multilingüe: creación de narraciones en 8 idiomas con una única instalación y API uniforme (`m.generate(texto, voice=...)`).
- Prototipado rápido de aplicaciones TTS: la API de `kittenml` permite cambiar entre cuantizaciones (int8, int4, float32) y voces con una línea de código, facilitando la evaluación de calidad frente a requisitos de memoria.
- Pipelines de datos sintéticos de audio: generación masiva de clips de voz para entrenamiento de modelos ASR o de detección de voz, aprovechando el bajo coste computacional en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; en GPU, el modelo ONNX int4 ocupa 4,0 MB por idioma y el int8 8,0 MB, por lo que el consumo de memoria es despreciable (por debajo de 100 MB incluyendo runtime y buffers).
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU sin PyTorch. Cualquier GPU moderna podría ejecutarlo, pero no es su escenario objetivo.
- Cabe en cualquier GPU de consumo (y en CPU sin GPU) gracias a su tamaño de 4-8 MB por idioma en ONNX.
- Opciones de despliegue: runtime ONNX (por ejemplo, `onnxruntime`), librería `kittenml` (`pip install kittenml`), o carga directa de los ficheros `.onnx` y `.npz`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kitten TTS 2 Pico | 7,2 M por idioma | 8 (en, de, es, it, pt, ru, hi, fr) | No disponible | Apache 2.0 | Hugging Face (ONNX int8/int4 y PyTorch float32) |
| Kokoro-82M | 82 M | No disponible en la información | No disponible | Apache 2.0 | Hugging Face |
| Piper (voces fr_FR-upmc, de_DE thorsten, ru_RU denis, etc.) | No disponible | Múltiples | No disponible | Apache 2.0 (pesos) / CC-BY-SA-4.0 o CC0 según dataset de voz | Hugging Face / Piper |
| Phonon 40M (Gradium) | 40 M | No disponible | No disponible | CC BY-NC 4.0 (no comercial) | Hugging Face |

Nota: los modelos comparados aparecen mencionados en las notas de licencia de la model card del espejo, pero no se dispone de especificaciones detalladas de los mismos en la información proporcionada. Kitten TTS 2 Pico destaca por ser el más pequeño de la comparativa (7,2 M frente a 82 M de Kokoro o 40 M de Phonon) y por ofrecer cuantización int4 de 4,0 MB por idioma con licencia Apache 2.0 permisiva para uso comercial.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible; al ser un modelo TTS, el riesgo relevante sería la pronunciación incorrecta o artefactos de audio, no la generación de contenido falso, pero no se documenta.
- Limitaciones de contexto o idioma: los idiomas soportados son 8; no se especifica cobertura de variantes dialectales dentro de cada idioma. El idioma se selecciona por la voz o mediante el parámetro `language`, lo que implica que no hay detección automática documentada.
- Restricciones de licencia: el espejo y el modelo original son Apache 2.0, permisivo para uso comercial. Sin embargo, las notas de la model card advierten de que otras piezas del stack de TTSFree4U (no del modelo en sí) tienen licencias distintas: eSpeak-NG es GPL-3.0-or-later, Phonon 40M es CC BY-NC 4.0 (solo no comercial) y algunos datasets de voces de Piper son CC-BY-SA-4.0. Si se usa únicamente Kitten TTS 2 Pico, aplica Apache 2.0.
- Este repositorio es un espejo no oficial del original KittenML/kitten-tts-2-pico; conviene verificar que la revisión fijada (`a5632deac7d92f6178db814d933eba746a97f2dc`) siga siendo la deseada y que los SHA-256 coincidan con el origen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la documentación de la API y el soporte dependen del proyecto original KittenML.
- No se documentan requisitos de muestreo, longitud máxima de texto de entrada ni comportamiento ante entradas fuera de dominio.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-kittenml-kitten-tts-2-pico
- Repositorio original: https://huggingface.co/KittenML/kitten-tts-2-pico
- Aplicación TTSFree4U: https://ttsfree4u.vercel.app
- Repositorio de voces premium de Gradium: https://huggingface.co/gradium/phonon-voices
- Instalación de la librería: `pip install kittenml`
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
