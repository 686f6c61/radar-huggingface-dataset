# Supernova11c/Supernova-TeraiTTS

## Resumen

Supernova TeraiTTS es un envoltorio en Python para síntesis de voz (text-to-speech) en nepalí, publicado por el desarrollador Supernova11c. No se trata de un modelo entrenado desde cero: la propia model card indica que la implementación actual descarga en tiempo de ejecución el modelo subyacente Oshara/xtts-v2-nepali, un fine-tune de Coqui XTTS v2 para nepalí. La librería aporta una API sencilla (`supernova_terai.tts.generate`) sobre ese checkpoint y declara el uso de la voz del fundador del proyecto como referencia de habla.

El modelo resuelve la generación de audio a partir de texto en nepalí con salida a 24 kHz, apoyándose en la arquitectura XTTS v2 de Coqui, que combina un modelo de lenguaje autorregresivo sobre tokens de audio con un decodificador vocacional y clonación de voz zero-shot a partir de una muestra de referencia. Es relevante por la escasez de recursos TTS abiertos para nepalí y por documentar de forma transparente que los pesos no son propios.

El proyecto está en fase temprana (primera versión, evaluación en curso), sin descargas ni interacciones registradas en Hugging Face, y con una licencia propia denominada supernova-horizon cuyos términos no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coqui XTTS v2 (modelo autorregresivo sobre tokens de audio con decodificador y clonación de voz) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nepalí (ne) |
| Licencia | supernova-horizon (licencia propia; el modelo subyacente tiene su propia licencia) |
| Formato de pesos | no disponible (la librería descarga el modelo upstream en tiempo de ejecución) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Coqui XTTS v2, un sistema TTS que tokeniza el audio y lo modela de forma autorregresiva, con capacidad de clonación de voz zero-shot a partir de un audio de referencia (`speaker_wav`). El checkpoint utilizado es Oshara/xtts-v2-nepali, un fine-tune de XTTS v2 sobre nepalí; no se dispone de datos sobre el volumen de horas de audio, la composición del corpus ni el procedimiento de ajuste empleado en ese fine-tune.

Supernova TeraiTTS no aporta entrenamiento propio según su model card: la propia documentación aclara que el repositorio no reclama los pesos upstream como propios y que cualquier checkpoint independiente de Supernova debería identificarse explícitamente. El autor menciona que un próximo modelo incluiría un tokenizador propio desde cero, pero no hay detalles técnicos publicados. La salida se genera a 24 kHz.

## Capacidades

- Síntesis de voz a partir de texto en nepalí.
- Clonación de voz zero-shot mediante un fichero de referencia (`speaker_wav`).
- Salida de audio a 24 kHz escrita en fichero WAV y reproducción desde Python.
- API de librería instalable vía pip (`supernova-teraitts`).
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.
- No se documenta multilingüismo más allá del nepalí.

## Casos de uso

- Locución de contenidos en nepalí: generar narraciones para vídeos, pódcast o audiolibros a partir de texto escrito, usando una voz de referencia autorizada.
- Accesibilidad: convertir documentos y artículos en nepalí a audio para personas con discapacidad visual o dificultades de lectura.
- Avisos y anuncios automatizados: producir mensajes de voz en nepalí para sistemas de megafonía, transporte o emergencias, con generación por lotes desde Python.
- Prototipado de asistentes de voz: integrar la librería en un pipeline de ASR más LLM para construir un asistente conversacional en nepalí en fase de prueba.
- Doblaje y localización de material formativo: sustituir la pista de voz de cursos o tutoriales manteniendo una voz de referencia consistente.
- Investigación en TTS de bajos recursos: servir como línea base para comparar fine-tunes de XTTS v2 en nepalí y evaluar calidad con distintas muestras de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; XTTS v2 se ejecuta habitualmente en GPU de consumo, pero no hay cifras publicadas para este proyecto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; la model card solo advierte de que la calidad puede variar según hardware.
- Opciones de despliegue: uso como librería Python (`pip install supernova-teraitts`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo TTS de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supernova TeraiTTS | no disponible | no disponible | nepalí | supernova-horizon | Hugging Face, 0 descargas |
| Oshara/xtts-v2-nepali | no disponible | no disponible | nepalí | no disponible en la información | Hugging Face (modelo upstream) |
| Coqui XTTS v2 (original) | no disponible | no disponible | multilingüe | Coqui Public Model License | Hugging Face / Coqui |

No se dispone de datos de rendimiento comparado entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- La calidad del habla puede variar según la longitud del texto, la pronunciación, la calidad del audio de referencia y el hardware.
- Solo deben usarse grabaciones de voz para las que se tenga permiso explícito; la clonación de voz plantea riesgos de suplantación y uso indebido.
- El proyecto está en fase temprana y su evaluación sigue en curso; no hay métricas publicadas de inteligibilidad ni de similitud de voz.
- La licencia supernova-horizon es propia y sus términos no se detallan; además, los pesos subyacentes tienen su propia licencia que debe revisarse antes de redistribuirlos.
- El repositorio no incluye pesos propios: descarga el modelo upstream en tiempo de ejecución, por lo que la disponibilidad depende de terceros.
- Cobertura limitada al nepalí; no se documenta soporte de otros idiomas ni de entradas multimodales.
- Riesgo de alucinación acústica (pronunciación incorrecta, artefactos o prosodia anómala) en textos largos o con términos poco frecuentes.

## Enlaces

- Hugging Face: https://huggingface.co/Supernova11c/Supernova-TeraiTTS
- Modelo upstream: https://huggingface.co/Oshara/xtts-v2-nepali
- Contacto del autor: Supernova11c.np@gmail.com
