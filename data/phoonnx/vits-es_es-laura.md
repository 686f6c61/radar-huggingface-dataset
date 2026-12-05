# Phoonnx/vits-es_es-laura

## Resumen

vits-es_es-laura es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el HiTZ Center (Universidad del Pais Vasco) bajo el identificador HiTZ/TTS-es_laura y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo convierte texto en castellano de Espana (es-ES) en audio inteligible, tomando como entrada fonemas en alfabeto IPA generados por el fonemizador AhoTTS.

El modelo resuelve el problema de la sintesis de voz en castellano dentro del ecosistema OVOS (Open Voice OS), un asistente de voz de codigo abierto. Su empaquetado como ONNX permite inferencia sin dependencias de frameworks de deep learning pesados, lo que facilita el despliegue en entornos con recursos limitados. El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo compacto orientado a inferencia en CPU o GPU de gama baja.

La relevancia actual radica en su integracion con el plugin ovos-tts-plugin-phoonnx, que permite a los desarrolladores de asistentes de voz de codigo abierto incorporar una voz en castellano con licencia Apache 2.0 sin depender de servicios en la nube. No se dispone de informacion publica sobre el numero de parametros ni la longitud de contexto en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | es-ES (castellano de Espana) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas ahotts en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina inferencia variacional, aprendizaje adversarial y alineamiento monotono para generar audio directamente a partir de fonemas, sin necesidad de un modelo acustico y un vocoder separados. El modelo original fue entrenado por el HiTZ Center, aunque la informacion proporcionada no detalla el numero de horas de audio, la composicion del dataset ni si se emplearon tecnicas de RLHF o fine-tuning especifico.

El empaquetado de Phoonnx convierte los pesos originales a formato ONNX para su ejecucion con la libreria phoonnx, que gestiona la carga del modelo y la sintesis a WAV. El front-end de texto delega en scriptconv, que normaliza el texto y lo convierte en fonemas mediante AhoTTSPhonemizer del paquete scriptconv_copyleft.phonemizers.eu. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz en castellano de Espana (es-ES) a partir de texto.
- Conversion de texto a fonemas IPA mediante el fonemizador AhoTTS.
- Generacion de audio en formato WAV.
- Integracion con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion en Python a traves de la API de TTSModelManager.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada exclusivamente al castellano de Espana.

## Casos de uso

- Asistentes de voz de codigo abierto: el modelo se integra en OVOS mediante el plugin ovos-tts-plugin-phoonnx, permitiendo respuestas habladas en castellano en asistentes domesticos sin depender de APIs en la nube, gracias a su formato ONNX y su tamano reducido (0,1 GB).
- Lectura de notificaciones y alertas: se puede usar para convertir mensajes de texto en audio en sistemas de monitorizacion o domotica, sintetizando frases cortas en es-ES con baja latencia al ejecutarse en CPU.
- Accesibilidad para personas con discapacidad visual: integracion en lectores de pantalla o aplicaciones de lectura de documentos que requieran una voz en castellano con licencia permisiva.
- Generacion de audiolibros o contenido educativo: sintesis por lotes de textos largos divididos en frases, usando la API de phoonnx para generar archivos WAV por segmento.
- Pruebas de integracion en pipelines de CI/CD: al ser un modelo ONNX ligero, se puede incluir en tests automatizados que verifiquen la generacion de audio sin necesidad de GPU.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz en castellano para validar flujos de dialogo antes de invertir en servicios TTS comerciales.
- Sistemas de anuncios publicos o kioscos interactivos: sintesis de mensajes dinamicos en es-ES en entornos con recursos de computo limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo ocupa 0,1 GB en disco y al ser ONNX puede ejecutarse en CPU.
- GPU recomendadas: no disponible; por el tamano del modelo, es probable que funcione en GPU consumer, pero no se confirma en la documentacion.
- Cabe en GPU consumer: no confirmado, aunque el tamano del repositorio (0,1 GB) sugiere que si.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria (TTS en castellano).

## Limitaciones y advertencias

- El modelo solo soporta castellano de Espana (es-ES); no se ha validado para otros dialectos o idiomas.
- La entrada debe ser texto normalizado y convertido a fonemas IPA mediante AhoTTS; un fallo en el front-end puede degradar la calidad del audio.
- No se dispone de informacion sobre sesgos de generacion (por ejemplo, sesgos de genero o prosodia) ni sobre la calidad subjetiva del audio (MOS).
- Riesgo de alucinacion no aplica en el sentido de modelos de lenguaje, pero puede haber errores de pronunciacion en palabras fuera del vocabulario o nombres propios.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream HiTZ/TTS-es_laura, ya que la model card indica que el upstream declara Apache 2.0.
- El modelo tiene solo 137 descargas y 0 likes, lo que indica poca validacion comunitaria; se recomienda probarlo en el caso de uso concreto antes de produccion.
- No se dispone de informacion sobre el numero de parametros, lo que limita la estimacion precisa de requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-es_es-laura
- Modelo upstream: https://huggingface.co/HiTZ/TTS-es_laura
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
