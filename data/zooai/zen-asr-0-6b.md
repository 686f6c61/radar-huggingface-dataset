# zooai/zen-asr-0.6b

## Resumen
Zen ASR 0.6B (`zooai/zen-asr-0.6b`) es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos y tamano compacto, distribuido como edicion de Zoo Labs Foundation a partir del maestro canonico `zenlm/zen-asr-0.6b`. Lo co-desarrollan Hanzo AI, Inc. y Zoo Labs Foundation dentro de la suite Zen LM, y su etiqueta de arquitectura en el Hub es `qwen3_asr`, con cerca de 938 millones de parametros reales de pesos. El objetivo declarado es la transcripcion multilingue de baja latencia y su despliegue en agentes de voz en el borde ("edge").

Aunque la ficha se denomina "0.6B", los metadatos del Hub registran 938.008.576 parametros de pesos completos, un tamano que condiciona las estimaciones de VRAM y de rendimiento. El modelo cubre ingles y chino, se publica bajo Apache-2.0 y se carga mediante la libreria `transformers` con el pipeline `automatic-speech-recognition`. Es relevante para desarrolladores que necesitan un modelo ASR ligero, de licencia permisiva y ejecutable en GPU de consumo o infraestructura de borde, sin depender de servicios externos.

No obstante, la informacion disponible es muy escasa: la model card no detalla datos de entrenamiento, benchmarks, requisitos de hardware ni limitaciones especificas, y el repositorio registra cero descargas y cero "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_asr` (familia Qwen3 ASR; detalles internos no disponibles) |
| Parametros totales | 938.008.576 (metadatos de pesos completos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos en safetensors; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | ingles (`en`) y chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

Otros datos del Hub: pipeline `automatic-speech-recognition`, tamano del repositorio 1,9 GB, modelo base `zenlm/zen-asr-0.6b` con relacion `finetune`, etiqueta `endpoints_compatible` y region `us`.

## Arquitectura y entrenamiento
La unica informacion arquitectonica disponible es la etiqueta del Hub `qwen3_asr`, que vincula el modelo con la familia Qwen3 ASR de reconocimiento del habla. No se publican detalles sobre el encoder de audio, el decoder de texto, el numero de capas, la atencion, ni si emplea decodificacion especulativa o tecnicas de atencion lineal. El identificador comercial "0.6B" no coincide con el recuento de parametros de los metadatos (938 millones), lo que conviene tener en cuenta al planificar recursos.

Tampoco hay informacion sobre el numero de tokens de audio o de texto usados en el entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni el proceso de ajuste que convierte `zenlm/zen-asr-0.6b` en esta edicion `zooai`. La model card unicamente indica que esta version es una "Zoo Labs Foundation Edition" derivada del maestro canonico para investigacion colectiva y evolucion federada en `zoo.network`.

## Capacidades
- Reconocimiento automatico del habla en ingles y chino, con el pipeline `automatic-speech-recognition` de `transformers`.
- Transcripcion orientada a baja latencia, segun las etiquetas `low-latency` y `edge` de la model card.
- Despliegue en infraestructura de borde y agentes de voz, objetivo declarado del modelo.
- Compatible con endpoints alojados (etiqueta `endpoints_compatible` del Hub).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio bidireccional, alineamiento temporal): no disponibles; el alineamiento se atribuye a un modelo separado, Zen Aligner, segun la model card.

## Casos de uso
- Transcripcion de reuniones y llamadas en ingles o chino: procesar flujos de audio de forma local con el pipeline `automatic-speech-recognition` y almacenar las transcripciones sin enviar datos a terceros, gracias a su licencia Apache-2.0 y su formato safetensors.
- Subtitulado y generacion de actas para contenido en ingles y chino: integrar el modelo en un pipeline de procesado por lotes que convierta audio en texto; el tamano de 938 millones de parametros permite ejecutarlo en una GPU de consumo.
- Agentes de voz en el borde: usar la etiqueta `edge` y el enfasis en baja latencia para desplegar dictado o comandos de voz en dispositivos locales o entornos con recursos limitados.
- Dictado y accesibilidad en escritorio: ofrecer transcripcion en tiempo real en aplicaciones de escritorio para usuarios que trabajan en ingles o chino, evitando dependencias de nube.
- Preprocesado de audio para busqueda y analitica: transcribir grabaciones de atencion al cliente o soporte en ingles y chino para indexar el texto resultante en un motor de busqueda.
- Fines de investigacion en ASR: al distribuirse como edicion Zoo Labs Foundation y en `zoo.network`, sirve como base para experimentos de ajuste fino, comparativas o evolucion federada sobre un modelo ASR ligero y abierto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: a partir de los 938.008.576 parametros, entre 2 GB y 4 GB en FP16 (aproximadamente 1,8 GB solo de pesos, mas memoria de activaciones y del encoder de audio); en cuantizaciones INT8/INT4 cabria por debajo de 2 GB, aunque el autor no documenta cuantizaciones.
- GPU recomendadas: no disponibles en la informacion del autor. Por tamano, cualquier GPU con 4 GB o mas de VRAM deberia ser suficiente en FP16.
- GPU de consumo: previsiblemente cabe en tarjetas como RTX 3060, RTX 4060, RTX 4070 y RTX 4090; la model card no lo confirma.
- Opciones de despliegue: `transformers` es la libreria declarada y el Hub marca `endpoints_compatible`. No hay informacion sobre soporte de vLLM, llama.cpp, Ollama o TGI, ni sobre el formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se ha proporcionado informacion sobre modelos comparables (por ejemplo, otros modelos ASR de la misma familia, como Zen ASR o Zen Aligner, mas alla de que la model card los menciona como piezas relacionadas). Por tanto, la comparativa cuantitativa no esta disponible: faltan datos de parametros, contexto, rendimiento y benchmarks del resto de alternativas.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; el autor no documenta sesgos de genero, acento, dialecto ni dominio.
- Riesgo de alucinacion: no se ha publicado informacion; como todo modelo ASR, puede producir transcripciones incorrectas en audio ruidoso o con acentos no representados en el entrenamiento, pero no hay datos para cuantificarlo.
- Cobertura de idiomas limitada a ingles y chino; no se declara soporte para castellano ni otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben revisarse `LICENSE` y `NOTICE` del repositorio, y la model card menciona terminos adicionales de la distribucion Zoo Labs Foundation.
- Caveat sobre el nombre: la denominacion "0.6B" no coincide con los 938 millones de parametros de los metadatos del Hub; hay que dimensionar el hardware con el dato de 938 millones.
- Ausencia de benchmarks, de detalles de entrenamiento y de requisitos de hardware publicados.
- Repositorio con cero descargas y cero "likes" en la fecha de consulta: sin senales de adopcion ni validacion externa aun.
- La model card esta redactada en gran parte como material de proyecto (organizacion, liderazgo y enlaces), con poca informacion tecnica verificable.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zooai/zen-asr-0.6b
- Modelo base: https://huggingface.co/zenlm/zen-asr-0.6b
- Zen ASR: https://huggingface.co/zenlm/zen-asr
- Zen Aligner: https://huggingface.co/zenlm/zen-aligner
- Coleccion Zen ASR: https://huggingface.co/collections/zenlm/zen-3-asr-transcription-and-alignment
- Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
