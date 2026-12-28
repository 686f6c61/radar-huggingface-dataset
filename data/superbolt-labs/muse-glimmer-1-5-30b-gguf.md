# superbolt-labs/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la familia de cuantizaciones GGUF publicada por SuperBolt Labs sobre el checkpoint BF16 `meta-models/Muse-Glimmer-1.5-30B`. Es un transformer multimodal denso de unos 29,6B parámetros (27.854.794.240 parámetros, según los metadatos del Hub) que procesa imagen, vídeo y texto en un único pipeline `image-text-to-text`. La distribución incluye doce cuantizaciones de texto evaluadas frente al modelo original, de las que once superaron el umbral de liberación de 0,20 nats de divergencia KL media.

La relevancia de esta ficha no radica en el modelo base, sino en el método de cuantización: SuperBolt aplica `superbolt-dynamic`, `model-xray` (análisis de sensibilidad por capa en BF16) e `imatrix`, y publica mediciones verificadas de KLD, coincidencia top-1, perplejidad y velocidad por cada nivel. Además, el checkpoint incorpora un drafter especulativo DFlash-2 oficial cuantizado en NVFP4 y un proyector de visión mixto INT4/Q8, que suman 3,30 GiB a los pesos.

Con 1.048.576 tokens de contexto configurado y atención mayoritariamente de ventana deslizante de 2.048 tokens, la familia está orientada a despliegue local y on-premise sobre llama.cpp, con capacidad de razonamiento multimodal de contexto largo y decodificación especulativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (52 bloques de texto: 13 de atención completa y 39 de ventana deslizante) con percepción ViT-G/14 de 50 capas y drafter DFlash-2 de 5 capas |
| Parámetros totales | 27.854.794.240 (metadatos del Hub); aproximadamente 29,6B según la model card |
| Parámetros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | 1.048.576 tokens configurados; ventana deslizante de 2.048 tokens en 39 de los 52 bloques |
| Tipos de cuantización | GGUF: SB-Q8_0, SB-Q6_K_XL, SB-Q5_K_XL y otros niveles de la matriz publicada, más drafter NVFP4 y proyector de visión mixto INT4/Q8 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |

Otras especificaciones de arquitectura recogidas en la model card:

| Parámetro | Valor |
|---|---|
| Anchura oculta | 6.656 |
| Cabezas de atención | 32 cabezas de consulta, 2 cabezas KV, dimensión de cabeza 128 |
| Proyector de visión | GVIT-G/14, 50 capas, imágenes y vídeo |
| Drafter especulativo | DFlash-2, 5 capas, 15 propuestas |
| Tamaño del repositorio | 208,5 GB |
| Descargas | 38.699 |
| Likes | 2 |
| Creado / actualizado | 2026-12-19 / 2026-12-28 |

## Arquitectura y entrenamiento

El checkpoint base es un transformer denso multimodal de aproximadamente 29,6B parámetros con 52 bloques de texto. Trece de ellos utilizan atención completa y 39 emplean atención de ventana deslizante de 2.048 tokens, un patrón híbrido que reduce el coste del contexto largo hasta los 1.048.576 tokens declarados. La dimensión oculta es de 6.656 y la configuración de atención es GQA de 32 cabezas de consulta y 2 cabezas KV con dimensión de cabeza 128, lo que implica un ratio de compresión KV de 16:1. La torre de percepción es un ViT-G/14 de 50 capas para imagen y vídeo, y el sistema incluye un drafter especulativo DFlash-2 de 5 capas que genera 15 propuestas por paso.

La model card no documenta el proceso de entrenamiento del modelo base (composición del dataset, número de tokens, RLHF/DPO). Lo que sí documenta esta distribución es el procedimiento de cuantización: SuperBolt analiza la sensibilidad de cada capa en BF16 (`model-xray`), asigna precisión de forma dinámica (`superbolt-dynamic`) y corrige con pesos de importancia (`imatrix`). Cada nivel liberado publica KLD media en nats, coincidencia top-1, perplejidad media, KLD por cinco dominios y memoria disponible para KV cache con cuantización Q8_0.

## Capacidades

- Generación de texto conversacional en un pipeline `image-text-to-text`, incluyendo chat multi-turno con etiquetas think según el etiquetado del modelo.
- Razonamiento multimodal: entrada de imágenes y vídeo mediante la torre ViT-G/14.
- Decodificación especulativa nativa mediante el drafter DFlash-2 incluido en el checkpoint (5 capas, 15 propuestas), que acelera la generación en llama.cpp.
- Contexto largo efectivo en los bloques de atención completa, útil para tareas de recuperación y resumen sobre entradas extensas.
- Modo agéntico evaluado: la model card publica un gráfico de benchmarks agénticos comparando BF16 de referencia frente a SB-Q4_K_XL, con trayectorias y scripts de reproducción en el repositorio `superbolt-labs/evals`.
- Compatibilidad con endpoints (`endpoints_compatible`) y con el ecosistema llama.cpp.
- Idiomas soportados: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue multimodal on-premise: la cuantización Q6_K_XL ocupa 24,80 GiB de texto (28,10 GiB con el drafter y el proyector) y la Q5_K_XL 21,06 GiB, lo que permite servir imagen y texto en una única GPU de 32 GB o en dos de 24 GB sin salir de infraestructura propia.
- Atención al cliente con contexto largo: la ventana configurada de 1.048.576 tokens, combinada con atención deslizante, permite mantener historiales extensos y adjuntar documentación o capturas en la misma conversación sin recortes agresivos.
- Análisis de documentos con imagen: al combinar ViT-G/14 y texto en el mismo checkpoint, el modelo puede extraer información de capturas, diagramas o páginas escaneadas y responder preguntas sobre ellas en una sola llamada.
- Evaluación de cuantizaciones en investigación: la familia publica KLD media, coincidencia top-1 y perplejidad por nivel (por ejemplo, Q8_0 con 0,00056 nats y 99,42 % top-1; Q6_K_XL con 0,00114 nats y 99,15 % top-1), lo que convierte al repositorio en una referencia para estudiar compensaciones de precisión y tamaño.
- Agentes con bucle de herramientas: los benchmarks agénticos publicados y la compatibilidad con endpoints facilitan integrar el modelo como planificador en pipelines de varios pasos con llamadas a funciones.
- Servidores locales con llama.cpp: la decodificación especulativa DFlash-2 integrada reduce la latencia de decodificación frente a un modelo de 30B sin drafter, un caso habitual en estaciones de trabajo con una sola GPU consumer o profesional.
- Procesado de vídeo: la torre de percepción declara soporte de vídeo además de imagen, lo que habilita resumen y etiquetado de clips cortos en entornos sin acceso a APIs externas.

## Benchmarks y rendimiento

Los únicos datos numéricos publicados corresponden a la fidelidad de las cuantizaciones frente al BF16 de referencia, no a benchmarks académicos de capacidad:

| Cuantización | Texto (GiB) | Con companions (GiB) | KLD media (nats) | Coincidencia top-1 | Perplejidad media | Estado |
|---|---:|---:|---:|---:|---:|---|
| SB-Q8_0 | 28,75 | 32,06 | 0,00056 | 99,42 % | 3,619 | Disponible |
| SB-Q6_K_XL | 24,80 | 28,10 | 0,00114 | 99,15 % | 3,621 | Disponible |
| SB-Q5_K_XL | 21,06 | 24,37 | No disponible (fila truncada) | No disponible | No disponible | Disponible |

El umbral de liberación declarado es de 0,20 nats de KLD media, superado por once de las doce cuantizaciones evaluadas. La model card incluye además gráficos de KLD frente a tamaño de checkpoint, KLD por cinco dominios, coincidencia top-1 por dominio y tablas de prefill y decodificación medidas, pero los valores concretos de esos gráficos no aparecen como texto en la información proporcionada.

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Q8_0: 28,75 GiB de pesos de texto y 32,06 GiB con drafter y proyector. Con KV cache Q8_0, la model card indica 13,9 GB disponibles (2,11M tokens) en configuraciones de 24 GB / 32 GB y 48 GB.
- Q6_K_XL: 24,80 GiB de texto y 28,10 GiB con companions; el dato de KV disponible en 32 GB es de 1,9 GB (274K tokens).
- Q5_K_XL: 21,06 GiB de texto y 24,37 GiB con companions, lo que deja margen para KV cache en una GPU de 32 GB.
- Una única RTX 4090 de 24 GB no permite cargar Q5_K_XL con companions completos (24,37 GiB); en ese caso hay que recurrir a niveles más bajos de la matriz o a cuantización parcial en CPU mediante llama.cpp.
- Para Q6_K_XL y Q8_0 se recomienda una GPU de 32 GB (por ejemplo, clase A100 40 GB o profesional de 32/48 GB) o reparto entre dos GPUs de 24 GB.
- Despliegue: llama.cpp es el runtime de referencia; el repositorio declara compatibilidad con endpoints. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: la model card publica tablas medidas de prefill y decodificación, y dispone de drafter DFlash-2 para especulación, pero las cifras concretas no están disponibles como texto en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Percepción | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF (SuperBolt) | ~29,6B denso | 1.048.576 | Imagen y vídeo (ViT-G/14) | Apache 2.0 | KLD 0,00056 nats y 99,42 % top-1 en Q8_0; benchmarks agénticos publicados en gráfico |
| Muse-Glimmer-1.5-30B (BF16, meta-models) | ~29,6B denso | 1.048.576 | Imagen y vídeo (ViT-G/14) | No disponible | No disponible |
| Alternativas de 30B multimodales cuantizadas en GGUF | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada solo permite comparar la familia SuperBolt con su propio checkpoint BF16 de origen. No se dispone de datos de terceros comparables para completar la tabla.

## Limitaciones y advertencias

- El modelo base no documenta el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO, por lo que no se pueden evaluar sesgos heredados ni composición lingüística.
- No hay resultados de benchmarks académicos publicados en la información disponible; las únicas métricas son de fidelidad de cuantización y agénticas en formato de gráfico.
- Los idiomas soportados no están declarados como texto en la información disponible.
- La cuantización introduce degradación acumulativa: incluso en Q6_K_XL, la coincidencia top-1 baja del 99,42 % (Q8_0) al 99,15 %, y el repositorio no publica los valores de los niveles por debajo de Q5_K_XL en la información disponible.
- Riesgo de alucinación: inherente a un modelo de 30B sin datos de evaluación publicados; conviene validar salidas en tareas críticas.
- El repositorio ocupa 208,5 GB, lo que exige planificar almacenamiento y descarga selectiva de los archivos GGUF necesarios.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio es una derivación cuantizada de un checkpoint de `meta-models`; verificar los términos del modelo base antes de producción.
- La ficha de la model card está truncada en la información proporcionada (la fila de Q5_K_XL aparece incompleta), por lo que pueden faltar niveles de cuantización y métricas asociadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-GGUF
- Colección SuperBolt Muse Glimmer 1.5 30B: https://huggingface.co/collections/superbolt-labs/muse-glimmer-15-30b-6b26c85c95e8b631cc36c6eb
- Repositorio de evaluaciones (trayectorias, scripts de reproducción): https://github.com/superbolt-labs/evals
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (sin URL directa en la búsqueda web)
