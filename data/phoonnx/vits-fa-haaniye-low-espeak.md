# Phoonnx/vits-fa-haaniye-low-espeak

## Resumen

vits-fa-haaniye-low-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su conjunto de voces Mimic3 y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en persa (farsi) a audio, recibiendo como entrada fonemas generados por espeak-ng en alfabeto IPA. Se trata de una voz etiquetada como "low", lo que indica una variante de baja calidad o bajo coste computacional dentro del catalogo de voces de Mimic3.

El modelo resuelve el problema de la sintesis de voz en persa dentro del ecosistema OVOS (Open Voice OS), permitiendo a asistentes de voz y aplicaciones de lectura en voz alta generar habla en farsi sin depender de servicios en la nube. Su empaquetado en ONNX y su integracion en phoonnx lo hacen desplegable tanto en Python como en el navegador mediante phoonnx.js.

Con un tamano de repositorio de 0,1 GB, es un modelo ligero orientado a inferencia en entornos con recursos limitados. La relevancia actual radica en su integracion dentro de una cadena de herramientas open source (phoonnx, scriptconv, OVOS) que facilita el despliegue de TTS multilingue en asistentes de voz locales y aplicaciones web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | Persa (fa) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak (alfabeto IPA) |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador variational autoencoder, un decoder basado en normalizing flows y un discriminador adversarial entrenado con aprendizaje adversarial, ademas de un modelado de duracion estocastico. Esta disenada para generar audio de forma directa a partir de texto sin necesidad de un vocoder separado, produciendo formas de onda de alta fidelidad.

En este caso concreto, el modelo no entrena sobre texto crudo sino sobre fonemas espeak en alfabeto IPA, lo que requiere un front-end de fonemizacion previo. El autor original es Mycroft AI, y el modelo proviene del repositorio mimic3-voices, en la ruta voices/fa/haaniye_low. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card no los detalla. La innovacion principal en este empaquetado es la conversion a ONNX y su integracion con la libreria phoonnx para inferencia portable.

## Capacidades

- Sintesis de voz (text-to-speech) en persa (farsi) a partir de texto de entrada.
- Conversion de texto a fonemas espeak en alfabeto IPA como paso previo a la sintesis.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx para asistentes de voz.
- Ejecucion en navegador mediante phoonnx.js con entrada espeak o unicode.
- No soporta tool calling ni function calling (no aplica a TTS).
- No soporta agentes ni razonamiento multi-paso (no aplica a TTS).
- Capacidad multilingue limitada exclusivamente al persa.

## Casos de uso

- Asistentes de voz locales en persa: el modelo se integra en OVOS mediante el plugin ovos-tts-plugin-phoonnx, permitiendo a un asistente domestico responder en farsi sin conexion a servicios en la nube, gracias a su naturaleza ONNX y su bajo peso (0,1 GB).
- Lectura en voz alta de contenido web en persa: aplicaciones de accesibilidad pueden sintetizar articulos o documentos en farsi usando la API de phoonnx, convirtiendo el texto a fonemas espeak y generando audio WAV.
- Sistemas de anuncios automatizados en farsi: en entornos como estaciones de transporte o comercios, el modelo puede generar anuncios pregrabados o dinamicos en persa con baja latencia al ejecutarse en CPU.
- Prototipado de interfaces conversacionales en persa: desarrolladores que necesiten validar un flujo de voz en farsi pueden usar este modelo ligero para generar respuestas de audio rapidamente sin infraestructura GPU.
- Educacion y aprendizaje de idiomas: el modelo puede generar pronunciaciones de texto persa para aplicaciones de aprendizaje, aunque la calidad "low" de la voz debe tenerse en cuenta para este uso.
- Integracion en aplicaciones web: mediante phoonnx.js, el modelo puede ejecutarse en el navegador para generar audio en persa en tiempo real, util para demos o aplicaciones de lectura sin backend.
- Automatizacion de contenido de audio para podcasts o audiolibros en persa: aunque la calidad es limitada, puede servir para generar borradores de audio o contenido de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un modelo ONNX de 0,1 GB, es probable que quepa en CPU y en GPUs de gama baja, pero no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible. Por el tamano del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, pero no hay datos oficiales.
- Cabe en GPU consumer: si, por el reducido tamano del repositorio (0,1 GB), aunque no se especifican requisitos exactos.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). Requiere espeak-ng instalado o el extra phoonnx[espeak].
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Contexto |
|---|---|---|---|---|---|---|
| vits-fa-haaniye-low-espeak | VITS | Persa (fa) | 0,1 GB | CC-BY-SA-4.0 | ONNX | no aplica |
| Otras voces Mimic3 (mismo repositorio) | VITS | Multiples idiomas | Variable | CC-BY-SA-4.0 | ONNX | no aplica |
| Modelos TTS multilingue genericos | no disponible | Multiples | no disponible | no disponible | no disponible | no aplica |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La voz esta etiquetada como "low", lo que sugiere una calidad de sintesis inferior a otras variantes del mismo catalogo; puede presentar artefactos o naturalidad reducida.
- El modelo solo soporta persa (fa); no es multilingue.
- Requiere un front-end de fonemizacion con espeak-ng; sin el instalado, el modelo no puede procesar texto correctamente. El uso de espyak (puerto de espeak-ng) puede provocar errores de pronunciacion en algunas palabras, segun advierte la model card.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para productos propietarios.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre tasas de alucinacion (no aplica directamente a TTS, pero si a posibles errores de pronunciacion).
- Al ser un modelo de TTS, no genera texto ni razona; las limitaciones de contexto e idioma se reducen a la fonetica del persa.
- No hay datos publicados sobre latencia, throughput ni requisitos exactos de hardware, lo que dificulta la planificacion de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-fa-haaniye-low-espeak
- Repositorio upstream (Mycroft AI): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/fa/haaniye_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS en Hugging Face: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
