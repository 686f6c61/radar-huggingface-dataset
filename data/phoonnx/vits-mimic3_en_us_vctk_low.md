# Phoonnx/vits-mimic3_en_US_vctk_low

## Resumen
El modelo `vits-mimic3_en_US_vctk_low` es un sistema de sintesis de voz (text-to-speech) de tipo VITS, desarrollado originalmente por Mycroft AI dentro del proyecto Mimic3 y empaquetado por Phoonnx para su libreria ONNX de TTS. Convierte texto en ingles estadounidense en audio inteligible, recibiendo como entrada fonemas IPA generados por el fonemizador gruut. Su tamano reducido (repo de 0,1 GB) y su formato ONNX lo orientan a inferencia ligera en CPU o GPU de gama baja, asi como a su integracion en asistentes de voz locales.

El modelo se distribuye como un checkpoint preentrenado, no como un modelo de lenguaje generativo: no admite instrucciones en lenguaje natural ni razonamiento, sino unicamente la sintesis de una frase en `en-US`. Su relevancia actual radica en que permite desplegar TTS neuronal sin dependencias de la nube, dentro del ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`, y en que el pipeline completo (normalizacion de texto, fonemizacion y sintesis) esta documentado y es reproducible.

La ficha se basa exclusivamente en la model card publicada por el autor; los datos no presentes en ella se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase; no gestiona contexto conversacional) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | ingles estadounidense (`en-US`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento
VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional condicionado por alineamiento monotonico y un decoder generativo adversarial, con un discriminador multiperiodo que se usa solo durante el entrenamiento. La model card no detalla la configuracion concreta de capas, dimensiones ocultas ni tasa de muestreo del checkpoint empaquetado, por lo que esos datos se consideran no disponibles.

El entrenamiento original corresponde al voice `en_US/vctk_low` del repositorio `MycroftAI/mimic3-voices`, derivado del corpus VCTK. La model card no especifica el numero de horas de audio, el numero de pasos de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo TTS de este tipo). Tampoco se documentan innovaciones adicionales como decodificacion especulativa. La unica innovacion relevante del empaquetado es la conversion a ONNX y la integracion del front-end de texto mediante `scriptconv` con el fonemizador gruut.

## Capacidades
- Sintesis de voz a partir de texto en ingles estadounidense, con salida en fichero WAV.
- Conversion de texto a fonemas IPA mediante gruut (`GruutPhonemizer` de `scriptconv.phonemizers.mul`).
- Normalizacion de texto y conversion de script delegadas a la libreria `scriptconv`.
- Inferencia sobre runtime ONNX, lo que permite ejecucion en CPU sin GPU dedicada.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx` y seleccion de voz en `mycroft.conf`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada al ingles `en-US`; no se declaran otros idiomas.
- Voz unica (`mimic3/en_US/vctk_low`); no se documenta seleccion de hablante dentro del checkpoint.

## Casos de uso
- Asistentes de voz locales: el modelo se integra en OVOS como modulo TTS y sintetiza respuestas del asistente sin enviar texto a servicios en la nube, lo que preserva la privacidad y reduce la latencia de red.
- Lectura de notificaciones y alertas en sistemas embebidos: al ejecutarse sobre ONNX en CPU, puede generar avisos hablados en dispositivos con recursos limitados (Raspberry Pi y similares).
- Accesibilidad para personas con discapacidad visual: conversion de texto de interfaces o documentos a audio en ingles, con un coste computacional bajo y sin dependencias externas.
- Generacion de locuciones para prototipos y demos: su tamano de 0,1 GB permite incluirlo en contenedores o imagenes de aplicaciones de prueba sin inflar el artefacto.
- Pruebas automatizadas de pipelines de voz: sirve como voz de referencia para validar integraciones de ASR/TTS, ya que la API de phoonnx es estable y el modelo es determinista en su uso basico.
- Aprendizaje y experimentacion con TTS neuronal: al estar empaquetado en ONNX y documentado el front-end gruut, es util para estudiar el flujo texto-fonema-audio sin entrenar un modelo desde cero.
- Sistemas de megafonia o anuncios pregrabados en ingles: generacion por lotes de ficheros WAV a partir de plantillas de texto, con la salvedad de que la licencia CC-BY-SA-4.0 exige atribucion y compartir igual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, WER, RTF) ni comparaciones cuantitativas con otros sistemas TTS.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; al ser un modelo de 0,1 GB en ONNX, es esperable que quepa en memoria de CPU, pero no se documenta el consumo exacto.
- GPU recomendadas: no disponibles; el modelo esta pensado para ejecucion via ONNX Runtime, que admite CPU y GPU, pero el autor no especifica hardware objetivo.
- Compatibilidad con GPU de consumo: previsiblemente si (cualquier GPU con soporte ONNX Runtime), aunque no se confirma en la documentacion.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS y ONNX Runtime como backend subyacente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| vits-mimic3_en_US_vctk_low (este) | VITS | en-US | ONNX | CC-BY-SA-4.0 | Empaquetado para phoonnx/OVOS, 0,1 GB |
| Piper (voces en_US) | VITS | en-US y otros | ONNX | MIT (segun proyecto) | Alternativa ligera para CPU; datos concretos no verificados en esta busqueda |
| Coqui TTS (VITS) | VITS | multiidioma | PyTorch/ONNX | MPL-2.0 (segun proyecto) | Framework mas amplio; datos concretos no verificados en esta busqueda |
| Mimic3 upstream (vctk_low) | VITS | en-US | varios | CC-BY-SA-4.0 | Origen del checkpoint; misma calidad de voz |

Los datos de los modelos alternativos no provienen de la informacion proporcionada y deben verificarse en sus respectivas fichas antes de usarse en produccion.

## Limitaciones y advertencias
- Solo sintetiza ingles estadounidense; no hay soporte declarado para otros idiomas ni para cambio de hablante.
- La voz procede del corpus VCTK y puede heredar sesgos de acento, genero y prosodia del dataset original; no se documenta analisis de sesgo.
- Riesgo de pronunciacion incorrecta en palabras fuera de vocabulario, siglas o nombres propios, ya que la calidad depende del fonemizador gruut y de la normalizacion de `scriptconv`.
- No es un modelo generativo de texto: no admite instrucciones, razonamiento ni tool calling; usarlo fuera del pipeline TTS no tiene sentido.
- La licencia CC-BY-SA-4.0 permite uso comercial, pero exige atribucion y que las obras derivadas se compartan bajo la misma licencia; conviene revisar el cumplimiento antes de distribuirlo en productos.
- No se documentan requisitos de latencia ni limites de longitud de texto; frases muy largas pueden degradar la prosodia o requerir troceado previo.
- El modelo depende de la version `--pre` de `phoonnx` y del extra `scriptconv[gruut]`, lo que implica riesgo de incompatibilidades entre versiones.
- No se han publicado evaluaciones objetivas de calidad (MOS) ni pruebas de robustez en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Phoonnx/vits-mimic3_en_US_vctk_low
- Repositorio upstream (MycroftAI/mimic3-voices, voz en_US/vctk_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/en_US/vctk_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Paper de VITS: no disponible en la informacion proporcionada
- Demo o blog del autor: no disponible en la informacion proporcionada
