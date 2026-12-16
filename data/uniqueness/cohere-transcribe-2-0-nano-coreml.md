# Uniqueness/cohere-transcribe-2.0-nano-coreml

## Resumen

`Uniqueness/cohere-transcribe-2.0-nano-coreml` es un espejo (mirror) no modificado de la conversión a Core ML del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, desarrollado originalmente por Cohere y Cohere Labs y convertido a Core ML por FluidInference. El repositorio existe para que una aplicación de iPhone pueda descargar los ficheros que necesita sin depender del repositorio upstream, fijando la revisión `79acae34e5ca9a7f6c21615788db8fd67305423e`.

El modelo resuelve transcripción de voz a texto en dos idiomas (árabe e inglés) con un tamaño reducido: el repositorio ocupa 0,5 GB e incluye pesos cuantizados a 8 bits en formato Core ML (`.mlmodelc`), junto con `vocab.json`, `config.json` y un `MANIFEST.json` con tamaños y hashes SHA-256. Su relevancia radica en que permite ejecutar ASR en dispositivo (on-device) en hardware Apple mediante el runtime FluidAudio, sin necesidad de servidor ni conexión.

Al tratarse de un espejo de artefactos de inferencia y no de un modelo entrenado desde cero, la información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada; los datos que no aparecen en la model card se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR encoder-decoder; artefactos Core ML: `cohere_encoder_v3`, `cohere_decoder_cache_external_v5`, `cohere_cross_kv`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (cuantizacion a 8 bits) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc`), mas `vocab.json`, `config.json` y `MANIFEST.json` |

## Arquitectura y entrenamiento

El modelo base es `CohereLabs/cohere-transcribe-2.0-nano`, un sistema de reconocimiento automático del habla con pipeline `automatic-speech-recognition`. Los artefactos publicados en este repositorio corresponden a una conversión a Core ML realizada por FluidInference, con tres componentes separados: un encoder (`cohere_encoder_v3.mlmodelc`), un decoder con caché externa (`cohere_decoder_cache_external_v5.mlmodelc`) y un módulo de cross-attention KV (`cohere_cross_kv.mlmodelc`). Esta descomposición es típica de implementaciones encoder-decoder para ASR en las que el decoder mantiene estado de caché entre pasos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas del modelo original en la información proporcionada. El repositorio no modifica los ficheros respecto al upstream; únicamente los replica y añade un manifiesto con tamaños y SHA-256 para verificación de integridad.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en árabe e inglés.
- Inferencia en dispositivo en plataformas Apple mediante Core ML y el runtime FluidAudio (versión 0.18.7 o posterior, con `DecoderVariant.v5`).
- Ejecución con pesos cuantizados a 8 bits (q8), orientada a reducir huella de memoria y tamaño de descarga.
- Verificación de integridad de los artefactos mediante `MANIFEST.json` (tamaño y SHA-256 por fichero).
- No se indica soporte de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de voz en aplicaciones iOS: la app descarga los `.mlmodelc` y ejecuta la inferencia con FluidAudio en el dispositivo, sin enviar audio a un servidor, lo que reduce latencia y evita problemas de privacidad.
- Dictado y notas de voz offline: el modelo transcribe audio en inglés o árabe en entornos sin conectividad, usando los pesos q8 para caber en la memoria de un iPhone.
- Subtitulado y actas de reuniones en dispositivo: integración en apps de grabación que generan transcripciones locales de conversaciones en inglés o árabe.
- Búsqueda sobre audio grabado: transcripción previa de grabaciones para indexar y buscar por texto en aplicaciones de gestión documental móvil.
- Asistentes de voz con procesamiento local: como etapa ASR en un pipeline de asistente que después pasa el texto a un módulo de comprensión o a un LLM local.
- Distribución reproducible de artefactos: uso del espejo con revisión fijada y `MANIFEST.json` para que los equipos de una app verifiquen hashes y versiones en sus pipelines de build y release.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el repositorio completo ocupa 0,5 GB; los pesos están cuantizados a q8, por lo que la huella de memoria en inferencia es reducida, aunque no se publica una cifra exacta.
- GPU recomendadas: no aplica en el sentido habitual; los artefactos son Core ML y están pensados para hardware Apple (iPhone y, presumiblemente, otros dispositivos Apple con Neural Engine/GPU integrada).
- Cabe en hardware de consumo: sí, en dispositivos Apple compatibles con Core ML; no se indica compatibilidad con GPU NVIDIA ni con CUDA.
- Opciones de despliegue: runtime FluidAudio 0.18.7 o posterior (`DecoderVariant.v5`) sobre Core ML. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser formatos GGUF ni safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Uniqueness/cohere-transcribe-2.0-nano-coreml | no disponible | no disponible | ar, en | Apache-2.0 | Core ML (q8) | Espejo en HF, 0 descargas, 0 likes |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | ar, en | Apache-2.0 | no disponible | Modelo base en HF |
| FluidInference/cohere-transcribe-2.0-nano-coreml | no disponible | no disponible | ar, en | Apache-2.0 | Core ML (q8) | Repositorio upstream de la conversión |

No se dispone de datos de benchmarks ni de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre árabe e inglés; no se indica soporte de otros idiomas.
- Al ser un espejo de artefactos Core ML, no incluye pesos en safetensors ni GGUF, por lo que no es directamente utilizable fuera del ecosistema Core ML/FluidAudio.
- Requiere FluidAudio 0.18.7 o posterior con `DecoderVariant.v5`; versiones anteriores del runtime pueden no ser compatibles.
- El repositorio no implica respaldo de Cohere, Cohere Labs ni FluidInference.
- No se publican datos de sesgos, tasas de alucinación, precisión (WER) ni latencia; deben validarse antes de usar en producción.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de la conversión upstream.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; su mantenimiento y actualización no están garantizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Uniqueness/cohere-transcribe-2.0-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversión Core ML upstream: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- Runtime FluidAudio: https://github.com/FluidInference/FluidAudio
