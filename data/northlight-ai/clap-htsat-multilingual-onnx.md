# northlight-ai/clap-htsat-multilingual-onnx

## Resumen

CLAP HTSAT-Fused Multilingual ONNX es una adaptación multilingüe del modelo Contrastive Language-Audio Pretraining (CLAP) `laion/clap-htsat-fused`, desarrollada por Pankaj Garg en Northlight. El modelo original aprende un espacio latente conjunto entre audio y texto que permite clasificación de audio zero-shot y recuperación audio-texto, pero estaba limitado al inglés. Esta versión extiende esa capacidad a 13 idiomas evaluados (inglés, español, francés, alemán, italiano, portugués, chino, japonés, coreano, árabe, ruso, hindi y turco) con cobertura de entrenamiento adicional en neerlandés y polaco, repartidos en 7 sistemas de escritura.

Técnicamente es un transformer de dos torres: una torre de audio HTSAT (Hierarchical Token-Semantic Audio Transformer) y una torre de texto RoBERTa, con 153,5 millones de parámetros totales. La innovación clave es que la torre de audio permanece 100 % congelada y bit-exacta respecto al modelo original (`max_abs_diff = 0.0` en los 28,2 M de parámetros del `audio_model` y la proyección), de modo que cualquier índice de embeddings de audio precalculado con `laion/clap-htsat-fused` sigue funcionando sin reindexar. Solo se reentrena la torre de texto.

El modelo se distribuye con pesos safetensors nativos (sin `trust_remote_code`) y exportaciones ONNX FP32 e INT8/FP16 compactas para despliegue en CPU y navegador mediante ONNX Runtime Web/WASM. Es relevante porque demuestra que se puede añadir multilingüismo a un modelo audio-texto sin tocar la arquitectura ni la torre de audio, con licencia Apache-2.0 limpia para uso comercial y procedencia de datos auditada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos torres: audio HTSAT + texto RoBERTa (CLAP contrastivo) |
| Parametros totales | 153.558.316 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 514 tokens de texto (`max_position_embeddings=514`); audio en ventanas de hasta 10 s (ramas `is_longer=False`/`True`) |
| Tipos de cuantizacion | FP32 (ONNX), INT8 UINT8 true-affine (embeddings de texto) + FP16 weight-only (encoder/heads y HTSAT) en export `_quantized` |
| Idiomas soportados | en, es, fr, de, it, pt, zh, ja, ko, ar, ru, hi, tr (evaluados); nl, pl (cobertura de entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (nativo), ONNX FP32 y ONNX INT8/FP16 (`_quantized`) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño CLAP de dos torres con pérdida contrastiva tipo InfoNCE. La torre de audio es un HTSAT que procesa espectrogramas mel y produce un embedding; la torre de texto es un RoBERTa byte-level UTF-8 con `vocab_size=50.265` y `max_position_embeddings=514`, sin ningún token `<unk>` en los 13 idiomas evaluados. Ambas torres se proyectan a un espacio común con escalas de temperatura aprendidas (`logit_scale_a`, `logit_scale_t`). La exportación ONNX resuelve las dos ramas de fusión de audio (corta y larga) mediante `torch.where`, sin ramificación en el grafo.

El entrenamiento fue exclusivamente de texto (cero formas de onda de audio): se reentrenó solo la torre de texto sobre fuentes permisivas auditadas — Tatoeba (CC-BY-2.0-FR, con atribución a 5.473 cuentas de contribuidores), Wikidata (CC0-1.0), el subconjunto permisivo de Open Multilingual WordNet (CC-BY-3.0/WordNet) y subtítulos acústicos sintéticos generados localmente con `Qwen/Qwen3-4B-Instruct-2507` (Apache-2.0). La torre de audio, la proyección de audio y ambas escalas de logit se mantienen bit-exactas respecto al modelo base (SHA256 `d47e1db3...`). El resultado es un modelo que mejora la clasificación zero-shot en 39/39 celdas canónicas y 91/91 celdas con todas las plantillas, sin regresiones, aunque las evaluaciones se informan como "development-informed".

## Capacidades

- Clasificación de audio zero-shot en 13 idiomas mediante etiquetas o frases candidatas en lenguaje natural.
- Recuperación audio-texto y texto-audio en espacio latente compartido (embeddings de audio y de texto).
- Extracción de embeddings de audio compatibles bit-exactamente con los índices precalculados de `laion/clap-htsat-fused`.
- Procesamiento de audio corto (≤10 s) y largo (fusión de ventanas) en un único grafo ONNX sin ramificación.
- Inferencia en navegador mediante ONNX Runtime Web/WASM con el export cuantizado.
- Multilingüismo nativo en consultas de texto (chino, árabe, japonés, hindi, ruso, español, etc.).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- No tiene modo thinking, visión ni audio generativo.

## Casos de uso

- Clasificación de eventos sonoros en centros de datos de monitorización: etiquetar clips de sensores acústicos con categorías en varios idiomas sin entrenar un clasificador específico, aprovechando la ventana de 10 s y la fusión de audio largo.
- Moderación de contenido en plataformas multilingües: detectar categorías de audio (música, voz, ruido) consultando con etiquetas en el idioma del revisor, sin necesidad de un modelo por idioma.
- Búsqueda semántica de archivos de audio: indexar una fonoteca con embeddings de audio del modelo (compatibles con índices existentes de `laion/clap-htsat-fused`) y consultar con texto en español, francés o hindi.
- Análisis de llamadas de atención al cliente: clasificar fragmentos de audio de llamadas en categorías como "tono de espera", "voz humana", "silencio" o "ruido de fondo" usando etiquetas en el idioma local.
- Aplicaciones web sin backend pesado: desplegar el export ONNX INT8/FP16 (290 MB totales) en el navegador con ONNX Runtime Web para clasificar audio capturado por micrófono en tiempo real.
- Etiquetado asistido de datasets de audio: preetiquetar clips con categorías zero-shot en varios idiomas antes de la revisión humana, reduciendo el coste de anotación en proyectos multilingües.
- Investigación en percepción auditiva comparada: usar el espacio compartido audio-texto para estudiar alineación semántica entre idiomas sin reentrenar la torre de audio.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluaciones informadas como development-informed; IC del 95 % entre corchetes donde se indica):

| Benchmark | Metrica | Base `laion/clap-htsat-fused` | Este modelo | Delta |
|---|---|---|---|---|
| ESC-50 (EN, canonico) | Accuracy | 84,75 % | 89,10 % | +4,35 pts (clip CI [+3,00, +5,70]) |
| ESC-50 (media 12 no-EN) | Accuracy | 14,06 % | 58,70 % | +44,64 pts (12/12 idiomas ganan) |
| UrbanSound8K (EN, canonico) | Accuracy | 68,40 % | 78,14 % | +9,73 pts (fold CI [+7,69, +11,93]) |
| UrbanSound8K (media 12 no-EN) | Accuracy | 21,17 % | 58,59 % | +37,42 pts (12/12 idiomas ganan) |
| FSD50K CC0/CC-BY (EN, canonico) | Macro mAP | 33,06 % | 43,52 % | +10,46 pts (uploader CI [+9,63, +11,01]) |
| FSD50K CC0/CC-BY (media 12 no-EN) | Macro mAP | 5,17 % | 19,28 % | +14,11 pts (+272,9 % rel.) |

Paridad de exportación ONNX: FP32 con 100,00 % de acuerdo top-1 (`min_cos >= 0,999999`) frente a PyTorch; cuantizado con 99,85 % de acuerdo medio (mínimo 99,67 %) en un holdout de 300 clips de UrbanSound8K y 99,78 % medio (mínimo 99,20 %) en un holdout de 250 clips de FSD50K.

## Requisitos de hardware

- Inferencia FP32 en CPU: viable con el export ONNX FP32 (617,65 MB); sin requisitos de GPU.
- Inferencia cuantizada en CPU/navegador: export INT8/FP16 de 290,33 MB totales (texto 231,78 MB + audio 58,55 MB), apto para ONNX Runtime Web/WASM.
- VRAM estimada: el modelo completo en FP32 ocupa aproximadamente 0,6 GB de pesos; con activaciones y batch pequeño, cabe holgadamente en cualquier GPU consumer con 4 GB o más (RTX 3050, RTX 4060, etc.).
- GPU recomendadas para throughput alto: A100, H100 o RTX 4090 para lotes grandes; no requiere GPU para funcionar.
- Opciones de despliegue: `transformers` (pipeline nativo `zero-shot-audio-classification`), ONNX Runtime (CPU/GPU), ONNX Runtime Web/WASM en navegador. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de embeddings audio-texto).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| northlight-ai/clap-htsat-multilingual-onnx | 153,5 M | 514 tokens | 13 evaluados + 2 entrenamiento | Apache-2.0 | safetensors, ONNX FP32/INT8-FP16 |
| laion/clap-htsat-fused | 153,5 M | 514 tokens | Ingles | Apache-2.0 | safetensors |
| Otros modelos audio-texto multilingues (p. ej. variantes de AudioCLIP o LAION-CLAP multilingues) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base: misma arquitectura y mismos parámetros, pero con torre de texto multilingüe y mejoras reportadas en ESC-50, UrbanSound8K y FSD50K tanto en inglés como en los 12 idiomas no ingleses. No se dispone de datos de benchmarks de alternativas multilingües comparables en la información proporcionada.

## Limitaciones y advertencias

- Las evaluaciones se describen como "development-informed", lo que puede introducir sesgo de selección; los resultados deben interpretarse con cautela hasta una validación independiente.
- Solo se reentrenó la torre de texto: los índices de texto precalculados con `laion/clap-htsat-fused` deben reencodearse (la identidad coseno en inglés frente al texto original es 0,8779).
- El modelo no es generativo: no produce texto, no razona y no soporta agentes ni tool calling.
- Ventana de audio limitada a ventanas de hasta 10 s; audios más largos requieren fusión de ventanas, lo que puede perder eventos aislados.
- Cobertura de idiomas desigual: 13 idiomas evaluados y 2 solo con cobertura de entrenamiento (nl, pl); otros idiomas no están soportados explícitamente.
- Riesgo de alucinación conceptual: la clasificación zero-shot puede asignar etiquetas plausibles pero incorrectas en audio ambiguo o con ruido; no hay calibración de confianza documentada.
- Sesgos potenciales heredados de las fuentes de texto (Tatoeba, Wikidata, WordNet) y de los subtítulos sintéticos generados por Qwen3-4B; no se documenta una auditoría de sesgos.
- Licencia Apache-2.0 permite uso comercial, pero la atribución CC-BY-2.0-FR de Tatoeba debe mantenerse según `TATOEBA_CONTRIBUTORS.txt` y `NOTICE`.
- El repo tiene 13 descargas y 0 likes en el momento de la consulta: ecosistema de validación aún muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/northlight-ai/clap-htsat-multilingual-onnx
- Modelo base: https://huggingface.co/laion/clap-htsat-fused
- Paper CLAP (arXiv:2211.06687): https://arxiv.org/abs/2211.06687
- Perfil del autor: https://huggingface.co/pankajmlai
- Organización Northlight: https://huggingface.co/northlight-ai
