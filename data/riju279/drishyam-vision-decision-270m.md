# riju279/drishyam-vision-decision-270m

## Resumen

drishyam-vision-decision-270m es un modelo de decisión documental de pequeño tamaño desarrollado por el usuario de Hugging Face riju279. A diferencia de un modelo generativo convencional, no produce texto: recibe una imagen de página de documento junto con una pregunta tipada (sí/no binaria, elección múltiple de 2 a 5 opciones o puntuación ordinal de 5 niveles) y devuelve una decisión calibrada. Está afinado a partir de google/t5gemma-2-270m, con una torre de visión SigLIP congelada y una cabeza de fila tipada sobre el encoder de t5gemma.

El modelo se centra en la verificación de campos en recibos escaneados (total, fecha, empresa) y en la detección de afirmaciones falsas. Su relevancia radica en el protocolo de evaluación publicado: sobre el benchmark público SROIE de verificación de recibos (2.166 filas, 50/50 verdadero/falso) alcanza un 95,89 % de exactitud global, un AUC de 0,9878 y un ECE de 0,0203, partiendo de un 51,2 % en la versión v2. La ficha documenta la cronología completa de iteraciones, incluidas las fallidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de visión SigLIP congelada + proyector de embeddings de página + cabeza de fila tipada sobre encoder t5gemma (`forward_row`) |
| Parametros totales | 270M (modelo base google/t5gemma-2-270m); desglose exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el modelo usa 256 slots de embedding de página más los tokens de pregunta y opciones |
| Tipos de cuantizacion | No disponible (evaluación en fp32; pesos en `best.pt`) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (licencia `gemma`, no Apache) |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

La arquitectura consta de tres componentes. Primero, una torre de visión de estilo SigLIP congelada que codifica cada página en 256 tokens de embedding de página, almacenados en caché y nunca re-codificados durante el entrenamiento. Segundo, un proyector que mapea esos embeddings al espacio del encoder de t5gemma. Tercero, una cabeza de fila tipada: cada pregunta se procesa como una fila de encoder con `inputs_embeds = [page_embs(256) ; tokens de pregunta y opciones]`, y las ranuras de respuesta se leen de la salida del encoder. Existen tres cabezas tipadas: `noul` (binaria), `choice` (2 a 5 opciones) y `score` (ordinal, 5 niveles). La calibración usa temperaturas ajustadas por NLL sobre validación sintética interna: noul T=5.0, choice T=3.62 y score T=1.215.

El entrenamiento parte de v4-best (reentrenamiento con pares balanceados 50/50, tras descartar 17.776 filas Yes sobrantes) y se adapta durante 2 épocas con lr 1e-5 sobre 3.150 filas de verificación construidas a partir de 625 recibos escaneados reales de SROIE trainval, con protocolo emparejado a la evaluación (misma plantilla de pregunta, 50/50 exacto, falsos extraídos de otros recibos, cero solapamiento con el conjunto de test). El entrenamiento completo llevó aproximadamente 6 minutos en una RTX 3060. La cronología documenta tres iteraciones: v2 (51,2 % en SROIE, con defecto de prior Yes medido), v3 (experimento de contrafactuales minoritarios descartado por la banda DEAD pre-registrada) y v4 (balance de respuestas que provocó colapso a always-No en SROIE, con AUC sin cambios en 0,517).

## Capacidades

- Decisión documental tipada: respuesta binaria sí/no, elección múltiple de 2 a 5 opciones y puntuación ordinal de 5 niveles sobre imágenes de página.
- Verificación de campos en recibos: total, fecha y empresa, con detección de afirmaciones verdaderas y falsas.
- Calibración de probabilidades mediante temperature scaling por primitiva (noul, choice, score).
- Procesamiento de páginas escaneadas reales mediante torre de visión SigLIP congelada.
- No genera texto libre: devuelve decisiones, no transcripciones.
- No dispone de tool calling, soporte de agentes ni capacidades multilingües documentadas.

## Casos de uso

- Verificación automática de campos en recibos: el modelo recibe la imagen del recibo y una afirmación sobre el total, la fecha o la empresa, y devuelve una decisión calibrada con AUC por campo de 0,984 (total), 0,966 (fecha) y 0,9998 (empresa) en el benchmark SROIE.
- Detección de fraude en justificantes de gastos: con una tasa de rechazo de afirmaciones falsas del 95,2 % y una aceptación de verdaderas del 96,1 %, puede integrarse en pipelines de auditoría para marcar recibos sospechosos antes de revisión humana.
- Validación de formularios escaneados con preguntas de opción múltiple: la cabeza `choice` permite clasificar documentos en 2 a 5 categorías predefinidas sin necesidad de un modelo generativo.
- Puntuación ordinal de calidad documental: la cabeza `score` de 5 niveles sirve para evaluar legibilidad o completitud de documentos en procesos de digitalización.
- Filtrado previo en pipelines de extracción de información: al ser un modelo de 270M con inferencia rápida, puede actuar como primera etapa que descarta documentos o afirmaciones no verificables antes de invocar modelos mayores.
- Control de calidad en digitalización de archivos: verificar que los metadatos extraídos por un sistema OCR coinciden con el contenido visual de la página, usando las decisiones calibradas para priorizar revisiones.

## Benchmarks y rendimiento

Resultados en el benchmark público SROIE de verificación de recibos v1 (361 recibos de test oficiales de SROIE Task-3, campos total/date/company, 50/50 verdadero/falso, 2.166 filas, semilla 2026, fp32):

| Metrica | v2 (2026-11-26) | v4 (2026-11-27) | v5-A (2026-11-27) |
|---|---|---|---|
| Exactitud global | 51,2 | 49,9 | 95,89 |
| AUC (P-Yes) | 0,516 | 0,517 | 0,9878 |
| ECE (15 bins) | 0,252 | 0,316 | 0,0203 |
| Aceptación TRUE total / date / company | 53,2 / 98,3 / 95,6 | 0,28 (todas) | 96,1 / 94,2 / 99,5 |
| Rechazo FALSE global | 20,1 | 99,7 (ciego) | 95,2 |
| AUC por campo (total / date / company) | ~moneda | 0,48 / 0,50 / 0,61 | 0,984 / 0,966 / 0,9998 |

Tabla de puertas internas (v5-A, `gate2_row_table_v5a.json`):

| Puerta | Valor | Umbral | Veredicto |
|---|---|---|---|
| Ablation flip | 0,373 | > 0,30 | PASS |
| Delta multiq (4dp) | 0,0 | == 0,0 | PASS |
| ECE (post-TS, 15 bins) | 0,1106 | < 0,08 | FAIL (caveat) |
| AUC familia no vista | 0,379 | > 0,75 | FAIL (v4: 0,394) |
| Jitter flip | 0,0116 | < 0,05 | PASS |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 3,2 GB y la evaluación se realizó en fp32. El entrenamiento de adaptación (2 épocas, 3.150 filas) se completó en unos 6 minutos en una RTX 3060.
- GPU recomendadas: RTX 3060 o superior para entrenamiento de adaptación; para inferencia, cualquier GPU consumer con suficiente VRAM para el modelo en fp32 más la torre SigLIP congelada.
- Cabe en GPU consumer: sí, según la evidencia del entrenamiento en RTX 3060.
- Opciones de despliegue: no disponibles; los pesos se distribuyen en PyTorch (`best.pt`) y la evaluación se realizó en fp32. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drishyam-vision-decision-270m | 270M | No disponible | Decisión documental calibrada | Gemma Terms of Use | Hugging Face (riju279/drishyam-vision-decision-270m) |
| google/t5gemma-2-270m | 270M | No disponible | Modelo base encoder-decoder | Gemma Terms of Use | Hugging Face (google) |
| Alternativas de verificación documental | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de resultados comparativos frente a otros modelos de decisión documental de tamaño similar.

## Limitaciones y advertencias

- La puerta interna de calibración ECE falla (0,1106 frente a umbral < 0,08). El reajuste de temperatura posterior (2026-11-28) corrige choice (0,115 → 0,074 con T=3.25) y score (0,050 → 0,004 con T=1.25), pero la primitiva noul permanece en ≥ 0,17 en su temperatura óptima de ECE (0,193 en bruto); el residuo se publica como problema abierto estructural.
- La puerta de AUC en familia no vista falla (0,379 frente a umbral > 0,75), lo que indica generalización limitada a dominios documentales distintos de los recibos SROIE.
- El modelo v4 sufrió colapso a always-No en SROIE (aceptación de verdaderas del 0,28 %); el balance de respuestas por sí solo no crea señal de afirmación, la adaptación de dominio fue necesaria.
- El experimento v3 mostró que añadir contrafactuales minoritarios enseña el prior, no la lectura del documento.
- Licencia Gemma Terms of Use, no Apache: existen restricciones de uso comercial sujetas a los términos de Google.
- No genera texto: no es adecuado para transcripción ni extracción generativa, solo para decisiones tipadas.
- El protocolo de evaluación SROIE es autodefinido por el autor sobre oro público, no un estándar de terceros.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de recibos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/riju279/drishyam-vision-decision-270m
- Modelo base: https://huggingface.co/google/t5gemma-2-270m
- Repositorio fuente citado en la model card: `drishyam-1` (no se proporciona URL directa)
- Artefactos de evaluación citados: `gate2_row_table_v5a.json`, `sroie_table_v5a.json`, `artifacts/ts_polish_v5a.json`, `docs/BENCHMARK_LEDGER.md` (en el repositorio fuente, sin URL directa)
