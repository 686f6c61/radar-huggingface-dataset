# Phoonnx/vits-fr_fr-tom-low-gruut

## Resumen

vits-fr_fr-tom-low-gruut es un modelo de sintesis de voz (text-to-speech) de tipo VITS para frances de Francia (fr-FR), desarrollado originalmente por Mycroft AI para su conjunto de voces Mimic 3 y reempaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo toma fonemas IPA generados por gruut como entrada de texto y produce audio de voz sintetica. Se trata de una voz etiquetada como "low", lo que indica una variante de baja calidad o de recursos reducidos dentro del catalogo de Mycroft, pensada para entornos con restricciones de computo.

El repositorio tiene un tamano de 0,1 GB y 69 descargas, lo que lo situa como un artefacto de nicho dentro del ecosistema de TTS open source. Su relevancia actual radica en que permite integrar sintesis de voz en frances en asistentes de voz basados en OVOS (Open Voice OS) mediante el plugin ovos-tts-plugin-phoonnx, sin depender de servicios en la nube. La licencia CC-BY-SA-4.0 permite uso comercial con atribucion y compartir igual.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni la composicion del dataset de entrenamiento en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | frances de Francia (fr-FR) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. VITS genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado en la inferencia. La variante "low" del nombre sugiere una configuracion reducida en capacidad o en calidad respecto a otras voces del catalogo Mimic 3.

La entrada de texto no es texto crudo, sino fonemas IPA producidos por el fonemizador gruut a traves de la libreria scriptconv de Phoonnx. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card no los detalla. El modelo original proviene del repositorio mimic3-voices de Mycroft AI, en la ruta voices/fr_FR/tom_low.

## Capacidades

- Sintesis de voz en frances de Francia a partir de texto escrito, previa conversion a fonemas IPA mediante gruut.
- Generacion de audio en formato WAV mediante la API de phoonnx (metodo synthesize_wav).
- Integracion con asistentes de voz OVOS a traves del plugin ovos-tts-plugin-phoonnx.
- Funcionamiento local y offline, sin dependencia de APIs externas.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada al frances de Francia exclusivamente.

## Casos de uso

- Asistentes de voz domoticos en OVOS: el modelo se selecciona en mycroft.conf como voz TTS para respuestas habladas en frances, aprovechando su integracion nativa con el plugin ovos-tts-plugin-phoonnx y su ejecucion local.
- Lectura de notificaciones y alertas en frances: al ser un modelo ligero (0,1 GB), puede sintetizar mensajes cortos en dispositivos de bajos recursos como Raspberry Pi sin latencia de red.
- Prototipado de interfaces conversacionales en frances: un desarrollador puede generar audio de prueba para validar flujos de dialogo antes de invertir en una voz de mayor calidad.
- Accesibilidad para personas con discapacidad visual: lectura de texto en pantalla en frances mediante la sintesis local, sin enviar contenido a servicios externos.
- Sistemas de megafonia o anuncios automatizados en entornos controlados: generacion de avisos pregrabados o dinamicos en frances para estaciones, comercios o edificios.
- Educacion y aprendizaje de frances: generacion de pronunciaciones de frases para materiales didacticos, con la salvedad de que la calidad "low" puede limitar la fidelidad fonetica.
- Integracion en pipelines de CI/CD para pruebas de regresion de audio: verificar que el texto de entrada se convierte correctamente en fonemas y audio en entornos automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el tamano del repositorio (0,1 GB) sugiere requisitos muy bajos, probablemente inferiores a 1 GB de memoria.
- GPU recomendadas: no disponible; por el tamano del modelo, es probable que funcione en CPU sin GPU dedicada.
- Cabe en GPU de consumo: previsiblemente si, dado el reducido tamano del artefacto, aunque no hay confirmacion oficial.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-fr_fr-tom-low-gruut (este modelo) | VITS | fr-FR | CC-BY-SA-4.0 | ONNX | Hugging Face, phoonnx |
| Otras voces Mimic 3 fr_FR (p. ej. variantes medium/high) | VITS | fr-FR | CC-BY-SA-4.0 | ONNX | Repositorio mimic3-voices |
| Voces VITS de la coleccion Phoonnx | VITS | varios | segun modelo | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La etiqueta "low" indica una variante de baja calidad o recursos reducidos; la naturalidad y fidelidad de la voz pueden ser inferiores a otras voces del catalogo.
- Solo soporta frances de Francia; no es multilingue.
- Requiere un front-end de fonemizacion (gruut via scriptconv) para convertir texto a fonemas IPA; sin este paso el modelo no recibe la entrada adecuada.
- Riesgo de errores de pronunciacion en palabras fuera del vocabulario o en nombres propios, dado el enfoque basado en fonemas.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre tasas de alucinacion o artefactos de audio.
- No se dispone de informacion sobre el numero de parametros ni sobre limites de longitud de texto de entrada.
- Para produccion, conviene validar la calidad de audio y la latencia en el hardware objetivo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-fr_fr-tom-low-gruut
- Repositorio upstream (Mycroft AI): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/fr_FR/tom_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
