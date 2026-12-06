# Phoonnx/glowtts-coqui-fa-custom-glow-tts

## Resumen

Glow-TTS en persa (fa) empaquetado en formato ONNX para la librería phoonnx. El modelo original es un Glow-TTS desarrollado por Coqui, publicado en la release v0.10.1 de su repositorio TTS, y aquí redistribuido por Phoonnx como artefacto listo para inferencia con su librería de síntesis de voz. El pipeline declarado es text-to-speech y el tamaño del repositorio es de 0,1 GB, lo que corresponde a un modelo acústico compacto basado en normalizing flows.

El modelo resuelve la síntesis de voz en persa a partir de fonemas IPA generados por espeak-ng. No es un modelo de lenguaje ni un sistema TTS de extremo a extremo con vocoder integrado en un único grafo: Glow-TTS es un modelo acústico que transforma secuencias de fonemas en representaciones mel-espectrales, y la generación de la forma de onda depende del vocoder que acompañe al pipeline. La relevancia actual es práctica: permite integrar TTS en persa en asistentes y sistemas de voz (por ejemplo, OVOS) mediante un runtime ONNX ligero, sin necesidad de GPUs de gran tamaño.

La información publicada es escasa: la model card no incluye número de parámetros, longitud de contexto, composición del dataset ni resultados de benchmarks. La ficha refleja únicamente lo declarado por el autor y marca explícitamente como "no disponible" todo dato ausente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acústico basado en normalizing flows, original de Coqui) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; entrada limitada por la secuencia de fonemas) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; el repo ocupa 0,1 GB) |
| Idiomas soportados | persa (fa) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (empaquetado para phoonnx) |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de síntesis acústica que emplea normalizing flows para mapear distribuciones latentes a mel-espectrogramas condicionados por fonemas, con alineamiento monotónico aprendido mediante atención. El modelo original fue entrenado por Coqui y publicado en la release v0.10.1 de su repositorio TTS bajo el identificador `tts_models--fa--custom--glow-tts`. Phoonnx no ha reentrenado el modelo: lo ha convertido a ONNX y lo ha integrado en su librería.

La entrada de texto no es texto crudo, sino fonemas en alfabeto IPA obtenidos con espeak-ng. phoonnx delega la normalización y la fonemización en la librería scriptconv, usando el fonemizador `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul` (extra `scriptconv[espeak]`). No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Síntesis de voz en persa (fa) a partir de texto, con fonemización previa mediante espeak-ng.
- Entrada basada en fonemas IPA, no en grafemas: requiere un front-end de fonemización correcto para obtener una pronunciación fiable.
- Ejecución en ONNX, lo que permite inferencia en CPU sin dependencias de frameworks de deep learning pesados.
- Integración con la librería phoonnx en Python (`TTSModelManager`, `voice.synthesize_wav`).
- Integración con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, seleccionable en `mycroft.conf`.
- No dispone de tool calling, function calling, razonamiento multi-paso, visión ni audio de entrada: es exclusivamente un modelo TTS.
- No dispone de capacidades multilingües más allá del persa.

## Casos de uso

- Asistentes de voz en persa sobre OVOS: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz `coqui-fa-custom-glow-tts` en `mycroft.conf` y obtener respuestas habladas en persa sin infraestructura GPU dedicada.
- Lectura de contenido en aplicaciones de accesibilidad: integración en Python con `voice.synthesize_wav` para convertir texto de artículos o notificaciones en audio WAV en tiempo de ejecución.
- Generación de avisos y locuciones pregrabadas: el modelo es adecuado para sintetizar mensajes cortos y repetitivos (anuncios, alertas) que se cachean como ficheros de audio.
- Prototipado de interfaces conversacionales en persa: al ser un modelo ONNX ligero (repo de 0,1 GB), permite iterar rápidamente en entornos de desarrollo sin GPU.
- Sistemas embebidos o de bajo consumo: la inferencia ONNX en CPU facilita el despliegue en dispositivos sin acelerador, siempre que la latencia aceptable sea moderada.
- Investigación en TTS persa: sirve como línea base Glow-TTS reproducible para comparar con modelos más recientes en persa, dado que el upstream de Coqui es público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo ONNX de 0,1 GB, la inferencia en CPU es viable y no requiere GPU dedicada.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime puede acelerar la inferencia, pero no hay datos publicados de rendimiento.
- Cabe en GPU de consumo: sí, por el tamaño del artefacto (0,1 GB), aunque no se han publicado mediciones.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles.
- Dependencia adicional: es necesario instalar espeak-ng (`apt install espeak-ng`) o el extra `phoonnx[espeak]`; el autor advierte que algunos fonemas de espyak difieren de espeak-ng y pueden producir palabras mal pronunciadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. La colección Glow-TTS de Phoonnx incluye otras voces empaquetadas, pero no se aportan sus métricas.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| glowtts-coqui-fa-custom-glow-tts | no disponible | no disponible | CC-BY-4.0 | ONNX | Hugging Face |
| Otras voces de la colección Glow-TTS de Phoonnx | no disponible | no disponible | no disponible | ONNX | Hugging Face |
| Modelos TTS persa alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo ni de los datos de entrenamiento originales de Coqui.
- Riesgo de alucinación en el sentido de pronunciación incorrecta: al depender de espeak-ng, una fonemización errónea produce audio mal pronunciado; el autor advierte explícitamente de diferencias entre espeak-ng y espyak.
- Limitación de idioma: solo persa (fa); no soporta otros idiomas.
- Limitación de entrada: el modelo consume fonemas IPA, no texto libre; requiere un front-end de fonemización correctamente instalado.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor original (Coqui) y respetar los términos de la licencia.
- El repositorio tiene pocas descargas (90) y ningún like, lo que indica validación comunitaria limitada.
- No se han publicado métricas de calidad (MOS, WER, latencia), por lo que la evaluación en producción debe hacerse con pruebas propias.
- Es un modelo acústico: la calidad final de la forma de onda depende del vocoder asociado en el pipeline de phoonnx, cuyo comportamiento no se detalla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-coqui-fa-custom-glow-tts
- Upstream Coqui TTS (release v0.10.1): https://github.com/coqui-ai/TTS/releases/download/v0.10.1_models/tts_models--fa--custom--glow-tts.zip
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- Colección Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
