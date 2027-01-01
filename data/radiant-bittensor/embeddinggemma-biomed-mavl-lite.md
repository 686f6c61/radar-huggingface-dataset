# radiant-bittensor/embeddinggemma-biomed-mavl-lite

## Resumen

EmbeddingGemma-Biomed MAVL-lite es un derivado del modelo de embeddings biomédicos google/embeddinggemma-biomed, publicado por radiant-bittensor bajo el paraguas del proyecto RADiant. Se trata de un modelo de embeddings (sentence-transformers) orientado a radiografías de tórax y a la minería de referencias ("RADiant reference miner"), que añade artefactos MAVL-lite propios: prototipos textuales multi-aspecto, prototipos visuales Tip-Adapter, una cabeza lineal de dominio des-sesgada y tensores de calibración con prior de clínica del 5 %.

La modificación sobre el upstream es fundamentalmente de poda y empaquetado: se eliminaron los pesos del codificador de audio (~300 M de parámetros, `audio_tower.*` y `embed_audio.*`), se fijó `audio_config` a null, se convirtió la plantilla de chat a JSON conforme a la puerta gate-g5 y se excluyeron artefactos no conformes (`canonical_genes.tsv`, `chat_template.jinja`, `tokenizer.model`). El resultado son 438.760.472 parámetros de pesos en safetensors (repo de ~0,9 GB).

Su relevancia es acotada pero específica: sirve como recuperador/embedder de imagen clínica y texto asociado dentro de pipelines de minería de referencias, no como modelo generativo. La licencia HAI-DEF impone restricciones de uso clínico estrictas que condicionan cualquier despliegue en producción sanitaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | embedding_gemma2 (transformer de embeddings, sentence-transformers); codificador de audio eliminado |
| Parámetros totales | 438.760.472 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use, sección 3.2 con restricciones de uso) |
| Formato de pesos | safetensors (+ `prototypes.safetensors`, `mavl_config.json`, `config.json`, `chat_template.json`) |

## Arquitectura y entrenamiento

El backbone es `embedding_gemma2` en configuración de embeddings (biblioteca `sentence-transformers`), heredado de google/embeddinggemma-biomed en el commit `a25d1dc4e8aa30d1c18f0dec5562e8fdeb08ef56`. Sobre ese backbone se aplican dos capas de artefactos adicionales: prototipos textuales multi-aspecto (prompts de texto), prototipos visuales mediante Tip-Adapter y una cabeza logística L2 des-sesgada por dominio, más tensores de calibración con un prior de prevalencia clínica del 5 % (variante "MAVL-lite Variant C").

Los artefactos MAVL-lite se entrenaron "estrictamente" con conjuntos públicos de radiografía de tórax de permisos comerciales: NIH ChestX-ray14 (fibrosis, neumonía, normales y negativos de patología competidora), RSNA Pneumonia Detection (neumonía adjudicada por radiólogos y negativos duros), TBX11K split core (tuberculosis y normales) y un subconjunto comercial de PMC Open Access (ejemplos de silicosis/silicotuberculosis verificados con filtrado de derechos de terceros por figura). El protocolo reportado es de 1.230 muestras de entrenamiento y 809 de evaluación retenida, disjuntas por paciente y por artículo. No se documentan el número de tokens de entrenamiento del backbone ni si hubo RLHF/DPO (no aplica a un embedder puro).

## Capacidades

- Generación de embeddings de texto e imagen para recuperación y similitud semántica (pipeline de embeddings, no generación autoregresiva).
- Representación de radiografías de tórax frontales y de descripciones/prompts clínicos en un espacio común, con prototipos textuales multi-aspecto.
- Clasificación lineal mediante cabeza logística L2 des-sesgada por dominio para etiquetas como fibrosis, neumonía, tuberculosis, silicosis y normal.
- Calibración de probabilidades con prior de clínica del 5 % (útiles en cribado con baja prevalencia).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo generativo).
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- Capacidad especial: minería de referencias (reference mining) para emparejar casos con referencias del repositorio RADiant.

## Casos de uso

- Recuperación de casos similares en un archivo radiológico: indexar radiografías de tórax con el embedder y usar búsqueda vectorial para devolver estudios previos con hallazgos comparables, aprovechando los prototipos visuales Tip-Adapter y los prototipos textuales multi-aspecto.
- Minería de referencias para construcción de datasets: emparejar figuras de artículos PMC de acceso abierto con imágenes de archivo para curar conjuntos etiquetados, tal como se describe en la procedencia del modelo.
- Clasificación auxiliar de hallazgos (fibrosis, neumonía, tuberculosis, silicosis, normal): usar la cabeza logística incluida sobre los embeddings para obtener puntuaciones, con la calibración de prior de clínica del 5 % para ajustar umbrales en cribado.
- Análisis de cohortes en investigación observacional: agrupar estudios por similitud de embeddings y analizar distribuciones de hallazgos, sin uso diagnóstico y cumpliendo las restricciones HAI-DEF.
- Evaluación de pipelines de embeddings clínicos: usar el checkpoint como referencia reproducible (commit upstream fijado, tensores y configuración explícitos) para comparar alternativas en el benchmark interno `testnet-cxr-002`.
- Búsqueda multimodal texto-imagen: formular consultas en texto clínico (p. ej. "infiltrado basal derecho") y recuperar radiografías candidatas mediante similitud en el espacio compartido.
- Deduplicación y control de calidad de datasets: detectar estudios duplicados o casi idénticos por umbral de similitud coseno antes de entrenar modelos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas de auditoría del conjunto retenido `testnet-cxr-002` en `radiant_sdk/docs/embeddinggemma-mavl-lite-experiment.md`, pero no se incluyen cifras ni comparativas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1 GB para los pesos base de 0,44 B de parámetros, más overhead de activaciones y del repo (~0,9 GB en disco); 1–2 GB en total es una estimación razonable.
- GPU recomendadas: cualquier GPU NVIDIA con 4 GB o más de VRAM (RTX 3050, RTX 3060, RTX 4090, A100, H100); su tamaño permite también despliegue en Apple Silicon por memoria unificada.
- Cabe en GPU de consumo: sí, en práctica totalidad de modelos con ≥4 GB de VRAM, dado el tamaño de 0,44 B.
- Opciones de despliegue: `sentence-transformers` y `transformers` (formato de referencia nativo); no se documentan variantes GGUF, llama.cpp u Ollama, y la poda del codificador de audio sugiere evitar scripts que asuman la configuración multimodal completa.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma-Biomed MAVL-lite (este) | 438.760.472 | no disponible | Embedder biomédico con prototipos MAVL-lite y cabeza de clasificación | HAI-DEF (use restrictions sección 3.2) | Hugging Face, repo de 0,9 GB, 112 descargas, 0 likes |
| google/embeddinggemma-biomed (upstream) | no disponible en la información | no disponible | Embedder biomédico multimodal (incluye codificador de audio de ~300 M) | HAI-DEF | Hugging Face, commit `a25d1dc4e8aa30d1c18f0dec5562e8fdeb08ef56` |
| Otros embedders biomédicos (p. ej. familia BioLORD, MedCPT) | no disponible en la información | no disponible | Embedders de texto biomédico | no disponible en la información | no disponible en la información |

La única comparativa verificable con datos de la información es frente al upstream google/embeddinggemma-biomed, del que se diferencia por la poda de ~300 M de parámetros de audio, la ausencia de `tokenizer.model` y la adición de artefactos MAVL-lite en `prototypes.safetensors` y `mavl_config.json`.

## Limitaciones y advertencias

- Licencia HAI-DEF con la sección 3.2: prohibido el uso para decisiones automatizadas en ámbitos que afecten a derechos o bienestar individual, incluida la atención sanitaria, y prohibido el ejercicio no licenciado de la medicina.
- Prohibido cualquier uso que pueda llevar a una autoridad reguladora sanitaria a considerar a Google "fabricante" de un dispositivo médico; se requiere autorización regulatoria cuando aplique.
- Cualquier redistribución de los pesos o de derivados (incluidas destilaciones) debe conservar las restricciones de la sección 3.2, incluir `LICENSE` y `NOTICE.txt` y marcar de forma prominente los archivos modificados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos/negativos en la recuperación y en la cabeza clasificadora; los umbrales deben validarse en el dominio objetivo.
- La calibración incorpora un prior de clínica del 5 %; en entornos con prevalencia distinta las probabilidades estarán mal calibradas si no se recalibran.
- Sesgos conocidos: no documentados explícitamente; los conjuntos fuente (NIH, RSNA, TBX11K, PMC) tienen Sesgos de población y de adquisición que se trasladan a los embeddings.
- Idiomas y longitud de contexto: no documentados, lo que impide planificar despliegues multilingües o con entradas largas sin validación previa.
- Se eliminaron el tokenizador `tokenizer.model` y la plantilla `chat_template.jinja`; los despliegues deben comprobar la tokenización compatible y el uso de `chat_template.json`.
- Modelo muy poco adoptado (112 descargas, 0 likes, creado en diciembre de 2026): madurez y soporte inciertos; no está pensado como sustituto de lectura radiológica.
- La procedencia de los prototipos MAVL-lite no describe hiperparámetros de entrenamiento, estrategia de aumentación ni controles de fuga más allá de la disyunción por paciente y artículo.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/radiant-bittensor/embeddinggemma-biomed-mavl-lite
- Modelo upstream: https://huggingface.co/google/embeddinggemma-biomed (commit `a25d1dc4e8aa30d1c18f0dec5562e8fdeb08ef56`)
- Términos de uso HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Política de usos prohibidos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy
- Documentación de auditoría mencionada (interna del repo RADiant): `radiant_sdk/docs/embeddinggemma-mavl-lite-experiment.md` (no se proporciona URL pública)
- Datasets citados: NIH ChestX-ray14, RSNA Pneumonia Detection, TBX11K (split core), subconjunto comercial PMC Open Access (sin URL en la información disponible)
- Papers, blogs, demos y repos adicionales: no disponibles en la información proporcionada
