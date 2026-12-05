# Phoonnx/styletts2-multi-kokoro-82m-espeak_misaki

## Resumen

styletts2-multi-kokoro-82m-espeak_misaki es un modelo de sintesis de voz (text-to-speech) derivado de hexgrad/Kokoro-82M, un modelo StyleTTS2 de 82 millones de parametros, empaquetado en formato ONNX por el proyecto Phoonnx para su uso con la libreria de inferencia phoonnx. El modelo original fue desarrollado por hexgrad y convertido a ONNX por onnx-community; esta ficha corresponde al empaquetado especifico de Phoonnx que anade el front-end de texto basado en fonemizadores espeak y misaki.

El modelo resuelve el problema de generar voz sintetica de calidad en ocho idiomas (ingles britanico y estadounidense, espanol, frances, hindi, italiano, japones, portugues de Brasil y chino) con un unico checkpoint de tan solo 82 millones de parametros, lo que lo hace apto para despliegue en CPU y dispositivos de recursos limitados. Su relevancia actual radica en que combina una arquitectura StyleTTS2 ligera con un pipeline de fonemizacion maduro (espeak-ng y los fonemizadores misaki para ingles, japones y chino), facilitando integracion en asistentes de voz como OVOS.

El paquete incluye 54 voces predefinidas identificadas por codigos de idioma y genero (por ejemplo `kokoro/af`, `kokoro/em_alex`, `kokoro/zf_xiaoxiao`), lo que permite seleccionar timbre y acento sin reentrenamiento. La licencia declarada es Apache 2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (sintesis de voz neuronal) |
| Parametros totales | 82 millones (segun nombre del modelo upstream Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no acepta contexto de texto largo como un LLM) |
| Tipos de cuantizacion | no disponible (formato ONNX; el repo ocupa 0,5 GB) |
| Idiomas soportados | en-GB, en-US, es, fr, hi, it, ja-JP, pt-BR, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak (IPA), misaki_en (IPA), misaki_ja (IPA), misaki_zh (IPA) |
| Voces incluidas | 54 voces predefinidas (prefijos af, am, bf, bm, ef, em, ff, hf, hm, if, im, jf, jm, pf, pm, zf, zm) |
| Libreria de inferencia | phoonnx (Python); plugin ovos-tts-plugin-phoonnx para OVOS |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Kokoro-82M de hexgrad, construido sobre la arquitectura StyleTTS2, un sistema de sintesis de voz neuronal que combina un generador acustico con un decodificador vocacional y utiliza representaciones de estilo para controlar prosodia y timbre. Con 82 millones de parametros, es un modelo considerablemente mas pequeno que los sistemas TTS basados en difusion o en LLM, lo que reduce drasticamente los requisitos de computo en inferencia.

La informacion proporcionada no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino especifico. El empaquetado de Phoonnx anade un front-end de texto basado en la libreria scriptconv, que normaliza el texto y lo convierte a fonemas IPA mediante espeak-ng (para todos los idiomas) o los fonemizadores misaki para ingles, japones y chino. La conversion a ONNX la realiza onnx-community (Kokoro-82M-v1.0-ONNX), lo que habilita ejecucion portable sin dependencia de PyTorch.

Una innovacion practica del empaquetado es la separacion entre el modelo acustico y el front-end de fonemizacion, permitiendo intercambiar fonemizadores (espeak frente a misaki) segun el idioma y la precision deseada. El autor advierte que algunos fonemas de espyak (port de espeak-ng en Python) difieren de los de espeak-ng nativo, lo que puede provocar pronunciaciones incorrectas en ciertas palabras si no se instala espeak-ng.

## Capacidades

- Sintesis de voz multiidioma en ocho idiomas: ingles (GB y US), espanol, frances, hindi, italiano, japones, portugues de Brasil y chino.
- 54 voces predefinidas con distintos timbres, generos y acentos, seleccionables por identificador (por ejemplo `kokoro/af_heart`, `kokoro/em_alex`, `kokoro/jf_gongitsune`).
- Generacion de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Fonemizacion basada en IPA mediante espeak-ng y los fonemizadores misaki (en, ja, zh) para mayor fidelidad en esos idiomas.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecucion en CPU y entornos con recursos limitados gracias al formato ONNX y al reducido tamano del modelo.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision: es exclusivamente un modelo de sintesis de voz.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede ejecutarse en CPU dentro de un asistente tipo OVOS o Mycroft mediante el plugin oficial, generando respuestas habladas en tiempo real sin GPU dedicada gracias a sus 82 millones de parametros.
- Lectura de contenido en aplicaciones de accesibilidad: convertir articulos, notificaciones o mensajes en audio en varios idiomas (es, en, fr, it, pt) con una unica instalacion y seleccion de voz por locale.
- Generacion de audiolibros y podcasts automatizados: sintetizar narraciones largas dividiendo el texto en frases y eligiendo voces distintas por personaje o seccion entre las 54 disponibles.
- Localizacion de productos digitales: producir locuciones en ocho idiomas para tutoriales, menus de aplicaciones o mensajes de sistema sin contratar voces humanas por idioma.
- Sistemas de anuncios publicos y telefonia interactiva (IVR): generar mensajes de voz dinamicos en tiempo real con baja latencia en servidores modestos, usando el formato ONNX para despliegue portable.
- Prototipado rapido de interfaces conversacionales: integrar TTS en demos de chatbots o agentes de voz para validar la experiencia de usuario antes de invertir en un proveedor comercial.
- Investigacion en prosodia y fonetica: al exponer fonemas IPA como entrada, permite experimentar con transcripciones foneticas controladas y comparar fonemizadores (espeak frente a misaki) sobre el mismo modelo acustico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo de 82 millones de parametros en ONNX y 0,5 GB de repositorio, es viable en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) seria sobredimensionada, y el modelo esta pensado para ejecucion en CPU.
- Cabe en GPU consumer: si, con amplio margen; tambien en dispositivos de bajos recursos y en CPU.
- Opciones de despliegue: libreria phoonnx (Python) y plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Dependencias: espeak-ng instalado en el sistema (por ejemplo `apt install espeak-ng`) o el extra `phoonnx[espeak]` con espyak; el extra `scriptconv[misaki]` para fonemizadores misaki.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| styletts2-multi-kokoro-82m-espeak_misaki (este) | 82 M | 8 (en, es, fr, hi, it, ja, pt, zh) | ONNX | Apache 2.0 | Empaquetado phoonnx con 54 voces y front-end espeak/misaki |
| hexgrad/Kokoro-82M (upstream) | 82 M | 8 | pesos originales (PyTorch) | Apache 2.0 | Modelo de origen; requiere conversion o uso con su propio runtime |
| onnx-community/Kokoro-82M-v1.0-ONNX | 82 M | 8 | ONNX | Apache 2.0 | Conversion ONNX base sin el front-end de phoonnx |
| Otros modelos StyleTTS2 de la coleccion Phoonnx | variable | variable | ONNX | Apache 2.0 | Variantes empaquetadas del mismo ecosistema |

No se dispone de datos de benchmarks para comparar el rendimiento objetivo (MOS, WER de sintesis) con alternativas como Piper, VITS o XTTS en la informacion proporcionada.

## Limitaciones y advertencias

- La calidad de pronunciacion depende del fonemizador: si se usa espyak en lugar de espeak-ng nativo, algunas palabras pueden pronunciarse incorrectamente.
- No es un modelo de lenguaje: no razona, no sigue instrucciones complejas ni soporta tool calling; solo convierte texto (o fonemas) en audio.
- El modelo card no documenta sesgos de genero, acento o idioma en las voces incluidas; la seleccion de voces por prefijo (af, am, etc.) refleja genero y locale, pero no se detallan limitaciones de representatividad.
- Riesgo de artefactos acusticos en textos muy largos o con caracteres fuera del inventario fonetico soportado; se recomienda segmentar el texto en frases.
- Cobertura idiomatica desigual: el modelo declara ocho idiomas, pero el front-end misaki solo cubre en, ja y zh; el resto depende de espeak, con calidad potencialmente variable.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo upstream (hexgrad/Kokoro-82M) y de las dependencias (espeak-ng es GPL, lo que puede afectar a la distribucion si se enlaza).
- El repositorio tiene pocas descargas (232) y cero likes en el momento de la consulta, lo que sugiere un ecosistema pequeno y poca validacion comunitaria.
- La fecha de creacion indicada (2026-11-14) es posterior a la consulta; conviene verificar la vigencia de los enlaces y del paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-multi-kokoro-82m-espeak_misaki
- Modelo upstream: https://huggingface.co/hexgrad/Kokoro-82M
- Conversion ONNX: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
