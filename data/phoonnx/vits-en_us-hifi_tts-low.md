# Phoonnx/vits-en_us-hifi_tts-low

## Resumen

vits-en_us-hifi_tts-low es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su suite de voces Mimic3 y empaquetado por Phoonnx en formato ONNX para su libreria de TTS homonima. El modelo convierte texto en ingles estadounidense en audio, tomando como entrada fonemas IPA generados por el fonemizador gruut, y esta pensado para sintesis de voz ligera y de baja latencia en entornos con recursos limitados.

La etiqueta "low" del nombre hace referencia a la variante de baja calidad o bajo coste computacional de la voz hifi-tts de Mimic3, lo que lo situa como una opcion para asistentes de voz embebidos, sistemas de domotica y aplicaciones donde el tamano del modelo (0,1 GB en el repositorio) y la velocidad priman sobre la fidelidad acustica maxima. Su integracion con OVOS (Open Voice OS) mediante el plugin ovos-tts-plugin-phoonnx lo orienta claramente al ecosistema de asistentes de voz open source.

Es relevante ahora porque ofrece una via sencilla de desplegar TTS neuronal en ingles dentro de pipelines Python y en dispositivos modestos, sin dependencias de servicios en la nube, bajo una licencia CC-BY-SA-4.0 que permite uso comercial con atribucion y comparticion de obra derivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX ya exportados) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut, alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de ejecucion | phoonnx |
| Autor original | Mycroft AI (voces Mimic3) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujo normalizador y un discriminador adversarial entrenado con perdidas de dominio temporal y espectral, junto con un modelado de duracion por alineamiento monotono. El resultado es un modelo que genera waveforms directamente a partir de fonemas sin necesidad de un vocoder externo separado.

En este caso, el modelo procede de la voz en_US/hifi-tts_low del repositorio mimic3-voices de Mycroft AI. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino, ya que la model card no detalla el proceso de entrenamiento. La innovacion practica aportada por Phoonnx es el empaquetado en ONNX y la integracion con la libreria scriptconv para normalizacion de texto y fonemizacion con gruut, lo que simplifica el despliegue en produccion.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en formato WAV.
- Conversion texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Generacion de audio de baja latencia orientada a variantes "low" de recursos reducidos.
- Integracion nativa con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Uso programatico en Python a traves de TTSModelManager y la API de voces de phoonnx.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz embebidos en OVOS: el modelo se selecciona como voz en mycroft.conf y sintetiza respuestas del asistente en ingles con baja carga de CPU, gracias a su formato ONNX y tamano reducido.
- Domotica y dispositivos IoT: al ocupar apenas 0,1 GB y ejecutarse via ONNX Runtime, puede desplegarse en Raspberry Pi o dispositivos similares para anuncios de voz locales sin conexion a la nube.
- Lectura de notificaciones y alertas: integrado en scripts Python que convierten mensajes de texto en audio WAV para sistemas de monitorizacion o paneles de control.
- Prototipado rapido de interfaces de voz: la instalacion con pip y el uso de TTSModelManager permiten incorporar TTS en un proyecto Python en pocas lineas para pruebas de concepto.
- Generacion de audiolibros o contenido narrado de bajo coste: adecuado cuando la fidelidad acustica no es critica y se prioriza el rendimiento por lotes.
- Accesibilidad: lectura en voz alta de contenido en ingles para aplicaciones de asistencia a personas con discapacidad visual, ejecutandose localmente y preservando la privacidad.
- Sistemas de respuesta vocal en call centers internos o IVR: sintesis de frases cortas en ingles con latencia baja en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX de 0,1 GB, la huella de memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) aceleraria la inferencia, aunque no se documentan requisitos especificos.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna, e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: phoonnx (Python), OVOS mediante ovos-tts-plugin-phoonnx, y ONNX Runtime de forma directa.
- Latencia y throughput: no disponibles en la informacion proporcionada; la variante "low" sugiere un coste computacional reducido, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-en_us-hifi_tts-low (este) | VITS | en-US | 0,1 GB | CC-BY-SA-4.0 | ONNX |
| Otras voces Mimic3 en_US (hifi-tts, glados, etc.) | VITS | en-US | variable | CC-BY-SA-4.0 | ONNX |
| Piper (voces en_US) | VITS | en-US | variable | MIT / otras | ONNX |
| Coqui TTS (modelos VITS) | VITS | multiidioma | variable | MPL-2.0 / otras | PyTorch |

La comparativa detallada de rendimiento no esta disponible en la informacion proporcionada. Frente a Piper, este modelo comparte la base VITS y el formato ONNX, pero se integra en el ecosistema phoonnx/OVOS en lugar de en el ecosistema Piper.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense; no es multilingue.
- Al ser una variante "low", la calidad acustica es inferior a la de modelos TTS de mayor tamano; puede sonar menos natural.
- Riesgo de errores de pronunciacion en palabras fuera de vocabulario, nombres propios o siglas, dependiendo de la fonemizacion de gruut.
- No se documentan sesgos especificos, pero al ser un modelo entrenado sobre datos de Mycroft AI puede reflejar sesgos acusticos del dataset original.
- La licencia CC-BY-SA-4.0 permite uso comercial, pero exige atribucion y que las obras derivadas se compartan bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No dispone de control de prosodia, emociones ni estilos; la salida es una sintesis neutra.
- La model card no detalla el proceso de entrenamiento ni metricas de calidad, lo que dificulta evaluar su idoneidad en produccion sin pruebas propias.
- Depende del ecosistema phoonnx y scriptconv; su mantenimiento futuro esta ligado a esos proyectos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Phoonnx/vits-en_us-hifi_tts-low)
- [Repositorio upstream de la voz en mimic3-voices](https://github.com/MycroftAI/mimic3-voices/tree/master/voices/en_US/hifi-tts_low)
- [Libreria phoonnx](https://github.com/TigreGotico/phoonnx)
- [Libreria scriptconv](https://github.com/TigreGotico/scriptconv)
- [Coleccion de modelos VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
