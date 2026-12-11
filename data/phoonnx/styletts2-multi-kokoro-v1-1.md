# Phoonnx/styletts2-multi-kokoro-v1.1

## Resumen

Phoonnx/styletts2-multi-kokoro-v1.1 es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura StyleTTS2, derivado del modelo Kokoro-82M-v1.1-zh de hexgrad y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo resuelve la conversion de texto a audio en ingles (variantes en-GB y en-US) y chino mandarin, con un tamano de repositorio de aproximadamente 0,1 GB, lo que lo situa en la categoria de modelos TTS ligeros aptos para despliegue en entornos con recursos limitados.

La relevancia de este empaquetado radica en su integracion con el ecosistema phoonnx y OVOS (Open Voice OS), lo que permite incorporar sintesis de voz multilingue en asistentes de voz y aplicaciones de automatizacion sin depender de servicios en la nube. El modelo incluye un front-end de texto basado en la libreria scriptconv, con fonemizadores especificos para ingles (misaki_en, alfabeto IPA) y chino (misaki_zh, alfabeto bopomofo).

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y cuenta con un conjunto amplio de voces predefinidas (masculinas y femeninas, en ingles y chino) identificadas por codigos como af_maple, bf_vale o zf_001. No se dispone de informacion detallada sobre el proceso de entrenamiento, el numero exacto de parametros ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (TTS no autorregresivo basado en difusion) |
| Parametros totales | no disponible (el modelo upstream se denomina Kokoro-82M, lo que sugiere ~82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato ONNX) |
| Idiomas soportados | en-GB, en-US, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas misaki_en (IPA) y misaki_zh (bopomofo) |
| Tamano del repositorio | ~0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura StyleTTS2, un sistema de sintesis de voz no autorregresivo que combina un codificador de estilo y un decodificador basado en difusion para generar audio de alta calidad. Esta arquitectura permite controlar el estilo prosodico de la voz generada y se caracteriza por su eficiencia computacional en comparacion con modelos TTS autorregresivos. El modelo concreto es una conversion ONNX del checkpoint Kokoro-82M-v1.1-zh de hexgrad, realizada por onnx-community, y posteriormente empaquetada por Phoonnx para su integracion en su libreria.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo upstream Kokoro-82M-v1.1-zh esta disenado para sintesis multilingue en ingles y chino, y el empaquetado de Phoonnx anade un front-end de texto basado en scriptconv que normaliza el texto y lo convierte a fonemas mediante los fonemizadores MisakiEnPhonemizer y MisakiZhPhonemizer. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Sintesis de voz multilingue en ingles britanico (en-GB), ingles estadounidense (en-US) y chino mandarin (zh).
- Generacion de audio a partir de texto con control de estilo y prosodia inherente a la arquitectura StyleTTS2.
- Amplio catalogo de voces predefinidas: 3 voces en ingles (af_maple, af_sol, bf_vale) y mas de 90 voces en chino (prefijos zf_ para femeninas y zm_ para masculinas).
- Integracion con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx para asistentes de voz.
- Front-end de texto con normalizacion y fonemizacion mediante scriptconv (misaki_en y misaki_zh).
- Ejecucion en formato ONNX, lo que facilita el despliegue en CPU y GPU sin dependencias de frameworks de deep learning pesados.
- No se documentan capacidades de clonacion de voz, control emocional explicito, tool calling ni razonamiento multi-paso (no aplicables a un modelo TTS).

## Casos de uso

- Asistentes de voz locales: el modelo puede integrarse en OVOS mediante el plugin ovos-tts-plugin-phoonnx para generar respuestas habladas en ingles y chino sin conexion a internet, gracias a su formato ONNX ligero (~0,1 GB) y su licencia permisiva.
- Lectura de articulos y documentos: con un front-end de normalizacion de texto y fonemizacion, el modelo convierte texto largo en audio, adecuado para aplicaciones de accesibilidad o lectura automatizada en entornos editoriales.
- Sistemas de atencion al cliente: sintesis de respuestas en ingles y chino para chatbots telefonicos o IVR, con voces masculinas y femeninas seleccionables segun el contexto y la region (en-GB frente a en-US).
- Generacion de audiolibros y contenido educativo: el amplio catalogo de voces chinas (mas de 90) permite narrar contenido con diferentes timbres y estilos, adecuado para plataformas de aprendizaje de idiomas o divulgacion.
- Integracion en pipelines de CI/CD para pruebas de audio: al ser un modelo ONNX pequeno, puede ejecutarse en contenedores ligeros para generar muestras de audio en pruebas automatizadas de calidad de voz o de localizacion.
- Prototipado rapido de aplicaciones TTS: la instalacion mediante pip install --pre phoonnx y la API de TTSModelManager permiten a desarrolladores integrar sintesis de voz en pocas lineas de codigo, ideal para validar productos antes de escalar a modelos mayores.
- Localizacion de contenido multimedia: generacion de pistas de voz en ingles y chino para videos, tutoriales o presentaciones, con seleccion de variante regional (en-GB o en-US) y voz concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un modelo de ~82M de parametros en formato ONNX, el uso de memoria es reducido (tipicamente por debajo de 1 GB en FP32 y menos en cuantizacion INT8).
- GPU recomendadas: no se especifican; por el tamano del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente, y tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual e incluso en dispositivos de borde, dado el reducido tamano del repositorio (~0,1 GB).
- Opciones de despliegue: phoonnx (Python y OVOS), ONNX Runtime; no se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| Phoonnx/styletts2-multi-kokoro-v1.1 | ~82M (upstream) | en-GB, en-US, zh | ONNX | Apache 2.0 | no disponible |
| hexgrad/Kokoro-82M-v1.1-zh | ~82M | en, zh | safetensors / ONNX | Apache 2.0 | no disponible |
| onnx-community/Kokoro-82M-v1.1-zh-ONNX | ~82M | en, zh | ONNX | Apache 2.0 | no disponible |
| Otros modelos StyleTTS2 del catalogo Phoonnx | no disponible | variable | ONNX | variable | no disponible |

La comparativa se limita a las variantes del mismo modelo upstream, ya que no se dispone de datos de rendimiento de otros modelos TTS comparables en la informacion proporcionada. El modelo se diferencia de sus antecesores principalmente por el empaquetado para phoonnx y la integracion con el front-end scriptconv.

## Limitaciones y advertencias

- Solo soporta ingles (en-GB y en-US) y chino mandarin (zh); no cubre otros idiomas.
- No se dispone de informacion sobre sesgos de generacion de voz por genero, acento o dialecto; el catalogo de voces esta sesgado hacia el chino (mas de 90 voces) frente al ingles (3 voces).
- Riesgo de errores de pronunciacion en palabras fuera del vocabulario o en textos con caracteres especiales, dependiente de la calidad de los fonemizadores misaki_en y misaki_zh.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream y de los fonemizadores de scriptconv (el extra scriptconv[misaki] proviene de scriptconv_copyleft, lo que puede implicar condiciones adicionales).
- El modelo esta empaquetado para la libreria phoonnx; su uso fuera de este ecosistema requiere convertir o adaptar los pesos ONNX manualmente.
- No se documentan mecanismos de control emocional explicito ni clonacion de voz; el estilo se limita a la prosodia aprendida por voz.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se dispone de informacion sobre latencia, throughput ni calidad objetiva (MOS) para evaluar su idoneidad en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-multi-kokoro-v1.1
- Modelo upstream: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- Conversion ONNX: https://huggingface.co/onnx-community/Kokoro-82M-v1.1-zh-ONNX
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
