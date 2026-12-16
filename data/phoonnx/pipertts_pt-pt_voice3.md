# Phoonnx/pipertts_pt-PT_voice3

## Resumen

`Phoonnx/pipertts_pt-PT_voice3` es un modelo de sintesis de voz (text-to-speech) en formato ONNX, publicado por el usuario Phoonnx y orientado a la variante europea del portugues (`pt-PT`). Se trata de una voz concreta ("voice3") entrenada sobre el dataset sintetico `Phoonnx/tuga-tts-train-synthetic-voice3`, lo que indica que el material de entrenamiento procede de una voz sintetica y no de grabaciones humanas originales.

El modelo sigue la familia Piper, un conjunto de modelos TTS ligeros basados en arquitecturas tipo VITS entrenadas con el framework Piper y exportadas a ONNX para inferencia en CPU. Su relevancia practica radica en que ocupa apenas 0,1 GB en el repositorio, lo que permite desplegarlo en dispositivos con recursos muy limitados (Raspberry Pi, portatiles, contenedores pequenos) sin GPU.

La informacion publica disponible es muy escasa: la model card no incluye descripcion tecnica, hiperparametros, datos de entrenamiento detallados ni resultados de evaluacion. La ficha se completa con los datos disponibles y marca explicitamente como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper TTS (familia VITS, exportada a ONNX); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no LLM) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | portugues (`pt`, variante `pt-PT`) |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-speech |
| Dataset de entrenamiento | `Phoonnx/tuga-tts-train-synthetic-voice3` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Piper, un sistema TTS neuronal de codigo abierto que combina un sintetizador acustico tipo VITS (generativo adversarial con flujo normalizador y decoder) con un fonemizador previo que convierte el texto en fonemas segun el idioma. La exportacion a ONNX permite ejecutar la inferencia con el runtime `onnxruntime`, tanto en CPU como en dispositivos embebidos, sin necesidad de GPU ni de frameworks de deep learning pesados.

Los datos de entrenamiento proceden del dataset `Phoonnx/tuga-tts-train-synthetic-voice3`, cuyo nombre sugiere un corpus sintetico generado para la voz "voice3" en portugues de Portugal. No se documenta el numero de horas de audio, la composicion del corpus, el proceso de alineamiento ni si hubo ajuste fino o destilacion. Tampoco se especifican hiperparametros de entrenamiento, funcion de perdida ni estrategia de aumento de datos. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Sintesis de voz a partir de texto en portugues europeo (`pt-PT`).
- Generacion de audio en formato ONNX ejecutable con `onnxruntime` en CPU.
- Integracion con el ecosistema Piper (binario `piper`, librerias Python y wrappers de terceros).
- Inferencia de baja latencia y bajo consumo de memoria gracias al tamano reducido del modelo.
- No se documentan capacidades de control de prosodia, estilo, emocion ni clonacion de voz.
- No se documenta soporte de SSML avanzado ni de marcas de hablante multiples.
- No se documentan capacidades multilingues: el modelo esta etiquetado unicamente como `pt`.

## Casos de uso

- Asistentes de voz en dispositivos embebidos: el modelo cabe en 0,1 GB y se ejecuta en CPU, por lo que puede integrarse en Raspberry Pi o dispositivos IoT para leer notificaciones, estados o respuestas de un asistente local en portugues de Portugal.
- Lectura de contenido en aplicaciones accesibles: conversion de articulos, correos o mensajes a audio para usuarios con discapacidad visual o para escucha en movilidad, con una voz `pt-PT` coherente.
- Sistemas de megafonia y avisos automatizados: generacion de anuncios pregrabados o dinamicos en transporte publico, comercios o edificios, donde el coste de una voz neuronal ligera es menor que el de soluciones comerciales.
- Pruebas y prototipado de productos de voz: los equipos que desarrollan interfaces conversacionales en portugues pueden usar esta voz para validar flujos de dialogo antes de contratar una voz de produccion.
- Generacion de audio para contenidos educativos: narracion de materiales didacticos o cursos en linea en portugues europeo, siempre que el uso sea no comercial por la licencia CC BY-NC 4.0.
- Integracion en pipelines de datos sinteticos: al estar entrenado sobre un dataset sintetico, el modelo puede servir para generar mas audio sintetico en tareas de aumento de datos o evaluacion de sistemas ASR en portugues.
- Automatizacion de locuciones internas: lectura de logs, alertas o resumenes en herramientas de monitorizacion para equipos que trabajan en portugues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas subjetivas (MOS) ni objetivas (MCD, WER de ASR sobre el audio generado) ni comparaciones con otras voces Piper en portugues.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (modelo ONNX disenado para ejecucion en CPU).
- Memoria RAM estimada: del orden de cientos de MB, incluyendo el runtime `onnxruntime` y el modelo de 0,1 GB.
- GPU recomendadas: no se requiere GPU; funciona en CPU. Si se desea acelerar, puede ejecutarse con `onnxruntime` sobre CPU con instrucciones AVX2 o con proveedores de ejecucion compatibles.
- Cabe en cualquier GPU consumer y en practicamente cualquier CPU moderna; tambien en dispositivos como Raspberry Pi 4/5.
- Opciones de despliegue: binario `piper` (CLI), libreria Python `piper-tts`, `onnxruntime`, y wrappers de terceros como `piper-phonemize`. No se documenta soporte nativo en vLLM, TGI ni llama.cpp (no aplica a modelos TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En modelos Piper tipicos la sintesis suele ser varias veces mas rapida que tiempo real en CPU, pero no hay datos publicados para esta voz concreta.

## Comparativa con modelos similares

| Modelo | Idioma | Formato | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Phoonnx/pipertts_pt-PT_voice3` | pt-PT | ONNX | 0,1 GB | CC BY-NC 4.0 | Hugging Face |
| Otras voces Piper para portugues (`rhasspy/piper-voices`, variantes `pt_BR` y `pt_PT`) | pt-BR / pt-PT | ONNX | ~60-100 MB | MIT / otras segun voz | Hugging Face / GitHub |
| Coqui TTS (modelos multilingues) | multi | PyTorch / ONNX | cientos de MB a GB | MPL 2.0 (codigo) y licencias por modelo | GitHub |
| Voces comerciales (ElevenLabs, Azure TTS) | pt-PT | API | no aplica | propietaria | servicios en la nube |

La comparativa detallada con metricas de calidad no esta disponible. La principal diferencia frente a otras voces Piper es la licencia CC BY-NC 4.0, que restringe el uso comercial, y el hecho de estar entrenada sobre un dataset sintetico.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa del titular. Esto descarta su empleo en productos o servicios de pago.
- Entrenamiento sobre voz sintetica: la calidad y naturalidad pueden ser inferiores a las de voces entrenadas con grabaciones humanas, y puede arrastrar artefactos propios del dataset sintetico.
- Sin metricas publicadas: no hay evaluaciones de MOS, inteligibilidad ni comparaciones objetivas, por lo que la calidad debe validarse en el caso de uso concreto.
- Cobertura limitada al portugues europeo: no se documenta soporte de otras variantes (`pt-BR`) ni de otros idiomas.
- Sin control de prosodia ni emocion: no se documentan marcas SSML avanzadas ni estilos.
- Riesgo de pronunciacion incorrecta en palabras extranjeras, siglas, numeros o nombres propios, comun en modelos TTS con fonemizador basado en reglas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso en produccion ni de mantenimiento activo.
- La model card no incluye informacion sobre sesgos, origen de los datos ni consideraciones eticas.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/pipertts_pt-PT_voice3
- Dataset de entrenamiento: https://huggingface.co/datasets/Phoonnx/tuga-tts-train-synthetic-voice3
- Proyecto Piper (repositorio oficial): https://github.com/rhasspy/piper
- Voces Piper disponibles: https://huggingface.co/rhasspy/piper-voices
- Runtime ONNX: https://onnxruntime.ai/
