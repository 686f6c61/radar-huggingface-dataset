# voicewell/omniasr-ctc-7b-v2-bfloat16

## Resumen

`voicewell/omniasr-ctc-7b-v2-bfloat16` es una cuantización en bfloat16 del modelo de reconocimiento automático del habla `hf-audio/omniasr-ctc-7b-v2`, publicado por el usuario `voicewell` en Hugging Face. Se trata de un modelo CTC (Connectionist Temporal Classification) de la familia OmniASR, disenado para transcripción multilingüe a gran escala: la model card declara cobertura de más de un millar de códigos de idioma ISO 639-3, lo que lo convierte en una herramienta orientada a escenarios de baja disponibilidad de datos.

El modelo cuenta con 6.505.761.328 parámetros según los metadatos del Hub y se distribuye en formato `safetensors` con la librería `transformers`, con un tamaño de repositorio de 13,0 GB. La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en productos propios sin restricciones copyleft.

Su relevancia actual radica en la combinación de un tamaño de 7B con una cobertura lingüística masiva y una arquitectura CTC, que permite transcripción sin necesidad de un decodificador autorregresivo, reduciendo la latencia frente a modelos seq2seq equivalentes. Está asociado al corpus `facebook/omnilingual-asr-corpus` y al artículo arXiv 2511.09690.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OmniASR CTC (familia `omniasr_ctc`); detalles internos no disponibles |
| Parametros totales | 6.505.761.328 (~7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (esta variante); otras cuantizaciones no disponibles |
| Idiomas soportados | Más de un millar de códigos ISO 639-3 (multilingüe; incluye `spa`, `eng`, `fra`, `deu`, `por`, `cat`, `eus`, `glg`, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 13,0 GB) |

## Arquitectura y entrenamiento

La model card identifica el modelo como `omniasr_ctc`, dentro de la línea OmniASR (omnilingual ASR). La arquitectura concreta (número de capas, dimensiones de atención, tipo de encoder) no está detallada en la información disponible. Lo que sí se confirma es el uso de una cabeza CTC, que evita el decodificador autorregresivo y permite alinear secuencias de audio y texto de forma directa mediante programación dinámica.

El modelo base es `hf-audio/omniasr-ctc-7b-v2`, y está vinculado al corpus `facebook/omnilingual-asr-corpus` y al preprint arXiv 2511.09690. No se dispone de información sobre el número de tokens de audio o texto empleados en el entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe con cobertura declarada de más de un millar de códigos de idioma.
- Transcripción de audio a texto mediante cabeza CTC, sin decodificador autorregresivo.
- Soporte de los idiomas principales de Europa y España, incluyendo castellano (`spa`), catalán (`cat`), euskera (`eus`), gallego (`glg`), inglés (`eng`), francés (`fra`), alemán (`deu`) y portugués (`por`).
- Adecuado para transcripción en idiomas de bajos recursos gracias a la amplia matriz de códigos ISO 639-3 soportados.
- Compatible con la librería `transformers` y con el pipeline `automatic-speech-recognition`.
- El tag `endpoints_compatible` indica que el modelo puede desplegarse a través de los Inference Endpoints de Hugging Face.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y notas de voz en castellano: el modelo puede procesar audio en `spa` mediante el pipeline `automatic-speech-recognition`, integrándose en flujos de trabajo internos sin coste de licencia gracias a Apache 2.0.
- Subtitulado multilingüe para plataformas de vídeo: la cobertura de más de mil códigos ISO 639-3 permite generar transcripciones en idiomas poco habituales que los modelos comerciales suelen ignorar.
- Archivado y digitalización de patrimonio oral: bibliotecas y archivos pueden transcribir grabaciones en lenguas minoritarias o dialectos, aprovechando el entrenamiento sobre el corpus `facebook/omnilingual-asr-corpus`.
- Atención al cliente por voz: la cabeza CTC reduce la latencia frente a modelos seq2seq, lo que resulta adecuado para transcripción en tiempo real en centros de contacto.
- Investigación lingüística comparada: el modelo sirve como punto de partida para estudiar el rendimiento de ASR en familias lingüísticas concretas, dado el amplio etiquetado de idiomas en sus metadatos.
- Sistemas de accesibilidad para personas con discapacidad auditiva: transcripción en tiempo real de audio en directo en idiomas europeos principales, con licencia que permite redistribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Los pesos en bfloat16 suman 13,0 GB, por lo que la inferencia requiere un mínimo de ~13-14 GB de VRAM solo para los pesos, más overhead de activaciones y buffers.
- GPU con >= 16 GB de VRAM: RTX 4090, RTX 4080 Super, L4, A10, A100, H100.
- No cabe en GPUs de consumo con <= 12 GB en bfloat16 sin cuantización adicional; no se han publicado variantes cuantizadas del modelo por debajo de bfloat16.
- Opciones de despliegue: `transformers` (librería declarada), Inference Endpoints de Hugging Face (tag `endpoints_compatible`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `voicewell/omniasr-ctc-7b-v2-bfloat16` | 6,5B | no disponible | >1.000 códigos ISO 639-3 | Apache 2.0 | Cuantización bfloat16 del base `hf-audio/omniasr-ctc-7b-v2` |
| `hf-audio/omniasr-ctc-7b-v2` | ~7B | no disponible | >1.000 códigos ISO 639-3 | no disponible en la información | Modelo base del anterior |
| Whisper large-v3 | ~1,55B | 30 s de audio por ventana | ~99 idiomas | MIT (según el modelo original de OpenAI) | Referencia extendida en ASR multilingüe; no disponible en la información proporcionada |
| MMS (Meta) | varios tamaños | no disponible | >1.000 idiomas | CC-BY-NC (según el proyecto) | Cubre también muchos idiomas; licencia más restrictiva |

La comparativa con Whisper y MMS se ofrece como referencia general de categoría; no se dispone de datos detallados de esos modelos en la información proporcionada para esta ficha.

## Limitaciones y advertencias

- No se han publicado benchmarks propios; sin cifras de WER por idioma no es posible validar la calidad real frente a alternativas.
- La cobertura declarada de más de mil códigos ISO 639-3 no garantiza por sí sola un rendimiento homogéneo; los idiomas con pocos datos de entrenamiento pueden presentar tasas de error elevadas.
- La cabeza CTC asume alineación monótona y puede degradarse en audio con música, solapamientos de voz o cambios de hablante sin segmentación previa.
- No se documenta la longitud máxima de audio soportada ni la estrategia de segmentación recomendada.
- Se desconoce si existe un componente de puntuación y mayúsculas; la salida CTC tiende a producir texto sin normalización.
- El repositorio registra 0 descargas y 0 "likes" en el momento de la consulta, lo que sugiere que es una cuantización recién publicada y sin validación comunitaria.
- Aunque la licencia es Apache 2.0, conviene verificar que el modelo base `hf-audio/omniasr-ctc-7b-v2` mantenga la misma licencia antes de redistribuciones comerciales.
- Riesgo de alucinación propio de ASR: el modelo puede generar palabras plausibles en pasajes ininteligibles o con ruido, sin mecanismo de confianza documentado.

## Enlaces

- Hugging Face: https://huggingface.co/voicewell/omniasr-ctc-7b-v2-bfloat16
- Modelo base: https://huggingface.co/hf-audio/omniasr-ctc-7b-v2
- Dataset asociado: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Paper: https://arxiv.org/abs/2511.09690
