# Zubr-AI/zubr-text-classification-3b

## Resumen

zubr-text-classification-3b es un modelo de clasificación y decisión desarrollado por Zubr-AI, adaptado a partir de Ministral-3-3B-Base-2512 de Mistral AI. Se distribuye en formato GGUF y está construido en torno a una tecnología propia denominada Vocabulary-Constrained Token Generation (VCTG), que restringe la generación a un diccionario cerrado de tokens permitidos (etiquetas de clase, dígitos de puntuación), de modo que el modelo no "escribe" respuestas libres sino que "elige" entre un conjunto acotado y siempre válido.

La propuesta es relevante para flujos de clasificación deterministas y parseables: al no poder generar tokens fuera de la lista permitida, elimina por diseño la alucinación de etiquetas no válidas. El repositorio incluye tres conjuntos de etiquetas predefinidos (`choice` con A–Z, `score` con 0–9 y `noul` con A/B), lo que cubre clasificación multiclase, puntuaciones numéricas y decisiones binarias.

El modelo declara 3.831.659.520 parámetros según los safetensors del repositorio y un tamaño de repo de 2,5 GB. La model card menciona además que conserva capacidades generativas heredadas de su base, aunque la información sobre arquitectura interna, contexto y entrenamiento es escasa y, en algunos puntos, contradictoria (ver sección de limitaciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer adaptado de Ministral-3-3B-Base-2512; la model card menciona "MoE, ~4B parámetros activos" pero no detalla la configuración de expertos |
| Parametros totales | 3.831.659.520 |
| Parametros activos | ~4B según la model card (dato no verificado ni detallado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; la model card cita Q3_K_M con cuantización imatrix |
| Idiomas soportados | 48 idiomas declarados en la model card: ru, be, en, es, fr, de, nl, ja, it, pl, da, ro, el, uk, br, ar, fa, tr, bn, id, hi, ne, pa, ta, te, zh, pt, ga, uz, tg, tk, lt, sr, bg, sv, fi, ca, gl, is, mr, kn, kk, bs, he, ur, cy, rm, mn |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (model.gguf); el repositorio incluye además Modelfile, decision.json, calibration.json y ollaya_config.json |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-3B-Base-2512 y añade una cabeza de decisión entrenada con 3.050 muestras mediante un procedimiento que la model card denomina "Trainaya PyTorch Decision Head", con regularización KL + RPS + L2-SP. La innovación central es VCTG: la generación se restringe a un vocabulario cerrado de respuestas, con segmentación del texto de entrada en unidades a nivel de frase y generación párrafo a párrafo, donde cada segmento mantiene su propio contexto compacto. Esto está pensado para análisis y resumen de documentos largos de forma estable.

La información sobre composición del dataset de entrenamiento, número de tokens, uso de RLHF/DPO y detalles de la arquitectura interna (número de capas, atención, configuración MoE) no está disponible en la documentación proporcionada. La model card incluye afirmaciones inconsistentes con los metadatos del repositorio (menciona "Gemma 4 26B A4B" y un archivo de ~13,33 GB, mientras que el modelo base declarado es Ministral-3-3B y el repo ocupa 2,5 GB), por lo que esos detalles deben tratarse con cautela.

## Capacidades

- Clasificación mediante etiquetas restringidas: conjuntos `choice` (A–Z, hasta 26 clases), `score` (0–9) y `noul` (A/B binario).
- Generación determinista y parseable: la salida solo puede contener tokens del diccionario permitido, lo que evita etiquetas fuera de lista.
- Segmentación a nivel de frase y generación párrafo a párrafo para textos largos.
- Contexto por párrafo: cada segmento mantiene su propio "pensamiento" contextual compacto, orientado a resúmenes fieles de documentos extensos.
- Modo de chat convencional: la model card indica que conserva capacidades generativas de su base y puede usarse como modelo instruct.
- Multilingüe: 48 idiomas declarados.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue vía Ollama mediante el Modelfile incluido.
- Tool calling, agentes y visión: no disponible en la información proporcionada.

## Casos de uso

- Clasificación de sentimiento en atención al cliente: con el conjunto `choice` se pueden mapear categorías de sentimiento o intención a letras A–Z, obteniendo salidas siempre válidas y fáciles de parsear en un pipeline.
- Moderación de contenido binaria: el conjunto `noul` (A/B) permite decidir seguro/no seguro o relevante/irrelevante con una salida determinista que no puede salirse de las dos etiquetas.
- Puntuación de relevancia en motores de búsqueda o RAG: el conjunto `score` (0–9) asigna una nota numérica a cada documento recuperado, con temperatura calibrada por tamaño de conjunto de etiquetas.
- Enrutamiento de tickets o correos: clasificación multiclase de hasta 26 categorías usando `choice`, adecuada para triaje automático en sistemas de soporte.
- Análisis y resumen de documentos largos: la segmentación por frases y el contexto por párrafo permiten describir textos extensos segmento a segmento de forma estable.
- Etiquetado de datasets a escala: al ser determinista y parseable, encaja en procesos de anotación automática donde se exige consistencia de formato.
- Despliegue local en Ollama: el Modelfile incluido permite levantar el modelo en entornos con CPU AVX2 o GPU, útil para prototipos y pruebas offline.

## Benchmarks y rendimiento

Datos de calibración publicados en la model card (`calibration.json`):

| Metrica | Baseline | Out-of-fold | Tras cuantizacion |
|---|---|---|---|
| Exactitud total | 77,28 % | 78,36 % | 78,36 % |
| choice (A–Z) | 76,83 % | 77,44 % | 77,44 % |
| score (0–9) | 58,52 % | 59,26 % | 59,26 % |
| noul (A/B) | 84,26 % | 86,04 % | 86,04 % |

La model card afirma que la cuantización a Q3_K_M no degrada la exactitud respecto a los resultados out-of-fold. La temperatura de muestreo está calibrada por tamaño de conjunto de etiquetas (desde 4,891 para 11+ opciones hasta 10,3 para puntuaciones). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM/VRAM: ~16 GB para el modelo más margen para contexto, según la model card.
- CPU con AVX2 o GPU NVIDIA/AMD; se recomienda GPU, aunque la model card señala que la inferencia en CPU es realista por el reducido número de parámetros activos.
- Espacio en disco: la model card indica ~2,31 GB libres necesarios, en línea con el tamaño de repo de 2,5 GB (aunque cita un archivo de ~13,33 GB, dato inconsistente).
- Despliegue: Ollama mediante el Modelfile incluido; runtime descrito como "llama engine" con layout `llm-logits-v1` en `ollaya_config.json`.
- vLLM, TGI, llama.cpp directo: no disponible en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| zubr-text-classification-3b | 3,83B | no disponible | Clasificación con VCTG sobre Ministral-3-3B | Apache 2.0 |
| Ministral-3-3B-Base-2512 | ~3B | no disponible | Modelo base generativo | no disponible |
| Clasificadores BERT/RoBERTa (p. ej. familia base) | 0,1–0,4B | 512 tokens típicamente | Clasificación supervisada clásica | variable |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, enfoque y licencia.

## Limitaciones y advertencias

- Inconsistencias documentales graves: la model card menciona "Gemma 4 26B A4B", un archivo de ~13,33 GB y una base "gemma-4-26B-A4B-it", mientras que los metadatos declaran Ministral-3-3B como base y un repo de 2,5 GB. Verificar antes de usar en producción.
- La exactitud en el conjunto `score` es baja (59,26 %), muy inferior a `choice` (77,44 %) y `noul` (86,04 %); no es fiable para puntuaciones finas.
- La clasificación está limitada a los diccionarios predefinidos; no admite etiquetas libres ni categorías fuera de `choice`, `score` o `noul` sin reconfiguración.
- Riesgo de alucinación reducido en modo decisión por el vocabulario restringido, pero el modo chat convencional conserva los riesgos habituales de un modelo generativo.
- Longitud de contexto no documentada; el rendimiento en documentos muy largos no está cuantificado.
- Sesgos: no se documentan evaluaciones de sesgo; al heredar datos multilingües de su base, pueden persistir sesgos de idioma y dominio.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Ministral-3-3B-Base-2512.
- Solo 244 descargas y 1 like en el momento de la ficha: ecosistema muy pequeño, poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Zubr-AI/zubr-text-classification-3b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
