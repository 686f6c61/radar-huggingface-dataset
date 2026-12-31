# superbolt-labs/gemma-4-E4B-it-GGUF

## Resumen

Gemma 4 E4B-IT es un modelo multimodal de Google disenado para despliegue en el borde (edge), con arquitectura Transformer y Per-Layer Embeddings, que constituye la base del trabajo de cuantizacion aqui presentado. El repositorio analizado, `superbolt-labs/gemma-4-E4B-it-GGUF`, ofrece cuantizaciones GGUF dinamicas orientadas a llama.cpp, calibradas con una matriz de importancia de cinco dominios y verificadas mediante divergencia KL en precision FP64 frente a la referencia BF16.

El paquete incluye una escalera completa de cuantizaciones (desde Q8_0 hasta IQ3_XXS) con metricas de fidelidad publicadas por el autor, un proyector multimodal en BF16 y ficheros de verificacion. Los metadatos del Hub indican 7.518.069.290 parametros de pesos completos y un tamano de repositorio de 41,0 GB, lo que refleja el conjunto de variantes GGUF mas el proyector y los artefactos de verificacion.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de aproximadamente 7,5 mil millones de parametros con ventanas de contexto nativas de 128K en GPU de consumo, usando cuantizaciones de 4,8 a 8,0 GiB y cache KV en Q8_0 con un coste de 14,88 KiB por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal para edge con Per-Layer Embeddings; 42 capas en total (7 capas de atencion global completa y 35 capas con atencion de ventana deslizante, w=512) |
| Parametros totales | 7.518.069.290 (segun metadatos del Hub) |
| Parametros activos | No aplica: no se describe como MoE en la informacion disponible |
| Longitud de contexto | 128K tokens nativos por peticion; el autor reporta capacidad agregada de KV de hasta 1,58M tokens en Q8_0 con 32 GB de VRAM (multiplexacion de KV entre flujos concurrentes) |
| Tipos de cuantizacion | GGUF: SB-Q8_0, SB-Q6_K_XL, SB-Q5_K_XL, SB-Q4_K_XL, SB-IQ4_XS, SB-IQ3_XXS; proyector multimodal en BF16; KV cache cuantizable en Q8_0, Q4_0 o BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para llama.cpp (mas mmproj BF16 y fichero imatrix) |

## Arquitectura y entrenamiento

El modelo base es un Transformer multimodal de Google pensado para dispositivos de borde, con Per-Layer Embeddings y 42 capas. La atencion es hibrida: 7 capas de atencion global completa y 35 capas con ventana deslizante de 512 tokens, lo que limita el coste de la cache KV. El autor documenta que la cache KV en Q8_0 consume 14,88 KiB por token (28,00 KiB en BF16 y 7,88 KiB en Q4_0), lo que hace viable el despliegue con contextos largos.

El trabajo de cuantizacion de superbolt-labs aplica una calibracion guiada por sensibilidad ("SuperBolt Dynamic GGUF") con una matriz de importancia de cinco dominios disjunta del conjunto de evaluacion, y verificacion mediante KL divergence exacta en FP64 contra la referencia BF16. El proyector multimodal se distribuye aparte en BF16 (`gemma-4-E4B-it-mmproj-BF16.gguf`). El autor indica que variantes de menor precision (SB-Q3_K_XL, SB-Q2_K_XL, SB-IQ2_XXS y SB-IQ1_M) superaron el umbral de 0,20 nats de KLD y fueron excluidas voluntariamente del lanzamiento. No se dispone de detalles sobre el dataset de entrenamiento, numero de tokens, ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidad multimodal: el repositorio incluye un proyector `mmproj` en BF16, por lo que el modelo puede procesar entrada visual ademas de texto.
- Razonamiento matematico y generacion de codigo, evaluados por el autor mediante KLD especifica por dominio (Math KLD, Coding KLD).
- Soporte de uso de herramientas: el autor reporta metricas especificas de Tool-Use KLD, lo que indica evaluacion de function calling.
- Integracion con llama.cpp mediante `--jinja` y endpoint HTTP compatible con OpenAI (`llama-server`).
- Contexto largo: 128K tokens nativos por peticion.
- Ejecucion en el borde con cuantizaciones de 4,8 a 8,0 GiB.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo cabe en una GPU de consumo con cuantizacion Q4_K_XL (5,86 GiB) y mantiene 128K tokens de contexto, adecuado para apps de escritorio o embebidos con llama-server.
- Analisis de imagenes en el borde: combinando el GGUF cuantizado con `gemma-4-E4B-it-mmproj-BF16.gguf` se puede hacer descripcion de imagenes, OCR o VQA local sin depender de la nube.
- Generacion de codigo con llamada a herramientas: las metricas de Tool-Use KLD (0,0058 en Q8_0, 0,0327 en Q4_K_XL) y el soporte `--jinja` permiten integrarlo en agentes de codigo que ejecutan funciones o consultan APIs.
- Atencion al cliente automatizada: con 128K de contexto y 1,58M de tokens agregados de KV en un servidor de 32 GB, es viable mantener conversaciones multi-turno de larga duracion con historial extenso.
- Asistente de razonamiento matematico: el Math KLD de 0,0013 en Q8_0 y 0,0189 en Q4_K_XL sugiere que las cuantizaciones altas preservan bien el comportamiento aritmetico, util para tutoria o resolucion paso a paso.
- Despliegue en portatiles o estaciones con 16 GB de VRAM: la cuantizacion IQ4_XS (5,62 GiB) deja 9,1 GiB de KV cache, suficiente para contextos de varios cientos de miles de tokens en Q8_0.
- Evaluacion de cuantizaciones en pipelines de investigacion: el repositorio incluye `gguf_5domain_kld.json` y `SHA256SUMS.txt`, lo que permite auditar la fidelidad frente a BF16 y reproducir las mediciones.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar proporciona metricas de fidelidad de cuantizacion: KLD medio frente a BF16, coincidencia Top-1% y KLD por dominio.

| Variante GGUF | Tamano | KLD medio | Top-1% | Math KLD | Coding KLD | Tool-Use KLD |
|---|---:|---:|---:|---:|---:|---:|
| SB-Q8_0 | 8,04 GiB | 0,0041 | 98,30% | 0,0013 | 0,0042 | 0,0058 |
| SB-Q6_K_XL | 6,75 GiB | 0,0072 | 97,47% | 0,0032 | 0,0079 | 0,0075 |
| SB-Q5_K_XL | 6,21 GiB | 0,0116 | 96,53% | 0,0080 | 0,0091 | 0,0092 |
| SB-Q4_K_XL | 5,86 GiB | 0,0328 | 94,04% | 0,0189 | 0,0240 | 0,0327 |
| SB-IQ4_XS | 5,62 GiB | 0,0476 | 93,20% | 0,0273 | 0,0385 | 0,0367 |
| SB-IQ3_XXS | 4,80 GiB | 0,1975 | 85,87% | 0,1152 | 0,1660 | 0,1613 |

Nota: IQ3_XXS queda muy cerca del limite de 0,20 nats de KLD que el autor impone como puerta de calidad; las variantes Q3_K_XL (0,3782), Q2_K_XL (0,3924), IQ2_XXS (1,1461) e IQ1_M (1,7532) fueron descartadas por superar ese umbral. No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso ocupa entre 4,80 GiB (IQ3_XXS) y 8,04 GiB (Q8_0); a ello se suma la cache KV (14,88 KiB por token en Q8_0).
- Con 16 GB de VRAM, el autor reporta 6,7 GB libres para KV en Q8_0 (unos 455K tokens agregados); con 32 GB, 22,5 GB libres (unos 1,58M tokens). Para Q4_K_XL, 8,8 GB libres en 16 GB (606K tokens) y 24,6 GB en 32 GB (1,73M tokens).
- GPU recomendadas: no se especifican modelos concretos, pero por tamano de pesos es viable en RTX 3090, RTX 4090, RTX 5090, A10G, L4, A100, H100 o GPUs de portatil con 16-32 GB de VRAM.
- Juicio propio: un modelo de ~7,5B en Q4_K_XL (5,86 GiB) cabe comodamente en GPUs de consumo de 8-12 GB, aunque el contexto util quedara limitado; para 128K tokens completos en Q8_0 KV se recomienda al menos 12-16 GB.
- Opciones de despliegue: llama.cpp (`llama-server`), por extension Ollama y cualquier wrapper compatible con GGUF; el autor proporciona receta de arranque y repositorio `superbolt-labs/recipes`.
- Latencia y throughput: no disponibles (no se reportan mediciones de tokens por segundo en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| superbolt-labs/gemma-4-E4B-it-GGUF (este) | 7,52B | 128K | Apache 2.0 | GGUF (6 variantes) | Incluye mmproj BF16, imatrix y verificacion KLD |
| google/gemma-4-E4B-it (BF16 original) | No disponible en la informacion | No disponible en la informacion | Apache 2.0 (heredada, segun el repo) | Safetensors BF16 | Referencia de fidelidad usada por el autor |
| Otras cuantizaciones GGUF de Gemma 4 E4B-IT | 7,52B | 128K | Apache 2.0 (heredada) | GGUF | No se dispone de datos concretos de autores comparables |

No se dispone en la informacion proporcionada de datos comparativos con modelos de otros fabricantes del mismo tamano (por ejemplo, otros 7-9B de 2026), por lo que la comparativa se limita al original BF16 y a la ausencia de mediciones cruzadas.

## Limitaciones y advertencias

- Sesgos: no se documentan en la informacion proporcionada; el modelo hereda los sesgos de `google/gemma-4-E4B-it`.
- Alucinacion: riesgo habitual en modelos de ~7,5B; no hay evaluacion de alucinacion publicada en este repositorio.
- Idiomas: la columna de idiomas no esta disponible en los metadatos; no se puede confirmar el soporte multilingue.
- Contexto: el limite nativo por peticion es 128K; los valores de KV agregados superiores (455K-1,81M) corresponden a multiplexacion entre flujos concurrentes, no a un contexto unico ampliado.
- Licencia: Apache 2.0 en el repositorio de cuantizacion, pero conviene verificar las condiciones de la licencia original de Google para el modelo base en el caso de uso previsto.
- Cuantizaciones de baja precision: IQ3_XXS tiene un KLD de 0,1975 nats, muy cerca del umbral de calidad, con Math KLD de 0,1152 y Top-1% de 85,87%; para tareas exigentes conviene usar Q4_K_XL o superior.
- Advertencia de fechas: el repositorio aparece creado y actualizado el 2026-12-30 sin descargas ni likes registrados; se trata de un lanzamiento nuevo sin validacion independiente publica.
- Restricciones de uso: no se documentan restricciones adicionales del cuantizador, pero el despliegue multimodal requiere descargar y usar correctamente el `mmproj` correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Coleccion del autor: https://huggingface.co/collections/superbolt-labs/gemma-4-e4b-it-6b358b87b270c6868237c41a
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Activos de la model card (imagenes Overview, Quality Frontier y Domain KLD Profile): https://huggingface.co/superbolt-labs/gemma-4-E4B-it-GGUF/tree/main/assets
