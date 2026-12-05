# yeowon/qwen3_asr_1.7b_ko-RungOmega-CUDA

## Resumen

`yeowon/qwen3_asr_1.7b_ko-RungOmega-CUDA` es un modelo de reconocimiento automático del habla (ASR) especializado en coreano, derivado mediante fine-tuning de `TeamUNIVA/qwen3_asr_1.7b_ko`, que a su vez se basa en la familia Qwen3-ASR. El autor del artefacto es el usuario de Hugging Face `yeowon`, y el modelo se distribuye como una variante cuantizada a 8 bits orientada a ejecución en Apple Silicon (MLX) y CUDA, con un conjunto de pesos en formato safetensors de aproximadamente 6,3 GB.

El modelo resuelve el problema de transcripción de voz a texto en coreano con un tamaño contenido: 2.074.715.776 parámetros totales, lo que lo sitúa en la franja de los modelos ASR de ~2B, un punto intermedio entre los modelos pequeños (Whisper small/medium) y los grandes (Whisper large-v3, 1,55B). Su relevancia actual radica en que combina la arquitectura Qwen3-ASR con cuantización de 8 bits y soporte declarado para MLX, lo que permite desplegarlo en hardware de consumo y en portátiles con chip de Apple.

La información pública disponible es escasa: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el acceso está restringido (gated) y no se han publicado resultados de benchmarks ni detalles del proceso de fine-tuning. La ficha se completa con los datos verificables del repositorio y se marcan explícitamente como "no disponible" los que no constan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para speech-to-text); detalles internos no disponibles |
| Parametros totales | 2.074.715.776 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (según tag del repositorio); pesos safetensors |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pytorch); tag mlx para Apple Silicon |
| Modelo base | TeamUNIVA/qwen3_asr_1.7b_ko |
| Tamano del repositorio | 6,3 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Libreria | pytorch |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-ASR del modelo base `TeamUNIVA/qwen3_asr_1.7b_ko`, que a su vez procede de la familia Qwen3-ASR. Se trata de un sistema de reconocimiento automático del habla basado en transformer, con un encoder acústico y un decoder de lenguaje, aunque la model card pública no detalla la configuración de capas, dimensiones ocultas ni el mecanismo de atención. El nombre del artefacto indica un tamaño nominal de 1.7B, mientras que el recuento real de safetensors asciende a 2.074.715.776 parámetros, diferencia habitual cuando se incluyen embeddings y cabezas adicionales o cuando el nombre comercial redondea a la baja.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. El fine-tuning sobre el modelo base coreano sugiere una especialización adicional en dominio coreano, pero el autor no documenta qué datos se emplearon ni qué hiperparámetros se utilizaron. La cuantización a 8 bits y la inclusión de etiquetas `mlx` y `apple-silicon` indican que el artefacto está pensado para inferencia eficiente en hardware de consumo, no para entrenamiento.

## Capacidades

- Transcripción de voz a texto en coreano (ASR) a partir de audio.
- Reconocimiento de habla continua, presumiblemente con puntuación y segmentación, aunque no se documenta explícitamente.
- Ejecución en Apple Silicon mediante MLX, según los tags del repositorio.
- Ejecución en GPU CUDA con pesos cuantizados a 8 bits.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: el único idioma declarado es el coreano.
- No se documentan modos especiales como thinking mode, visión o audio de entrada más allá del propio ASR.

## Casos de uso

- Transcripción de reuniones y actas en coreano: el modelo convierte grabaciones de audio en texto para generar resúmenes y actas, aprovechando su especialización monolingüe en coreano.
- Subtitulado automático de vídeo en coreano: integrado en un pipeline de postproducción, genera pistas de subtítulos SRT a partir de la pista de audio.
- Atención al cliente con voz: transcripción de llamadas o mensajes de voz entrantes para su enrutamiento y análisis posterior en un CRM.
- Archivado y búsqueda de contenido audiovisual: indexación de podcasts, entrevistas y clases en coreano para búsqueda por texto.
- Accesibilidad: generación de transcripciones en directo para personas con discapacidad auditiva en entornos de habla coreana.
- Investigación lingüística y corpus: creación de corpus transcritos de coreano hablado para estudios fonéticos o de análisis del discurso.
- Prototipado en portátil con Apple Silicon: al estar cuantizado a 8 bits y etiquetado para MLX, permite probar pipelines ASR localmente sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.074.715.776 parámetros en 8 bits, el peso de los pesos ronda los 2 GB; sumando overhead de activaciones y buffers, se estima un consumo de 3-5 GB de VRAM, aunque no se dispone de medición oficial.
- GPU recomendadas: no disponible de forma oficial; por tamaño, cabría en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100. Para CUDA se requiere una GPU con al menos 6 GB de VRAM en la práctica.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB o superiores, y en chips Apple Silicon (M1/M2/M3) mediante MLX.
- Opciones de despliegue: al ser un modelo ASR basado en transformers, puede servirse con Hugging Face Transformers, vLLM (si soporta la arquitectura Qwen3-ASR), TGI o un servidor propio en PyTorch; para Apple Silicon, MLX. No se documenta soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yeowon/qwen3_asr_1.7b_ko-RungOmega-CUDA | 2.074.715.776 | no disponible | coreano | Apache 2.0 | gated, 0 descargas |
| TeamUNIVA/qwen3_asr_1.7b_ko | ~1.7B (nominal) | no disponible | coreano | no disponible | público (modelo base) |
| Whisper large-v3 (OpenAI) | 1.550M | 30 s de audio por ventana | multilingüe (99 idiomas) | MIT | público, ampliamente adoptado |
| Whisper medium (OpenAI) | 769M | 30 s de audio por ventana | multilingüe | MIT | público |

La comparación con Whisper es la más natural por categoría (ASR transformer). Whisper large-v3 ofrece cobertura multilingüe y una licencia MIT permisiva, mientras que este modelo se limita al coreano y su acceso es restringido. No se dispone de datos de WER para comparar rendimiento real.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que complica la automatización en CI/CD.
- Idiomas: solo se declara coreano; no debe usarse para otros idiomas sin verificación previa.
- Sesgos: no documentados; al ser un fine-tuning sobre un modelo base coreano, puede heredar sesgos acústicos y léxicos del corpus de entrenamiento original.
- Riesgo de alucinación: en ASR, el decoder de lenguaje puede generar texto plausible no presente en el audio, especialmente en segmentos ruidosos o con silencios; se recomienda validación con umbral de confianza.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `TeamUNIVA/qwen3_asr_1.7b_ko` y de la familia Qwen3-ASR por si imponen restricciones adicionales.
- Cuantización 8-bit: puede degradar ligeramente la precisión de transcripción respecto a los pesos originales en fp16/bf16; no se han publicado métricas comparativas.
- Documentación mínima: sin model card detallada, sin benchmarks y con 0 descargas, el modelo no ha sido validado por la comunidad; no se recomienda para producción sin evaluación propia.
- Fecha de creación futura (2026-11-06) en los metadatos: conviene verificar la integridad y procedencia del artefacto antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/yeowon/qwen3_asr_1.7b_ko-RungOmega-CUDA
- Modelo base: https://huggingface.co/TeamUNIVA/qwen3_asr_1.7b_ko
- Repositorio de Qwen3-ASR (familia): https://github.com/QwenLM/Qwen3-ASR (referencia general de la familia, no específica de este artefacto)
