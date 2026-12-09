# quangminhmd/cohere-transcribe-2.0-nano-metal

## Resumen

Cohere Transcribe 2.0 Nano Metal es una exportación de formato del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario quangminhmd. No se trata de un modelo entrenado desde cero ni de un fine-tuning: según la model card, los pesos originales de Cohere Labs (licencia Apache 2.0) se han convertido mediante la herramienta `tools/export.py` del proyecto cohere-metal para que puedan ser consumidos por un motor de inferencia propio orientado a Metal, la API de cómputo de Apple. El resultado es un paquete de artefactos binarios (`weights.bin`, `index.json`, `vocab.json`, `alignment.json`) en lugar de los pesos en safetensors habituales.

El modelo resuelve la transcripción de voz a texto con marcas de tiempo a nivel de palabra (el fichero `alignment.json` contiene el vocabulario del cabezal de alineamiento temporal). Su relevancia es acotada: sirve para ejecutar el modelo base de Cohere en dispositivos Apple mediante un motor alternativo, y está pensado para la aplicación ViPath Translate (iOS, paquete `Packages/CohereMetal`). El autor declara explícitamente que no tiene vínculo con Cohere.

La información publicada es muy escasa: no se detallan arquitectura, número de parámetros, longitud de contexto de audio ni idiomas soportados. El repositorio ocupa 0,9 GB, lo que da una idea aproximada del tamaño de los pesos en fp16, pero no permite inferir con rigor el número de parámetros. Cualquier dato no confirmado se marca como no disponible en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento del habla de Cohere Labs; arquitectura concreta no publicada en la informacion disponible) |
| Parametros totales | no disponible (repo de 0,9 GB, compatible con pesos fp16) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 en los tensores del motor; pesos de normalizacion y tabla mel en fp32; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.bin` (binario propio alineado a 16 KiB), `index.json`, `vocab.json`, `alignment.json`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

No hay información pública en la model card sobre la arquitectura interna del modelo base (tipo de encoder, mecanismo de atención, número de capas o dimensión oculta). Lo único documentado es el proceso de exportación: los pesos de CohereLabs/cohere-transcribe-2.0-nano se convierten con `tools/export.py` del repositorio cohere-metal (MIT, commit `ead347d`) y se empaquetan en un binario `weights.bin` con todos los tensores que lee el motor, alineados a 16 KiB, junto con un índice que mapea nombre de tensor a desplazamiento, forma y tipo de dato.

El autor indica de forma explícita que la conversión es solo de formato y que no se ha realizado entrenamiento adicional. Por tanto, no hay datos sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones de entrenamiento. La única particularidad técnica destacable es la inclusión de un cabezal de alineamiento temporal a nivel de palabra, cuyas etiquetas se exportan en `alignment.json`, y de una tabla mel en fp32 para el preprocesado de audio.

## Capacidades

- Reconocimiento automático del habla (ASR): transcripción de audio a texto, tarea declarada en el pipeline del repositorio.
- Alineamiento temporal a nivel de palabra: el fichero `alignment.json` contiene el vocabulario del cabezal de timestamps, lo que permite marcar cuándo se pronuncia cada palabra.
- Preprocesado de audio integrado: la exportación incluye la tabla mel en fp32 empleada por el motor.
- Ejecución en Metal: los artefactos están preparados para un motor de inferencia sobre la API Metal de Apple, orientado a la app ViPath Translate en iOS.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje generativo de propósito general).
- Capacidades multilingües: no disponible (no se documentan idiomas).
- Modo thinking, visión o audio de entrada más allá del propio ASR: no disponible.

## Casos de uso

- Transcripción en dispositivos Apple: el paquete está pensado para integrarse en apps iOS mediante el motor Metal del proyecto cohere-metal, de modo que la transcripción se ejecute en el propio dispositivo sin depender de servicios en la nube.
- Subtitulado con marcas de tiempo: gracias a `alignment.json`, se pueden generar subtítulos sincronizados palabra a palabra en un reproductor o editor de vídeo dentro de una app iOS.
- Traducción con transcripción previa: la app declarada por el autor, ViPath Translate, sugiere un flujo de dictado o traducción de voz; el modelo aporta la transcripción que alimenta el traductor.
- Notas de voz y actas de reuniones: transcripción de grabaciones locales en el dispositivo, aprovechando que los pesos se distribuyen en un formato compacto de 0,9 GB.
- Investigación sobre motores de inferencia alternativos: sirve como caso de estudio para evaluar el rendimiento del motor cohere-metal frente a implementaciones estándar (PyTorch, ONNX) sobre el mismo modelo base.
- Prototipado de asistentes de voz offline: integración en apps que requieren privacidad, ya que el audio no sale del dispositivo al ejecutarse con Metal de forma local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,9 GB y los tensores se almacenan en fp16, por lo que se puede estimar un consumo de memoria del orden de 1 GB para los pesos, sin contar activaciones ni buffers del motor.
- GPU recomendadas: el formato está orientado a Metal, es decir, a chips Apple (series M1, M2, M3, M4 y posteriores) y a la GPU integrada de iPhone/iPad compatibles con Metal. No se documenta soporte para A100, H100 o RTX 4090, ya que el binario es específico del motor cohere-metal.
- ¿Cabe en GPU de consumo? Sí, por tamaño (menos de 1 GB de pesos), siempre que se use el motor Metal en hardware Apple; en GPU NVIDIA no hay soporte documentado para este formato.
- Opciones de despliegue: motor cohere-metal (repositorio de BradleyFarquharson) y la app ViPath Translate. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el formato `weights.bin` es propietario del motor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano Metal (esta ficha) | no disponible | no disponible | binario propio para Metal | Apache 2.0 | Hugging Face, 0 descargas |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | pesos originales del modelo base | Apache 2.0 | Hugging Face (modelo base) |
| Whisper (variantes de OpenAI) | no disponible en esta ficha | no disponible | safetensors, GGUF, etc. | MIT | amplia disponibilidad |

La comparación con alternativas de la misma categoría (ASR) queda limitada porque no se dispone de parámetros, contexto ni benchmarks del modelo base en la información proporcionada. La diferencia principal frente al modelo base es el formato: esta exportación solo es utilizable con el motor cohere-metal, mientras que los pesos originales de Cohere Labs pueden cargarse con librerías estándar.

## Limitaciones y advertencias

- No es un modelo entrenado ni afinado: es una conversión de formato; cualquier limitación del modelo base se hereda sin cambios.
- Formato propietario: `weights.bin` e `index.json` solo los entiende el motor cohere-metal; no se puede cargar con transformers, vLLM, llama.cpp u Ollama sin reconvertir.
- Dependencia de hardware Apple: el motor está orientado a Metal, por lo que no se puede ejecutar en GPU NVIDIA o AMD con este paquete.
- Idiomas no documentados: no se puede confirmar qué lenguas transcribe correctamente.
- Sin métricas de calidad: no hay benchmarks, WER ni evaluaciones publicadas, lo que impide estimar la precisión en producción.
- Riesgo de alucinación en la transcripción: como todo modelo ASR, puede generar texto plausible en segmentos con ruido o silencio; no hay datos específicos para este caso.
- Sesgos: no disponibles; dependen del dataset de entrenamiento del modelo base, no documentado aquí.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y declara no estar vinculado a Cohere; conviene revisar la licencia y las condiciones del modelo base antes de desplegar.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- Fecha de creación futura (2026-12-09) en los metadatos: conviene verificar la integridad y procedencia de los artefactos antes de usarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quangminhmd/cohere-transcribe-2.0-nano-metal
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor cohere-metal: https://github.com/BradleyFarquharson/cohere-metal
