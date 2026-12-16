# sem-xarala/sem

## Resumen

`sem-xarala/sem` es un modelo de audio a texto publicado por el usuario sem-xarala en Hugging Face, construido sobre la librería SpeechBrain y afinado a partir del modelo base `HRB25/embeddinggemma-2-sem-audio`. Su tarea declarada es `audio-text-to-text`, es decir, recibir una señal de audio y producir una salida textual, y está orientado al idioma wolof (`wo`), una lengua de Senegal y Gambia con recursos digitales muy limitados.

El modelo se ha entrenado o evaluado sobre el conjunto de datos `perrynelson/waxal-wolof`, que aporta audio y transcripciones en wolof, y declara la métrica `google_bleu` como referencia de calidad. La relevancia de este tipo de modelos radica en cubrir lenguas de bajos recursos, donde los sistemas ASR y de comprensión de audio comerciales tienen un rendimiento muy pobre por falta de datos.

La información pública disponible es muy escasa: no hay detalles sobre arquitectura interna, número de parámetros, longitud de contexto ni resultados numéricos de benchmarks. La ficha refleja únicamente lo que consta en la model card y en los metadatos de Hugging Face, marcando como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (librería declarada: SpeechBrain) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Wolof (`wo`) |
| Licencia | OpenRAIL |
| Formato de pesos | No disponible (se infiere compatible con SpeechBrain; no se detalla safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo. Los metadatos indican que se sirve mediante la librería SpeechBrain, un framework de código abierto orientado a tareas de voz y audio, y que el pipeline es `audio-text-to-text`. El modelo es un fine-tuning del checkpoint `HRB25/embeddinggemma-2-sem-audio`, lo que sugiere que parte de un modelo multimodal de audio preentrenado y lo adapta a wolof.

El entrenamiento se asocia al dataset `perrynelson/waxal-wolof`, con la métrica `google_bleu` declarada para evaluar la calidad de las transcripciones o traducciones generadas. No se especifican el número de tokens, la composición del dataset, la existencia de fases de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se detalla si el modelo emplea un encoder de audio con un decoder de texto, un modelo de embeddings proyectado o una arquitectura híbrida.

## Capacidades

- Conversión de audio a texto (ASR) en wolof, según el pipeline declarado `audio-text-to-text`.
- Procesamiento de audio mediante SpeechBrain, lo que permite integrarlo en pipelines de voz existentes.
- Evaluación mediante BLEU de Google, orientada a medir la fidelidad de la transcripción o traducción.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del wolof.
- No se documentan capacidades especiales como modo de razonamiento, visión o audio de salida.

## Casos de uso

- Transcripción de audio en wolof para servicios públicos: el modelo puede convertir grabaciones de consultas ciudadanas, llamadas o mensajes de voz en texto, facilitando su tratamiento posterior en sistemas de gestión documental.
- Subtitulado y archivado de contenido en wolof: permite generar transcripciones de programas de radio o televisión en wolof, un caso habitual en medios senegaleses y gambianos donde el contenido oral es mayoritario.
- Atención al cliente en lengua local: integrado en un pipeline de voz, puede transcribir la intervención del usuario para que un sistema posterior la clasifique o responda, reduciendo la brecha lingüística en servicios telefónicos.
- Investigación lingüística y corpus: sirve para construir corpus anotados en wolof a partir de audio, alimentando estudios fonéticos, sociolingüísticos o el desarrollo de recursos para lenguas de bajos recursos.
- Evaluación de calidad de ASR en lenguas africanas: al estar entrenado sobre `waxal-wolof`, puede emplearse como línea base para comparar sistemas de reconocimiento de voz en wolof.
- Accesibilidad y educación: transcripción de materiales educativos en audio en wolof para generar apuntes o subtítulos accesibles, útil en contextos con baja alfabetización digital.
- Integración en aplicaciones de voz offline: al servirse con SpeechBrain, puede desplegarse en entornos con recursos limitados donde no se dispone de servicios ASR comerciales en wolof.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara la métrica `google_bleu` como criterio de evaluación, sin aportar valores numéricos ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el número de parámetros ni el formato de pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con la información publicada.
- Opciones de despliegue: SpeechBrain como librería principal; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables en la misma categoría (ASR en wolof con SpeechBrain) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse sobre un dataset específico (`perrynelson/waxal-wolof`) puede heredar los sesgos de dominio, hablantes y condiciones de grabación de ese corpus.
- Riesgo de alucinación: no evaluado; en tareas ASR, el riesgo se manifiesta como transcripciones inventadas o incorrectas en audio ruidoso o con acentos no representados.
- Limitaciones de contexto o idioma: el modelo está orientado exclusivamente al wolof; no se documenta cobertura de otras lenguas ni de variantes dialectales.
- Restricciones de licencia: la licencia OpenRAIL impone restricciones de uso derivadas del marco RAIL (uso responsable, prohibición de aplicaciones dañinas); conviene revisar los términos concretos antes de un despliegue comercial.
- Caveats para producción: no hay información sobre parámetros, cuantizaciones soportadas, requisitos de hardware ni métricas de calidad, lo que impide evaluar su viabilidad en producción. El modelo tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- El campo `new_version` apunta a `llamaindex/OCRia-nano-1`, lo que indica que el autor señala una versión posterior; conviene consultarla antes de adoptar `sem`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sem-xarala/sem
- Modelo base: https://huggingface.co/HRB25/embeddinggemma-2-sem-audio
- Dataset de entrenamiento: https://huggingface.co/datasets/perrynelson/waxal-wolof
- Nueva versión indicada por el autor: https://huggingface.co/llamaindex/OCRia-nano-1
- SpeechBrain (librería): https://speechbrain.github.io/
