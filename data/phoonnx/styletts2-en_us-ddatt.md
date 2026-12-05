# Phoonnx/styletts2-en_us-ddatt

## Resumen

StyleTTS2-en_us-ddatt es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, desarrollado originalmente por el autor ddatt y empaquetado por Phoonnx para su librería de inferencia ONNX. El modelo genera audio en inglés estadounidense (en-US) a partir de texto, utilizando fonemas espeak en alfabeto IPA como entrada. Se distribuye como pesos ONNX dentro del repositorio de Phoonnx, con un tamaño de 0,3 GB.

El modelo resuelve el problema de la síntesis de voz en entornos donde se requiere inferencia ligera mediante ONNX Runtime, sin depender de frameworks de deep learning pesados. Su integración con phoonnx y con el plugin `ovos-tts-plugin-phoonnx` lo hace adecuado para asistentes de voz y sistemas OVOS (Open Voice OS). La entrada de texto se procesa mediante la librería scriptconv, que normaliza el texto y lo convierte a fonemas espeak.

La relevancia actual del modelo radica en su empaquetado para despliegue en producción con ONNX, lo que facilita su ejecución en CPU y en dispositivos con recursos limitados. No se dispone de información sobre el número de parámetros, la longitud de contexto ni los datos de entrenamiento en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | StyleTTS2 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en-US (inglés estadounidense) |
| Licencia | other (sin licencia registrada; consultar la versión upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura StyleTTS2, un sistema de síntesis de voz neuronal que combina un codificador de estilo y un decodificador basado en difusión para generar audio con control sobre el estilo de habla. La entrada al modelo son fonemas en alfabeto IPA generados por espeak-ng, no texto directo. El modelo original fue entrenado por ddatt y publicado en el repositorio DDATT/StyleTTS2-ONNX-Cpp, desde donde Phoonnx lo ha empaquetado para su librería.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es su exportación a ONNX para inferencia eficiente y su integración con el front-end de texto de scriptconv, que normaliza el texto y lo convierte a fonemas espeak. El modelo no incluye mecanismos de decodificación especulativa ni atención lineal.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés estadounidense a partir de texto.
- Generación de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Control de estilo de habla inherente a la arquitectura StyleTTS2 (no documentado explícitamente en la model card).
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Procesamiento de texto mediante fonemización con espeak-ng (o espyak como alternativa).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No soporta visión, audio de entrada ni modo thinking.
- Capacidad multilingüe limitada exclusivamente al inglés estadounidense.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra directamente mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo configurar la voz `ddatt/en-styletts2` en `mycroft.conf` para respuestas habladas en inglés.
- Síntesis de voz en aplicaciones Python: mediante la API de phoonnx, se puede cargar la voz y generar archivos WAV a partir de texto, adecuado para pipelines de generación de audio bajo demanda.
- Lectura de textos en inglés en dispositivos con recursos limitados: al ejecutarse sobre ONNX Runtime, el modelo puede desplegarse en CPU sin necesidad de GPU, lo que lo hace viable en sistemas embebidos o servidores ligeros.
- Generación de audiolibros o contenido narrado: el modelo produce audio en inglés estadounidense a partir de texto plano, útil para convertir documentos en audio.
- Pruebas de integración en sistemas de voz: su empaquetado ONNX y su licencia abierta (aunque no registrada) permiten evaluar la calidad de StyleTTS2 en entornos de desarrollo antes de adoptar una solución comercial.
- Accesibilidad: conversión de texto a voz para aplicaciones de lectura en pantalla o interfaces de accesibilidad en inglés, con inferencia local sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,3 GB, es probable que la inferencia se realice en CPU, pero no se confirma en la documentación.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU consumer? No se especifica; el tamaño del repositorio (0,3 GB) sugiere que podría ejecutarse en hardware modesto, pero no hay datos confirmados.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| styletts2-en_us-ddatt | StyleTTS2 | en-US | ONNX | other (sin registrar) | Hugging Face (Phoonnx) |
| StyleTTS2 (otros empaquetados Phoonnx) | StyleTTS2 | varios | ONNX | other | Colección Phoonnx en Hugging Face |
| DDATT/StyleTTS2-ONNX-Cpp | StyleTTS2 | en-US | ONNX | no disponible | Hugging Face (DDATT) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés estadounidense (en-US); no es multilingüe.
- La licencia es "other" y no hay licencia registrada; es necesario consultar la versión upstream (DDATT/StyleTTS2-ONNX-Cpp) antes de cualquier uso comercial.
- La entrada debe ser texto en inglés; el front-end de scriptconv normaliza el texto, pero no se documentan limitaciones específicas de normalización.
- La fonemización depende de espeak-ng; si se usa espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No se dispone de información sobre sesgos, riesgo de alucinación (en TTS, errores de pronunciación o entonación) ni limitaciones de contexto.
- No apto para tareas de razonamiento, código, matemáticas ni agentes.
- El modelo no incluye mecanismos de control de estilo explícitos en la documentación proporcionada.

## Enlaces

- [Hugging Face: Phoonnx/styletts2-en_us-ddatt](https://huggingface.co/Phoonnx/styletts2-en_us-ddatt)
- [Upstream: DDATT/StyleTTS2-ONNX-Cpp](https://huggingface.co/DDATT/StyleTTS2-ONNX-Cpp)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Colección StyleTTS2 de Phoonnx](https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7)
