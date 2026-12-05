# Phoonnx/vits-gl_es-celtia-hitz_center

## Resumen

vits-gl_es-celtia-hitz_center es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el HiTZ Center (Centro Vasco de Tecnología del Lenguaje) y empaquetado por Phoonnx en formato ONNX para su uso con la librería phoonnx. El modelo genera voz en gallego (código de idioma `gl`, variante `gl-ES`) a partir de texto, utilizando la voz denominada "celtia". Su propósito es ofrecer síntesis de voz de calidad neuronal para esta lengua minoritaria, integrándose en ecosistemas de asistentes de voz como OVOS.

El empaquetado en ONNX y la integración con la librería phoonnx facilitan su despliegue en entornos Python y en sistemas de asistencia por voz, sin necesidad de infraestructura de entrenamiento. El repositorio es de tamaño reducido (0,1 GB), lo que indica un modelo compacto, típico de las arquitecturas VITS orientadas a inferencia eficiente.

La relevancia actual del modelo radica en su contribución a la disponibilidad de TTS neuronal para el gallego, un idioma con recursos tecnológicos limitados en comparación con lenguas mayoritarias, y en su licencia Apache 2.0, que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | gallego (`gl`, variante `gl-ES`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales. VITS produce audio de forma directa a partir de fonemas, sin necesidad de un vocoder separado, lo que simplifica el despliegue.

El modelo original procede de HiTZ/TTS-gl_celtia, del HiTZ Center. La información disponible no detalla el número de horas de audio de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino adicional. La entrada de texto se procesa mediante el fonemizador Cotovia (`CotoviaPhonemizer` de `scriptconv_copyleft.phonemizers.gl`), que normaliza el texto y lo convierte al alfabeto fonético de Cotovia, el front-end requerido por el modelo.

## Capacidades

- Síntesis de voz (text-to-speech) en gallego a partir de texto escrito.
- Generación de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalización y conversión de texto a fonemas mediante el fonemizador Cotovia.
- Uso en Python a través de `TTSModelManager` y la carga de la voz `hitz/gl_celtia-vits`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en gallego: el modelo puede integrarse en OVOS como motor TTS para responder a los usuarios en gallego, aprovechando el plugin `ovos-tts-plugin-phoonnx` y la configuración mediante `mycroft.conf`.
- Lectura de contenido web o documentos: se puede utilizar para convertir artículos, noticias o textos en audio gallego, pasando el texto por el fonemizador Cotovia y generando WAV con `synthesize_wav`.
- Accesibilidad: síntesis de voz para personas con discapacidad visual que consuman contenido en gallego, integrada en aplicaciones de lectura de pantalla.
- Sistemas de anuncios públicos: generación de mensajes de audio en gallego para estaciones, aeropuertos o comercios, donde se requiere una voz clara y consistente.
- Aplicaciones educativas: creación de materiales de aprendizaje de idiomas o lectura asistida en gallego, con audio generado bajo demanda.
- Prototipado de interfaces conversacionales: desarrollo de chatbots o IVR en gallego que necesiten una capa de síntesis de voz local y ligera, sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere un modelo compacto que probablemente cabe en GPU de gama baja o incluso en CPU.
- GPU recomendadas: no disponible; por el tamaño del repositorio, es plausible su ejecución en GPUs consumer como GTX 1650 o superiores, aunque no se confirma.
- Cabe en GPU consumer: probablemente sí, dado el tamaño reducido del repositorio, aunque no se especifica.
- Opciones de despliegue: phoonnx (Python), plugin OVOS (`ovos-tts-plugin-phoonnx`), y ejecución mediante ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto |
|---|---|---|---|---|---|
| vits-gl_es-celtia-hitz_center | VITS | gallego | Apache 2.0 | ONNX | no aplica |
| HiTZ/TTS-gl_celtia | VITS | gallego | Apache 2.0 | no disponible | no aplica |
| Otros modelos VITS de Phoonnx | VITS | varios | Apache 2.0 | ONNX | no aplica |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta gallego (`gl-ES`); no genera voz en otros idiomas.
- Es exclusivamente un modelo TTS: no realiza comprensión de texto, razonamiento ni otras tareas.
- La calidad de la síntesis depende del front-end Cotovia; textos con caracteres o formatos no cubiertos por el fonemizador pueden producir errores de pronunciación.
- No se han publicado métricas objetivas (MOS, WER) en la información disponible, por lo que la calidad subjetiva no está cuantificada.
- Aunque la licencia es Apache 2.0, se recomienda verificar la licencia del modelo upstream (HiTZ/TTS-gl_celtia) y de los datos de entrenamiento para uso comercial.
- El modelo está empaquetado para phoonnx; su uso fuera de esta librería requiere adaptar la inferencia ONNX manualmente.
- No se dispone de información sobre sesgos o alucinaciones, aunque en TTS el riesgo principal es la mala pronunciación o entonación en textos fuera del dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-gl_es-celtia-hitz_center
- Modelo upstream: https://huggingface.co/HiTZ/TTS-gl_celtia
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Paper VITS: no disponible en la información proporcionada.
