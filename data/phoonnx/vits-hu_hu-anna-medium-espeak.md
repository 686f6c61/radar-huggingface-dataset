# Phoonnx/vits-hu_hu-anna-medium-espeak

## Resumen

vits-hu_hu-anna-medium-espeak es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y empaquetado por Phoonnx para su librería ONNX de TTS. El modelo genera audio a partir de texto en húngaro (hu-HU) y toma como entrada fonemas en alfabeto IPA producidos por espeak-ng, no texto en crudo.

El modelo resuelve el problema de la síntesis de voz ligera y ejecutable en local para húngaro: al estar exportado a ONNX y pesar apenas 0,1 GB, puede integrarse en asistentes de voz, sistemas de accesibilidad o pipelines de audio sin depender de servicios en la nube. Su licencia MIT facilita el uso comercial y la redistribución.

Es relevante ahora por su integración con el ecosistema OVOS/Mycroft mediante el plugin ovos-tts-plugin-phoonnx, y porque el autor ha publicado una versión retrenada (v2) sobre los modelos base de Piper 1.5 que reemplaza a este repositorio. La voz concreta es "anna" en calidad media, una de las voces húngaras del catálogo de Piper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS, variacional con decoder adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo no detalla variantes) |
| Idiomas soportados | húngaro (hu-HU) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-speech |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo y un discriminador adversarial entrenado con pérdidas de reconstrucción y de confrontación, además de alineamiento monotónico. El modelo original proviene de rhasspy/piper-voices, en la ruta hu/hu_HU/anna/medium, y fue entrenado por Rhasspy dentro del proyecto Piper.

El autor indica que upstream retrenó esta voz sobre los modelos base de Piper 1.5; esa versión retrenada es Phoonnx/vits-hu_hu-anna-medium-espeak-v2, que reemplaza a este repositorio. No se dispone de datos sobre número de tokens, composición del dataset, horas de audio de entrenamiento ni si hubo ajuste por RLHF o DPO; esa información no está disponible en la model card.

La innovación técnica destacable es el empaquetado para phoonnx: el modelo se sirve vía ONNX y el front-end de texto delega en scriptconv, que normaliza el texto y lo convierte a fonemas mediante EspeakPhonemizer (extra scriptconv[espeak]). La calidad "medium" indica un compromiso entre tamaño y fidelidad dentro del catálogo de voces Piper.

## Capacidades

- Síntesis de voz a partir de texto en húngaro (hu-HU), con salida en fichero WAV mediante voice.synthesize_wav.
- Conversión de texto a fonemas IPA con espeak-ng o con el port espyak incluido en phoonnx[espeak].
- Ejecución local sobre ONNX, sin dependencia de APIs externas.
- Integración con OVOS/Mycroft mediante el plugin ovos-tts-plugin-phoonnx, seleccionable en mycroft.conf.
- Ejecución en navegador a través de phoonnx.js, que soporta voces VITS con entrada espeak o unicode.
- No soporta tool calling, agentes, razonamiento multi-step, visión ni audio de entrada; es exclusivamente un modelo TTS.
- Capacidad multilingüe limitada al húngaro; no se declaran otros idiomas.

## Casos de uso

- Asistentes de voz locales en húngaro: integrado en OVOS/Mycroft mediante ovos-tts-plugin-phoonnx, el modelo lee respuestas del asistente en tiempo real sin enviar texto a la nube, lo que preserva la privacidad del usuario.
- Accesibilidad para personas con discapacidad visual: lectura de pantalla y de documentos en húngaro en aplicaciones de escritorio o web, aprovechando el tamaño reducido (0,1 GB) para ejecutarse en equipos modestos.
- Sistemas de anuncios y megafonía automatizada: generación de avisos pregrabados o dinámicos en húngaro para transporte, comercios o edificios, con síntesis bajo demanda.
- Audiolibros y contenido educativo: conversión de textos largos a audio en húngaro, encadenando frases mediante synthesize_wav en un pipeline por lotes.
- Prototipado de interfaces de voz: desarrollo de demos y pruebas de concepto de IVR o chatbots de voz en húngaro, con despliegue local y licencia MIT que permite uso comercial.
- Síntesis en el navegador: uso de phoonnx.js para generar voz en aplicaciones web sin backend, útil en herramientas de aprendizaje de idiomas o lectores web.
- Generación de datasets de audio sintético: creación de muestras de voz en húngaro para aumentar datos de entrenamiento de otros sistemas de ASR o de diálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,1 GB) el modelo es apto para CPU y GPUs de gama baja.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente, incluidas GTX 1050 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna e incluso en CPU, dado el reducido tamaño del modelo.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS/Mycroft), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-hu_hu-anna-medium-espeak (este) | VITS | hu-HU | 0,1 GB | MIT | Hugging Face, phoonnx |
| Phoonnx/vits-hu_hu-anna-medium-espeak-v2 | VITS | hu-HU | no disponible | MIT (según upstream) | Hugging Face, phoonnx |
| Otras voces Piper hu_HU (catálogo rhasspy/piper-voices) | VITS | hu-HU | variable | MIT | Hugging Face, Piper |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la comparativa se limita a parámetros estructurales y disponibilidad.

## Limitaciones y advertencias

- El repositorio está reemplazado por la versión v2 retrenada sobre Piper 1.5; se recomienda evaluar esa versión para nuevos despliegues.
- Solo soporta húngaro; introducir texto en otros idiomas producirá una pronunciación incorrecta o ininteligible.
- La entrada debe ser texto normalizado y fonemizado correctamente; el front-end depende de espeak-ng, y el port espyak puede diferir en algunos fonemas, provocando errores de pronunciación en ciertas palabras.
- No se dispone de información sobre sesgos de género, acento o prosodia en la voz "anna"; al ser una voz sintética de calidad media, puede sonar menos natural que voces de mayor calidad.
- Riesgo de alucinación acústica: en textos con caracteres especiales, números o abreviaturas mal normalizados, la síntesis puede producir artefactos o pausas anómalas.
- La licencia MIT del upstream permite uso comercial, pero conviene verificar los términos de la model card original de rhasspy/piper-voices y las dependencias de espeak-ng (GPL) en la distribución del producto.
- No se documentan límites de longitud de texto por invocación; para textos largos debe trocearse manualmente en frases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hu_hu-anna-medium-espeak
- Versión retrenada v2: https://huggingface.co/Phoonnx/vits-hu_hu-anna-medium-espeak-v2
- Upstream (Piper voices, hu_HU/anna/medium): https://huggingface.co/rhasspy/piper-voices/tree/main/hu/hu_HU/anna/medium
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
