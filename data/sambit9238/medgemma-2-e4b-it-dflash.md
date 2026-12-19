# sambit9238/medgemma-2-E4B-it-DFlash

## Resumen

DFlash es un modelo borrador (drafter) de decodificacion especulativa de 160,6 millones de parametros entrenables, publicado por el usuario sambit9238, pensado para acelerar la inferencia de `google/medgemma-2-E4B-it` en vLLM. Implementa el metodo DFlash de decodificacion especulativa por difusion en bloques y se sirve junto al modelo objetivo: MedGemma verifica cada token propuesto y conserva unicamente los que habria generado por si mismo, de modo que la salida no cambia sustancialmente.

Su relevancia radica en que Google no ofrece un drafter oficial de decodificacion especulativa para MedGemma 2, y los asistentes de Gemma 4 no estan oficialmente soportados sobre MedGemma 2. Este borrador se entreno sobre respuestas del propio MedGemma 2 E4B y se publica junto con el dataset de entrenamiento y los scripts, lo que permite reentrenarlo para ajustes finos propios.

Segun las mediciones del autor en una RTX PRO 6000 Blackwell con vLLM 0.35, el borrador casi duplica el throughput de salida (de 800 a 1.655 tok/s con 8 peticiones concurrentes en BF16) sin degradar la precision en MedQA, MedMCQA y PubMedQA. Es un componente de infraestructura, no un modelo de proposito general: solo procesa tokens de texto y requiere vLLM con soporte para `dflash`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash block-diffusion drafter (`DFlashDraftModel` de speculators 0.10), 3 capas estilo Qwen3 (2 de ventana deslizante, 1 de atencion completa) |
| Parametros totales | 160,6 M entrenables; 328.685.056 parametros en el fichero (incluye una rebanada de 65.536 filas de la LM head de MedGemma) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (el fichero publicado); el modelo objetivo admite BF16 y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | `health-ai-developer-foundations` (terminos de Google Health AI Developer Foundations) |
| Formato de pesos | safetensors (657 MB en BF16, repositorio de 0,7 GB) |

Detalles adicionales de arquitectura: anchura oculta de 2.560, MLP de 3.840, 8 cabezas de 256 dimensiones y 2 cabezas KV. Toma estados ocultos de las capas 1, 11, 21, 31 y 40 de las 42 capas de MedGemma. Tamano de bloque de 16, con 4 a 6 tokens de borrador recomendados. Vocabulario de borrador de 65.536 tokens (los mas frecuentes de las respuestas de entrenamiento, que cubren el 99,99 % de los tokens de respuesta), mapeado al vocabulario de 262.144 de MedGemma.

## Arquitectura y entrenamiento

El modelo es un drafter de difusion en bloques que predice un bloque de tokens candidatos a partir de los estados ocultos intermedios del modelo objetivo (capas 1, 11, 21, 31 y 40 de MedGemma 2 E4B). Usa tres capas con atencion hibrida: dos de ventana deslizante y una de atencion completa, con 8 cabezas de consulta y 2 cabezas KV. El vocabulario reducido de 65.536 entradas reduce el coste de la cabeza de prediccion y se remapea al vocabulario completo de MedGemma en tiempo de servicio.

El entrenamiento se realizo sobre el dataset `sambit9238/medgemma-2-E4B-it-regen-230k`, compuesto por respuestas regeneradas del propio MedGemma 2 E4B. No se dispone de datos sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO, mas alla de lo indicado en la model card. El autor publica tambien los scripts de entrenamiento en el directorio `training` del repositorio.

## Capacidades

- Prediccion especulativa de tokens de texto para MedGemma 2 E4B, con bloques de hasta 16 posiciones y 4 a 6 tokens de borrador recomendados.
- Integracion con vLLM mediante `speculative-config` con metodo `dflash`.
- Compatible con el modelo objetivo en BF16 y en la build NVFP4 del autor (`sambit9238/medgemma-2-E4B-it-NVFP4`); en NVFP4 la aceptacion baja aproximadamente un 4 % (2,32 frente a 2,41 tokens por ciclo).
- Programacion de longitud de borrador por tamano de lote en vLLM 0.35 (`num_speculative_tokens_per_batch_size`).
- No procesa imagenes ni audio: solo ve tokens de texto.
- No es un modelo generativo autonomo; no tiene capacidades de razonamiento, codigo, matematicas ni tool calling propias.

## Casos de uso

- Servicio de preguntas medicas en produccion con vLLM: desplegar MedGemma 2 E4B con este drafter y `num_speculative_tokens: 6` reduce el tiempo mediano por token de 8,4 ms a 3,9 ms a 1 peticion/s, lo que mejora la latencia percibida en consultas clinicas interactivas.
- Atencion al paciente a escala moderada: con trafico de hasta 8 peticiones/s el drafter casi duplica el throughput (1.655 frente a 800 tok/s en BF16 con 8 peticiones concurrentes), adecuado para chatbots medicos con carga sostenida y respuestas de hasta 1.024 tokens.
- Evaluacion de modelos medicos en lote: acelerar la generacion de respuestas sobre conjuntos como MedQA, MedMCQA o PubMedQA sin alterar la precision (diferencias no significativas: z = -0,33 en 4.273 items).
- Reentrenamiento para ajustes finos propios: el dataset y los scripts de entrenamiento publicados permiten adaptar el drafter a una version afinada de MedGemma 2 E4B y mantener la aceleracion.
- Reduccion de coste en GPU de gama alta: al disminuir el tiempo por token, se puede atender el mismo volumen de peticiones con menos instancias o con GPU menos potentes, siempre que la carga se mantenga por debajo de 8 peticiones/s.
- Despliegue con cuantizacion NVFP4: combinado con la build NVFP4 del modelo objetivo, mantiene la aceleracion con una perdida de aceptacion del 4 %, util en entornos con restricciones de memoria.

## Benchmarks y rendimiento

Rendimiento bajo trafico realista (objetivo NVFP4, llegadas de Poisson, 600 prompts reservados, temperatura 1,0 / top-p 0,95 / top-k 64, respuestas de hasta 1.024 tokens). Tiempo mediano por token de salida en milisegundos (menor es mejor):

| Configuracion | 1 req/s | 4 req/s | 8 req/s | 32 req/s | Tokens por ciclo |
|---|---|---|---|---|---|
| Sin drafter | 8,4 | 9,0 | 10,0 | 20,9 | — |
| Este drafter, 6 tokens | 3,9 | 4,1 | 5,1 | 25,4 | 2,32 |
| Este drafter, 4 tokens | 3,9 | 4,1 | 4,8 | 27,4 | 2,24 |
| Este drafter, 15 tokens | 4,3 | 6,2 | 19,7 | 40,8 | 2,36 |
| Este drafter, 15 tokens + programacion por lote | 4,1 | 4,8 | 9,4 | 24,9 | 2,37 |
| vLLM n-gram, 5 tokens | 7,2 | 8,4 | 29,4 | 38,3 | 1,19 |

Throughput en BF16 con 8 peticiones concurrentes en una RTX PRO 6000 Blackwell: 800 tok/s sin drafter frente a 1.655 tok/s con el drafter (2,07x); tiempo mediano por token de 9,5 ms a 4,2 ms; 2,41 tokens aceptados por ciclo de borrador a temperatura 1.

Precision (objetivo NVFP4, decodificacion greedy, drafter a 15 tokens):

| Benchmark | Sin drafter | Con drafter | Solo acierto con / solo sin | Test pareado |
|---|---|---|---|---|
| MedQA | 69,9 % | 70,5 % | 105 / 97 | z = 0,56 |
| MedMCQA | 58,7 % | 57,9 % | 139 / 154 | z = -0,88 |
| PubMedQA | 75,1 % | 75,0 % | 42 / 43 | z = -0,11 |
| Total (4.273) | — | — | 286 / 294 | z = -0,33 |

## Requisitos de hardware

- El drafter ocupa 657 MB en BF16 (repositorio de 0,7 GB), por lo que la VRAM adicional es minima frente al modelo objetivo.
- Medido en una RTX PRO 6000 Blackwell con vLLM 0.35; no hay datos publicados para otras GPU.
- Cabe en GPU de consumo en cuanto a memoria del drafter, pero el requisito real lo marca MedGemma 2 E4B (BF16 o NVFP4), no el borrador.
- Despliegue: vLLM con `--speculative-config '{"method": "dflash", ...}'`; se recomienda `attention_backend: TRITON_ATTN` en el entorno probado (driver 580 / CUDA 13.0) porque los kernels FlashAttention por defecto fallaron con un error de toolchain PTX.
- Latencia: 3,9 ms por token a 1 peticion/s y 5,1 ms a 8 peticiones/s con 6 tokens de borrador (objetivo NVFP4).
- Throughput: hasta 2,07x en BF16 con 8 peticiones concurrentes.
- Bajo sobrecarga (32 peticiones/s) el drafter empeora la latencia (25,4 ms frente a 20,9 ms sin drafter); conviene limitar o desactivar la especulacion a esa carga.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| sambit9238/medgemma-2-E4B-it-DFlash | Drafter DFlash para MedGemma 2 E4B | 160,6 M entrenables (329 M en fichero) | no disponible | 2,07x throughput, 2,32-2,41 tokens/ciclo | health-ai-developer-foundations |
| vLLM n-gram | Especulacion n-gram integrada en vLLM | 0 | no aplica | 1,19 tokens/ciclo; 29,4 ms/token a 8 req/s | Apache 2.0 (vLLM) |
| Asistentes de Gemma 4 (Google) | Drafters de decodificacion especulativa | no disponible | no disponible | no disponible | no disponible (no soportados oficialmente para MedGemma 2) |
| Sin drafter (MedGemma 2 E4B directo) | Inferencia estandar | — | — | 800 tok/s BF16 a 8 concurrentes | health-ai-developer-foundations |

## Limitaciones y advertencias

- Solo texto: el drafter no ve embeddings de imagen ni de audio, por lo que no acelera las partes multimodales de MedGemma.
- Bajo carga alta (32 peticiones/s) el drafter hace el servidor mas lento que sin el; hay que limitar o desactivar la especulacion en esos regimenes.
- Los borradores largos no compensan: con unos 2,3 tokens aceptados por ciclo, usar 15 tokens desperdicia la mayor parte del trabajo de verificacion.
- La salida no es identica palabra por palabra con y sin drafter: la verificacion de varios tokens en una pasada cambia las formas de las matrices y los tokens casi empatados pueden invertirse por redondeo en NVFP4 o BF16. La precision agregada no cambia.
- En NVFP4 la aceptacion baja alrededor de un 4 % respecto a BF16.
- La licencia `health-ai-developer-foundations` impone terminos especificos de Google para uso en salud; es obligatorio revisar los terminos antes de cualquier uso comercial o clinico.
- No es un modelo autonomo: requiere MedGemma 2 E4B como modelo objetivo y vLLM con soporte `dflash`.
- No hay informacion publicada sobre sesgos, idiomas soportados ni contexto maximo del drafter.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sambit9238/medgemma-2-E4B-it-DFlash
- Modelo objetivo: https://huggingface.co/google/medgemma-2-E4B-it
- Build NVFP4 del objetivo: https://huggingface.co/sambit9238/medgemma-2-E4B-it-NVFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/sambit9238/medgemma-2-E4B-it-regen-230k
- Repositorio DFlash: https://github.com/z-lab/dflash
- Discusion sobre soporte de drafters en MedGemma 2: https://huggingface.co/google/medgemma-2-26B-A4B-it/discussions/1
- Terminos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
