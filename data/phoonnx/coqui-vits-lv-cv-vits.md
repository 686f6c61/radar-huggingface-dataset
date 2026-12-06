# Phoonnx/coqui-vits-lv-cv-vits

## Resumen

El modelo `Phoonnx/coqui-vits-lv-cv-vits` es un sistema de síntesis de voz (text-to-speech) de arquitectura VITS, desarrollado originalmente por Coqui y empaquetado en formato ONNX por Phoonnx para su uso con la librería `phoonnx`. El modelo está entrenado específicamente para letón (`lv-LV`) sobre el corpus Common Voice y se distribuye con licencia BSD-3-Clause, lo que permite uso comercial sin restricciones significativas.

Su relevancia radica en que permite integrar síntesis de voz en letón en aplicaciones locales y en el ecosistema OVOS mediante un plugin de TTS, sin depender de servicios en la nube. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace ligero y fácil de desplegar en entornos con recursos limitados.

La entrada de texto se realiza a nivel de grafemas (caracteres), sin necesidad de un fonemizador específico para letón, simplificando su integración en pipelines de producción. El modelo está pensado para escenarios de conversión texto-a-voz de un solo hablante en letón.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | leton (lv-LV) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo condicional de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador y un discriminador adversarial entrenado conjuntamente. VITS permite generar audio de forma directa a partir de texto sin necesidad de un modelo acústico y un vocoder separados, lo que reduce la latencia y simplifica el despliegue.

El modelo fue entrenado por Coqui sobre el corpus Common Voice en letón, según se desprende de la nomenclatura `lv--cv--vits` y de la nota de licencia de la model card. No se dispone de información sobre el número exacto de horas de audio, el número de pasos de entrenamiento ni la composición detallada del dataset. La entrada de texto se procesa a nivel de grafemas mediante el `GraphemePhonemizer` de la librería `scriptconv`, sin fonemización específica del letón.

## Capacidades

- Síntesis de voz de un solo hablante en letón (`lv-LV`) a partir de texto.
- Entrada basada en grafemas (caracteres del texto), sin requerir transcripción fonética previa.
- Generación de audio en formato WAV mediante la API de `phoonnx`.
- Integración como plugin de TTS en el ecosistema OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecución local mediante ONNX Runtime, sin dependencia de servicios en la nube.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidades multilingües limitadas al letón.

## Casos de uso

- Asistentes de voz en letón: el modelo puede sintetizar respuestas habladas en aplicaciones de asistente personal desplegadas con OVOS, seleccionándolo mediante la configuración del plugin `ovos-tts-plugin-phoonnx`.
- Lectura de contenido en aplicaciones de accesibilidad: conversión de texto a voz para usuarios con discapacidad visual que necesiten consumir contenido en letón, ejecutándose localmente en el dispositivo.
- Sistemas de navegación o anuncios por voz: generación de avisos hablados en letón en entornos embebidos, gracias al reducido tamaño del modelo (0,1 GB) y a su formato ONNX.
- Automatización de atención al cliente con respuestas de voz: síntesis de mensajes pregrabados o dinámicos en letón en centralitas telefónicas o chatbots de voz.
- Generación de audiolibros o contenido educativo: conversión de textos largos en letón a audio para plataformas de aprendizaje de idiomas o publicaciones accesibles.
- Integración en pipelines de CI/CD para pruebas de voz: generación automatizada de muestras de audio en letón para validar sistemas de reconocimiento de voz o de diálogo.
- Prototipado de interfaces conversacionales: creación rápida de demos de voz en letón sin coste de API, usando la librería `phoonnx` en Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (0,1 GB) sugiere que el modelo cabe holgadamente en memoria de cualquier GPU consumer e incluso puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU con soporte para ONNX Runtime (por ejemplo, NVIDIA GTX 1060 o superior); no se requieren GPU de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `phoonnx` (Python), `ovos-tts-plugin-phoonnx` (OVOS), ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/coqui-vits-lv-cv-vits | VITS | letón (lv-LV) | no aplica | BSD-3-Clause | ONNX | Hugging Face |
| Coqui TTS VITS (otros idiomas) | VITS | varios | no aplica | BSD-3-Clause (según modelo) | original Coqui | GitHub Coqui |
| Modelos TTS multilingües comerciales | no disponible | varios | no aplica | propietaria | API | servicios en la nube |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta letón (`lv-LV`); no está entrenado para otros idiomas.
- Al ser un modelo TTS de un solo hablante, no permite selección de voz ni clonación.
- Riesgo de pronunciación incorrecta en palabras fuera del dominio de Common Voice (nombres propios, siglas, términos técnicos).
- No se dispone de información sobre sesgos demográficos o de género en la voz generada.
- La licencia BSD-3-Clause permite uso comercial, pero se recomienda verificar la procedencia de los datos de Common Voice y las condiciones de atribución.
- El modelo depende de la librería `phoonnx` y de `scriptconv` para el preprocesado de texto; cambios en estas dependencias pueden afectar a la integración.
- No se han publicado métricas objetivas de calidad (MOS, WER) en la información disponible.
- El repositorio tiene pocas descargas (77) y ningún like, lo que sugiere una adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-lv-cv-vits
- Repositorio original Coqui TTS (release v0.8.0): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--lv--cv--vits.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
