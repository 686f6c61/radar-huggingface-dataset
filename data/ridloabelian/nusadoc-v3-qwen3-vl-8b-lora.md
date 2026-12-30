# ridloabelian/nusadoc-v3-qwen3-vl-8b-lora

## Resumen

NusaDoc v3.0 es un adaptador LoRA sobre Qwen/Qwen3-VL-8B-Instruct, desarrollado por ridloabelian como parte del ecosistema NusaStack. Resuelve un problema muy concreto: la extraccion estructurada y fiable de informacion a partir de documentos visuales indonesios, incluyendo documentos financieros y administrativos, formularios manuscritos, informes de laboratorio clinicos y graficos infograficos del organismo estadistico BPS. El adaptador se publica como modulo PEFT (pesos safetensors, 0,4 GB de repositorio) y se apoya en el modelo base multimodal de 8 mil millones de parametros.

La relevancia practica del modelo radica en que convierte un modelo generalista en un extractor fiable para 12 generos visuales concretos del contexto indonesio. Segun la evaluacion del autor sobre 432 documentos ineditos y tres condiciones visuales por documento, la precision exacta de extraccion pasa del 3,01 % del modelo base al 95,14 % con el adaptador, y la precision por campo sube del 70,91 % al 99,52 %. El entrenamiento se realizo en una A100-SXM4 de 40 GB en precision bf16 con LoRA de rango 32 y alpha 64.

Dado que se trata de un adaptador y no de un modelo completo, todas las capacidades derivadas del backbone Qwen3-VL-8B-Instruct (razonamiento visual, conversacion, contexto extendido) se conservan, mientras que la especializacion documental se obtiene en capa LoRA. Existe ademas una distribucion cuantizada independiente en GGUF Q4_K_M con proyector mmproj en f16 para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-VL-8B-Instruct; backbone multimodal Qwen3-VL (transformer de vision-lenguaje) |
| Parametros totales | 8 B del modelo base; tamano de adaptador no disponible (repo de 0,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | LoRA en safetensors (bf16 en entrenamiento); distribucion GGUF Q4_K_M con mmproj-f16 en el repo derivado |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT); GGUF en la variante ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3-VL-8B-Instruct, un modelo de vision-lenguaje que combina un encoder visual con un decodificador transformer de lenguaje de 8 mil millones de parametros. La especializacion se introduce mediante LoRA con rango r=32, alpha=64 y pesos en bf16, entrenados en una NVIDIA A100-SXM4-40GB (39,5 GB de VRAM). El regimen documentado en la model card contempla 2 epocas, 270 pasos de optimizador, batch efectivo de 16 y tasa de aprendizaje 1e-4, con val_loss final de 0,0007.

El corpus de entrenamiento cubre 12 generos visuales indonesios: 9 generos financieros y administrativos ya cubiertos en etapas previas, mas 3 generos nuevos (formulario_tulisan_tangan, hasil_lab_medis y grafik_infografis_bps). No se proporcionan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Extraccion estructurada de documentos a partir de imagenes (image-text-to-text).
- Reconocimiento de texto impreso y OCR sobre 12 generos visuales indonesios.
- Reconocimiento de escritura manual en formularios (formulario_tulisan_tangan).
- Lectura e interpretacion de informes de laboratorio clinicos (hasil_lab_medis).
- Interpretacion de graficos e infograficos del organismo estadistico BPS (grafik_infografis_bps).
- Extraccion de campos y line items con altas tasas de exactitud (99,52 % field accuracy segun la evaluacion del autor).
- Conversacion multi-turno y razonamiento visual multimodal heredados del modelo base.
- Soporte de tool calling y function calling: no documentado especificamente en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Capacidades multilingues limitadas a indonesio e ingles.

## Casos de uso

- Automatizacion de procesamiento de facturas y documentos financieros: el adaptador especializado en los 9 generos financieros/administrativos extrae campos y line items con precision del 99,31 % en line items, adecuado para pipelines de contabilidad y conciliacion de recibos.
- Digitalizacion de formularios manuscritos: el genero formulario_tulisan_tangan permite procesar inscripciones, encuestas y formularios cumplimentados a mano y volcar los datos a bases estructuradas.
- Extraccion de resultados de laboratorio clinico: el genero hasil_lab_medis permite leer informes medicos y estructurar analiticas, util para integracion con HIS/EMR.
- Interpretacion de graficos e infograficos estadisticos: el genero grafik_infografis_bps permite extraer series temporales y valores de los infograficos que publica BPS, util para analisis economico automatizado.
- Despliegue local en hardware modesto: la variante GGUF Q4_K_M con mmproj f16 permite ejecutar la extraccion en equipos sin GPU de datacenter, muy relevante para entornos con requisitos de soberania de datos.
- Fine-tuning adicional: al ser LoRA, el adaptador cabe sobre el modelo base y puede servir de arranque para nuevos generos documentales sin reentrenar desde cero.
- Evaluacion y auditoria reproductible: el repositorio incluye el banco limpio de 12 generos (nusadoc-v3-bench) con test_sha256 publica, lo que permite reproducir las metricas antes de adoptarlo en produccion.

## Benchmarks y rendimiento

Evaluacion inedita sobre n=432 documentos x 12 generos x 3 condiciones visuales, segun la model card:

| Cobertura | Muestras | Base exact | NusaDoc v3.0 exact | Base field acc | NusaDoc key field acc | Base line items | NusaDoc line items |
|---|---:|---:|---:|---:|---:|---:|---:|
| Overall (12 generos) | 432 | 3,01 % | 95,14 % (+92,13 pp) | 70,91 % | 99,52 % | 92,82 % | 99,31 % |
| Shared (9 generos) | 324 | 2,78 % | 94,44 % | 69,85 % | 99,44 % | 96,60 % | 99,07 % |
| New (3 generos) | 108 | 3,70 % | 97,22 % (+93,52 pp) | 74,11 % | 99,73 % | 81,48 % | 100,00 % |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones con otros adaptadores o modelos de document AI.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo en A100-SXM4-40GB con bf16.
- GPU recomendadas: NVIDIA A100 (40 GB) segun la model card; compatibles con H100 y GPUs de 24-48 GB segun la cuantizacion elegida (no documentado).
- Cabe en GPU de consumo: no documentado; depende de la variante GGUF Q4_K_M, cuyo requisito exacto no figura en la informacion proporcionada.
- Opciones de despliegue: libreria PEFT sobre el modelo base Qwen3-VL-8B-Instruct; el repo derivado ofrece GGUF Q4_K_M + mmproj-f16 (compatible con llama.cpp y servidores GGUF); vLLM, TGI u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documental | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ridloabelian/nusadoc-v3-qwen3-vl-8b-lora (ficha actual) | 8 B base + LoRA r=32 | no disponible | Exact 95,14 % en 12 generos indonesios (n=432) | Apache-2.0 | Hugging Face y GGUF derivado |
| Qwen/Qwen3-VL-8B-Instruct (modelo base) | 8 B | no disponible | Base exact 3,01 % segun la propia evaluacion | Apache-2.0 | Hugging Face |
| Otros adaptadores LoRA de document AI indonesio | no disponible | no disponible | no disponible | no disponible | no dispon |
| Modelos generalistas de OCR/vision-lenguaje | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables con datos publicados en el mismo banco de evaluacion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; la especializacion en 12 generos indonesios puede reducir el rendimiento fuera de ese dominio.
- Riesgo de alucinacion: no se cuantifica en la model card; aunque la field accuracy alcanza el 99,52 %, existe un residual de errores en campos y line items.
- Limitaciones de contexto o idioma: el modelo solo declara indonesio e ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0 en el adaptador, lo que permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct impone sus propios terminos que deben verificarse.
- Advertencia para produccion: las metricas son autoinformadas por el autor sobre su propio banco (test_sha256 publica) y no se han replicado de forma independiente; la distribucion se limita a LoRA + GGUF Q4_K_M, sin otras cuantizaciones publicadas.
- Caveat de despliegue: al requerir el modelo base Qwen3-VL-8B-Instruct junto al adaptador, el consumo total de recursos supera el del repositorio LoRA (0,4 GB) mas el peso del backbone.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante GGUF: https://huggingface.co/ridloabelian/nusadoc-v3-qwen3-vl-8b-gguf
- Banco de evaluacion: https://huggingface.co/datasets/ridloabelian/nusadoc-v3-bench
- Playground: https://huggingface.co/spaces/ridloabelian/nusadoc-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusadoc
- Ecosistema NusaStack: https://github.com/ridloabelian/nusastack
- Informe tecnico: https://arxiv.org/abs/2612.31735
- Citacion: https://doi.org/10.48550/arXiv.2612.31735
- Perfil Google Scholar del autor: https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- Perfil ORCID del autor: https://orcid.org/0009-0004-6302-5608
