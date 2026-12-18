# TokenAI-zer/NemoChonk-Nano-95B-A7B-Preview-3bit-MLX

## Resumen
NemoChonk-Nano-95B-A7B-Preview-3bit-MLX es una cuantización no oficial en 3 bits para Apple Silicon, publicada por el usuario TokenAI-zer, del modelo NemoChonk-Nano-95B-A7B-Preview de Mistral AI (también denominado Mistral 5 Nano Preview). Se trata de un modelo de mezcla de expertos (MoE) de aproximadamente 95.000 millones de parámetros lógicos con unos 6.700 millones activos por token, orientado a generación de texto y razonamiento multilingüe en 49 idiomas.

La relevancia de esta variante es práctica: reduce el checkpoint a 43,14 GiB (46,32 GB) en 8 ficheros safetensors, con una media efectiva de 3,762 bits por peso, lo que permite cargar un modelo de este tamaño en equipos Apple Silicon con memoria unificada alta. A cambio, la cuantización es con pérdida, no se han publicado benchmarks posteriores a la cuantización y el modelo solo es cargable con una compilación específica de `mlx-lm` procedente de un pull request aún no fusionado.

Es importante señalar que esta variante es solo de texto: el codificador de visión del modelo original se ha omitido porque la implementación MLX no soporta imágenes. Además, incluye los pesos del módulo MTP de 3 tokens, pero ningún runtime MLX los utiliza todavía, por lo que no hay aceleración en la decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemochonk` (MoE con atención lineal GDP y atención dispersa DSA) |
| Parametros totales | 98,493B lógicos en el checkpoint (95,192B en el modelo de lenguaje + 3,300B en el módulo MTP) |
| Parametros activos | Aproximadamente 6,7B por token |
| Longitud de contexto | 1.048.576 tokens en la configuración; el contexto usable depende de la memoria disponible |
| Tipos de cuantizacion | Expertos enrutados: Affine 3-bit, grupo 64; resto de capas lineales y embeddings: Affine 8-bit, grupo 64; router, proyecciones pequeñas y normas: sin cuantizar (BF16/FP32) |
| Idiomas soportados | 49 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Safetensors para MLX (8 ficheros, 43,14 GiB / 46,32 GB); no es GGUF ni PyTorch |

## Arquitectura y entrenamiento
La arquitectura `nemochonk` consta de 72 subcapas distribuidas en 40 bloques: 32 capas de atención lineal GDP con 3 pasos de Householder y 8 capas de atención dispersa DSA con un indexador Lightning. Incluye 28 capas MoE latentes con 512 expertos enrutados (top-10) más un experto compartido, un residual ancho de 3 flujos y un tamaño oculto de 3072. El tamaño total del checkpoint es de 98,493B parámetros lógicos, de los cuales 95,192B corresponden al modelo de lenguaje y 3,300B al módulo MTP de una capa y profundidad 3.

La cuantización parte de la revisión `9cd610c` del modelo original de Mistral AI, donde los expertos estaban en MXFP4 y el resto en BF16. En esta variante, los expertos enrutados se recuantizan a Affine 3-bit con grupo 64 y el resto de capas lineales y embeddings a Affine 8-bit con grupo 64; el router (`gate`), las proyecciones `decay_proj` y `beta_proj` de GDP, el indexador `wk` y `weights_proj` se mantienen en BF16, mientras que los parámetros de decaimiento, los sesgos del router y los pesos del residual ancho quedan en FP32. La distribución resultante es: 94,85% de los pesos lógicos en 3 bits (38,062 GiB), 5,09% en 8 bits (4,963 GiB) y un 0,06% en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco hay datos sobre innovaciones de decodificación especulativa activas: el módulo MTP está presente pero no se utiliza en la práctica.

## Capacidades
- Generación de texto conversacional y de propósito general en 49 idiomas.
- Razonamiento de múltiples pasos, según la etiqueta `reasoning` del repositorio.
- Capacidad de contexto largo: la configuración admite hasta 1.048.576 tokens, aunque el contexto usable real está limitado por la memoria del equipo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües amplias, con 49 idiomas listados, incluyendo lenguas con alfabetos no latinos (árabe, persa, hindi, bengalí, tailandés, hebreo, tamil, telugu, etc.).
- Capacidad de visión: no incluida en esta variante (el codificador de visión se ha omitido).
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso
- Generación de código en local sobre Apple Silicon: el modelo puede ejecutarse en un Mac con memoria unificada alta y generar funciones, scripts y explicaciones técnicas sin depender de la nube. La prueba de velocidad del autor utiliza precisamente un prompt de programación (fusionar intervalos solapados en Python).
- Asistencia conversacional multilingüe: con 49 idiomas soportados, es adecuado para atención al cliente o asistentes internos que deban responder en español, francés, alemán, árabe, hindi o japonés dentro de la misma aplicación.
- Procesamiento de documentos largos: el contexto configurado de 1.048.576 tokens permite analizar contratos, informes o bases de código extensas, siempre que la memoria disponible permita cargar el contexto completo. El autor verificó la recuperación de una aguja a 12.048 tokens en los tres niveles de cuantización.
- Razonamiento offline en entornos con requisitos de privacidad: al ejecutarse localmente con MLX, los datos no salen del equipo, lo que resulta útil para análisis de información sensible en investigación o entornos regulados.
- Prototipado de agentes y pipelines de razonamiento: la etiqueta `reasoning` y la arquitectura MoE con expertos especializados permiten experimentar con tareas de múltiples pasos, aunque el soporte de tool calling no está documentado.
- Evaluación comparativa de cuantizaciones: al existir variantes de 2, 3 y 4 bits del mismo modelo, este repositorio sirve para estudiar el compromiso entre memoria (40,52 GB, 46,36 GB y 55,11 GB de directorio) y calidad en tareas de código y recuperación de contexto.
- Generación de texto en idiomas de bajos recursos: la cobertura de 49 idiomas, incluidos nepalí, gaélico, maltés o urdu, permite aplicaciones de traducción y redacción en lenguas menos representadas en otros modelos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que estas variantes no tienen resultados de benchmarks posteriores a la cuantización.

Los únicos datos de rendimiento disponibles son las pruebas de velocidad del autor en un Apple M5 Max (CPU de 18 núcleos, GPU de 40 núcleos, 128 GB de memoria unificada, macOS 27.2.1) con `mlx-lm` del PR #2203 (commit `2c56535`) y MLX 0.32.5:

| Variante | Directorio del modelo | Bits efectivos/peso | Memoria pico | Velocidad de decodificación (media de 3 ejecuciones) | Aguja encontrada a 12.048 tokens |
|---|---|---|---|---|---|
| 2bit | 37,73 GiB (40,52 GB) | 3,288 | 39,4 GB | 73,9 tok/s (73 a 75) | sí |
| 3bit (esta) | 43,17 GiB (46,36 GB) | 3,762 | 45,0 GB | 76,3 tok/s (76 a 76) | sí |
| 4bit | 51,33 GiB (55,11 GB) | 4,474 | 53,5 GB | 73,1 tok/s (73 a 73) | sí |

## Requisitos de hardware
- VRAM/memoria unificada estimada: el directorio completo ocupa 43,17 GiB (46,36 GB) y la memoria pico medida en la prueba de velocidad es de 45,0 GB. El contexto largo incrementa este requisito.
- GPU recomendadas: Apple Silicon con memoria unificada alta; la medición de referencia se hizo en un Apple M5 Max con 128 GB. No hay datos para GPUs NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 64 GB de memoria unificada, aunque con margen limitado para contexto extenso; con 128 GB hay holgura.
- Opciones de despliegue: únicamente `mlx-lm` desde el pull request #2203 (instalación con `pip install "git+https://github.com/dsif2012/mlx-lm@2c56535e8779e7258127d7ea384af87b9e3cdc21"`). Las versiones publicadas de `mlx-lm`, oMLX, LM Studio, llama.cpp y Ollama no pueden cargarlo actualmente.
- Latencia y throughput: 76,3 tok/s de decodificación en el Apple M5 Max citado, con una variación de 76 a 76 tok/s en tres ejecuciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-3bit-MLX (esta variante) | 98,493B lógicos, ~6,7B activos | 1.048.576 tokens en configuración | 76,3 tok/s en M5 Max; sin benchmarks de calidad publicados | mistral-5-ecosystem-open-weight-license | Hugging Face, solo MLX con PR #2203 |
| NemoChonk-Nano-95B-A7B-Preview-4bit-MLX | 98,493B lógicos, ~6,7B activos | 1.048.576 tokens en configuración | 73,1 tok/s en M5 Max; sin benchmarks de calidad publicados | mistral-5-ecosystem-open-weight-license | Hugging Face, solo MLX con PR #2203 |
| NemoChonk-Nano-95B-A7B-Preview-2bit-MLX | 98,493B lógicos, ~6,7B activos | 1.048.576 tokens en configuración | 73,9 tok/s en M5 Max; sin benchmarks de calidad publicados | mistral-5-ecosystem-open-weight-license | Hugging Face, solo MLX con PR #2203 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95,192B en el modelo de lenguaje | 1.048.576 tokens en configuración | No disponible en la información proporcionada | mistral-5-ecosystem-open-weight-license | Hugging Face (revisión `9cd610c`) |

La comparativa se limita a las variantes del mismo modelo base porque no se dispone de datos de otros modelos de la misma categoría en la información proporcionada. La diferencia principal entre las tres cuantizaciones es la memoria: 40,52 GB, 46,36 GB y 55,11 GB de directorio respectivamente, con velocidades de decodificación muy similares (73 a 76 tok/s) porque solo unos 6,7B parámetros están activos por token.

## Limitaciones y advertencias
- Solo texto: el codificador de visión del modelo original se ha omitido, por lo que no puede procesar imágenes.
- Requiere una compilación no fusionada de `mlx-lm` (PR #2203). Las herramientas estándar (mlx-lm publicado, oMLX, LM Studio, llama.cpp, Ollama) no cargan el modelo. Si la versión fusionada cambia el diseño de los pesos, estos ficheros podrían necesitar reconstrucción.
- Cuantización con pérdida: los expertos enrutados pasan de MXFP4 a Affine 3-bit, y no hay benchmarks posteriores que cuantifiquen la degradación de calidad.
- El módulo MTP de 3 tokens está incluido pero ningún runtime MLX lo usa, así que no acelera la decodificación.
- El contexto usable real depende de la memoria disponible, aunque la configuración declare 1.048.576 tokens.
- Riesgo de alucinación y sesgos: no hay información específica publicada para esta variante; al ser una cuantización agresiva de un modelo de razonamiento, conviene validar las salidas en producción.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y debe revisarse antes de cualquier uso comercial; el autor de la cuantización no está afiliado a Mistral AI ni a NVIDIA.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.
- El recuento de parámetros no está verificado por Hugging Face; los datos de tamaño se basan en la configuración y las cabeceras de safetensors publicadas por el autor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/TokenAI-zer/NemoChonk-Nano-95B-A7B-Preview-3bit-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante 2bit: https://huggingface.co/TokenAI-zer/NemoChonk-Nano-95B-A7B-Preview-2bit-MLX
- Variante 4bit: https://huggingface.co/TokenAI-zer/NemoChonk-Nano-95B-A7B-Preview-4bit-MLX
- Licencia: https://huggingface.co/TokenAI-zer/NemoChonk-Nano-95B-A7B-Preview-3bit-MLX/blob/main/LICENSE.md
- Pull request de mlx-lm que añade la arquitectura `nemochonk`: https://github.com/ml-explore/mlx-lm/pull/2203
- Compilación del PR para instalación: https://github.com/dsif2012/mlx-lm
