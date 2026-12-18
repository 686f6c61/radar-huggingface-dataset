# rajveer43/veloxquant-mlx

## Resumen

VeloxQuant-MLX es una biblioteca de código abierto, no un modelo de pesos, desarrollada por rajveer43 y publicada en PyPI bajo licencia MIT. Su propósito es comprimir y cuantizar la caché KV (KV cache) de modelos LLM durante la inferencia en Apple Silicon, integrándose sobre `mlx_lm` y `mlx-vlm` sin modificar el código del modelo. La versión descrita en la model card es la 0.97.0.

El problema que aborda es el crecimiento lineal de la caché KV con la longitud de contexto: para un modelo como Qwen3-4B en bf16, la caché ocupa unos 147.456 bytes por token, lo que equivale a aproximadamente 2,4 GB a 16k tokens y 4,8 GB a 32k tokens. En equipos Mac con 16-24 GB de memoria unificada, este consumo compite con los pesos del modelo, el sistema operativo y otras aplicaciones, limitando la ventana de contexto efectiva.

La biblioteca expone 43 métodos publicados (20 de cuantización, 16 de evicción/mezcla y 7 híbridos) a través de un único objeto de configuración (`KVCacheConfig`), permitiendo comparar enfoques sobre el propio modelo y hardware del usuario. Es relevante ahora porque ofrece una vía práctica para ejecutar contextos largos en hardware de consumo Apple Silicon, un nicho con herramientas de optimización menos maduras que el ecosistema CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: biblioteca de compresión de caché KV para transformers sobre MLX |
| Parametros totales | No disponible (no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | Depende del modelo subyacente y del método de compresión aplicado |
| Tipos de cuantizacion | 20 métodos de cuantización (p. ej. 2-4 bits), 16 de evicción/mezcla y 7 híbridos; 43 métodos en total |
| Idiomas soportados | Inglés (según metadatos de la model card) |
| Licencia | MIT |
| Formato de pesos | No aplica: la biblioteca no incluye pesos; opera sobre modelos MLX existentes (p. ej. mlx-community) |
| Version descrita | 0.97.0 |
| Plataforma | Apple Silicon (M1 y posteriores), macOS |
| Python | >= 3.10 |
| Dependencias | mlx>=0.18, mlx-lm>=0.31.3, numpy>=1.26, scipy>=1.11 |

## Arquitectura y entrenamiento

VeloxQuant-MLX no entrena modelos; es una capa de infraestructura de inferencia. Su arquitectura se organiza en torno a `KVCacheConfig(method=..., bit_width_inlier=...)`, que se pasa a `KVCacheBuilder.for_model(model, config)` para construir una caché por capa. Los métodos entre capas reciben un coordinador. Cada método implementa una subclase de la `KVCache` de `mlx_lm`, sobrescribiendo `update_and_fetch`, `trim`, `state` y `nbytes`.

El paquete se divide en módulos: `veloxquant_mlx.cache` (43 clases de caché y registro de métodos con familia, tier de servicio, madurez y capacidades), `veloxquant_mlx.quantizers` (núcleos algorítmicos: TurboQuant, KIVI, KVQuant, SnapKV, H2O, etc.), `veloxquant_mlx.metal` (kernels Metal para empaquetado de bits, cuantización/decodificación RVQ, KIVI, RaBitQ, VecInfer y selecciones de evicción como SnapKV, H2O, TOVA, PyramidKV, Q-Filters y Keyformer, cada uno con fallback en MLX), `veloxquant_mlx.integration` (parcheo de `mlx_lm` y `mlx-vlm`, plantillas de chat, manejo de caché de prefijos), `veloxquant_mlx.planning` (estimador de memoria y planificador de estrategias para `recommend`/`auto-config`), `veloxquant_mlx.cli` y `veloxquant_mlx.transfer` (transferencia de KV entre modelos).

Un punto técnico destacable y honesto de la documentación: la mayoría de cuantizadores almacenan actualmente K/V de-cuantizados, por lo que su memoria residente iguala la de la caché sin cuantizar; la ratio de compresión describe la representación codificada (contabilidad), no los bytes en memoria. El servidor emite un aviso y el registro etiqueta esos métodos como `accounting_only`. Los métodos medidos por debajo del baseline en dispositivo son `turboquant_rvq` (claves empaquetadas, valores en fp16), `kivi` con `kivi_packed_storage=True` y los métodos de evicción de tokens. Otros métodos (`kvquant`, `palu`, `kvtc`, `amc`, `anchorkv`, `age_tiered`, `tova`, `chunkkv`) aparecen por encima del baseline por retención oculta, en investigación (issue #27).

## Capacidades

- Compresión de caché KV para modelos LLM existentes en MLX, sin modificar el código del modelo.
- 43 métodos seleccionables mediante `KVCacheConfig(method="<id>")`: 20 de cuantización, 16 de evicción/mezcla y 7 híbridos.
- Métodos estables recomendados como punto de partida: `kivi`, `turboquant_rvq` y `snapkv`.
- Integración con `mlx_lm.generate`, `mlx_lm.server` y `mlx-vlm`, incluyendo plantillas de chat y caché de prefijos.
- Kernels Metal optimizados con fallback en MLX para portabilidad.
- Planificador de memoria y estrategia (`recommend`, `auto-config`) para elegir método según el modelo y el hardware.
- CLI con subcomandos: `methods`, `recommend`, `auto-config`, `benchmark`, `serve`, `vlm-serve`, `panel` y `precompute`.
- Transferencia de KV entre modelos (`veloxquant_mlx.transfer`), separada de los 43 métodos.
- Soporte de modelos de visión-lenguaje vía `mlx-vlm` (`vlm-serve`).
- No es un modelo generativo: no tiene capacidades propias de razonamiento, código o tool calling; estas dependen del modelo MLX subyacente.

## Casos de uso

- Ejecución de contextos largos en Mac de consumo: con 16-24 GB de memoria unificada, aplicar `kivi` o `turboquant_rvq` reduce el espacio de la caché KV y permite ventanas de 32k tokens o más donde sin compresión el modelo no cabría junto a los pesos y el sistema operativo.
- Servidor local de inferencia (`mlx_lm.server`): la biblioteca parchea el servidor para usar cachés comprimidas, útil para desplegar un asistente local con reutilización de prefijos de prompt en equipos Apple Silicon.
- Comparación empírica de métodos de compresión: el CLI `benchmark` y el dataset `veloxquant-mlx-benchmarks` permiten evaluar los 43 métodos sobre un modelo y un Mac concretos, algo útil para investigación reproducible en optimización de inferencia.
- Aplicaciones de visión-lenguaje locales: mediante `vlm-serve` y la integración con `mlx-vlm`, se pueden procesar imágenes con contexto extenso en hardware Apple sin salir del equipo.
- Planificación de despliegue: `recommend` y `auto-config` estiman la memoria necesaria y proponen una estrategia de caché adecuada antes de lanzar el modelo, reduciendo el ensayo y error en producción.
- Evaluación de madurez para producción: el registro de métodos expone tier de servicio (`accounting_only`, `not_trimmable`, `crashes`) y madurez, permitiendo filtrar qué métodos son seguros bajo `mlx_lm.server` y cuáles no.
- Transferencia de estado KV entre modelos: el módulo `transfer` permite reutilizar contexto entre ejecuciones o modelos distintos, útil en pipelines con cambio de modelo o de instancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al dataset `rajveer43/veloxquant-mlx-benchmarks` para los números por método, pero no incluye cifras concretas en el texto proporcionado. Sí se indica cualitativamente qué métodos se midieron por debajo del baseline en dispositivo (`turboquant_rvq`, `kivi` con `kivi_packed_storage=True` y los métodos de evicción de tokens) y cuáles por encima (`kvquant`, `palu`, `kvtc`, `amc`, `anchorkv`, `age_tiered`, `tova`, `chunkkv`), sin valores numéricos.

## Requisitos de hardware

- Plataforma obligatoria: Apple Silicon (M1 o posterior) con macOS; no funciona en x86 ni en GPU NVIDIA/AMD.
- Memoria: el consumo depende del modelo MLX subyacente y del método elegido. Como referencia de la propia documentación, la caché KV de Qwen3-4B en bf16 ocupa unos 147.456 bytes por token (≈2,4 GB a 16k tokens, ≈4,8 GB a 32k), que es lo que la biblioteca busca reducir.
- GPU recomendadas: no aplica el catálogo NVIDIA (A100, H100, RTX 4090); el hardware objetivo son chips Apple M1/M2/M3/M4 con memoria unificada de 16-24 GB o superior.
- Cabe en hardware de consumo: sí, ese es su propósito principal (Mac con 16-24 GB de memoria unificada).
- Opciones de despliegue: `mlx_lm.generate`, `mlx_lm.server`, `mlx-vlm`, y el CLI propio (`serve`, `vlm-serve`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. VeloxQuant-MLX no es un modelo sino una biblioteca de compresión de caché KV; no se han proporcionado alternativas comparables en la información disponible. Como referencia contextual, la propia model card menciona que los métodos implementados provienen de publicaciones como TurboQuant, KIVI, KVQuant, SnapKV, H2O, TOVA, PyramidKV, Q-Filters, Keyformer, entre otras, pero no ofrece una comparativa de rendimiento frente a ellas.

## Limitaciones y advertencias

- No contiene pesos: es una biblioteca; requiere un modelo MLX existente (por ejemplo de `mlx-community`) para funcionar.
- Solo Apple Silicon y macOS: no hay soporte para CUDA, ROCm ni CPU x86.
- Advertencia crítica de contabilidad: la mayoría de cuantizadores almacenan K/V de-cuantizados, por lo que la memoria residente iguala la caché sin cuantizar; la ratio de compresión es contable, no real. El registro los marca como `accounting_only`.
- Varios métodos (`kvquant`, `palu`, `kvtc`, `amc`, `anchorkv`, `age_tiered`, `tova`, `chunkkv`) muestran retención oculta de memoria por encima del baseline, en investigación (issue #27); no son aptos para producción sin verificación.
- Algunos métodos no son recortables (`not_trimmable`), lo que impide la reutilización de prefijos de prompt; otros directamente fallan bajo `mlx_lm.server` (`crashes`).
- La compresión de caché introduce pérdida de calidad en la generación; la magnitud depende del método, el bit width y la longitud de contexto, y debe validarse por caso de uso.
- Idiomas: la model card declara únicamente inglés; el soporte multilingüe depende del modelo subyacente, no de la biblioteca.
- Licencia MIT: permisiva para uso comercial, pero las publicaciones subyacentes de cada método pueden tener condiciones propias que conviene revisar.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta y versión 0.97.0: madurez temprana, API susceptible de cambios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rajveer43/veloxquant-mlx
- Repositorio en GitHub: https://github.com/rajveer43/VeloxQuant-MLX
- Paquete en PyPI: https://pypi.org/project/veloxquant-mlx/
- Dataset de benchmarks: https://huggingface.co/datasets/rajveer43/veloxquant-mlx-benchmarks
- Demo (Space): https://huggingface.co/spaces/rajveer43/veloxquant-mlx-demo
- Notas de investigación: RESEARCH.md (en el repositorio de GitHub)
- Issue de auditoría de almacenamiento: https://github.com/rajveer43/VeloxQuant-MLX/issues/27
- Modelos MLX de referencia: https://huggingface.co/mlx-community
- Referencias arXiv citadas en los metadatos: 2402.02750, 2401.18079, 2504.19874, 2404.14469, 2306.14048, 2309.17453, 2510.06175, 2412.19442
