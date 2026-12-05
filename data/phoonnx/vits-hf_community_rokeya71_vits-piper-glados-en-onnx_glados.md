# Phoonnx/vits-hf_community_rokeya71_VITS-Piper-GlaDOS-en-onnx_glados

## Resumen

vits-hf_community_rokeya71_VITS-Piper-GlaDOS-en-onnx_glados es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original fue creado por rokeya71 bajo el nombre VITS-Piper-GlaDOS-en-onnx y reproduce la voz del personaje GlaDOS del videojuego Portal, en ingles estadounidense (en-US). Phoonnx se limita a reempaquetar los pesos en formato ONNX y a integrarlos en su ecosistema de voces, de modo que puedan ejecutarse tanto en Python como en el asistente OVOS o en el navegador mediante phoonnx.js.

El modelo resuelve un caso de uso muy concreto: disponer de una voz sintetica con una identidad sonora reconocible (robotica, femenina, con un timbre caracteristico de GlaDOS) para proyectos de ocio, prototipos, videojuegos, mods o demos. No es un modelo de proposito general ni compite en calidad con sistemas TTS neuronales de gran escala; su valor esta en la ligereza del formato ONNX, la licencia MIT y la facilidad de integracion en pipelines existentes de Phoonnx.

El repositorio ocupa aproximadamente 0,1 GB y acumula 115 descargas en el momento de la consulta. La entrada de texto se realiza mediante fonemas espeak (alfabeto IPA), por lo que requiere espeak-ng o el puerto espyak para funcionar correctamente. No se dispone de informacion publica sobre el tamano en parametros, la composicion del dataset de entrenamiento ni metricas objetivas de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de ejecucion | phoonnx (Python), phoonnx.js (navegador), plugin ovos-tts-plugin-phoonnx |
| Autor original | rokeya71 |
| Empaquetador | Phoonnx |
| Fecha de creacion | 2026-11-14 |
| Fecha de actualizacion | 2026-11-25 |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un codificador de texto, un prior variacional, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de dominio temporal y espectral. El modelo genera directamente la forma de onda a partir de fonemas, sin necesidad de un vocoder separado, lo que simplifica el despliegue y reduce la latencia frente a pipelines en dos etapas.

No se dispone de informacion sobre el numero de tokens de audio empleados en el entrenamiento, la composicion del dataset, la presencia de RLHF/DPO ni detalles del proceso de fine-tuning que dio lugar a la voz GlaDOS. La model card de Phoonnx unicamente indica que el modelo procede de rokeya71/VITS-Piper-GlaDOS-en-onnx y que se ha reempaquetado para la libreria phoonnx. La unica innovacion tecnica documentada es el empaquetado en ONNX y la integracion con el front-end de texto de scriptconv, que normaliza el texto y lo convierte a fonemas espeak antes de la inferencia.

## Capacidades

- Sintesis de voz en ingles estadounidense (en-US) con una identidad sonora basada en el personaje GlaDOS.
- Generacion de audio a partir de texto plano mediante fonemizacion espeak en alfabeto IPA.
- Ejecucion en Python a traves de la libreria phoonnx y del plugin ovos-tts-plugin-phoonnx para OVOS.
- Ejecucion en navegador mediante phoonnx.js, con entrada espeak o unicode.
- Integracion con el sistema de gestion de voces de phoonnx (TTSModelManager), que permite cargar y mezclar voces.
- Salida en formato WAV mediante la API voice.synthesize_wav.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni vision: es exclusivamente un modelo TTS.
- No se documentan capacidades multilingues mas alla del ingles estadounidense.

## Casos de uso

- Mods y contenido fan de Portal: el modelo reproduce la voz de GlaDOS para dialogos personalizados en mods, mapas o videos, aprovechando la licencia MIT y el formato ONNX ligero.
- Prototipos de asistentes de voz en OVOS: se selecciona la voz en mycroft.conf mediante el plugin ovos-tts-plugin-phoonnx y se obtiene una voz robotica caracteristica sin coste de licencia.
- Demos web interactivas: phoonnx.js permite cargar la voz en el navegador y sintetizar frases en tiempo real, util para demostraciones de TTS sin backend.
- Videojuegos indie y prototipos: la inferencia ONNX ligera (repositorio de 0,1 GB) permite integrar la voz en motores como Godot o Unity mediante bindings ONNX.
- Generacion de audio para podcasts o videos de humor: la voz GlaDOS aporta un tono reconocible para contenido parodico o narrativo.
- Pruebas de integracion de pipelines TTS: sirve como voz de referencia para validar el front-end de scriptconv y la fonemizacion espeak en entornos de desarrollo.
- Accesibilidad y lectura de texto en aplicaciones de escritorio: su baja huella de almacenamiento y la licencia permisiva facilitan su inclusion en utilidades de lectura por voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) se estima un consumo muy bajo, inferior a 1 GB en la mayoria de configuraciones, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponible. Al ser un modelo VITS en ONNX de pequeno tamano, es probable que funcione en CPU y en GPUs de gama baja, pero no se documenta.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio, aunque no se confirma oficialmente.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin ovos-tts-plugin-phoonnx (OVOS). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Contexto / notas |
|---|---|---|---|---|---|
| vits-hf_community_rokeya71_VITS-Piper-GlaDOS-en-onnx_glados | VITS | en-US | MIT | ONNX | Voz GlaDOS, empaquetado para phoonnx |
| rokeya71/VITS-Piper-GlaDOS-en-onnx (upstream) | VITS | en-US | MIT | ONNX | Modelo original del que deriva esta ficha |
| Otras voces VITS de la coleccion Phoonnx | VITS | variable | variable | ONNX | Misma libreria de ejecucion, distintas voces |

No se dispone de datos de rendimiento objetivo para establecer una comparacion cuantitativa con alternativas como Piper, Coqui TTS o modelos TTS comerciales.

## Limitaciones y advertencias

- Modelo especializado en una unica voz y un unico idioma (en-US); no es un TTS multilingue.
- Requiere espeak-ng instalado o el extra phoonnx[espeak] con espyak; algunas diferencias foneticas de espyak pueden provocar pronunciaciones incorrectas.
- No se documentan sesgos especificos, pero al derivar de una voz de personaje ficticio puede no ser adecuado para aplicaciones de marca o corporativas.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar artefactos o pronunciaciones erroneas ante entradas fuera de dominio o textos no normalizados correctamente.
- La licencia MIT del upstream permite uso comercial, pero la identidad sonora de GlaDOS esta asociada a una franquicia de Valve; el uso comercial de la voz puede plantear riesgos legales ajenos a la licencia del modelo.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que impide evaluar sesgos de acento, genero o calidad en dominios concretos.
- El repositorio tiene muy pocas descargas (115) y ningun like, por lo que la validacion comunitaria es practicamente nula.
- No hay benchmarks publicados que permitan garantizar calidad objetiva en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_rokeya71_VITS-Piper-GlaDOS-en-onnx_glados
- Modelo upstream: https://huggingface.co/rokeya71/VITS-Piper-GlaDOS-en-onnx
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
