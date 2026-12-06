# rushin07/sovereign-pii-indic-v1

## Resumen

SovereignPII-v1 es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en textos multilingües de la India. Lo desarrolla el usuario rushin07 y parte del checkpoint base `google/muril-base-cased`, un encoder BERT multilingüe preentrenado específicamente para lenguas indias. El modelo se presenta como una herramienta de "zero-leak" orientada al cumplimiento normativo de la DPDP Act india, con aplicación en sectores BFSI (banca, servicios financieros y seguros), sanidad y compliance empresarial.

Con 177.282.073 parámetros y un repositorio de 0,7 GB, se trata de un modelo compacto de la familia BERT, pensado para inferencia en CPU y GPUs de gama de entrada. Su propuesta diferencial no es el tamaño ni el contexto, sino la cobertura multiescritura: inglés, hindi en devanagari, hinglish en transliteración latina y tamil. El modelo se entrenó íntegramente con datos sintéticos, sin datos personales reales, lo cual es relevante para su adopción en entornos regulados.

La relevancia actual radica en la creciente demanda de anonimización y enmascarado de PII en pipelines de datos empresariales, donde los enfoques basados en reglas se quedan cortos ante variaciones de escritura y transliteración. El autor reporta un F1 de 94,2% en su benchmark interno, frente a una línea base basada en reglas de 54,91%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MuRIL base), cabeza de clasificación de tokens |
| Parametros totales | 177.282.073 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el checkpoint base MuRIL soporta hasta 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | FP16 e INT8 mencionados por el autor; no se detallan formatos publicados |
| Idiomas soportados | Inglés, hindi (devanagari y hinglish en transliteración latina), tamil |
| Licencia | Apache 2.0 (según la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `google/muril-base-cased` (236M parámetros según el autor; el recuento real de safetensors es de 177.282.073) para clasificación de tokens con esquema IOB. MuRIL es un encoder transformer derivado de BERT que fue preentrenado con corpus de lenguas indias, incluyendo texto transliterado, lo que explica su idoneidad para hinglish y tamil. La cabeza de clasificación se entrena sobre etiquetas a nivel de subword alineadas mediante mapeo exacto de offsets de caracteres (`return_offsets_mapping=True`), una decisión técnica correcta para tareas de extracción de spans.

El entrenamiento se realizó con 4.500 registros sintéticos balanceados, generados mediante muestreo basado en plantillas e inserción determinista de entidades. La distribución cubre chats de soporte, transcripciones de llamadas, notas KYC y correos de disputas financieras. No se usaron datos personales reales en ninguna fase. La optimización se llevó a cabo en una NVIDIA RTX 3050 Laptop (4 GB de VRAM) con precisión mixta FP16, optimizador AdamW, learning rate 3e-5 y decaimiento lineal, durante aproximadamente 12 minutos. No se menciona RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un modelo encoder de clasificación.

## Capacidades

- Detección y etiquetado de entidades PII a nivel de span en textos en inglés, hindi (devanagari), hinglish (transliteración latina) y tamil.
- Clasificación de tokens con esquema IOB, adecuada para extracción de entidades y enmascarado selectivo.
- Procesamiento de textos de dominios BFSI: chats de soporte, transcripciones de llamadas, notas KYC y correos de disputas.
- Capacidad multilingüe y multiescritura, incluyendo mezcla de scripts en un mismo documento.
- No soporta tool calling ni function calling: es un modelo encoder de clasificación, no generativo.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Inferencia ligera: aproximadamente 850 MB en FP16/INT8 según el autor, ejecutable en CPU de gama de entrada.

## Casos de uso

- Enmascarado de PII en pipelines de datos: el modelo etiqueta spans de PII en registros de entrada antes de almacenarlos o enviarlos a sistemas downstream, reduciendo la exposición de datos personales en logs y almacenes.
- Cumplimiento de la DPDP Act en procesos KYC: las notas KYC contienen nombres, direcciones y números de identificación; el modelo permite detectarlos y anonimizarlos de forma automática antes de su archivo o compartición.
- Redacción de transcripciones de call centers: las transcripciones de llamadas de soporte contienen PII verbal; el modelo puede procesarlas para sustituir entidades por marcadores antes de usarlas en analítica o QA.
- Indexación de metadatos con privacidad: el autor menciona el uso para metadata indexing, es decir, extraer entidades estructuradas de documentos sin conservar los valores originales, útil para búsqueda y clasificación documental.
- Filtrado previo en correos de disputas financieras: detección de datos sensibles en correos entrantes para enrutarlos a colas seguras o aplicar políticas de retención.
- Preprocesado para entrenamiento de modelos: limpieza de PII en corpus internos antes de usarlos para fine-tuning de otros modelos, mitigando riesgos de memorización de datos personales.
- Despliegue en entornos con recursos limitados: al caber en CPU y en 4 GB de VRAM, puede ejecutarse en oficinas o sedes sin GPUs dedicadas, algo relevante para despliegues on-premise en banca y sanidad.

## Benchmarks y rendimiento

El autor reporta resultados sobre su propio benchmark interno, "Frozen Multi-Script Indian PII Benchmark v1", con 1.500 muestras held-out generadas a partir de plantillas disjuntas y pools de entidades no compartidos con el entrenamiento. No se han publicado resultados en benchmarks estándar reconocidos (MMLU, HumanEval, GSM8K, etc.), que por otra parte no aplican a un modelo de clasificación de tokens.

| Metrica | SovereignPII-v1 | Baseline basado en reglas |
|---|---|---|
| Recall (span-level) | 94,8% | 54,91% |
| Precision (span-level) | 93,6% | no disponible |
| F1 (span-level, IOB via seqeval) | 94,2% | no disponible |

Advertencia: estos resultados proceden de un benchmark propietario del autor, generado sintéticamente con la misma metodología que los datos de entrenamiento. No constituyen una validación independiente ni garantizan el rendimiento en datos reales de producción.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 850 MB en FP16/INT8 según el autor; en FP32 se situaría en torno a 700-800 MB de pesos más overhead, estimación no confirmada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor entrenó en una RTX 3050 Laptop de 4 GB.
- Cabe en GPU de consumo: sí, en RTX 3050, RTX 3060, RTX 4060 y superiores; también en iGPUs con suficiente memoria compartida.
- CPU: ejecutable en procesadores de gama de entrada Intel i3/i5 o AMD Ryzen sin acelerador dedicado, según el autor.
- Opciones de despliegue: no se especifican en la model card; al ser un modelo BERT en safetensors, es compatible con Hugging Face Transformers, ONNX Runtime y potencialmente con servidores de inferencia tipo TGI o TorchServe. La conversión a GGUF para llama.cpp no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SovereignPII-v1 | 177,3M | no disponible | Clasificación de tokens PII (en, hi, hinglish, ta) | Apache 2.0 | Hugging Face |
| google/muril-base-cased | 236M (según autor) | 512 tokens | Encoder multilingüe indio (preentrenamiento) | Apache 2.0 | Hugging Face |
| GLiNER (familia) | variable (desde ~50M) | variable | Extracción zero-shot de entidades nombradas | Apache 2.0 en versiones base | Hugging Face |
| Presidio (Microsoft, basado en reglas + spaCy) | no aplica | no aplica | Detección de PII | MIT | GitHub |

La comparación con GLiNER y Presidio es orientativa: GLiNER es un extractor zero-shot de entidades y Presidio es un framework de detección de PII basado en reglas y modelos NER genéricos. No se dispone de comparaciones directas publicadas entre SovereignPII-v1 y estos sistemas sobre el mismo conjunto de evaluación.

## Limitaciones y advertencias

- El benchmark de evaluación es interno, sintético y generado con la misma metodología que los datos de entrenamiento; el rendimiento en datos reales puede diferir sustancialmente.
- Solo cubre tres lenguas (inglés, hindi y tamil) y sus variantes de escritura; no cubre otras lenguas indias ni español.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin validación comunitaria ni revisión independiente.
- La model card indica 236M parámetros para el checkpoint base, pero los pesos publicados suman 177,3M; conviene verificar la integridad del checkpoint antes de usarlo en producción.
- Riesgo de alucinación de spans: como clasificador, puede etiquetar como PII fragmentos que no lo son (falsos positivos) o dejar pasar entidades no vistas en las plantillas sintéticas.
- Sesgos potenciales derivados de la generación sintética por plantillas: la distribución de entidades y formatos puede no reflejar la diversidad real de nombres, direcciones o identificadores indios.
- Aunque la licencia declarada es Apache 2.0, el campo de licencia en Hugging Face aparece como "no disponible"; conviene confirmar los términos antes de uso comercial.
- No es un modelo generativo: no puede redactar, resumir ni responder preguntas; su uso está limitado a etiquetado y extracción.
- No se documentan límites de longitud de entrada ni el comportamiento con documentos largos; el checkpoint base MuRIL está limitado a 512 tokens, lo que obliga a fragmentar documentos extensos.

## Enlaces

- Hugging Face: https://huggingface.co/rushin07/sovereign-pii-indic-v1
- Checkpoint base MuRIL: https://huggingface.co/google/muril-base-cased
- Referencia de MuRIL (paper): https://arxiv.org/abs/2103.10730
- Documentación de seqeval: https://github.com/chakki-works/seqeval
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos del autor.
