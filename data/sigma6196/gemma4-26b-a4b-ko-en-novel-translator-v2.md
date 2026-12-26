# sigma6196/gemma4-26b-a4b-ko-en-novel-translator-v2

## Resumen
El modelo `sigma6196/gemma4-26b-a4b-ko-en-novel-translator-v2` es un traductor especializado de coreano a ingles para novelas web, desarrollado por el usuario sigma6196 sobre el modelo base `llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic`. Se trata de un ajuste fino mediante LoRA y fusión WiSE-FT de un modelo Gemma 4 MoE de 26B de parametros totales y aproximadamente 4B activos, con 128 expertos enrutados, orientado a la traduccion literaria de novelas web sin censura, incluyendo contenido para adultos (R-19).

El modelo resuelve un problema concreto: la traduccion de novelas web coreanas manteniendo una correspondencia sin perdidas entre el texto fuente y la salida, gracias a un formato de bloques indexados (`[0] ... [N-1]`) que permite reconstruir ficheros EPUB/XHTML completos sin alterar la estructura del documento. Es relevante por su enfoque en un dominio especializado (traduccion literaria de ficcion coreana a ingles), su soporte de contenido sin filtrar y su distribucion tanto en safetensors BF16 como en GGUF cuantizados (Q8_0 y Q6_K) listos para inferencia local.

Los pesos publicados corresponden a una fusion WiSE-FT con factor 0.50 (`W = W_base + 0.50 × ΔW_stage1`), seleccionada frente a otras variantes (Stage 1 completo, Stage 1b, Stage 2, factores 0.375x/0.625x/0.750x y span-CPO) mediante evaluaciones ciegas con jueces LLM de dos familias y una revision cualitativa de 12 capitulos con 84 valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 MoE (128 expertos enrutados) |
| Parametros totales | 26B (indicado en el nombre del modelo) |
| Parametros activos | ~4B (indicado en la model card) |
| Longitud de contexto | 16384 tokens (max_seq_length usado en entrenamiento) |
| Tipos de cuantizacion | BF16 (safetensors), Q8_0, Q6_K (GGUF). Q4_K_M no se distribuye por corrupcion de delimitadores |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (11 shards, 48.07 GiB) y GGUF (llama.cpp b13721) |

## Arquitectura y entrenamiento
El modelo se basa en Gemma 4 en configuracion Mixture-of-Experts de 26B parametros totales y unos 4B activos, con 128 expertos enrutados en las capas MoE. Sobre esa base se aplico un ajuste fino con LoRA (`r=16, lora_alpha=32`) que cubre atencion, MLP y los 128 expertos enrutados (`experts.gate_up_proj` y `experts.down_proj`), entrenado en BF16 con `max_seq_length=16384`, `items_per_step=8`, aprendizaje coseno con `peak_lr=3e-5` y entropia cruzada por bloques sobre tokens de respuesta. El presupuesto de entrenamiento alcanzo 1.851 pasos, 14.979 capitulos y 117.846.977 tokens procesados, partiendo de un dataset de 40.000 pares capitulo-capítulo filtrados (10.790 novelas, 1.382 capitulos R-19) generados con DeepSeek.

La seleccion final no se baso solo en NLL, sino en fusiones en espacio de pesos WiSE-FT: se aplico un factor 0.50 sobre la delta de entrenamiento (`W = W_base + 0.50 × ΔW_stage1`) antepone preservar el formato estricto de bloques indexados y la logica de genero y sujeto del coreano, sin las regresiones observadas en Stage 2, Stage 1b y span-CPO. El pipeline incluye un script `reconstruct_xhtml.py` para extraer y reconstruir XHTML de forma lossless y una plantilla de prompt exacta usada en entrenamiento y evaluacion.

## Capacidades
- Traduccion de coreano a ingles de novelas web en formato de bloques indexados `[0] ... [N-1]` con delimitadores preservados.
- Reconstruccion sin perdidas de EPUB/XHTML completos mediante el script `reconstruct_xhtml.py`.
- Manejo de contenido para adultos (R-19) sin rechazos, segun la model card (0/24 refusals y 95.8% de explicitud en la evaluacion del modelo base).
- Preservacion de etiquetas HTML en linea como `<br/>` dentro de bloques de texto.
- Reglas de estilo literario, narracion en pasado y reglas especificas de ficcion sin censura.
- Soporte de generacion conversacional y despliegue compatible con endpoints.
- Idiomas: unicamente coreano e ingles.
- Capacidades de razonamiento general y codigo heredadas del modelo base, aunque no evaluadas en la model card.

## Casos de uso
- Traduccion profesional de novelas web coreanas a ingles para plataformas editoriales: el modelo produce capitulos completos con delimitadores indexados que se reconstruyen sin perdidas en XHTML, lo que permite publicar directamente manteniendo mayusculas, cursivas y saltos de linea originales.
- Pipeline editorial automatizado de EPUB: combinando la salida del modelo con `reconstruct_xhtml.py`, un editor puede traducir capitulos enteros y regenerar el EPUB sin tocar codigo ni perder estructura.
- Traduccion de ficcion con contenido adulto: las reglas de entrenamiento preservan el contenido R-19 sin recortes ni rechazos, adecuado para editoriales especializadas en novelas web para adultos.
- Localizacion rapida de catalogos de ficcion coreana: la ventana de 16384 tokens permite procesar capitulos completos o capitulos largos sin truncado, reduciendo la fragmentacion editorial.
- Despliegue local con llama.cpp en GPU de consumo: las versiones GGUF Q8_0 (25.02 GiB) y Q6_K (21.08 GiB) permiten ejecucion en tarjetas de gama alta como RTX 4090 o A6000, con 12/12 bloques exactos en las pruebas publicadas.
- Servicios de traduccion bajo demanda: el repositorio es compatible con endpoints y puede servirse con vLLM a partir de los safetensors BF16, permitiendo integracion en APIs REST.
- Herramientas de asistencia al traductor: la plantilla de prompt y el formato indexado permiten integrar el modelo en editores que muestren fuente y traduccion alineadas por bloques `[i]`.

## Benchmarks y rendimiento
En la model card se reportan metricas del proceso de entrenamiento y de la evaluacion cualitativa, aunque no hay benchmarks estandar (MMLU, HumanEval, GSM8K). Datos relevantes:

| Metrica | Valor |
|---|---|
| Val NLL final (Stage 1, 60 capitulos) | 0.32322 (mejor, paso 1800) |
| Val NLL inicial | 1.39938 |
| Evaluacion GGUF Q8_0 | 12/12 bloques exactos, 142.9 tok/s |
| Evaluacion GGUF Q6_K | 12/12 bloques exactos, 191.0 tok/s |
| Evaluation GGUF Q4_K_M (no distribuido) | 0/12 bloques exactos |
| Evaluacion GGUF Q4_K_M_q8head | 0/12 bloques exactos |
| Tasa de rechazo del base en R-19 | 0/24 rechazos, 95.8% explicitud |

No se han publicado resultados completos de benchmarks en la informacion disponible para las versiones publicadas (los resultados de comparativa con span-CPO aparecen truncados en la model card). No inventar cifras adicionales.

## Requisitos de hardware
- VRAM estimada para inferencia: BF16 completo requiere 48.07 GiB (pesos) mas activaciones; Q8_0 ocupa 25.02 GiB; Q6_K ocupa 21.08 GiB.
- GPUs recomendadas: H200 (usada en entrenamiento, con ~65.51 GiB de pico), A100 80 GB, H100 80 GB para BF16; A6000 48 GB o RTX 6000 Ada para Q8_0/Q6_K.
- En GPU de consumo: Q6_K y Q8_0 pueden caber en RTX 4090 24 GB con margen ajustado (Q6_K 21.08 GiB puede requerir configuracion cuidada de offload); Q4 no se recomienda por la perdida total de formato.
- Opciones de despliegue: Transformers y vLLM con los safetensors BF16; llama.cpp con los GGUF (exportados con llama.cpp b13721, commit 9835ebd03ce75497e8c6ab04397d1ef4a5c47ebe); tambien Ollama u otros frontales compatibles con GGUF.
- Latencia y throughput: 142.9 tok/s con Q8_0 y 191.0 tok/s con Q6_K en el entorno de evaluacion del autor (no se especifica GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en traduccion |
|---|---|---|---|---|
| sigma6196/gemma4-26b-a4b-ko-en-novel-translator-v2 | 26B totales, ~4B activos | 16384 | other | 12/12 bloques exactos en Q8_0/Q6_K; NLL 0.32322 |
| llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic (base) | 26B totales, ~4B activos | no disponible | no disponible en la informacion | Base sin ajuste especifico; KL 0.1237 en el shootout |
| Gemma 4 26B-A4B it (base general, no incluido en la info) | 26B totales, ~4B activos | no disponible | no disponible | No disponible |
| Otros traductores ko-en publicados en HF | no disponible | no disponible | no disponible | No disponible |

No hay comparativas directas con otros traductores especializados en la informacion proporcionada. Los jueces automaticos usados en seleccion fueron `google/gemma-4-31B-it` y `Qwen/Qwen3.5-27B`, pero son referencia de evaluacion, no alternativas comparables como traductores ko-en.

## Limitaciones y advertencias
- Sesgos y calidad: la model card no documenta sesgos sistematicos, pero el modelo hereda sesgos del modelo base y del dataset DeepSeek usado para entrenamiento.
- Riesgo de alucinacion: en modelos de traduccion de ficcion existe riesgo de omisiones, duplicaciones o cambios de genero; el autor documenta regresiones de genero y lineas duplicadas en variantes descartadas (Stage 1b), lo que indica sensibilidad a ese tipo de fallo.
- Contexto e idioma: solo coreano→ingles, con ventana maxima de 16384 tokens; capitulos en coreano que exceden esa longitud fueron descartados durante el entrenamiento (171 saltados por `>16K`).
- Restricciones de licencia: licencia "other"; no se detalla en la informacion disponible si el uso comercial esta permitido y bajo que condiciones, por lo que debe consultarse el fichero de licencia antes de produccion. El tag `not-for-all-audiences` implica contenido para adultos.
- Produccion: no usar cuantizacion Q4_K_M ni Q4_K_M_q8head, que destruyen los delimitadores de bloque (0/12 bloques exactos). El Q6_K produce prosa ligeramente mas blanda que Q8_0.
- El directorio `adapter/` contiene un LoRA distinto (r=16, alpha=32) que debe escalarse a 0.50x (`lora_alpha=16`) para reproducir los pesos publicados; no confundir con los pesos fusionados.
- El modelo base es una variante "ultra-uncensored-heretic", por lo que puede generar contenido sensible o para adultos sin filtro; no apto para audiencias generales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sigma6196/gemma4-26b-a4b-ko-en-novel-translator-v2
- Modelo base: https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic
- Repositorio llama.cpp (version b13721, commit 9835ebd03ce75497e8c6ab04397d1ef4a5c47ebe): no disponible en la informacion proporcionada como URL explicita, buscar en https://github.com/ggml-org/llama.cpp
- Jueces LLM usados en evaluacion: `google/gemma-4-31B-it` y `Qwen/Qwen3.5-27B` (no se proporcionan URLs directas en la informacion)
