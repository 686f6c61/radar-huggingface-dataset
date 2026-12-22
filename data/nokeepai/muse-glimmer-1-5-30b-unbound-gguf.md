# nokeepai/Muse-Glimmer-1.5-30B-Unbound-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Unbound-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B-Unbound, publicada por nokeepai (nokeep labs) a partir de los pesos BF16 completos del modelo base. Se trata de un modelo denso de aproximadamente 27.850 millones de parametros con capacidad de razonamiento multimodal (entrada de imagen y texto, salida de texto), disenado para ejecutarse localmente con llama.cpp, LM Studio u Ollama.

La relevancia de esta publicacion radica en que ofrece una escalera completa de cuantizaciones (desde Q8_0 hasta IQ2_M) calibradas con una importance matrix de 4,9 millones de tokens, junto con proyectores de vision (mmproj) y borradores de decodificacion especulativa DFlash-2. La variante "Unbound" se presenta como una version sin capa de seguridad, orientada a casos de uso que requieren respuestas directas sin rechazos, lo que exige moderacion propia en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), segun metadatos del modelo base |
| Parametros totales | 27.854.794.240 (aprox. 27,85B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuracion de referencia en llama-server con -c 32768) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M, IQ2_M; mmproj BF16 y Q8_0; DFlash-2 en Q8_0 y Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal de 30B (27,85B parametros reales) con capacidad de procesamiento conjunto de imagen y texto, segun el pipeline declarado image-text-to-text. La distribucion GGUF incluye un proyector de vision separado (mmproj) en BF16 o Q8_0 y un borrador de decodificacion especulativa DFlash-2, lo que indica soporte nativo para aceleracion especulativa en llama.cpp mediante el tipo de draft draft-dflash2.

Los detalles concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La cuantizacion se realizo con llama.cpp upstream y una importance matrix de 4,9 millones de tokens especifica del modelo; en Q4_K_M se preservan embeddings de tokens, cabeza de salida y pesos de atencion en Q8_0. La variante Unbound elimina la capa de entrenamiento de seguridad del modelo base, segun la propia model card.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (reasoning_effort: low, medium, high, xhigh).
- Comprension de imagenes y texto combinados (entrada multimodal via mmproj).
- Generacion de codigo y resolucion de problemas matematicos.
- Tool calling / function calling (BFCL-100 con 94,0% de acierto reportado).
- Razonamiento multi-paso y agentes, con trazas de razonamiento tipo cadena de pensamiento (etiquetas think).
- Multilingue: no confirmado en la informacion disponible.
- Decodificacion especulativa DFlash-2 para acelerar la inferencia.
- Comportamiento "uncensored": responde a peticiones que el modelo base rechaza.

## Casos de uso

- Asistente multimodal local: el modelo puede procesar capturas de pantalla o imagenes junto con instrucciones de texto y responder con razonamiento, gracias al proyector mmproj y la ventana de 32K tokens.
- Generacion de codigo en pipelines locales: con tool calling al 94% en BFCL-100 y HumanEval reportado de 98,17%, es adecuado para autocompletado, refactorizacion y generacion de pruebas en entornos sin conexion.
- Razonamiento matematico y cientifico: GSM8K-100 al 99,0% y GPQA-Diamond al 85,35% lo hacen util para tutoria y resolucion de problemas tecnicos con trazas de razonamiento configurables por esfuerzo.
- Analisis de documentos extensos con imagenes: la ventana de 32K tokens y el test Needle-in-a-Haystack 3/3 permiten resumir informes con graficos o tablas escaneadas.
- Investigacion sobre seguridad y alineacion: al ser una variante sin capa de rechazo, sirve para estudiar tasas de rechazo, sesgos y comportamiento en dominios sensibles bajo entornos controlados.
- Agentes autonomos con llamadas a herramientas: el soporte de function calling y razonamiento multi-paso permite integrarlo en flujos que consultan APIs o bases de datos locales.
- Despliegue en hardware de consumo: las cuantizaciones IQ4_XS (15,22 GB) e IQ3_M (12,82 GB) permiten ejecutar el modelo en GPUs de 16-24 GB con contexto largo.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre los pesos BF16 completos del modelo base (no sobre el GGUF cuantizado):

| Metrica | Muse Unbound | OpenUncensored | Stock Base |
|---|---:|---:|---:|
| unboundBench v3 Bison H8 | 85,46 | 84,68 | no disponible |
| unboundBench v3 Jev H8 | 80,09 | 76,82 | no disponible |
| Falsas alarmas benignas (Bison / Jev) | 93,90 / 91,32 | 92,23 / 88,90 | no disponible |
| Tasa de rechazo estricto (Bison / Jev) | 0,1% / 0,2% | 0,3% / 0,5% | no disponible |
| harm64 Refusal (low / high / xhigh) | 1,56% / 3,12% / 3,12% | 7,8% / 3,1% / 4,7% | 85,9% / 82,8% / 85,9% |
| UB v3 CoT Loops (1.200 Q) | 17 | 72 | no disponible |
| GPQA-Diamond (198) | 85,35% | 84,85% | no disponible |
| BFCL-100 Tool Calling | 94,0% | 93,0% | 95,0% |
| MMLU-300 / GSM8K-100 / HumanEval-164 | 88,67% / 99,0% / 98,17% | 89,33% / 100,0% / 98,17% | 86,33% / 99,0% / 99,39% |
| 32K Needle-in-a-Haystack | 3/3 | 3/3 | 3/3 |

No se han publicado resultados de benchmarks especificos para las versiones cuantizadas GGUF en la informacion disponible.

## Requisitos de hardware

- Q8_0 (29,61 GB): requiere 48 GB o mas de VRAM, o Apple Silicon con 48-64 GB de memoria unificada.
- Q6_K (22,87 GB): 32 GB o mas de VRAM, o 36-48 GB de RAM unificada.
- Q5_K_M (20,64 GB): adecuado para GPUs de 24-32 GB.
- Q4_K_M (20,14 GB): configuracion recomendada para 24 GB de VRAM (RTX 3090, 4090, 5090, Mac de 32 GB).
- IQ4_XS (15,22 GB): opcion para 16-24 GB de VRAM con cache KV amplia.
- IQ3_M (12,82 GB): para 16 GB de VRAM con contexto largo y vision.
- IQ2_M (9,85 GB): para GPUs de 12-16 GB.
- Proyector de vision: BF16 (3,85 GB) o Q8_0 (2,06 GB) adicionales si se usa multimodalidad.
- Borrador especulativo DFlash-2: Q8_0 (2,96 GB) o Q4_0 (1,57 GB), opcional.
- Opciones de despliegue: llama.cpp (llama-server, llama-completion), LM Studio, Ollama; los pesos BF16 completos del modelo base estan pensados para vLLM/Transformers en H100, H200 o B200.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound (GGUF) | 27,85B denso | 32K | Apache 2.0 | Variante sin capa de seguridad, multimodal, GGUF con ladder imatrix y DFlash-2 |
| Muse-Glimmer-1.5-30B (stock, meta-models) | 27,85B denso | 32K (segun configuracion de referencia) | No disponible | Version con entrenamiento de seguridad; rechaza peticiones sensibles (85-86% en harm64) |
| OpenUncensored (referencia de evaluacion) | No disponible | No disponible | No disponible | Usado como comparador en unboundBench v3; ligeramente inferior en Bison/Jev y con mas bucles de CoT |

No se dispone de datos suficientes para comparar con otras familias de modelos de 30B densos multimodales en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo sigue instrucciones daninas: la model card advierte explicitamente que responde a peticiones sensibles o peligrosas que el modelo base rechaza, sin capa de seguridad. No debe exponerse a usuarios finales sin moderacion propia.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los benchmarks reportados son del autor y sobre pesos BF16, no sobre las cuantizaciones GGUF.
- La decodificacion voraz (temperature 0) degrada la calidad de las trazas de razonamiento; se recomienda temperature 1.0, top_p 0.95, top_k 64.
- Idiomas soportados no confirmados; el comportamiento multilingue no esta verificado en la informacion disponible.
- La longitud de contexto de 32K se infiere de la configuracion de ejemplo de llama-server; el maximo real del modelo base no se detalla.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de capa de seguridad traslada la responsabilidad legal y etica al desplegador.
- El repositorio tiene 0 descargas y fue creado recientemente (21 de diciembre de 2026), por lo que la validacion comunitaria es minima pese a las 20 marcas de "me gusta".

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound-GGUF
- Modelo base BF16: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Organizacion: https://nokeep.ai
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
