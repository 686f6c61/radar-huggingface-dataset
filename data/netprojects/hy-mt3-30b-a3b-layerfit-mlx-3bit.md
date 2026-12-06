# netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-3bit

## Resumen

Hy-MT3-30B-A3B-LayerFit-MLX-3bit es una cuantización de 3 bits del modelo de traducción tencent/Hy-MT3-30B-A3B, publicada por NetProjects (Paris Michalas) para su ejecución en Apple Silicon mediante la librería MLX. El modelo base es el modelo de traducción más potente de Tencent dentro de la familia Hy-MT3, con soporte de aproximadamente 100 idiomas y una arquitectura de mezcla de expertos (MoE) de 30.000 millones de parámetros totales y unos 3.000 millones activos por token.

La particularidad de esta build es el método LayerFit, una búsqueda por capas que asigna presupuesto de bits de forma no uniforme: mide cuánto degrada la cuantización a cada componente (expertos, experto compartido, atención, embeddings y cabeza de salida) y concentra los bits donde más aportan, manteniendo el mismo tamaño total que una cuantización estándar de 3 bits. Según el autor, esto eleva la coincidencia top-1 con bf16 del 81,5% al 86,1% y reduce el error KL un 39%.

Es relevante porque permite ejecutar un modelo de traducción multilingüe de 30B en Macs con 18 GB de memoria unificada, un escenario antes reservado a modelos mucho más pequeños o a cuantizaciones de menor calidad. El repositorio ocupa 13,2 GB e incluye una implementación propia de la arquitectura `hy_v3` en MLX, ya que mlx-lm todavía no la incorpora de serie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`hy_v3`), implementación MLX incluida en el repo (`hy_v3.py`) |
| Parametros totales | 30.064.725.888 (30B) |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | no disponible (la model card permite hasta 4.096 tokens nuevos de generación) |
| Tipos de cuantizacion | 3 bits con precisión mixta por capas (LayerFit); el router se mantiene en float32 sin cuantizar |
| Idiomas soportados | ~100 idiomas (según la model card del build); lista concreta no disponible |
| Licencia | Apache-2.0 (fichero LICENSE.txt de Tencent, sin modificar) |
| Formato de pesos | safetensors (MLX), repositorio de 13,2 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con unos 30B de parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por paso de decodificación frente a un denso de tamaño equivalente. La arquitectura se identifica como `hy_v3` y no está soportada nativamente por mlx-lm, por lo que el repositorio incluye una implementación propia en MLX (`hy_v3.py`) referenciada desde `config.json`; es necesario activar `trust_remote_code`.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: no se detallan el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La intervención de NetProjects se limita a la cuantización: LayerFit mide la sensibilidad de cada bloque (expertos, experto compartido, atención, embeddings y cabeza de salida) y distribuye el presupuesto de bits de forma no uniforme dentro del mismo tamaño objetivo. El router de la MoE permanece en float32 y no se cuantiza, lo que preserva la calidad del enrutamiento. La receta exacta de asignación de bits se publica en `layerfit-recipe.json`.

## Capacidades

- Traducción multilingüe en torno a 100 idiomas, con prompts de traducción que cubren griego, chino, japonés, alemán, francés, español, árabe y ruso, además de traducción desde griego y chino hacia inglés.
- Generación de texto condicionada por prompt de instrucciones, orientada a tareas de traducción con formato de salida controlado (solo el resultado traducido).
- Salida de hasta 4.096 tokens nuevos por generación según los ajustes recomendados por Tencent.
- Ejecución en Apple Silicon mediante MLX, con pesos en safetensors y decodificación estándar de mlx-lm.
- Soporte de tool calling, function calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Traducción de documentación técnica en local: el modelo traduce pasajes largos entre decenas de idiomas en un Mac con 18 GB de memoria unificada, sin enviar contenido a servicios externos, lo que encaja en flujos con requisitos de confidencialidad.
- Localización de productos de software: se puede integrar en un pipeline que reciba cadenas de interfaz y devuelva traducciones con el formato de salida restringido que el modelo ya maneja en sus prompts de referencia.
- Traducción de correspondencia y textos administrativos: con temperatura 0,7 y top_p 1,0, el modelo produce salidas estables para documentos de extensión media, y la coincidencia del 94,6% con bf16 en posiciones medidas reduce la necesidad de revisión manual.
- Prototipado e investigación en traducción automática: al ser una build MLX con licencia Apache-2.0 y receta de cuantización publicada, sirve para experimentar con precisión mixta por capas y medir el impacto de la cuantización en la calidad de traducción.
- Procesamiento por lotes en estaciones de trabajo Mac: el tamaño de 13,2 GB permite mantener el modelo cargado y procesar colas de traducción en segundo plano en equipos con 18-24 GB de memoria.
- Evaluación comparativa de cuantizaciones: el repositorio incluye builds de 3, 4, 6 y 8 bits del mismo modelo base, lo que facilita comparar calidad y huella de memoria en un mismo entorno de ejecución.
- Traducción de contenido multilingüe para comunidades: al cubrir alrededor de 100 idiomas, puede emplearse para traducir material divulgativo a idiomas menos representados en otros modelos, siempre que se valide la calidad por idioma.

## Benchmarks y rendimiento

| Prueba | Coincidencia top-1 con bf16 | Error (KL) |
|---|---|---|
| Cuantización estándar de 3 bits (mismos bits en todas las capas) | 81,5% | 0,3768 |
| LayerFit 3 bits (esta build) | 86,1% | 0,2313 (39% menor) |

Datos adicionales aportados por el autor: en los 10 prompts de traducción usados para todas sus builds de Hy-MT3, esta build supera 10/10 y elige el mismo siguiente token que bf16 en el 94,6% de 204 posiciones. Las mediciones se realizaron en un MacBook Pro M5 Max el 27 de noviembre de 2026 con mlx-lm 0.32. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la información disponible.

## Requisitos de hardware

- Memoria recomendada por el autor: 18 GB de memoria unificada en Mac (frente a 24 GB para la build de 4 bits de 16,9 GB).
- Tamaño en disco: 13,2 GB.
- GPU recomendadas: Apple Silicon; las pruebas se hicieron en un MacBook Pro con chip M5 Max. El soporte en GPU NVIDIA no está contemplado en esta build, que depende de MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos 18 GB de memoria unificada; no está pensada para GPUs discretas convencionales.
- Opciones de despliegue: mlx-lm (versión >= 0.32.2) con `trust-remote-code`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-30B-A3B-LayerFit-MLX-3bit | 30B totales, ~3B activos | no disponible | 3 bits LayerFit, 13,2 GB | Apache-2.0 | Hugging Face, MLX |
| Hy-MT3-30B-A3B-LayerFit-MLX-4bit | 30B totales, ~3B activos | no disponible | 4 bits LayerFit, 16,9 GB | Apache-2.0 | Hugging Face, MLX |
| Hy-MT3-30B-A3B-MLX-6bit / 8bit | 30B totales, ~3B activos | no disponible | 6 y 8 bits estándar | Apache-2.0 | Hugging Face, MLX |
| tencent/Hy-MT3-30B-A3B (base) | 30B totales, ~3B activos | no disponible | bf16 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 3 bits introduce degradación medible: la coincidencia top-1 con bf16 es del 86,1%, por lo que aproximadamente una de cada siete decisiones de token difiere del modelo original.
- El modelo está especializado en traducción; no se documentan capacidades de razonamiento general, código, matemáticas, tool calling ni agentes, y no deberían asumirse.
- Requiere `trust-remote-code` y una implementación de arquitectura no incluida en mlx-lm, lo que añade superficie de riesgo y dependencia del código del repositorio.
- La lista concreta de idiomas soportados no está disponible; la cifra de ~100 idiomas proviene de la model card del build y debe validarse por par de idiomas antes de usarla en producción.
- No se publican métricas de calidad de traducción (BLEU, COMET, chrF) ni evaluaciones de sesgo o alucinación; las pruebas del autor se limitan a 10 prompts y 204 posiciones.
- Licencia Apache-2.0 permite uso comercial, pero el fichero LICENSE.txt es el de Tencent y debe revisarse junto con el NOTICE de la conversión; LayerFit es una marca registrada de NetProjects y el proyecto no está afiliado a Tencent.
- El rendimiento está atado al ecosistema MLX y Apple Silicon; no hay builds equivalentes para CUDA en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Build de 4 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Hy-MT3-30B-A3B-MLX-8bit
- Colección de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- NetProjects: https://netprojects.com
