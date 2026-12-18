# TokenAI-zer/NemoChonk-Nano-95B-A7B-Preview-2bit-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-2bit-MLX es una cuantización no oficial en formato MLX de 2 bits del modelo NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview) de Mistral AI, publicada por el usuario TokenAI-zer para su ejecución en Apple Silicon. Se trata de un modelo de arquitectura MoE (mixture of experts) de tipo latente con 98,493 mil millones de parámetros lógicos totales, de los cuales solo unos 6,7 mil millones están activos por token, lo que permite velocidades de decodificación propias de un modelo mucho más pequeño a cambio de un consumo de memoria elevado.

La relevancia de esta variante radica en su compresión agresiva: los expertos enrutados se recuantizan a 2 bits afín con grupo 32 a partir de los pesos MXFP4 originales de Mistral, mientras que el resto de capas lineales y embeddings se mantienen en 8 bits. El resultado es un checkpoint de 37,70 GiB (40,48 GB) con una media efectiva de 3,288 bits por peso, lo que permite cargar un modelo de casi 100.000 millones de parámetros en equipos Apple Silicon de 64 GB o más. El contexto configurado alcanza 1.048.576 tokens, aunque el contexto usable depende de la memoria disponible.

Es importante señalar que esta variante es solo de texto (el codificador de visión se ha omitido porque la implementación MLX no soporta imágenes) y que requiere una versión de mlx-lm de una pull request no fusionada (PR #2203) que añade la arquitectura `nemochonk`; las versiones publicadas de mlx-lm, oMLX, LM Studio, llama.cpp y Ollama no pueden cargarla actualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemochonk`: 72 subcapas en 40 bloques (32 GDP linear-attention con 3 pasos Householder, 8 DSA sparse-attention con Lightning indexer), 28 capas MoE latentes con 512 expertos enrutados (top-10) más un experto compartido, residual ancho de 3 flujos, hidden size 3072 |
| Parametros totales | 98,493B lógicos (95,192B en el modelo de lenguaje + 3,300B en el módulo MTP) |
| Parametros activos | ~6,7B por token (según la model card) |
| Longitud de contexto | 1.048.576 tokens en configuración; el contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | Expertos enrutados: Affine 2-bit, grupo 32; otras capas lineales y embeddings: Affine 8-bit, grupo 64; router, proyecciones pequeñas y normas: como se publicaron (BF16/FP32). Media efectiva: 3,288 bits/peso |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors MLX (8 shards, 37,70 GiB / 40,48 GB); no es GGUF ni PyTorch |

## Arquitectura y entrenamiento

La arquitectura `nemochonk` combina atención lineal GDP (con 3 pasos Householder) en 32 de los 40 bloques con atención dispersa DSA (con un Lightning indexer) en los 8 bloques restantes, e intercala 28 capas de MoE latente con 512 expertos enrutados (top-10) más un experto compartido. El modelo emplea un residual ancho de 3 flujos y un tamaño oculto de 3072. Incluye además un módulo MTP (multi-token prediction) de 1 capa y profundidad 3, cuyos pesos se incluyen en el checkpoint pero que ningún runtime MLX utiliza todavía, por lo que la decodificación no se acelera.

Esta variante es una recuantización de los pesos originales de mistralai/NemoChonk-Nano-95B-A7B-Preview (revisión `9cd610c`, con expertos MXFP4 y resto en BF16). Los expertos enrutados se recuantizan a 2 bits afín con grupo 32, mientras que las demás capas lineales y embeddings pasan a 8 bits afín con grupo 64. Se mantienen sin cambios el router MoE (`gate`), las proyecciones `decay_proj` y `beta_proj` del GDP, el `wk` y `weights_proj` del indexer (BF16), y los parámetros de decaimiento, sesgos del router y pesos del residual ancho (FP32). No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento (etiqueta `reasoning` en el modelo base).
- Capacidades multilingües en 50 idiomas, con especial cobertura de lenguas europeas, asiáticas y de la India.
- Soporte de contexto largo: hasta 1.048.576 tokens configurados (se ha verificado la recuperación de una aguja a 12.048 tokens en las pruebas del autor).
- Arquitectura MoE con activación dispersa (top-10 de 512 expertos), que reduce el coste computacional por token.
- Módulo MTP incluido en los pesos, aunque no aprovechado por los runtimes actuales.
- Capacidad de visión: no incluida en esta variante (el codificador de visión se ha omitido).
- Soporte de tool calling / function calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede gestionar conversaciones multi-turno con contexto extenso (hasta 1.048.576 tokens configurados) en equipos con 64 GB o más de memoria unificada, aprovechando la velocidad de decodificación de ~74 tok/s medida en un M5 Max.
- Generación de código en local: la prueba de velocidad del autor utiliza un prompt de programación (fusionar intervalos solapados en Python), lo que indica que el modelo está orientado a tareas de código; puede integrarse en flujos de desarrollo sobre macOS sin conexión a la nube.
- Procesamiento de documentos largos: gracias a la ventana de contexto de más de un millón de tokens, es adecuado para resumir o analizar documentos extensos en local, siempre que la memoria disponible permita mantener el contexto activo.
- Investigación en cuantización de MoE: esta variante sirve como referencia práctica para estudiar el impacto de la cuantización a 2 bits en los expertos de un MoE de ~95B, comparando con las variantes de 3 y 4 bits publicadas por el mismo autor.
- Aplicaciones multilingües en local: con 50 idiomas soportados, puede emplearse en tareas de traducción o atención al cliente multilingüe en entornos sin acceso a API externas.
- Evaluación de arquitecturas híbridas de atención: la combinación de GDP linear-attention y DSA sparse-attention con MoE latente resulta relevante para investigadores que estudian arquitecturas eficientes de contexto largo.
- Prototipado en macOS con MLX: para desarrolladores que ya trabajan con el ecosistema MLX de Apple y quieren probar un modelo de escala ~95B en hardware de consumo profesional (Mac Studio, MacBook Pro con M5 Max).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que estas variantes no tienen resultados de benchmarks posteriores a la cuantización.

Los únicos datos de rendimiento disponibles son mediciones de velocidad del autor en un Apple M5 Max (18 núcleos de CPU, 40 núcleos de GPU, 128 GB de memoria unificada, macOS 27.2.1) con mlx-lm de la PR #2203 (commit `2c56535`) y MLX 0.32.5:

| Variante | Directorio del modelo | Bits/peso efectivos | Memoria pico | Velocidad de decodificación (media de 3 ejecuciones) | Aguja encontrada a 12.048 tokens |
|---|---|---|---|---|---|
| 2bit (esta) | 37,73 GiB (40,52 GB) | 3,288 | 39,4 GB | 73,9 tok/s (73 a 75) | sí |
| 3bit | 43,17 GiB (46,36 GB) | 3,762 | 45,0 GB | 76,3 tok/s (76 a 76) | sí |
| 4bit | 51,33 GiB (55,11 GB) | 4,474 | 53,5 GB | 73,1 tok/s (73 a 73) | sí |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 39,4 GB de memoria pico medida en la prueba de velocidad del autor para esta variante de 2 bits; el directorio completo ocupa 37,73 GiB (40,52 GB).
- GPU recomendadas: Apple Silicon exclusivamente (el formato MLX solo se ejecuta en chips de Apple). La medición se realizó en un Apple M5 Max con 128 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 48-64 GB de memoria unificada (la memoria pico medida es de 39,4 GB, por lo que se necesita margen para el sistema y el contexto).
- Opciones de despliegue: únicamente mlx-lm desde la pull request #2203 (commit `2c56535`, instalable con `pip install "git+https://github.com/dsif2012/mlx-lm@2c56535e8779e7258127d7ea384af87b9e3cdc21"`), probado con MLX 0.32.5. Las versiones publicadas de mlx-lm, oMLX, LM Studio, llama.cpp y Ollama no pueden cargarla actualmente.
- Latencia y throughput estimados: 73,9 tok/s de decodificación (media de 3 ejecuciones, rango 73-75) en Apple M5 Max con el prompt de código del test del autor. No se proporcionan datos de latencia de prefill ni de throughput con contextos largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-2bit-MLX (esta variante) | 98,493B totales, ~6,7B activos | 1.048.576 tokens en config | 73,9 tok/s en M5 Max; aguja a 12.048 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face, requiere mlx-lm PR #2203 |
| NemoChonk-Nano-95B-A7B-Preview-3bit-MLX | 98,493B totales, ~6,7B activos | 1.048.576 tokens en config | 76,3 tok/s en M5 Max; 45,0 GB pico | mistral-5-ecosystem-open-weight-license | Hugging Face, requiere mlx-lm PR #2203 |
| NemoChonk-Nano-95B-A7B-Preview-4bit-MLX | 98,493B totales, ~6,7B activos | 1.048.576 tokens en config | 73,1 tok/s en M5 Max; 53,5 GB pico; expertos MXFP4 originales | mistral-5-ecosystem-open-weight-license | Hugging Face, requiere mlx-lm PR #2203 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 98,493B totales (95,192B LM + 3,300B MTP) | 1.048.576 tokens en config | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (pesos MXFP4/BF16) |

Las tres variantes cuantizadas decodifican a velocidad similar (~73-76 tok/s) porque solo unos 6,7B parámetros están activos por token; la diferencia principal es el consumo de memoria. La variante de 4 bits conserva los expertos exactamente como los publicó Mistral y es la más cercana al original; las de 3 y 2 bits sacrifican precisión en los expertos a cambio de memoria. No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización es con pérdida y no hay resultados de benchmarks posteriores a la cuantización publicados; el impacto en la calidad respecto al modelo base es desconocido.
- Requiere una versión no fusionada de mlx-lm (PR #2203) que añade la arquitectura `nemochonk`; si la versión fusionada cambia el diseño de los pesos, estos archivos podrían necesitar reconstruirse.
- No es compatible con las versiones publicadas de mlx-lm, oMLX, LM Studio, llama.cpp ni Ollama.
- Solo texto: el codificador de visión se ha omitido porque la implementación MLX no soporta imágenes.
- El módulo MTP incluido en los pesos no lo utiliza ningún runtime MLX, por lo que no acelera la decodificación.
- El contexto usable real depende de la memoria disponible, aunque la configuración indique 1.048.576 tokens.
- Es una cuantización no oficial: el autor no está afiliado a Mistral AI ni a NVIDIA; el modelo pertenece a Mistral AI.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other"; deben revisarse sus términos antes de cualquier uso comercial.
- El recuento de parámetros no está verificado según la información de Hugging Face.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.

## Enlaces

- Repositorio de esta variante: https://huggingface.co/TokenAI-zer/NemoChonk-Nano-95B-A7B-Preview-2bit-MLX
- Variante de 3 bits: https://huggingface.co/TokenAI-zer/NemoChonk-Nano-95B-A7B-Preview-3bit-MLX
- Variante de 4 bits: https://huggingface.co/TokenAI-zer/NemoChonk-Nano-95B-A7B-Preview-4bit-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/TokenAI-zer/NemoChonk-Nano-95B-A7B-Preview-2bit-MLX/blob/main/LICENSE.md
- Pull request de mlx-lm que añade la arquitectura `nemochonk`: https://github.com/ml-explore/mlx-lm/pull/2203
- Build de mlx-lm referenciado en la model card: https://github.com/dsif2012/mlx-lm/tree/2c56535e8779e7258127d7ea384af87b9e3cdc21
