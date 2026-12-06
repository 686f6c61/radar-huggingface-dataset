# Phoonnx/vits-hi_in-pratham

## Resumen

`vits-hi_in-pratham` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo original procede del repositorio de voces Piper de PravalX, concretamente de la variante `hi_IN/pratham/medium`, y está orientado exclusivamente al hindi de la India (`hi-IN`). Su función es convertir texto en audio inteligible con una calidad media, pensada para asistentes de voz y sistemas embebidos más que para producción de audio de alta fidelidad.

La relevancia de este modelo reside en su formato de despliegue: al estar empaquetado como ONNX para phoonnx, puede ejecutarse en Python y en el ecosistema OVOS (Open Voice OS) sin depender de los frameworks de entrenamiento originales. Esto lo hace adecuado para asistentes de voz locales, dispositivos de recursos limitados y aplicaciones que requieren síntesis de voz en hindi sin conexión a servicios en la nube.

El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo compacto y ligero. No se dispone de información detallada sobre el número de parámetros, la longitud de contexto ni los datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | hindi de la India (`hi-IN`) |
| Licencia | other (el upstream declara `cc` en la model card de PravalX/piper-voices) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python y OVOS) |
| Fecha de creacion | 2026-11-14 |
| Fecha de actualizacion | 2026-11-25 |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional condicionado por texto, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado con aprendizaje adversario. El modelo genera audio directamente a partir de fonemas, sin necesidad de un vocoder externo separado, lo que simplifica el despliegue y reduce la latencia.

El modelo original fue entrenado por PravalX como parte de su colección de voces Piper para hindi (`hi_IN/pratham/medium`). No se dispone de información sobre el número de horas de audio, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en TTS). La entrada de texto se procesa mediante fonemización con espeak-ng, que convierte el texto hindi en fonemas IPA antes de pasarlos al modelo. Phoonnx emplea la librería `scriptconv` para la normalización de texto y la fonemización, usando `EspeakPhonemizer` del módulo `scriptconv_copyleft.phonemizers.mul`.

## Capacidades

- Síntesis de voz (text-to-speech) en hindi de la India a partir de texto escrito.
- Conversión de texto a fonemas IPA mediante espeak-ng para la entrada del modelo.
- Generación de audio en formato WAV mediante la API de phoonnx (`voice.synthesize_wav`).
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada exclusivamente al hindi (`hi-IN`).

## Casos de uso

- Asistentes de voz locales en hindi: el modelo puede integrarse en OVOS para responder oralmente a consultas de usuario en hindi, funcionando sin conexión a internet y con un consumo de recursos reducido gracias a su formato ONNX y su tamaño de 0,1 GB.
- Lectura de notificaciones y mensajes: aplicaciones de mensajería o sistemas de alertas pueden convertir texto en audio hindi para usuarios con discapacidad visual o en contextos de conducción, usando la API `synthesize_wav` de phoonnx.
- Sistemas de información pública: tótems o quioscos interactivos en la India que necesiten anunciar información en hindi pueden emplear este modelo para generar locuciones dinámicas sin depender de servicios TTS en la nube.
- Automatización del hogar: integración en asistentes domésticos basados en OVOS para confirmar acciones o leer estados de dispositivos en hindi, aprovechando el plugin `ovos-tts-plugin-phoonnx` y la configuración vía `mycroft.conf`.
- Accesibilidad web: sitios web dirigidos a hablantes de hindi pueden usar phoonnx.js para sintetizar contenido textual en el navegador, ofreciendo lectura en voz alta sin necesidad de backend.
- Prototipado de aplicaciones de voz: desarrolladores que necesiten un TTS rápido y ligero para pruebas de concepto en hindi pueden cargar el modelo con `TTSModelManager` y generar audio en pocas líneas de código.
- Educación y aprendizaje de idiomas: herramientas de aprendizaje de hindi pueden generar pronunciaciones de palabras o frases para practicar la escucha, aunque la calidad media del modelo puede limitar su uso en contextos de enseñanza formal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; dado el tamaño del repositorio (0,1 GB), el modelo es muy ligero y probablemente requiera menos de 1 GB de memoria en inferencia ONNX.
- GPU recomendadas: no se especifican; por su tamaño, cualquier GPU consumer moderna (por ejemplo, GTX 1060 o superior) debería ser suficiente, aunque también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM; también en CPU.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-hi_in-pratham (este modelo) | VITS | hi-IN | 0,1 GB (repo) | other (upstream `cc`) | ONNX | Hugging Face, phoonnx |
| PravalX/piper-voices hi_IN/pratham/medium | VITS | hi-IN | no disponible | cc (segun upstream) | Piper (ONNX) | Hugging Face |
| Otras voces Piper para hindi | VITS | hi-IN | variable | variable | ONNX | Hugging Face (colección Piper) |
| Modelos TTS multilingües comerciales (p. ej. Google Cloud TTS, Amazon Polly) | no disponible | múltiples, incl. hindi | no aplica (servicio) | propietaria | API | Servicios en la nube |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo entrenado con datos de un hablante concreto (pratham), la voz generada estará limitada a ese timbre y estilo, sin diversidad de voces.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir pronunciaciones incorrectas, especialmente si se usa el port espyak en lugar de espeak-ng, ya que algunos fonemas difieren y el modelo puede decir mal algunas palabras.
- Limitaciones de contexto o idioma: el modelo solo soporta hindi (`hi-IN`); no acepta texto en otros idiomas ni dispone de ventana de contexto textual.
- Restricciones de licencia: la licencia declarada es `other`, y el upstream indica `cc` en la model card de PravalX/piper-voices; es necesario verificar los términos exactos de la licencia `cc` (probablemente Creative Commons, pero sin especificar la variante) antes de un uso comercial.
- Caveats para producción: la calidad es media (variante `medium`), adecuada para asistentes y notificaciones pero no para doblaje o audiolibros; requiere espeak-ng instalado para una fonemización correcta; el modelo está empaquetado para phoonnx, por lo que no es directamente compatible con otros frameworks TTS sin conversión.
- El repositorio tiene pocas descargas (91) y ningún like, lo que sugiere una adopción limitada y poca validación por parte de la comunidad.

## Enlaces

- [Hugging Face: Phoonnx/vits-hi_in-pratham](https://huggingface.co/Phoonnx/vits-hi_in-pratham)
- [Upstream: PravalX/piper-voices/hi/hi_IN/pratham/medium](https://huggingface.co/PravalX/piper-voices/tree/main/hi/hi_IN/pratham/medium)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Repositorio phoonnx.js](https://github.com/TigreGotico/phoonnx.js)
- [Demo en vivo de phoonnx.js](https://tigregotico.pt/demo)
- [Colección VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
