# zaycker/Inkling-2-Mini-Unbound-v3.1-pi-adapted-oQ4h-mtp

## Resumen

Inkling-2-Mini-Unbound-v3.1-pi-adapted-oQ4h-mtp es una cuantizacion mixta de 4-5 bits del checkpoint Inkling-2-Mini-Unbound-v3.1-pi-adapted, publicada por el usuario zaycker en Hugging Face. El modelo resultante combina 26.707B parametros logicos en un peso de 15.581 GiB (16.730 GB), con un promedio efectivo de 5.011 bits por peso, y esta empaquetado en formato MLX para ejecucion en Apple Silicon.

La ficha se centra en la variante cuantizada: no se dispone de informacion sobre el modelo base original (autor, arquitectura interna, datos de entrenamiento o licencia). La relevancia actual de esta publicacion radica en que permite ejecutar un modelo de ~26.7B parametros con un footprint de ~16 GB en hardware Apple, gracias a la combinacion de NVFP4, trellis de 4 y 5 bits, affine de 8 bits y capas residuales en BF16/FP32.

El repo incluye tambien un modulo de vision de 0.318B parametros (0.593 GiB), lo que indica que el checkpoint soporta entrada multimodal, aunque no se detallan las capacidades concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (transformer con bucle recurrente, segun el tag del repo); detalles internos no disponibles |
| Parametros totales | 26.707B logicos (26.388B en el modelo de lenguaje + 0.318B en vision) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: NVFP4 grupo 16, trellis 4-bit row scale, trellis 5-bit row scale, affine 8-bit grupo 64, BF16 y FP32; promedio efectivo 5.011 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX); tamano del repo 16.8 GB |

Distribucion de bits por peso:

| Formato de almacenamiento | Pesos logicos | Porcentaje | Almacenamiento | Bits/peso efectivos |
|---|---|---|---|---|
| NVFP4, grupo 16 | 20.384B | 76.327% | 10.679 GiB | 4.50 |
| Trellis 4-bit, row scale | 3.058B | 11.449% | 1.431 GiB | 4.02 |
| Trellis 5-bit, row scale | 1.019B | 3.816% | 0.596 GiB | 5.02 |
| Affine 8-bit, grupo 64 | 1.572B | 5.887% | 1.556 GiB | 8.50 |
| BF16 | 0.637B | 2.387% | 1.187 GiB | 16.00 |
| FP32 | 0.036B | 0.133% | 0.133 GiB | 32.00 |
| Total | 26.707B | 100% | 15.581 GiB | 5.011 |

## Arquitectura y entrenamiento

El tag `inkling2_loop` sugiere una arquitectura tipo transformer con bucles recurrentes sobre bloques, pero la model card no documenta la estructura interna, el numero de capas, las dimensiones ocultas ni el mecanismo de atencion. Tampoco se especifica si se trata de un modelo denso o MoE, aunque el recuento de parametros activos no aparece en la informacion disponible.

No hay datos sobre el entrenamiento del modelo base: ni numero de tokens, ni composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruction tuning. La variante publicada es exclusivamente un proceso de cuantizacion post-entrenamiento realizada con oQ (oMLX v0.8.6rc2), que asigna precision variable por tensor segun su sensibilidad: la mayoria de los pesos (76.3%) se almacenan en NVFP4 con grupo 16, mientras que capas criticas se conservan en trellis de 4/5 bits, affine de 8 bits o BF16/FP32. La model card indica que la version se re-cuantizo el 2026-12-16 y recomienda descargarla de nuevo si se tenia una copia anterior.

## Capacidades

- Generacion de texto autoregresiva (inferida de la presencia de un modelo de lenguaje de 26.388B parametros).
- Procesamiento de imagenes: el checkpoint incluye un modulo de vision de 0.318B parametros, lo que implica soporte multimodal, aunque no se detallan tareas concretas.
- Razonamiento, codigo, matematicas y capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (thinking): no disponible.
- El sufijo `mtp` en el nombre del repo podria referirse a multi-token prediction, pero no se confirma en la documentacion.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado en MLX con 15.581 GiB de almacenamiento, lo que permite ejecutar un modelo de ~26.7B parametros en equipos con 16 GB o mas de memoria unificada (MacBook Pro M-series, Mac Studio), sin depender de GPU CUDA.
- Prototipado de aplicaciones multimodales: al incluir un modulo de vision de 0.318B parametros, se puede usar para tareas que combinen imagen y texto (descripcion, VQA) en un entorno local sin exponer datos a servicios externos.
- Evaluacion de tecnicas de cuantizacion: el repo documenta en detalle la distribucion de bits por tensor (NVFP4, trellis, affine, BF16), lo que lo convierte en una referencia util para investigar el impacto de la cuantizacion mixta en modelos de ~27B.
- Despliegue en entornos con restricciones de memoria: con 16.8 GB de repo, cabe en estaciones de trabajo con 24-32 GB de RAM unificada, permitiendo servir el modelo a baja concurrencia para tareas de generacion de texto y analisis de imagenes.
- Experimentacion con arquitecturas recurrentes: el tag `inkling2_loop` sugiere un diseno con bucles; el checkpoint sirve para estudiar el comportamiento de este tipo de arquitecturas bajo cuantizacion agresiva.
- Integracion en pipelines MLX: al usar la libreria `mlx`, el modelo se puede cargar directamente en scripts Python con `mlx_lm` o `mlx-vlm` (para la parte de vision) en flujos de generacion por lotes o servidores locales tipo `mlx_lm.server`.
- Base para fine-tuning o adaptaciones: el sufijo `pi-adapted` sugiere que el checkpoint ya incorpora alguna adaptacion; puede servir como punto de partida para tareas especificas, siempre que se verifique la licencia (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~16 GB para los pesos en cuantizacion mixta (15.581 GiB de almacenamiento); se recomienda al menos 20-24 GB de memoria unificada para incluir cache KV y overhead de ejecucion.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 series) con memoria unificada de 24 GB o superior; no aplica CUDA porque el formato es MLX.
- Compatibilidad con GPU de consumo: si cabe en MacBook Pro de 24-32 GB; no es directamente ejecutable en RTX 4090 ni otras GPU NVIDIA sin conversion previa del formato.
- Opciones de despliegue: `mlx_lm` (texto), `mlx-vlm` (multimodal), `mlx_lm.server` para servidor HTTP local; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes del modelo base (arquitectura, contexto, benchmarks, licencia) para establecer una comparativa fiable con alternativas de la misma categoria. Comparar solo por tamano (~26.7B parametros, ~16 GB cuantizado) no permitiria evaluar rendimiento ni calidad.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3.1-pi-adapted-oQ4h | 26.707B logicos | no disponible | no disponible | MLX safetensors | Cuantizacion mixta 5.011 bits/peso |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | Sin datos del modelo base para emparejar |

## Limitaciones y advertencias

- La model card no proporciona informacion sobre el modelo base: autor original, dataset, arquitectura detallada, contexto, idiomas ni licencia.
- La licencia no esta especificada, por lo que no se puede confirmar si se permite uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- El checkpoint esta en formato MLX, lo que limita su ejecucion a hardware Apple Silicon; no es directamente compatible con vLLM, llama.cpp ni Ollama.
- La cuantizacion mixta a 5.011 bits/peso promedio (con 76.3% de pesos en NVFP4) puede degradar la calidad respecto al modelo original en tareas sensibles a precision (matematicas, codigo, razonamiento largo); no se aportan evaluaciones que lo cuantifiquen.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- El sufijo `mtp` y el tag `inkling2_loop` no estan documentados; no se confirma si el modelo implementa multi-token prediction ni el comportamiento exacto del bucle recurrente.
- El repo ocupa 16.8 GB; la descarga y carga requieren espacio en disco y memoria suficientes.
- No se documenta si el modulo de vision esta cuantizado con la misma receta o si mantiene precision completa; la tabla indica 0.593 GiB para 0.318B parametros, lo que sugiere ~16 bits/peso (BF16), pero no se confirma.
- La model card advierte que la version se re-cuantizo el 2026-12-16; copias anteriores pueden diferir.

## Enlaces

- Hugging Face: https://huggingface.co/zaycker/Inkling-2-Mini-Unbound-v3.1-pi-adapted-oQ4h-mtp
- Repositorio de la herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
