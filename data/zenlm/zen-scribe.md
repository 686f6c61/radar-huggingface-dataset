# zenlm/zen-scribe

## Resumen

Zen Scribe es un repositorio de la organizacion Zen LM (co-desarrollada por Hanzo AI, Inc. y Zoo Labs Foundation) alojado en Hugging Face bajo el identificador `zenlm/zen-scribe`. A pesar del nombre, los pesos almacenados actualmente en el repositorio no corresponden a un modelo de escritura ni de generacion de texto: coinciden con un modelo de reconocimiento automatico del habla (ASR) de arquitectura `Qwen3ASRForConditionalGeneration` (`model_type: qwen3_asr`). El propio autor indica en la model card que los pesos dedicados de Zen Scribe estan pendientes y que el repositorio ha sido retirado de los listados activos de modelos de escritura del catalogo Zen LM mientras se conservan los ficheros existentes.

El modelo tiene aproximadamente 2.349 millones de parametros y un tamano de repositorio de 4,7 GB en formato safetensors, con soporte para diez idiomas (ingles, chino, japones, coreano, frances, aleman, espanol, portugues, italiano y ruso) y licencia Apache 2.0. Su relevancia practica actual es limitada: quien necesite reconocimiento de voz deberia usar Zen ASR o Zen ASR 0.6B, y quien necesite generacion de texto deberia usar Zen 7 o Zen 6. Este repositorio debe considerarse un contenedor en estado de espera mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3ASRForConditionalGeneration` (`model_type: qwen3_asr`), transformers |
| Parametros totales | 2.349.217.408 (2,35 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, ja, ko, fr, de, es, pt, it, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano de repositorio: 4,7 GB) |

## Arquitectura y entrenamiento

La arquitectura declarada en `config.json` es `Qwen3ASRForConditionalGeneration` con `model_type: qwen3_asr`, es decir, un modelo de reconocimiento automatico del habla basado en la familia Qwen3 adaptada a la tarea ASR, integrado en la libreria `transformers` y con pipeline `automatic-speech-recognition`. El repositorio incluye la etiqueta `pending`, que refleja que los pesos definitivos de Zen Scribe aun no estan disponibles.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas como RLHF o DPO, ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal u otras). Tampoco se detalla si los pesos actuales provienen de un fine-tuning sobre Qwen3 ASR o de una adaptacion interna de Zen LM. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Reconocimiento automatico del habla (ASR) en los diez idiomas declarados (en, zh, ja, ko, fr, de, es, pt, it, ru), segun el pipeline configurado.
- Generacion de texto y escritura: no disponible en los pesos actuales, segun la propia model card, que indica explicitamente que los pesos actuales coinciden con ASR y no con un modelo de escritura.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: diez idiomas listados en metadatos y en la model card.
- Capacidades especiales (modo thinking, vision, audio): el pipeline ASR implica procesamiento de audio como entrada, pero no se detallan caracteristicas adicionales.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el pipeline `automatic-speech-recognition` y el soporte de diez idiomas permiten transcribir audio en entornos multilingues, siempre que se acepte que el repositorio esta en estado pendiente y no es la via recomendada (el autor remite a Zen ASR).
- Subtitulado y transcripcion de contenido audiovisual: el modelo puede generar transcripciones base para posterior traduccion o edicion, aprovechando la cobertura de ingles, chino, japones, coreano y principales idiomas europeos.
- Evaluacion y prototipado de pipelines ASR: util para desarrolladores que quieran comparar el rendimiento de un checkpoint Qwen3 ASR de 2,35 mil millones de parametros frente a Zen ASR o Zen ASR 0.6B en un entorno de pruebas.
- Integracion en flujos de atencion al cliente con voz: transcripcion de llamadas para analitica y busqueda, aunque en produccion deberia sustituirse por los modelos ASR activos del catalogo.
- Investigacion sobre modelos multilingues de reconocimiento de voz: el repositorio permite inspeccionar la configuracion `qwen3_asr` y su integracion en `transformers` como referencia tecnica.
- Migracion de codigo entre checkpoints: desarrolladores que ya usan la API de `Qwen3ASRForConditionalGeneration` pueden cargar este repositorio para validar su pipeline antes de cambiar a los modelos recomendados por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, MMLU ni de ninguna otra evaluacion, y el estado pendiente del repositorio sugiere que no hay una evaluacion publicada de los pesos de escritura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia basada en el tamano de 2,35 mil millones de parametros y un repositorio de 4,7 GB en safetensors, la inferencia en precision de 16 bits requeriria aproximadamente 4,7 GB solo de pesos, mas memoria para el procesamiento de audio y el estado de atencion.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs consumer con al menos 8 GB de VRAM en precision reducida, aunque no hay confirmacion oficial.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas de VRAM, segun el calculo anterior; no confirmado por el autor.
- Opciones de despliegue: `transformers` (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| `zenlm/zen-scribe` | 2,35 mil millones | no disponible | ASR (pesos actuales) | Apache 2.0 | Pendiente / en espera |
| `zenlm/zen-asr` | no disponible | no disponible | ASR | no disponible en la informacion | Recomendado por el autor para ASR |
| `zenlm/zen-asr-0.6b` | 0,6 mil millones (segun nombre) | no disponible | ASR | no disponible en la informacion | Recomendado por el autor para ASR |
| `zenlm/zen7` | no disponible | no disponible | Generacion de texto | no disponible en la informacion | Recomendado por el autor para escritura |
| `zenlm/zen6-mlx` | no disponible | no disponible | Generacion de texto | no disponible en la informacion | Recomendado por el autor para escritura |

La comparativa se limita a los modelos del propio catalogo Zen LM citados en la model card; no se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos alternativos.

## Limitaciones y advertencias

- Estado del checkpoint: los pesos actuales no corresponden a un modelo de escritura, sino a un modelo ASR. Cualquier uso previsto de Zen Scribe como generador de texto fallara o producira resultados incoherentes.
- Repositorio en espera: el autor ha retirado el repositorio de los listados activos del catalogo Zen LM, por lo que no debe considerarse estable para produccion.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible para la tarea ASR; en transcripcion, los modelos ASR pueden producir texto plausible en segmentos de audio ruidoso, pero no hay datos publicados.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte se limita a los diez idiomas declarados y no se especifica cobertura de dialectos o acentos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; deben revisarse los ficheros `LICENSE` y `NOTICE` del repositorio.
- Caveat para produccion: el autor recomienda explicitamente usar Zen ASR o Zen ASR 0.6B para reconocimiento de voz y Zen 7 o Zen 6 para generacion de texto. No se recomienda desplegar `zenlm/zen-scribe` en produccion hasta que se publiquen los pesos dedicados de escritura.
- Numero de descargas muy bajo (38) y ausencia de likes, lo que indica un repositorio practicamente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen-scribe
- Zen LM: https://zenlm.io
- Documentacion de Zen LM: https://docs.zenlm.io
- Blog de Zen LM: https://blog.zenlm.io
- Papers de Zen LM: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zen ASR: https://huggingface.co/zenlm/zen-asr
- Zen ASR 0.6B: https://huggingface.co/zenlm/zen-asr-0.6b
- Zen 7: https://huggingface.co/zenlm/zen7
- Zen 6 (MLX): https://huggingface.co/zenlm/zen6-mlx
