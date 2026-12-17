# sivasub987/paradee-voice-multi-ipa-7m

## Resumen

Paradee Voice multilingual IPA 7M es un modelo de síntesis de voz (text-to-speech) compacto de 16.611.666 parámetros (etiquetado como "7M" por su procedencia del estudiante destilado), desarrollado por el usuario sivasub987 y publicado en Hugging Face bajo arquitectura Pocket TTS. Se obtiene mediante poda del modelo profesor sivasub987/paradee-voice-multi-ipa-teacher-24l (24 capas) y posterior ajuste fino sobre datos de fonemas IPA y tonos en cinco idiomas: tamil, malayo, mandarín, cantonés e inglés.

El modelo está diseñado para clonación de voz zero-shot multilingüe a partir de representaciones fonéticas IPA, pero el propio autor declara que el experimento está concluido y que el artefacto está roto: la evaluación muestra colapso de salida hacia frases genéricas en inglés ("Thank you"), CER/WER de 1.00 en todos los idiomas y similitud de identidad prácticamente nula. Se publica únicamente como registro negativo de investigación y no debe usarse para clonación.

Su relevancia es, por tanto, documental: ilustra los límites de la poda agresiva y del ajuste fino de pocos pasos (2000) sobre un profesor débil en chino y cantonés, y sirve como referencia para futuros trabajos de destilación de respuesta del profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (flow_lm + decodificador Mimi); 8 capas, d_model 224, 2 cabezas KV, tabla IPA de rango 64, cabeza one-step drifting |
| Parametros totales | 16.611.666 (flow_lm 4.245.409 + Mimi 12.366.257) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32, 66 MB) |
| Idiomas soportados | tamil (ta), malayo (ms), mandarín (zh), cantonés (yue), inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0,1 GB |
| Libreria | pocket-tts |
| Modelo base | sivasub987/paradee-voice-multi-ipa-teacher-24l |
| Tokenizer | IPA, 4000 tokens (gabrione, con byte fallback) |

## Arquitectura y entrenamiento

El modelo es un estudiante Pocket TTS podado desde el profesor de 24 capas. La poda combina selección de canales por PCA de covarianza residual (32 lotes, 79.688 tokens por capa) y `shrink_checkpoint`: se conservan las capas [0, 1, 2, 3, 20, 21, 22, 23] del profesor, se reduce d_model de 1024 a 224, las cabezas KV de 16 a 2, se estrecha la FFN y se añade una tabla IPA de rango 64. El `flow_net`, EOS, `z_proj` y el decodificador Mimi (2,6M) provienen del modelo 7m-LCV del autor. El tokenizer IPA tiene 4000 entradas con byte fallback.

El ajuste fino se realizó durante 2000 pasos con lr 2e-4, batch 8×8, flujo drifting, sobre 8909 filas de IPA+tono (FLEURS + LCV de nuevos idiomas + replay), alcanzando una pérdida de flujo de validación de ~1,10–1,13. El autor señala que este ajuste es insuficiente: habría requerido destilación de respuesta del profesor con 296 h / 45k + 100k pasos, y además el propio profesor es débil en chino y cantonés.

## Capacidades

- Generación de voz a partir de texto en cinco idiomas (ta, ms, zh, yue, en) mediante entrada fonética IPA.
- Clonación de voz zero-shot a partir de una referencia de audio (en teoría; en la práctica no funcional).
- Soporte de tonos en los idiomas que los requieren (mandarín, cantonés, tamil).
- Tokenizer IPA con byte fallback para cobertura de caracteres.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio más allá de la síntesis.
- Según la evaluación del autor, las salidas colapsan a frases genéricas en inglés y la identidad de voz es casi nula, por lo que las capacidades declaradas no se cumplen en la práctica.

## Casos de uso

- Registro negativo de investigación: documentar el fallo de la poda agresiva (24L → 8 capas, d_model 1024 → 224) y del ajuste fino corto (2000 pasos) en clonación de voz multilingüe, para evitar repetir el mismo enfoque.
- Referencia metodológica para destilación de respuesta del profesor: el informe del autor detalla qué habría hecho falta (296 h, 45k+100k pasos) y sirve de guía para diseñar experimentos posteriores.
- Estudio de métricas de evaluación TTS: los resultados CER/WER, ECAPA, WavLM y UTMOS22/UTMOSv2 publicados permiten calibrar umbrales de "modelo roto" en pipelines de evaluación.
- Análisis de colapso de salida en modelos TTS pequeños: útil para investigar por qué un modelo entrenado con datos IPA colapsa a frases en inglés y cómo detectarlo con Whisper large-v3.
- Base para experimentos de continuación con más pasos o destilación: el checkpoint puede servir como inicialización en trabajos que apliquen el régimen de entrenamiento recomendado por el autor.
- Docencia y formación en TTS: ejemplo real de artefacto publicado con transparencia sobre resultados negativos, útil en cursos de evaluación de modelos generativos.
- No se recomienda para ningún caso de uso en producción, clonación de voz, atención al cliente ni generación de audio real.

## Benchmarks y rendimiento

Evaluación sobre 100 hablantes retenidos de FLEURS (20 por idioma; referencia = utt0, objetivo = utt1; transcripción con Whisper large-v3):

| Idioma | CER / WER | ECAPA | WavLM | UTMOS22 | UTMOSv2 |
|---|---|---|---|---|---|
| Mandarín | CER 1.00 | -0.004 | 0.458 | 1.62 | 2.51 |
| Cantonés | CER 1.00 | 0.021 | 0.425 | 1.76 | 2.69 |
| Tamil | CER 1.00 | 0.032 | 0.363 | 1.73 | 2.40 |
| Malayo | WER 1.00 | 0.026 | 0.350 | 1.63 | 2.59 |
| Inglés | WER 1.01 | 0.011 | 0.615 | 2.06 | 2.16 |

Pérdida de flujo de validación: ~1,10–1,13. Los valores de UTMOS están por debajo del modelo base 7m del autor. El autor concluye que el modelo no es utilizable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 16,6M parámetros en fp32 (66 MB) el modelo cabe holgadamente en cualquier GPU, aunque el decodificador Mimi y el pipeline de audio añaden overhead no cuantificado.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (RTX 3060 o superior) sería suficiente en términos de memoria.
- Cabe en GPU consumer: sí, por tamaño de pesos; el cuello de botella real es la calidad, no la memoria.
- Opciones de despliegue: la librería `pocket-tts` (carga con `TTSModel.load_model(config="model_config.yaml")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Paradee Voice multilingual IPA 7M (este) | 16,6M | no disponible | ta, ms, zh, yue, en | CC-BY-4.0 | Roto, solo investigación |
| sivasub987/paradee-voice-multi-ipa-teacher-24l | no disponible (24 capas) | no disponible | ta, ms, zh, yue, en | CC-BY-4.0 (derivada) | Débil en zh/yue según el autor |
| 7m-LCV del autor | no disponible | no disponible | no disponible | CC-BY-4.0 | Base de referencia; UTMOS superior al 7M |
| Kyutai Pocket TTS | no disponible | no disponible | no disponible | Código MIT, pesos CC-BY-4.0 | Proyecto upstream |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo la afirmación del autor de que el UTMOS de este 7M está por debajo de su base 7m.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo está roto y no debe usarse para clonación de voz.
- CER/WER de 1.00 en todos los idiomas evaluados: las salidas colapsan a frases genéricas en inglés ("Thank you").
- Similitud de identidad (ECAPA) prácticamente nula (valores entre -0.004 y 0.032).
- UTMOS22/UTMOSv2 por debajo del modelo base 7m del autor.
- El profesor de origen también es débil en chino y cantonés, lo que limita cualquier destilación posterior.
- El ajuste fino de 2000 pasos es muy inferior al régimen recomendado (296 h, 45k+100k pasos de destilación de respuesta del profesor).
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el estado técnico del modelo lo desaconseja por completo.
- Requiere consentimiento para clonación de voz; prohibido el uso para suplantación de identidad.
- Riesgo alto de alucinación y de outputs ininteligibles; no apto para producción.
- No se ha publicado línea base de 18m, ni Breeze, ni una comparación con modelos compactos de clase 100M.
- Deben conservarse los avisos de atribución upstream (gabrione, 7m-LCV, Kyutai Pocket TTS, FLEURS, LCV).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sivasub987/paradee-voice-multi-ipa-7m
- Modelo profesor: https://huggingface.co/sivasub987/paradee-voice-multi-ipa-teacher-24l
- Informe técnico: https://github.com/siva-sub/paradee-voice/blob/main/docs/MULTILINGUAL_TEACHER_PRUNE.md
- Demos de escucha (ref vs teacher 24L vs 7M): https://sivasub987-paradee-voice-demo.static.hf.space/samples/multi_ipa_final/index.html
- Repositorio del proyecto: https://github.com/siva-sub/paradee-voice
