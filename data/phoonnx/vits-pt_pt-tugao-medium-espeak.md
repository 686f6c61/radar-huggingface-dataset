# Phoonnx/vits-pt_pt-tugao-medium-espeak

## Resumen

vits-pt_pt-tugao-medium-espeak es un modelo de síntesis de voz (text-to-speech) de arquitectura VITS, empaquetado por Phoonnx a partir de la voz original de Rhasspy publicada en el repositorio piper-voices. Concretamente, deriva de la voz pt_PT/tugão/medium del proyecto Piper, que Rhasspy entrenó para portugués de Portugal con calidad media. Phoonnx se limita a reempaquetar los pesos en formato ONNX para que funcionen con su librería de TTS homónima, orientada al ecosistema OVOS (Open Voice OS).

El modelo resuelve la conversión de texto a audio en portugués europeo mediante fonemas espeak-ng en alfabeto IPA como entrada, lo que lo hace dependiente del fonemizador externo. Es relevante para desarrolladores que necesitan una voz TTS ligera, de licencia MIT y ejecutable en CPU, integrable en asistentes de voz domésticos o pipelines de audio sin infraestructura GPU.

El repositorio ocupa 0,1 GB y tiene un uso muy limitado (74 descargas, 0 likes). La propia model card advierte de que esta versión ha sido sustituida por una revisión posterior (v2) reentrenada sobre los modelos base de Piper 1.5, por lo que se recomienda evaluar esa variante para nuevos despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | portugués de Portugal (pt-PT) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Autor original | Rhasspy (proyecto Piper) |
| Empaquetado | Phoonnx |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial, junto con un decoder de waveform (típicamente HiFi-GAN). Este diseño permite generar audio de forma no autorregresiva a partir de fonemas, con una latencia baja y una calidad razonable para voces de tamano medio. La variante "medium" de Piper corresponde a un compromiso entre calidad y velocidad, pensado para ejecución en CPU.

El modelo original fue entrenado por Rhasspy dentro del proyecto Piper sobre el corpus de voces piper-voices. La model card no detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o ajuste fino; esa información no está disponible en la documentación proporcionada. La innovación relevante aquí es el empaquetado: Phoonnx convierte los pesos a ONNX y los expone mediante su librería, con un front-end de texto que delega la normalización y la fonemización en scriptconv y en el fonemizador espeak-ng. La entrada no es texto crudo, sino fonemas espeak, lo que introduce una dependencia crítica del fonemizador.

## Capacidades

- Síntesis de voz a partir de texto en portugués de Portugal, con salida en audio WAV.
- Fonemización mediante espeak-ng (o el port espyak, con posibles divergencias fonéticas).
- Generación de audio no autorregresiva, adecuada para inferencia en tiempo real o casi real.
- Integración con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecución en Python a través de phoonnx y en navegador a través de phoonnx.js.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje: es exclusivamente un modelo TTS.
- Capacidad multilingüe limitada a pt-PT; no cubre otras variantes del portugués ni otros idiomas.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz domésticos en OVOS: el modelo se selecciona mediante configuración en mycroft.conf y proporciona respuestas habladas en portugués europeo con latencia baja en CPU.
- Lectura de notificaciones y alertas en aplicaciones de domótica: al ser un modelo ligero en ONNX, puede ejecutarse en dispositivos de bajos recursos para convertir mensajes de texto en audio.
- Generación de audiolibros o locuciones de contenido corto: la voz media permite sintetizar frases de forma secuencial y ensamblar pistas de audio en pipelines de postproducción.
- Sistemas de accesibilidad para personas con discapacidad visual: integración en lectores de pantalla o aplicaciones que conviertan texto en voz en portugués de Portugal.
- Pruebas automatizadas de interfaces de voz: generación de utterances sintéticas para validar sistemas de reconocimiento de voz o de diálogo.
- Prototipado rápido de productos de voz: la licencia MIT y el formato ONNX facilitan la experimentación sin dependencias de servicios en la nube.
- Kioscos o terminales de información: respuestas habladas pregrabadas dinámicamente para puntos de atención al público en Portugal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica de forma estricta; el modelo está pensado para inferencia en CPU. El repositorio ocupa 0,1 GB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican; al ser un modelo VITS medium en ONNX, no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, en cualquier GPU con unos pocos cientos de MB libres, aunque no es necesario.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin ovos-tts-plugin-phoonnx; requiere espeak-ng instalado en el sistema.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-pt_pt-tugao-medium-espeak (este) | VITS | pt-PT | MIT | ONNX | Empaquetado por Phoonnx; sustituido por v2 |
| Phoonnx/vits-pt_pt-tugao-medium-espeak-v2 | VITS | pt-PT | MIT (según upstream) | ONNX | Reentrenado sobre Piper 1.5; reemplaza a este |
| rhasspy/piper-voices pt_PT/tugão/medium | VITS | pt-PT | MIT | Piper/ONNX | Fuente original del modelo |
| Otras voces Piper pt-PT | VITS | pt-PT | MIT | ONNX | Disponibles en el repositorio piper-voices |

## Limitaciones y advertencias

- Modelo obsoleto: la model card indica que esta versión ha sido sustituida por v2, reentrenada sobre los modelos base de Piper 1.5.
- Dependencia de espeak-ng: sin el binario instalado, la fonemización puede ser incorrecta; el port espyak produce fonemas distintos y puede pronunciar mal algunas palabras.
- Entrada restringida a fonemas IPA: no acepta texto crudo directamente sin el front-end de scriptconv.
- Cobertura lingüística limitada a pt-PT; no soporta otras variantes ni idiomas.
- Riesgo de pronunciación incorrecta en palabras con fonética irregular, nombres propios o extranjerismos.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling.
- Licencia MIT declarada por el upstream, lo que permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento originales de Piper.
- Sin datos publicados de benchmarks ni de calidad perceptual (MOS) en la información disponible.
- Uso muy limitado en la comunidad (74 descargas), lo que reduce la validación práctica reportada.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-pt_pt-tugao-medium-espeak
- Versión v2: https://huggingface.co/Phoonnx/vits-pt_pt-tugao-medium-espeak-v2
- Upstream Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/pt/pt_PT/tugão/medium
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo: https://tigregotico.pt/demo
