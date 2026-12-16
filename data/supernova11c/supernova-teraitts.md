# Supernova11c/SUPERnova-TeraiTTS

## Resumen

SUPERnova-TeraiTTS es un proyecto de síntesis de voz (text-to-speech) para nepalí publicado por el usuario Supernova11c en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una interfaz en Python construida sobre el modelo base `Oshara/xtts-v2-nepali`, un fine-tune de Coqui XTTS v2 para nepalí. El repositorio actúa como capa de acceso (librería `supernova-teraitts`) que descarga los pesos upstream en tiempo de ejecución y expone una API sencilla para generar audio a partir de texto en nepalí.

El modelo resuelve un caso de uso muy concreto: generar voz en nepalí con una API simple desde Python, incluyendo clonación de voz mediante un fichero WAV de referencia (`speaker_wav`). La salida se produce a 24 kHz. Su relevancia es limitada fuera del ecosistema nepalí: el repositorio no contiene pesos propios (tamaño 0.0 GB), las descargas y likes son cero y el autor declara explícitamente que no reclama los pesos upstream como propios.

Arquitectura, tamaño y contexto no están documentados en la información disponible; la arquitectura subyacente es Coqui XTTS v2, un modelo TTS basado en transformers con clonación de voz zero-shot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Coqui XTTS v2 (modelo base `Oshara/xtts-v2-nepali`) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Nepalí (principal); etiquetas del repo indican `en, ne` |
| Licencia | `supernova-horizon` (license_name), etiqueta `other` |
| Formato de pesos | No disponible (el repositorio no contiene pesos; descarga el modelo upstream en tiempo de ejecución) |
| Frecuencia de muestreo de salida | 24 kHz |
| Tarea | Text-to-speech |
| Tamaño del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es Coqui XTTS v2, un sistema de síntesis de voz neuronal basado en transformers que permite clonación de voz zero-shot a partir de un audio de referencia. El modelo concreto utilizado es `Oshara/xtts-v2-nepali`, un fine-tune de XTTS v2 sobre datos de nepalí.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento, ni sobre si se aplicaron técnicas de RLHF, DPO u otras. El autor aclara en la model card que el repositorio no contiene un checkpoint entrenado de forma independiente por Supernova: la librería descarga el modelo upstream en tiempo de ejecución. Menciona también que un futuro modelo incluiría un tokenizador propio entrenado desde cero, pero no aporta detalles técnicos ni fechas.

## Capacidades

- Síntesis de voz en nepalí a partir de texto.
- Clonación de voz mediante audio de referencia (`speaker_wav`) en formato WAV.
- Generación de audio a 24 kHz.
- API en Python mediante la librería `supernova-teraitts` (`tts.generate(...)`).
- Reproducción directa del audio generado (`audio.play()`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni otras modalidades (visión, audio de entrada más allá de la referencia de voz).
- Capacidades multilingües: las etiquetas del repositorio incluyen `en` y `ne`, pero la model card solo declara nepalí como idioma principal; no hay evidencia de soporte inglés documentado.

## Casos de uso

- Narración de contenido en nepalí: generar locuciones para vídeos, audiolibros o podcasts a partir de texto, usando la API de Python y un audio de referencia para fijar la voz.
- Accesibilidad para lectores de pantalla: convertir texto en nepalí a voz para aplicaciones de lectura asistida, aprovechando la salida a 24 kHz.
- Atención al cliente en nepalí: generar respuestas de voz pregrabadas o dinámicas para sistemas de IVR, siempre que la calidad del fine-tune sea suficiente (no evaluada).
- Prototipado de asistentes de voz: integrar la librería en prototipos de asistentes conversacionales en nepalí para validar flujos antes de invertir en un TTS comercial.
- Contenido educativo: producir material audio en nepalí para cursos o tutoriales, con la ventaja de poder clonar la voz del locutor autorizado.
- Pruebas de clonación de voz: experimentar con clonación zero-shot usando audios de referencia propios, con fines de investigación o demos.
- Localización de interfaces: generar avisos y mensajes de voz en nepalí para aplicaciones móviles o kioscos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Al tratarse de un modelo TTS basado en XTTS v2, el consumo dependerá del checkpoint upstream; no se proporcionan cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: la librería `supernova-teraitts` (instalable con `pip install supernova-teraitts`) y el modelo upstream `Oshara/xtts-v2-nepali`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma principal | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SUPERnova-TeraiTTS | TTS (capa sobre XTTS v2) | Nepalí | No disponible | No aplica | `supernova-horizon` | Hugging Face (repo sin pesos) |
| Oshara/xtts-v2-nepali | TTS (fine-tune XTTS v2) | Nepalí | No disponible | No aplica | No disponible en la información | Hugging Face (modelo base) |
| Coqui XTTS v2 | TTS multilingüe | Multilingüe | No disponible | No aplica | Coqui Public Model License | Disponible en Coqui/XTTS |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos propios: el tamaño es 0.0 GB y la librería descarga el modelo upstream en tiempo de ejecución. No debe tratarse como un checkpoint independiente.
- La licencia `supernova-horizon` es una licencia personalizada; deben revisarse sus términos antes de cualquier uso comercial o redistribución. Además, los pesos upstream (`Oshara/xtts-v2-nepali`) tienen su propia licencia, que hay que verificar por separado.
- La calidad de la síntesis puede variar según la longitud del texto, la pronunciación, la calidad del audio de referencia y el hardware, según el propio autor.
- Solo deben usarse grabaciones de voz con permiso explícito; la clonación de voz plantea riesgos de suplantación y uso indebido.
- Proyecto en fase temprana: el autor indica que las pruebas y evaluaciones están en curso. No hay benchmarks publicados.
- Cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación por la comunidad.
- El soporte de inglés aparece en las etiquetas del repositorio, pero la model card solo declara nepalí; no hay documentación de calidad en inglés.
- No se documentan sesgos conocidos ni tasas de alucinación (no aplica de forma directa a un modelo TTS, pero sí el riesgo de pronunciación incorrecta).

## Enlaces

- Hugging Face: https://huggingface.co/Supernova11c/SUPERnova-TeraiTTS
- Modelo base: https://huggingface.co/Oshara/xtts-v2-nepali
- Contacto del autor: Supernova11c.np@gmail.com
