# zviratko/Qwen4-35B-A3B-Uncensored-oQ6e-mtp

## Resumen

`zviratko/Qwen4-35B-A3B-Uncensored-oQ6e-mtp` es una cuantización de 6 bits en formato MLX del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, un derivado sin censura (fine-tune orientado a eliminar rechazos y restricciones de alineamiento) de la familia Qwen4 con arquitectura MoE. El autor, `zviratko`, ha aplicado la herramienta oMLX tras el arreglo de cuantización del PR #6207 y ha trasplantado la cabeza MTP (multi-token prediction) actualizada del modelo stock upstream `Qwen/Qwen4-35B-A3B` en el commit `e45bb95`.

El modelo declara 35B en el nombre (parámetros activos, dado el sufijo A3B) pero los pesos reales del repositorio suman 56.823.261.843 parámetros totales, lo que es coherente con una arquitectura MoE de 35B activos sobre un total cercano a 57B. Está pensado para ejecutarse en hardware Apple Silicon mediante MLX, no en GPUs CUDA convencionales, lo que restringe su despliegue a entornos macOS con memoria unificada.

Su relevancia es doble: por un lado, ofrece una variante cuantizada a 6 bits de un modelo sin censura con decodificación especulativa vía MTP; por otro, es un artefacto muy reciente (creado en diciembre de 2026) con cero descargas y cero likes, sin model card sustantiva más allá de la nota técnica sobre la sustitución de la cabeza MTP. La información disponible sobre capacidades, entrenamiento y benchmarks es prácticamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Qwen4, con cabeza MTP (multi-token prediction); tag `qwen4_moe` |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | 35B (deducido del nombre `35B-A3B`; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (`oQe`, esquema oMLX con bits y group sizes por módulo e imatrix) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), librería `mlx` |
| Tamano del repo | 62,3 GB |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored |
| Herramienta de cuantizacion | oMLX (tras PR #6207) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) de la familia Qwen4, identificado por el tag `qwen4_moe`, con una cabeza MTP (multi-token prediction) que permite decodificación especulativa y por tanto acelerar la generación. El repositorio es una cuantización, no un entrenamiento: el autor aplicó oMLX para cuantizar a 6 bits el modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored` y después sustituyó todos los tensores `mtp.*` por la versión re-cuantizada de la cabeza stock actualizada de `Qwen/Qwen4-35B-A3B` en el commit `e45bb95` ("Update MTP weights (1207)"), manteniendo los mismos bits por módulo, group sizes e imatrix original. Según la model card, la cabeza del modelo fuente era byte-idéntica a la cabeza stock anterior, por lo que el intercambio es equivalente. El tronco (trunk) no se modificó.

No hay información sobre el número de tokens de entrenamiento, composición del dataset, ni si el modelo base pasó por RLHF, DPO u otras etapas de alineamiento. El calificativo "Uncensored" sugiere que el fine-tune del modelo base eliminó total o parcialmente los rechazos y el alineamiento de seguridad, pero no se detalla la metodología.

## Capacidades

- Generación de texto autoregresiva, con decodificación especulativa acelerada por la cabeza MTP.
- Razonamiento y conversación multi-turno (heredado de la familia Qwen4; sin confirmación explícita en la model card).
- Generación de código y matemáticas: capacidad esperable en la familia Qwen4, pero no documentada en este repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo "uncensored": el fine-tune del modelo base está orientado a reducir rechazos y restricciones de contenido; el alcance exacto no está documentado.
- Ejecución en Apple Silicon vía MLX; no compatible de forma nativa con CUDA.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el formato MLX y la cuantización a 6 bits permiten ejecutar un MoE de ~57B parámetros totales en equipos Apple Silicon de gama alta, algo inviable en FP16 en la mayoría de estaciones de trabajo.
- Aceleración de generación con MTP: la cabeza de predicción multi-token actualizada permite decodificación especulativa, útil en aplicaciones interactivas donde la latencia por token importa (chat, autocompletado).
- Investigación sobre alineamiento y censura: al ser un derivado "uncensored", sirve para estudiar el comportamiento de modelos sin salvaguardas y comparar respuestas frente al modelo stock.
- Experimentación con cuantización oMLX: el repositorio documenta un flujo concreto (PR #6207, trasplante de cabeza MTP) que resulta útil como referencia para quienes cuantizan modelos MoE con cabezas auxiliares.
- Prototipado de pipelines de generación de texto en local sin dependencia de la nube, aprovechando el tamaño del repo (62,3 GB) para despliegue en disco local.
- Evaluación de decodificación especulativa: comparar throughput con y sin MTP sobre el mismo tronco para medir la ganancia real en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 62,3 GB en 6 bits, por lo que se necesita al menos ~64 GB de memoria unificada para cargar los pesos, más overhead para contexto y caché KV.
- Hardware objetivo: Apple Silicon con MLX (serie M, con 64 GB o más de memoria unificada recomendable; 96 GB o 128 GB para contexto largo).
- GPU CUDA (A100, H100, RTX 4090): no soportadas de forma nativa por este artefacto, que es específico de MLX. Un RTX 4090 (24 GB) no puede cargar los pesos.
- Cabe en consumer GPU: no en el sentido habitual (CUDA); sí en Mac con memoria unificada suficiente.
- Opciones de despliegue: MLX (`mlx-lm`), dado que la librería declarada es `mlx`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la presencia de MTP sugiere mejora en decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| zviratko/Qwen4-35B-A3B-Uncensored-oQ6e-mtp | 56,8B totales / 35B activos | no disponible | 6 bits (oQe) | no disponible | MLX safetensors |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | completa (sin cuantizar) | no disponible | safetensors |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | completa | no disponible | safetensors |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, formato y esquema de cuantización.

## Limitaciones y advertencias

- Modelo "uncensored": el fine-tune del que deriva está orientado a eliminar rechazos y salvaguardas, lo que implica riesgo elevado de generar contenido dañino, ofensivo o ilegal; no apto para producción sin filtros externos.
- Riesgo de alucinación: no evaluado; sin benchmarks ni documentación de fiabilidad.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; verificar antes de cualquier despliegue productivo.
- Idiomas y contexto no documentados: no se puede planificar su uso multilingüe ni con ventanas largas sin validación empírica.
- Artefacto con cero descargas y cero likes: sin validación comunitaria; la calidad de la cuantización y del trasplante de la cabeza MTP no está verificada por terceros.
- Dependencia de MLX: no ejecutable en CUDA sin conversión adicional; limita el despliegue a ecosistema Apple.
- Tamaño de 62,3 GB: requiere hardware con memoria unificada amplia y almacenamiento suficiente; inviable en portátiles de gama media.
- El autor declara que el tronco no se modificó y que el intercambio de cabeza MTP es "like-for-like", pero no aporta métricas que lo confirmen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo stock upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de la cabeza MTP actualizada: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Referencia al PR de cuantización oMLX #6207: no disponible como enlace directo en la información proporcionada.
