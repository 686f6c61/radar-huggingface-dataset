# nibor1896/Qwen3.8-Flash-Next-CNQ4.5-M

## Resumen

Qwen3.8-Flash-Next-CNQ4.5-M es una cuantización en formato CNQ del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario nibor1896. El checkpoint original es un modelo MoE con torre de visión, orientado a tareas image-text-to-text, y esta versión lo empaqueta en un único contenedor de 104,7 GB (NVFP4 a 4,5 bits por peso) para ejecutarse exclusivamente en el motor crow-nest, desarrollado por el mismo autor.

La relevancia de esta ficha radica en que no se trata de un checkpoint estándar: el contenedor no carga en Transformers, vLLM, SGLang, TokenSpeed ni llama.cpp, y está pensado para inferencia local en una única GPU NVIDIA Blackwell (RTX 5090) con una capa de expertos en memoria del host. La cuantización es calibration-free, con redondeo al más cercano, y mantiene en BF16 las embeddings, `lm_head`, router, gate del experto compartido, todas las normas y tensores 1-D.

El modelo base se distribuye bajo Qwen Community License 1.0, mientras que el motor y el conversor son Apache-2.0. El repo incluye sidecar de verificación, manifiestos de hot-set y ficheros de self-test con goldens de capas 0 y 3 para validar la integridad de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (torre de texto + torre de visión); detalles de capas y atención no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el manifiesto de hot-set se denomina `longctx2100`, sin más detalle) |
| Tipos de cuantizacion | NVFP4 a 4,5 bpw (CNQ4.5-M), round to nearest, calibration free; BF16 en embeddings, `lm_head`, router, shared expert gate, normas y tensores 1-D; sub-block scales con `--scales mse` |
| Idiomas soportados | en, de |
| Licencia | qwen-community-1.0 (pesos); Apache-2.0 (motor y conversor) |
| Formato de pesos | Contenedor propietario `.cnq` (1 fichero, 1.658 tensores, index v1); no GGUF, no safetensors estándar |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un MoE multimodal con torre de visión completa, según la model card del quant. Esta cuantización conserva la torre de visión íntegra con la misma política de cuantización que la torre de texto; desde crow-nest v0.5.0 (2026-09-24), `serve` prefiere el proyector F16 de llama.cpp cuando lo encuentra. La cuantización emplea NVFP4 a 4,5 bpw con redondeo al más cercano y sin calibración, y mantiene en BF16 los componentes sensibles: embeddings, `lm_head`, router, gate del experto compartido, todas las normas y todos los tensores 1-D. Las escalas de sub-bloque se generan con `--scales mse`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se detallan innovaciones técnicas del checkpoint original más allá de su naturaleza MoE y multimodal. La model card indica que las secciones "Highlights", "Model Overview", la mitad upstream de "Benchmark Results", las filas de muestreo de "Best Practices" y el BibTeX de "Citation" están citadas literalmente de la tarjeta upstream en la revisión `de4b8e4d43b917e7706784d8bb445c9af86a3540` y describen el modelo BF16 original, no esta cuantización.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text (pipeline declarado: `image-text-to-text`).
- Procesamiento de imágenes mediante torre de visión completa incluida en el contenedor.
- Soporte multilingüe limitado a inglés y alemán según los metadatos del repo.
- Capacidad MoE (mezcla de expertos) con router y experto compartido, ambos preservados en BF16.
- Servidor HTTP propio con endpoint OpenAI-style `/v1/chat/completions` a través de crow-nest.
- No hay información disponible sobre tool calling, function calling, modo agente, modo thinking ni capacidades de audio.

## Casos de uso

- Inferencia local multimodal en una RTX 5090: el contenedor de 104,7 GB está diseñado para ejecutarse en una sola GPU Blackwell con una capa de expertos fijada en memoria del host, lo que permite desplegar un MoE multimodal en hardware de consumo de gama alta.
- Asistente de escritorio con imágenes: el endpoint `/v1/chat/completions` de crow-nest permite integrar el modelo en aplicaciones locales que reciben capturas de pantalla o imágenes y devuelven texto, sin depender de servicios en la nube.
- Backend del agente Crow: la model card indica que el uso previsto es servir como motor del agente Crow, de modo que encaja en flujos agénticos locales donde el modelo alterna texto e imagen.
- Validación de cuantizaciones en investigación: los ficheros de self-test (activaciones y goldens de capas 0 y 3) y el sidecar JSONL permiten medir el error de la cuantización frente al modelo sin cuantizar, útil para estudiar el impacto de NVFP4 a 4,5 bpw en un MoE multimodal.
- Evaluación de motores alternativos: al no cargar en vLLM, SGLang, Transformers ni llama.cpp, este repo sirve para probar y comparar el motor crow-nest frente a stacks estándar en tareas de visión-lenguaje.
- Reproducibilidad de despliegues: los hashes SHA256 y el manifiesto de self-test permiten verificar la integridad del contenedor de 105 GB antes de desplegarlo en producción local, algo relevante en entornos con requisitos de auditoría.
- Procesamiento de documentos con imágenes en inglés o alemán: el soporte declarado de en y de, junto con la torre de visión, permite extraer y resumir información de documentos escaneados en esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una sección "Benchmark Results" cuya mitad upstream procede de la tarjeta del modelo BF16 original, pero no se incluyen cifras en la información proporcionada. Tampoco se ofrecen métricas de latencia o throughput más allá de la indicación de que todas las mediciones registradas provienen de una RTX 5090.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el contenedor ocupa 104,7 GB en disco y el uso previsto es una única GPU con una capa de expertos en memoria del host, lo que implica que no todos los pesos residen en VRAM.
- GPU recomendadas: NVIDIA Blackwell (`sm_120`), con todos los números medidos en una RTX 5090.
- Cabe en consumer GPU: sí, en RTX 5090, según las mediciones registradas; no hay datos para otras consumer GPU.
- Opciones de despliegue: exclusivamente crow-nest (servidor HTTP propio con `/v1/chat/completions`); no carga en Transformers, vLLM, SGLang, TokenSpeed ni llama.cpp.
- Plataformas: Linux (crow-nest v0.3.0 a v0.7.0) y Windows (solo crow-nest v0.3.0, 2026-09-17; sin ejecuciones registradas después de v0.3.1).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-CNQ4.5-M | no disponible (MoE) | no disponible | qwen-community-1.0 | `.cnq` (crow-nest) | Hugging Face, solo motor crow-nest |
| Qwen/Qwen3.8-Flash-Next (BF16) | no disponible (MoE) | no disponible | qwen-community-1.0 | safetensors estándar | Hugging Face, compatible con stacks habituales |
| Otras cuantizaciones del mismo base | no disponible | no disponible | según autor | no disponible | no disponible |

La comparación se limita al modelo base y a esta cuantización, ya que no se han identificado en la información proporcionada alternativas de la misma categoría con datos verificables.

## Limitaciones y advertencias

- El contenedor no es un checkpoint estándar: no carga en Transformers, vLLM, SGLang, TokenSpeed ni llama.cpp, solo en crow-nest. Esto limita gravemente la portabilidad.
- El uso previsto es inferencia local en una GPU Blackwell con expertos en memoria del host; no se ofrece endpoint alojado.
- Soporte de idiomas declarado únicamente en inglés y alemán; el rendimiento en castellano no está documentado.
- La cuantización NVFP4 a 4,5 bpw introduce error frente al BF16 original; el sidecar y los self-test permiten medirlo, pero no se publican cifras agregadas de degradación.
- La model card advierte de que varias secciones provienen literalmente de la tarjeta upstream y describen el modelo BF16, no esta cuantización, por lo que pueden inducir a confusión.
- No hay datos de sesgos, alucinación ni evaluaciones de seguridad en la información disponible.
- La licencia Qwen Community License 1.0 puede imponer restricciones al uso comercial; debe revisarse el fichero LICENSE incluido.
- El soporte de Windows solo está registrado hasta crow-nest v0.3.0; ejecuciones posteriores no están documentadas.
- El repo tiene 0 descargas y 1 like, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/nibor1896/Qwen3.8-Flash-Next-CNQ4.5-M
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor crow-nest: https://github.com/nibor1896/crow-nest
