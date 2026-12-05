# Phoonnx/vits-pl_pl-jarvis

## Resumen

vits-pl_pl-jarvis es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por WitoldG dentro del repositorio polish_piper_models y empaquetado por Phoonnx para su librería ONNX de TTS. El modelo genera audio a partir de texto en polaco (pl-PL) y se distribuye en formato ONNX, lo que permite su ejecución eficiente en CPU y su integración en entornos Python y en el asistente OVOS.

El modelo resuelve la conversión de texto a voz para el idioma polaco con una huella de almacenamiento reducida (0,1 GB en el repositorio) y una licencia permisiva MIT. La entrada de texto se procesa mediante fonemas espeak-ng en alfabeto IPA, lo que exige la instalación del binario espeak-ng o del extra de Python correspondiente. Es relevante para proyectos que necesitan una voz polaca ligera, ejecutable localmente y sin dependencias de servicios en la nube.

La ficha se basa exclusivamente en la información publicada en Hugging Face y en la model card; no se dispone de detalles sobre el número de parámetros, la longitud de contexto (no aplica a TTS) ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl-PL (polaco) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales. El modelo produce audio directamente a partir de fonemas, sin necesidad de un vocoder separado en tiempo de inferencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá de las propias de VITS. El modelo upstream es WitoldG/polish_piper_models, y esta versión es un empaquetado ONNX para phoonnx. La entrada de texto se normaliza y convierte a fonemas mediante scriptconv y espeak-ng.

## Capacidades

- Síntesis de voz (text-to-speech) en polaco (pl-PL) a partir de texto escrito.
- Generación de audio en formato WAV mediante la API de phoonnx (voice.synthesize_wav).
- Entrada basada en fonemas espeak-ng en alfabeto IPA, lo que permite un control preciso de la pronunciación.
- Integración con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecución en Python y en el navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, agentes, razonamiento multi-step ni otras capacidades de modelos de lenguaje; es exclusivamente un modelo TTS.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz locales en polaco: el modelo puede integrarse en OVOS como módulo TTS para leer respuestas del asistente en tiempo real, gracias a su formato ONNX ligero y su ejecución en CPU.
- Lectura de textos en aplicaciones de accesibilidad: se puede usar para convertir artículos o documentos en audio para usuarios con discapacidad visual, invocando voice.synthesize_wav sobre cada fragmento de texto.
- Generación de audiolibros o podcasts automatizados: el modelo sintetiza frases en polaco de forma secuencial, y su reducido tamaño (0,1 GB) permite procesar grandes volúmenes de texto en servidores sin GPU.
- Sistemas de navegación o anuncios por voz: integrado en aplicaciones de movilidad, el modelo puede generar indicaciones habladas en polaco con baja latencia al ejecutarse en local.
- Pruebas de integración continua para pipelines de TTS: al ser un modelo ONNX pequeño, se puede usar en tests automatizados para validar la calidad de la síntesis y la integración con phoonnx sin depender de servicios externos.
- Prototipado de interfaces conversacionales en polaco: desarrolladores que necesiten una voz polaca para demos o MVPs pueden cargar el modelo con TTSModelManager y generar audio en pocas líneas de código.
- Educación y aprendizaje de idiomas: el modelo puede generar pronunciaciones de palabras o frases en polaco para aplicaciones de aprendizaje, con control de fonemas mediante espeak-ng.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para ejecución en CPU con ONNX Runtime.
- GPU recomendadas: no disponible; al ser un modelo VITS pequeño (0,1 GB), no requiere GPU dedicada.
- Cabe en cualquier GPU consumer e incluso en CPU de gama baja; no se especifican requisitos mínimos.
- Opciones de despliegue: phoonnx (Python), OVOS mediante ovos-tts-plugin-phoonnx, y phoonnx.js en el navegador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamano | Notas |
|---|---|---|---|---|---|---|
| vits-pl_pl-jarvis | VITS | pl-PL | MIT | ONNX | 0,1 GB | Empaquetado para phoonnx |
| WitoldG/polish_piper_models (upstream) | VITS | pl-PL | no disponible | no disponible | no disponible | Modelo original del que deriva |
| Otros modelos VITS de la colección Phoonnx | VITS | varios | MIT (segun colección) | ONNX | variable | Misma librería de ejecución |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta polaco (pl-PL); no es multilingüe.
- La calidad de la síntesis depende de la correcta instalación de espeak-ng; si se usa el port espyak, algunos fonemas pueden diferir y provocar pronunciaciones incorrectas.
- No se dispone de información sobre sesgos, riesgo de alucinación (no aplica a TTS en el sentido habitual) ni limitaciones de contexto.
- La licencia es MIT, lo que permite uso comercial, pero se recomienda revisar los términos del modelo upstream (WitoldG/polish_piper_models), ya que la model card indica que "the upstream release states its terms".
- El modelo está empaquetado para phoonnx; su uso fuera de esta librería requeriría adaptar la entrada de fonemas y el runtime ONNX.
- No se han publicado métricas de calidad (MOS, inteligibilidad) en la información disponible, por lo que la evaluación subjetiva queda a cargo del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-pl_pl-jarvis
- Modelo upstream: https://huggingface.co/WitoldG/polish_piper_models
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
