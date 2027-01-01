# zeekay/zen-asr

## Resumen

Zen ASR (`zeekay/zen-asr`) es un modelo de reconocimiento automático del habla (ASR) open-weight de la suite Zen LM, desarrollado conjuntamente por Hanzo AI, Inc. y Zoo Labs Foundation. Esta ficha corresponde a la edición de investigación personal de Zach Kelling (zeekay), un finetune derivado del modelo canónico `zenlm/zen-asr`. Su propósito es la transcripción multilingüe, los agentes de voz y el procesamiento de audio en streaming.

El modelo se distribuye con la librería `transformers`, en formato `safetensors`, con un total de 2.349.217.408 parámetros de pesos (aproximadamente 2,35 mil millones). Está etiquetado para inglés (`en`) y chino (`zh`), y se publica bajo licencia Apache-2.0, lo que facilita su integración en productos comerciales y flujos de investigación.

Su relevancia actual radica en la disponibilidad de un modelo ASR abierto con pesos descargables, compatible con el ecosistema de `transformers` y orientado a casos de streaming y transcripción, en un contexto donde la mayoría de soluciones ASR de alta calidad son propietarias o requieren servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_asr` (transformer ASR; detalles internos no disponibles) |
| Parametros totales | 2.349.217.408 (~2,35B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se especifican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | automatic-speech-recognition |
| Modelo base | zenlm/zen-asr (finetune) |
| Tamano del repositorio | 4.7 GB |
| Descargas / likes (Hub) | 0 / 0 |

## Arquitectura y entrenamiento

Zen ASR emplea la arquitectura marcada en el Hub como `qwen3_asr`, integrada en el ecosistema de `transformers`. La información disponible no detalla la configuración interna de capas, dimensión oculta, número de cabezas de atención ni el mecanismo exacto de procesamiento de audio (por ejemplo, encoder de audio, extractor de características o proyección al decoder). Tampoco se especifica la longitud de contexto ni el número de tokens de entrenamiento.

Respecto al entrenamiento, la model card indica únicamente que `zeekay/zen-asr` es un finetune de `zenlm/zen-asr` dentro de la edición de investigación de Zach Kelling. No se documentan la composición del dataset, el uso de RLHF/DPO, ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. Las etiquetas del repositorio mencionan soporte de streaming y transcripción, pero sin detalles técnicos sobre cómo se implementa el streaming.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés y chino.
- Transcripción de audio, con soporte declarado para streaming mediante etiquetas del repositorio.
- Integración nativa con la librería `transformers` y el pipeline `automatic-speech-recognition`.
- Uso en agentes de voz y flujos de transcripción según la descripción del autor.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de visión, generación de texto general, razonamiento, matemáticas ni tool calling/function calling.
- No se indica un modo de razonamiento ni etiquetas think en la model card.

## Casos de uso

- Transcripción de reuniones y llamadas en inglés o chino: el modelo puede alimentar pipelines de ASR que convierten audio en texto para actas, búsqueda y resúmenes posteriores mediante otros modelos de lenguaje.
- Agentes de voz: al integrarse en pipelines de `transformers`, puede actuar como componente de reconocimiento en asistentes conversacionales, con la ventaja de ser un modelo open-weight desplegable en infraestructura propia.
- Subtitulado y accesibilidad: generación de transcripciones para vídeo y audio en inglés y chino, aprovechando la licencia Apache-2.0 para uso comercial.
- Procesamiento de audio en streaming: la etiqueta `streaming` sugiere su uso en aplicaciones de transcripción en tiempo real, aunque faltan detalles técnicos sobre latencia y segmentación.
- Investigación en ASR: como finetune de `zenlm/zen-asr`, sirve de base para experimentos de ajuste fino y evaluación comparativa en inglés y chino.
- Análisis de contenido multimedia a gran escala: transcripción por lotes de archivos de audio para indexación o minería de datos, desplegando el modelo en infraestructura con GPUs propias.
- Integración en plataformas de atención al cliente: transcripción de conversaciones de voz en inglés o chino para su posterior análisis con modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 2,35B parámetros en `safetensors` (repositorio de 4,7 GB), la inferencia en precisión completa o media (fp16/bf16) requiere aproximadamente 5 GB solo para pesos, antes de considerar el encoder de audio, los estados de atención y el procesamiento de audio.
- GPU recomendadas: no especificadas por el autor. Por el tamaño, cabría en GPUs de consumo como RTX 3090 o RTX 4090 en fp16 (24 GB), y en GPUs de centro de datos como A100 o H100 con holgura.
- ¿Cabe en GPU de consumo?: probablemente sí en tarjetas con 24 GB o más, según el tamaño de pesos; no hay confirmación oficial.
- Opciones de despliegue: `transformers` (librería declarada); también es compatible con endpoints según la etiqueta del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen-asr | ~2,35B | no disponible | en, zh | apache-2.0 | Hugging Face (0 descargas) |
| zenlm/zen-asr | no disponible | no disponible | no disponible | apache-2.0 (según modelo base) | Hugging Face |
| zenlm/zen-asr-0.6b | no disponible (nombre sugiere ~0,6B) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de benchmarks para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos ni evaluaciones de justicia.
- Riesgo de alucinación: no disponible de forma específica para ASR; como todo modelo de transcripción, puede generar errores en audio con ruido, acentos no representados o dominios especializados.
- Limitaciones de idioma: solo se declaran inglés y chino; no se garantiza el rendimiento en otros idiomas, incluido el castellano.
- Limitaciones de contexto: la longitud de contexto y el máximo de audio procesable no están documentados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse `LICENSE` y `NOTICE` del repositorio.
- Es un fork de investigación personal (zeekay-edition) con 0 descargas y 0 likes en el Hub; no hay evidencia pública de validación en producción.
- El modelo base y la organización declaran vínculos con Hanzo AI y Zoo Labs; conviene verificar la procedencia de los datos de entrenamiento antes de uso en producción.
- No se publican benchmarks, lo que impide evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen-asr
- Modelo base: https://huggingface.co/zenlm/zen-asr
- Zen ASR 0.6B: https://huggingface.co/zenlm/zen-asr-0.6b
- Zen Aligner: https://huggingface.co/zenlm/zen-aligner
- Colección Zen ASR: https://huggingface.co/collections/zenlm/zen-3-asr-transcription-and-alignment
- Sitio del proyecto: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog del proyecto: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Sitio personal de Zach Kelling: https://zeekay.io
- Blog de Zach Kelling: https://blog.zeekay.io
