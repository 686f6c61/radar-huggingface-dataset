# Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed

## Resumen

Inkling-2-Mini-MTPLX-Bare-Speed es un paquete cuantizado del modelo Inkling-2-Mini de Thinking Machines Lab, distribuido por el usuario Youssofal para ejecutarse en Apple Silicon mediante MTPLX, una app y CLI de inferencia local para macOS. El modelo base es un MoE de 26.400 millones de parámetros totales con 3.400 millones activos por token, orientado a programación, agentes e imágenes, con una ventana de contexto de hasta 1M de tokens según la model card del autor. Este paquete concreto aplica cuantización de 4 bits en atención, cabeza de salida y embeddings, y mantiene los pesos NVFP4 oficiales en las capas de expertos 0 a 19, recodificando las capas 20 a 23 de MXFP8 a NVFP4.

La relevancia de este paquete radica en que incorpora decodificación especulativa mediante la cabeza de borrador propia del modelo (multi-token prediction), de modo que MTPLX propone varios tokens y los verifica en una sola pasada del modelo completo, preservando la distribución del modelo original. El paquete incluye la torre de visión completa, por lo que puede procesar capturas de pantalla, diagramas y fotografías. El tamaño de descarga es de 16,0 GB y el repo ocupa 31,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con torre de visión; cuantización NVFP4 y 4 bits |
| Parametros totales | 26.400 millones (26.4B), según la model card del autor |
| Parametros activos | 3.400 millones (3.4B) por token |
| Longitud de contexto | Hasta 1M de tokens (según la model card del autor) |
| Tipos de cuantizacion | NVFP4 (expertos), 4 bits en grupos de 64 (atención, cabeza de salida, embeddings), 8 bits (etiqueta del repo), FP16 (build para M1/M2) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería mtplx) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de tipo mixture of experts con 26.400 millones de parámetros totales y 3.400 millones activos por token, según los datos de la model card. Incorpora una torre de visión completa que permite entrada de imagen y texto (pipeline image-text-to-text). El paquete Bare Speed aplica una cuantización mixta: las capas de expertos 0 a 19 conservan los pesos NVFP4 oficiales, las capas 20 a 23 se recodifican de MXFP8 a NVFP4, y las proyecciones de atención, la cabeza de salida y los embeddings usan pesos de 4 bits en grupos de 64, con calibración offline de activaciones (activation-aware rounding) en las proyecciones de atención y la cabeza de salida, además de una base de Hadamard con signo plegada offline en las proyecciones y tablas de atención relativa.

El modelo base emplea multi-token prediction (MTP): una cabeza de borrador propia que MTPLX usa para decodificación especulativa, proponiendo varios tokens que se verifican en una sola pasada del modelo completo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Según las mediciones del autor, el paquete mantiene el mismo token top en 239 de 256 posiciones (93,4%) tras un prompt de 4.142 tokens, con una divergencia KL media de 0,0297 frente a los pesos oficiales, y una pérdida de +0,0109 nats por token (error estándar 0,0040) en 6.140 tokens de código y prosa reales.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (etiquetas think) según las etiquetas del repo.
- Generación de código: supera 6 de 6 pruebas ejecutables de programación (3 tareas, 2 semillas cada una, temperatura 1.0) según el autor.
- Comprensión de imágenes: lee capturas de pantalla, diagramas y fotografías; en una prueba leyó el nombre de un test fallido y ambos contadores.
- Tool calling / function calling: en una prueba de turno de llamada a herramienta, invocó la herramienta solicitada con la ciudad indicada por el usuario.
- Soporte de agentes y razonamiento multi-paso (etiquetas agent y multi-step reasoning en el repo).
- Decodificación especulativa mediante multi-token prediction (MTP) con la cabeza de borrador del propio modelo.
- Capacidades multilingües: no disponible (los idiomas no están especificados).

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar y verificar código en el propio equipo gracias a sus 3.400 millones de parámetros activos y a la decodificación especulativa, que en las pruebas del autor alcanza 128,8 tok/s en pico sobre un MacBook Pro M5 Max.
- Revisión de capturas de pantalla y errores de test: la torre de visión completa permite leer el nombre de un test y sus contadores directamente de una captura, integrándose en flujos de depuración.
- Agentes con tool calling: el modelo invoca herramientas con los parámetros indicados por el usuario, adecuado para automatizaciones multi-paso en local.
- Conversaciones largas con contexto extenso: la ventana de hasta 1M de tokens permite mantener sesiones de código o documentación extensas sin truncar, aunque la latencia aumenta con el prefill.
- Procesamiento de diagramas y documentación técnica: al aceptar imagen y texto, puede extraer información de diagramas de arquitectura o documentación escaneada.
- Despliegue en estaciones de trabajo Apple Silicon: con 16,0 GB de descarga y 18,3 GiB de memoria pico sirviendo un prompt de 4.142 tokens, cabe en Macs de 24 GB o más (M3, M4, M5) y en M1/M2 de 32 GB o más con el build FP16.

## Benchmarks y rendimiento

Datos medidos por el autor en MTPLX 2.13 (22 de noviembre de 2026) sobre un MacBook Pro M5 Max con 128 GB, sampler del modelo (temperatura 1.0, top-p 1.0, top-k desactivado), con los pesos iniciales del paquete antes de la calibración de activaciones y la actualización de la base de Hadamard:

| Prueba | Resultado |
|---|---|
| Velocidad de decodificación en pico (128 tokens, prompt de 4.142 tokens en caché, `mtplx serve`) | 128,8 tok/s |
| Primer token en prompt nuevo de 4.142 tokens (media de 3 ejecuciones) | 1,69 s (mín. 1,62, máx. 1,72); prefill a 2.466 tok/s |
| Ruta de código de M3/M4 (forzada en el mismo M5 Max) | 106,1 tok/s; primer token de seguimiento en 0,06 s |
| Mismo token top que los pesos oficiales (256 posiciones tras prompt de 4.142 tokens) | 239 de 256 (93,4%); divergencia KL media 0,0297 |
| Pérdida en 6.140 tokens de código y prosa reales frente a pesos oficiales | +0,0109 nats por token (error estándar 0,0040) |
| Pruebas ejecutables de código (3 tareas, 2 semillas, temperatura 1.0) | 6 de 6 aprobadas |
| Captura de pantalla de un test fallido | leyó el nombre del test y ambos contadores |
| Turno de llamada a herramienta | invocó la herramienta solicitada con la ciudad indicada |
| Memoria pico sirviendo un prompt de 4.142 tokens | 18,3 GiB |

Comparativa de motores del autor (23 de noviembre de 2026, mismo M5 Max de 128 GB, un stream, sampler del modelo, medias de 2 a 9 ejecuciones):

| Prueba (pesos oficiales, 20,2 GB) | MTPLX 2.13.2 | mlx-serve 26.11.4 pre-release | oMLX 0.8.3 |
|---|---:|---:|---:|
| Prompt de código de 4.142 tokens: primera petición tras carga | 96,2 | 79,0 | 62,9 |
| Prompt de código de 4.142 tokens: petición repetida | 90,5 | 73,9 | 57,6 |
| Prompt corto de 558 tokens | 75,0 | 72,3 | 56,8 |
| Respuesta larga de 1.500 tokens | 78,1 | 70,1 | 53,0 |
| Media de las cuatro pruebas | 85,0 | 73,8 | 57,6 |

| Prueba (cada motor con su paquete rápido: MTPLX Optimized Speed 17,2 GB, mlx-serve 8-bit 18,7 GB, oMLX oQ4e 16,9 GB) | MTPLX 2.13.2 | mlx-serve 26.11.4 pre-release | oMLX 0.8.3 |
|---|---:|---:|---:|
| Prompt de código de 4.142 tokens: primera petición tras carga | 97,7 | 83,2 | 66,3 |
| Prompt de código de 4.142 tokens: petición repetida | 101,2 | 85,6 | 74,9 |
| Prompt corto de 558 tokens | 95,0 | 90,5 | 69,8 |
| Respuesta larga de 1.500 tokens | 94,6 | 83,5 | 64,7 |
| Media de las cuatro pruebas | 97,1 | 85,7 | 68,9 |

El autor señala que MTPLX queda por detrás en tiempo al primer token sobre los pesos oficiales con un prompt nuevo de 4.142 tokens (la model card se corta en ese punto).

## Requisitos de hardware

- Memoria: el paquete se ofrece en M3, M4 y M5 con 24 GB o más (de MacBook Air a Mac Studio); los M1 y M2 con 32 GB o más usan el build FP16.
- Memoria pico medida: 18,3 GiB sirviendo un prompt de 4.142 tokens.
- Descarga: 16,0 GB (paquete Bare Speed); el repo ocupa 31,4 GB.
- GPU: exclusivo de Apple Silicon (M3, M4, M5; M1/M2 con FP16). No hay soporte indicado para GPU NVIDIA o AMD.
- Despliegue: MTPLX (app y CLI, `mtplx serve`); el autor compara con mlx-serve y oMLX como motores alternativos sobre MLX.
- Rendimiento estimado: 128,8 tok/s en pico en M5 Max; 106,1 tok/s en la ruta de M3/M4; prefill a 2.466 tok/s; primer token de 1,69 s en prompt de 4.142 tokens. Sesiones largas en un Mac caliente rinden menos que el pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-MTPLX-Bare-Speed | 26,4B totales / 3,4B activos | Hasta 1M tokens | 97,1 tok/s de media con su paquete rápido en M5 Max | Apache 2.0 | Hugging Face (mtplx) |
| Inkling-2-Mini (pesos oficiales, vía mlx-serve) | 26,4B totales / 3,4B activos | Hasta 1M tokens | 85,7 tok/s de media con su paquete 8-bit | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (pesos oficiales, vía oMLX) | 26,4B totales / 3,4B activos | Hasta 1M tokens | 68,9 tok/s de media con su paquete oQ4e | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos frente a otros modelos de la misma categoría (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- El paquete es específico de Apple Silicon y de la librería MTPLX; no es ejecutable en GPU NVIDIA ni en entornos Linux estándar sin conversión.
- Las cifras de rendimiento proceden del autor y se midieron sobre un M5 Max de 128 GB con presión térmica nominal; en sesiones largas o con el Mac caliente la velocidad baja del pico.
- La calibración de activaciones y la base de Hadamard plegada no estaban aplicadas en los pesos iniciales con los que se midieron los benchmarks de 22 de noviembre de 2026.
- La cuantización de 4 bits introduce divergencia respecto a los pesos oficiales: 93,4% de coincidencia en el token top y +0,0109 nats por token de pérdida.
- No hay datos sobre sesgos, idiomas soportados ni evaluación de alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el paquete deben cumplir las condiciones de sus respectivos repositorios.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- La model card del autor está truncada en la sección de comparativas de motores, por lo que faltan datos sobre el tiempo al primer token frente a mlx-serve y oMLX.

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed
- MTPLX: https://mtplx.com
- Página del modelo en MTPLX: https://mtplx.com/models/inkling-2-mini/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: thinkingmachines/Inkling-2-Mini (referenciado en la model card; sin URL directa en la información proporcionada)
- Resultado de búsqueda web no relacionado con el modelo (puentes cripto): https://symbiosis.finance/blog/best-crypto-bridges-2025-top-cross-chain-bridge-solutions-for-defi
