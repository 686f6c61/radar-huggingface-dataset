# Saystroke/parakeet-unified-en-0.6b-gguf

## Resumen

Parakeet Unified English 0.6B en GGUF es una redistribución cuantizada del modelo de reconocimiento automático del habla nvidia/parakeet-unified-en-0.6b, publicada por Saystroke dentro de su catálogo de modelos de voz para la aplicación homónima. El modelo convierte audio en texto en inglés, con soporte de transcripción en directo y marcas de tiempo, y está empaquetado en un único fichero GGUF Q8_0 de 731,4 MB pensado para ejecutarse en local mediante el runtime transcribe.cpp.

Con 618.309.121 parámetros (0,6B), el modelo está orientado a inferencia en CPU o GPU de consumo, sin necesidad de infraestructura de servidor. Su relevancia radica en que permite integrar ASR en tiempo real en aplicaciones de escritorio o pipelines locales con un peso en disco inferior a 1 GB, manteniendo una tasa de error de palabra del 1,6 % en LibriSpeech test-clean según las mediciones upstream citadas.

La publicación es de carácter redistributivo: Saystroke no ha modificado ni reproducido los pesos, sino que reempaqueta la conversión GGUF de handy-computer del modelo original de NVIDIA, con su propia licencia específica distinta de la licencia MIT de la aplicación Saystroke.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de NVIDIA; arquitectura concreta no detallada en la informacion proporcionada) |
| Parametros totales | 618.309.121 (618M) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica variante publicada en este repo) |
| Idiomas soportados | ingles (en) |
| Licencia | model-specific (propia del modelo, enlazada en LICENSE del repo; distinta de la MIT de la app Saystroke) |
| Formato de pesos | GGUF |

Datos adicionales: tamano del repo 0,7 GB; fichero principal `parakeet-unified-en-0.6b-Q8_0.gguf` de 731,4 MB; SHA-256 `4b50b6dd862bf6e346929aaf4f5eaacec003bfa3f56462d6c874b41ef2f38795`; pipeline `automatic-speech-recognition`; runtime `transcribe.cpp`.

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna del modelo base NVIDIA (tipo de encoder, atencion, capas, mecanismo de streaming) ni sobre el proceso de entrenamiento (numero de tokens de audio, composicion del dataset, tecnicas de aumento de datos o ajuste). La model card de esta redistribucion solo documenta que se trata de una conversion GGUF de handy-computer del modelo nvidia/parakeet-unified-en-0.6b, redistribuida sin cambios por Saystroke.

La innovacion practica de esta publicacion no esta en el modelo en si, sino en el empaquetado: cuantizacion Q8_0 en GGUF compatible con transcribe.cpp, lo que habilita transcripcion local con texto parcial durante el habla (streaming) y marcas de tiempo, sin depender de frameworks de Python ni de GPU dedicada. La cuantizacion Q8_0 reduce el peso respecto a los pesos originales manteniendo, segun las mediciones upstream citadas, un WER del 1,6 % en LibriSpeech test-clean.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles: conversion de audio a texto.
- Transcripcion en directo con salida parcial de texto mientras se habla (streaming).
- Generacion de marcas de tiempo.
- Ejecucion local en el equipo del usuario mediante el runtime transcribe.cpp.
- Integracion directa en la aplicacion Saystroke (descarga, seleccion y uso desde el menu Models).
- No se documentan capacidades de traduccion, diarizacion de hablantes, deteccion de idioma, puntuacion automatica ni procesamiento de audio distinto de la transcripcion.

## Casos de uso

- Subtitulado en directo de reuniones y videollamadas en ingles: el soporte de streaming y marcas de tiempo permite emitir texto parcial mientras los participantes hablan, con inferencia 100 % local y un peso en disco de 731,4 MB.
- Dictado por voz en aplicaciones de escritorio: al ejecutarse sobre transcribe.cpp sin GPU dedicada, puede integrarse en editores o herramientas ofimaticas para transcribir dictado en ingles en tiempo real.
- Generacion de subtitulos para grabaciones y podcasts en ingles: la salida con timestamps facilita alinear el texto con la pista de audio en un pipeline posterior de postproduccion.
- Transcripcion de notas de voz y llamadas grabadas en flujos de atencion al cliente: el modelo puede procesar audio almacenado en local para generar transcripciones indexables, evitando enviar datos de voz a servicios en la nube.
- Accesibilidad para personas con discapacidad auditiva: la salida parcial en directo permite mostrar texto sobre la pantalla mientras se reproduce o captura audio en ingles.
- Prototipado e investigacion en ASR: al ser un GGUF ligero con cuantizacion Q8_0 y hash SHA-256 publicado, sirve como baseline reproducible para experimentos de transcripcion en entornos sin infraestructura GPU.
- Documentacion de sesiones tecnicas y clases: transcripcion local de grabaciones en ingles para generar actas o apuntes sin depender de API externas.

## Benchmarks y rendimiento

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 1,6 % |

Estos valores proceden de las mediciones upstream citadas por el autor (conversion GGUF de handy-computer) para esta cuantizacion; Saystroke indica explicitamente que no ha reproducido de forma independiente las puntuaciones. No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, LibriSpeech test-other, Common Voice u otros conjuntos) ni comparativas con modelos de ASR alternativos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero Q8_0 ocupa 731,4 MB en disco; la model card advierte de que hay que reservar memoria adicional para el motor (transcribe.cpp) y los buffers de audio. No se publican cifras concretas de memoria total en ejecucion.
- GPU recomendadas: no disponible (no se especifican modelos de GPU en la informacion proporcionada).
- GPU de consumo: no disponible como requisito; el diseno con transcribe.cpp y formato GGUF apunta a ejecucion local en CPU o en GPU de gama baja, pero no se documentan modelos concretos.
- Opciones de despliegue: transcribe.cpp como runtime principal; integracion en la aplicacion Saystroke. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/parakeet-unified-en-0.6b-gguf (Q8_0) | 618M | no disponible | WER 1,6 % en LibriSpeech test-clean (medicion upstream) | model-specific | GGUF en Hugging Face; runtime transcribe.cpp y app Saystroke |
| handy-computer/parakeet-unified-en-0.6b-gguf | 618M (origen de la conversion) | no disponible | WER 1,6 % en LibriSpeech test-clean | no disponible | GGUF en Hugging Face |
| nvidia/parakeet-unified-en-0.6b | 618M | no disponible | no disponible en la informacion proporcionada | no disponible | Modelo original en Hugging Face |

No se dispone en la informacion proporcionada de datos sobre otros modelos de ASR comparables (por ejemplo, alternativas de otros fabricantes o tamanos) para ampliar la comparativa.

## Limitaciones y advertencias

- Solo admite ingles: no hay soporte multilingue documentado ni deteccion automatica de idioma.
- Es una redistribucion sin modificaciones: cualquier limitacion del modelo original nvidia/parakeet-unified-en-0.6b aplica igualmente aqui, y no se documentan en esta ficha.
- Licencia model-specific: es responsabilidad del usuario revisar el fichero LICENSE antes de un uso comercial; la licencia MIT de la aplicacion Saystroke no cubre los pesos del modelo.
- Riesgo de errores de transcripcion en audio con ruido, acentos marcados, vocabulario tecnico o nombres propios: solo se reporta WER en LibriSpeech test-clean, un conjunto de lectura limpia, por lo que el rendimiento en audio real puede ser peor.
- Las cifras de WER no han sido reproducidas de forma independiente por Saystroke.
- Cuantizacion unica Q8_0: no hay variantes mas ligeras (Q4, Q5) publicadas en este repo para entornos con menos memoria.
- No se documentan funciones como diarizacion, puntuacion, normalizacion de texto o traduccion.
- El repo registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre el empaquetado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saystroke/parakeet-unified-en-0.6b-gguf
- Descarga directa del GGUF Q8_0: https://huggingface.co/Saystroke/parakeet-unified-en-0.6b-gguf/resolve/main/parakeet-unified-en-0.6b-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/parakeet-unified-en-0.6b-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/parakeet-unified-en-0.6b-gguf/blob/main/NOTICE
- Perfil del autor: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
- Modelo original: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- Conversion GGUF de handy-computer: https://huggingface.co/handy-computer/parakeet-unified-en-0.6b-gguf/blob/7e948f21b7bdbac698d3318db9d350f1096f3b6c/README.md
