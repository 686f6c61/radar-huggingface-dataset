# Phoonnx/vits-hf_community_Sigurdur_vits_icelandic_rosa_female_monospeaker

## Resumen

Este repositorio contiene un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, empaquetado en formato ONNX para su uso con la libreria phoonnx del mismo autor (Phoonnx). El modelo original fue entrenado por el usuario Sigurdur y publicado como `Sigurdur/vits_icelandic_rosa_female_monospeaker`; este repositorio es una redistribucion lista para consumir desde phoonnx y desde el ecosistema OVOS.

Se trata de un modelo monospeaker de voz femenina para islandes (`is-IS`), con entrada de texto basada en grafemas (caracteres) en lugar de fonemas, lo que simplifica el front-end y evita depender de un diccionario fonetico especifico del idioma. El repositorio ocupa aproximadamente 0,1 GB, lo que lo situa en el rango de modelos TTS ligeros aptos para ejecucion en CPU o en hardware modesto.

Su relevancia es acotada pero clara: cubre una lengua de bajos recursos como el islandes dentro de un ecosistema de asistentes de voz open source (OVOS), con licencia MIT y despliegue via ONNX Runtime. No es un modelo de proposito general ni compite con sistemas TTS neuronales de gran escala; es una pieza de infraestructura para sintesis local de islandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; la entrada es una frase en grafemas) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; el repo no detalla variantes cuantizadas) |
| Idiomas soportados | islandes (`is-IS`) |
| Licencia | MIT |
| Formato de pesos | ONNX (empaquetado para la libreria phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial multiperiodo durante el entrenamiento. El resultado es un modelo que genera formas de onda directamente a partir de la secuencia de entrada, sin necesidad de un vocoder externo. En este caso, la entrada es a nivel de grafemas, procesada por el `GraphemePhonemizer` de la libreria scriptconv, que normaliza el texto y lo convierte en la secuencia de caracteres que consume el modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el hablante de origen mas alla de la etiqueta "rosa_female_monospeaker", ni sobre si se aplicaron tecnicas de RLHF o ajuste fino posteriores. La model card no documenta hiperparametros, duracion del audio de entrenamiento ni procedimiento de alineacion. La unica innovacion tecnica reseñable documentada es el empaquetado ONNX para phoonnx y la integracion con el plugin `ovos-tts-plugin-phoonnx` para asistentes OVOS.

## Capacidades

- Sintesis de voz a partir de texto en islandes (`is-IS`), con salida en formato WAV mediante `voice.synthesize_wav`.
- Voz femenina monospeaker (una sola identidad vocal, "rosa").
- Entrada basada en grafemas: no requiere fonemizacion dependiente de diccionario, lo que reduce el riesgo de errores en palabras fuera de vocabulario.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecucion via ONNX Runtime, lo que permite despliegue en CPU sin GPU dedicada.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente un modelo TTS.
- No se documentan capacidades de control de prosodia, emocion, velocidad ni clonacion de voz.

## Casos de uso

- Asistentes de voz locales en islandes: integrado en OVOS mediante `ovos-tts-plugin-phoonnx`, el modelo permite dotar de voz a un asistente domestico que opere en islandes sin depender de servicios cloud, gracias a su ejecucion ONNX en CPU.
- Lectura de notificaciones y alertas en islandes: en sistemas de monitorizacion o domotica, el modelo puede convertir mensajes cortos en audio para anuncios verbales, con latencia baja por el tamano reducido del modelo (0,1 GB).
- Accesibilidad para usuarios islandeses con discapacidad visual: sintesis de contenido web o de documentos en voz femenina islandesa, ejecutable localmente para preservar privacidad.
- Prototipado de interfaces de voz para productos dirigidos al mercado islandes: al ser un modelo MIT y ligero, permite iterar rapidamente en demos y pruebas de concepto sin coste de licencia.
- Generacion de audio para contenido educativo en islandes: narracion de material didactico o de aprendizaje de idiomas, donde la pronunciacion por grafemas simplifica el manejo de palabras poco frecuentes.
- Investigacion en TTS de bajos recursos: como punto de partida o baseline para experimentos con islandes, al estar disponible en ONNX y con pipeline reproducible via phoonnx y scriptconv.
- Pruebas de integracion en pipelines CI/CD de asistentes de voz: el modelo puede cargarse en tests automatizados para verificar que el plugin TTS devuelve audio valido en cada build.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repo (0,1 GB) es plausible ejecucion en CPU, pero no se documenta el consumo exacto.
- GPU recomendadas: no disponible; al ser un modelo VITS ligero en ONNX, no requiere GPU dedicada y puede ejecutarse en CPU.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; el despliegue documentado es via ONNX Runtime, que soporta CPU y GPU, pero no se detallan requisitos.
- Opciones de despliegue: libreria phoonnx (`pip install --pre phoonnx`), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime como backend subyacente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto/entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Phoonnx / Sigurdur) | VITS | Islandes (`is-IS`) | Grafemas | MIT | ONNX | Hugging Face, phoonnx, OVOS |
| VITS original (Kim et al., 2021) | VITS | Multiples (segun checkpoint) | Fonemas | MIT | PyTorch | Repositorios academicos |
| Modelos TTS de OVOS/Phoonnx para otras lenguas | VITS | Varias | Grafemas o fonemas | Segun modelo | ONNX | Coleccion VITS de Phoonnx |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) entre este modelo y alternativas, por lo que la comparativa se limita a caracteristicas estructurales. Para islandes, no se identifican en la informacion proporcionada otros modelos TTS open source comparables.

## Limitaciones y advertencias

- Modelo monospeaker: solo genera una voz femenina ("rosa"); no permite seleccion de hablante ni clonacion.
- Cobertura limitada a islandes: no se documenta soporte de otras lenguas ni de code-switching.
- Entrada por grafemas: aunque simplifica el front-end, puede producir pronunciaciones incorrectas en palabras extranjeras, siglas o numeros mal normalizados por scriptconv.
- Riesgo de alucinacion acustica: como todo modelo generativo TTS, puede producir artefactos, ruido o pronunciaciones erroneas en entradas atipicas o muy largas.
- Sin datos de evaluacion: no hay MOS, WER ni benchmarks publicados, lo que impide estimar calidad objetiva frente a alternativas.
- Licencia MIT: permite uso comercial, pero el autor remite a los terminos del release upstream (`Sigurdur/vits_icelandic_rosa_female_monospeaker`), que conviene verificar antes de produccion.
- Dependencia de phoonnx y scriptconv: el uso practico requiere estas librerias del mismo autor, lo que introduce acoplamiento a su mantenimiento.
- Repositorio con muy poca traccion (84 descargas, 0 likes): senal de escasa validacion por parte de la comunidad.
- No se documentan limites de longitud de texto por inferencia; entradas largas pueden requerir troceado manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_Sigurdur_vits_icelandic_rosa_female_monospeaker
- Modelo upstream: https://huggingface.co/Sigurdur/vits_icelandic_rosa_female_monospeaker
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
