# yadavkapil7155/InternVL3-14B-Instruct-GGUF

## Resumen

InternVL3-14B-Instruct-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo multimodal OpenGVLab/InternVL3-14B-Instruct, publicada por el usuario yadavkapil7155 en Hugging Face. El modelo base es un vision-language model de 14.766.040.064 parametros (~14,8 B) desarrollado por OpenGVLab (Shanghai AI Laboratory), disenado para tareas de image-text-to-text: comprension de imagenes, OCR y razonamiento visual combinado con generacion de texto.

Esta ficha se centra en la version GGUF, que permite ejecutar el modelo en llama.cpp con soporte multimodal mediante el proyector `mmproj` en precision F16. La relevancia practica de esta publicacion es que ofrece 14 niveles de cuantizacion (desde Q8_0 hasta Q2_K) con benchmarks medidos de perplejidad, coincidencia top-1, throughput y verificacion OCR, lo que permite desplegar un VLM de ~15 B en GPUs de consumo (8-16 GB de VRAM) sin depender de infraestructura de servidor.

El repositorio ocupa 124,9 GB e incluye todos los ficheros de cuantizacion, el proyector mmproj y, presumiblemente, pesos en BF16. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base InternVL3-14B-Instruct; familia InternVL3 de OpenGVLab) |
| Parametros totales | 14.766.040.064 (~14,8 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, Q2_K (mas BF16 de referencia) |
| Idiomas soportados | en (segun metadatos de la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal en GGUF F16 (`InternVL3-14B-Instruct-mmproj-F16.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la documentacion proporcionada. El modelo base pertenece a la familia InternVL3 de OpenGVLab, orientada a tareas multimodales image-text-to-text, pero esta ficha no puede confirmar detalles como tipo de backbone, numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica documentada en esta publicacion es la cuantizacion: se ofrecen 14 variantes GGUF evaluadas frente a un baseline BF16 con perplejidad WikiText-2 de 4,8221 +/- 0,10566 (40 chunks, n_ctx=512). El proyector multimodal se distribuye en F16 y es necesario para habilitar la comprension de imagen y OCR. La evaluacion se realizo con `llama-perplexity`, `llama-bench` y `llama-mtmd-cli` sobre 2x NVIDIA T4 con `-ngl 99`.

## Capacidades

- Generacion de texto conversacional (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes: descripcion de contenido visual y extraccion de informacion.
- OCR: transcripcion de texto visible en imagenes (verificado como "Vision OCR Pass: True" en todas las cuantizaciones).
- Razonamiento multimodal: combinacion de entrada visual y textual en un mismo prompt.
- Integracion con llama.cpp mediante `llama-mtmd-cli` (CLI) y `llama-server` (servidor compatible con OpenAI).
- Soporte de contexto configurable en llama-server (ejemplo con `-c 8192`).
- Capacidades de tool calling, agentes, thinking mode, audio o multi-step reasoning: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles (`en`) en los metadatos.

## Casos de uso

- Digitalizacion de documentos con OCR: el modelo puede transcribir texto visible en imagenes (facturas, formularios, capturas) usando `llama-mtmd-cli` con el proyector mmproj-F16; la verificacion OCR superada en todas las cuantizaciones lo hace apto para pipelines de extraccion documental en local.
- Atencion al cliente con soporte visual: un servidor `llama-server` compatible con OpenAI permite recibir imagenes de producto o capturas de error y responder en texto; util para soporte tecnico que requiere interpretar pantallazos.
- Analisis de imagenes en entornos con GPU de consumo: con Q4_K_M (8,37 GB) o IQ4_XS (7,62 GB) cabe en GPUs de 12 GB o incluso 8 GB con cuantizaciones Q3, lo que habilita prototipos de vision por computador sin infraestructura cloud.
- Clasificacion y descripcion automatica de contenido visual: para catalogos, moderacion o etiquetado de imagenes en lotes, usando el servidor OpenAI-compatible y prompts estandarizados.
- Asistentes de accesibilidad: descripcion de imagenes para usuarios con discapacidad visual, ejecutandose en local con baja latencia en GPUs T4 o superiores.
- Automatizacion de pruebas visuales en CI: integracion del servidor llama-server en pipelines para comparar capturas de UI y detectar regresiones textuales mediante OCR.
- Investigacion en VLMs cuantizados: el conjunto de 14 cuantizaciones con metricas RMS Δp y Top-1 Match permite estudiar el impacto de la cuantizacion en modelos multimodales de ~15 B.

## Benchmarks y rendimiento

Datos de la model card, evaluados frente a BF16 (WikiText-2 perplexity 4,8221 +/- 0,10566, 40 chunks, n_ctx=512) en 2x NVIDIA T4 con `-ngl 99`:

| Quant | Tamano (GB) | RMS Δp (%) | Top-1 Match (%) | PP512 (t/s) | TG128 (t/s) | Vision OCR Pass |
|---|---:|---:|---:|---:|---:|:---:|
| Q8_0 | 14,62 | 1,091 | 98,627 | 673,8 | 16,6 | True |
| Q6_K | 11,29 | 2,422 | 96,569 | 573,8 | 18,6 | True |
| Q5_K_M | 9,78 | 3,846 | 95,471 | 581,6 | 22,2 | True |
| Q5_K_S | 9,56 | 4,113 | 94,892 | 578,4 | 22,7 | True |
| Q4_K_M | 8,37 | 7,143 | 91,431 | 610,3 | 24,7 | True |
| Q4_K_S | 7,98 | 7,826 | 90,569 | 662,1 | 26,8 | True |
| IQ4_XS | 7,62 | 7,761 | 90,529 | 706,2 | 29,0 | True |
| IQ4_NL | 8,01 | 7,703 | 90,833 | 667,0 | 26,8 | True |
| Q3_K_L | 7,38 | 11,736 | 86,225 | 526,1 | 22,4 | True |
| Q3_K_M | 6,83 | 12,236 | 85,275 | 537,3 | 23,5 | True |
| Q3_K_S | 6,20 | 14,824 | 82,118 | 506,1 | 20,8 | True |
| IQ3_M | 6,44 | 16,158 | 81,343 | 569,4 | 18,7 | True |
| IQ3_S | 6,23 | 18,725 | 78,363 | 556,9 | 17,9 | True |
| Q2_K | 5,37 | 21,683 | 73,422 | 406,9 | 25,0 | True |

Definiciones segun la model card: RMS Δp (%) es la desviacion cuadratica media de probabilidad respecto al baseline BF16 (menor es mejor); Top-1 Match (%) es el porcentaje de tokens en los que la cuantizacion predice el mismo token top-1 que BF16 (mayor es mejor); PP512 y TG128 son throughput de procesado de prompt (512 tokens) y generacion (128 tokens) en 2x T4.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 5,37 GB (Q2_K) y 14,62 GB (Q8_0) solo para pesos; hay que anadir el proyector mmproj-F16 y la cache de contexto.
- Recomendaciones de la model card: 16 GB+ VRAM para Q6_K (11,29 GB, 96,57 % top-1) o Q8_0 (14,62 GB, 98,63 % top-1); 12 GB para Q4_K_M (8,37 GB, 91,43 % top-1) o IQ4_XS (7,62 GB, 29,0 t/s); 8 GB para Q3_K_M (6,83 GB) o Q3_K_S (6,20 GB).
- GPUs de referencia en las pruebas: 2x NVIDIA T4 con `-ngl 99` (descarga completa de capas a GPU).
- Cabe en GPU de consumo: si, con cuantizaciones Q4 o inferiores en GPUs de 8-12 GB; Q6_K y Q8_0 requieren 12-16 GB.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` para CLI multimodal y `llama-server` para servidor compatible con OpenAI con `-c 8192 -ngl 99`). No se documentan otras opciones (vLLM, TGI, Ollama) en la informacion disponible.
- Throughput medido en 2x T4: PP512 entre 406,9 t/s (Q2_K) y 706,2 t/s (IQ4_XS); TG128 entre 16,6 t/s (Q8_0) y 29,0 t/s (IQ4_XS). La latencia concreta no se reporta.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, la unica comparacion posible es con el propio modelo base sin cuantizar:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternVL3-14B-Instruct-GGUF (esta publicacion) | ~14,8 B | no disponible (ejemplo con 8192) | GGUF (14 cuantizaciones + mmproj F16) | MIT | Hugging Face, 7.269 descargas |
| OpenGVLab/InternVL3-14B-Instruct (base) | ~14,8 B | no disponible | safetensors (presumible, no confirmado) | MIT | Hugging Face |

Comparativa con alternativas de la misma categoria (otros VLM de ~14 B en GGUF): no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; como todo VLM, puede generar descripciones o transcripciones incorrectas, por lo que conviene validar salidas OCR en produccion.
- Limitaciones de contexto o idioma: solo se declara ingles (`en`); no se especifica la longitud de contexto nativa del modelo base, y el ejemplo de servidor usa 8192 tokens.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero conviene verificar la licencia del modelo base OpenGVLab/InternVL3-14B-Instruct, ya que esta publicacion es una derivada.
- Caveats para produccion: el proyector multimodal F16 es obligatorio para tareas de vision; sin el, el modelo solo funciona como LLM de texto. Las cuantizaciones por debajo de Q4 (Q3, IQ3, Q2) degradan notablemente la fidelidad (Top-1 Match entre 73,4 % y 86,2 %; RMS Δp de 11,7 % a 21,7 %), por lo que no se recomiendan para tareas sensibles a precision. El repositorio ocupa 124,9 GB, lo que exige descargar selectivamente solo los ficheros necesarios. La publicacion es de un usuario individual (yadavkapil7155), no del equipo OpenGVLab, con solo 1 like, por lo que la procedencia de las cuantizaciones debe tratarse con cautela.
- No se documentan capacidades de tool calling, agentes ni thinking mode; no asumir su disponibilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/yadavkapil7155/InternVL3-14B-Instruct-GGUF
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-14B-Instruct
- Fichero proyector multimodal: `InternVL3-14B-Instruct-mmproj-F16.gguf` (en el mismo repositorio)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
