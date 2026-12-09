# TiGa-RCE/LFM2-1.2B-MLX-oQ2.5e

## Resumen

LFM2-1.2B-MLX-oQ2.5e es una cuantizacion mixta del modelo LFM2-1.2B de Liquid AI, publicada por el usuario TiGa-RCE en Hugging Face. El checkpoint original se ha recomprimido mediante la herramienta oQ (oMLX v0.8.6rc1), una tecnica de cuantizacion de precision mixta orientada a Apple Silicon a traves del framework MLX. El resultado ocupa 0,45 GiB en disco con un promedio efectivo de 3,300 bits por peso, lo que permite ejecutar un modelo de 1.170 millones de parametros en hardware con memoria unificada muy limitada.

El modelo base LFM2 pertenece a la familia de modelos compactos de Liquid AI, disenados para inferencia en dispositivo (on-device) con un equilibrio entre calidad y eficiencia. Esta version cuantizada hereda esa orientacion y anade un esquema de cuantizacion por capas: la mayor parte de los pesos se almacena en affine 3-bit con grupo 128 (86,998% de los parametros), mientras que una fraccion menor usa grupos mas finos (64) y precisiones de 4 y 5 bits para preservar capas sensibles.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion mixta aplicada a un modelo pequeno; por otro, advierte de que se trata de una publicacion de terceros con cero descargas y sin model card completa (sin licencia, idiomas ni pipeline declarados), lo que exige cautela antes de usarla en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2 de Liquid AI); detalles exactos no disponibles en la informacion proporcionada |
| Parametros totales | 1.170.340.608 (1,170B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3-bit grupo 128 (86,998%), affine 3-bit grupo 64 (11,468%), affine 4-bit grupo 64 (1,434%), affine 5-bit grupo 64 (0,090%), BF16 (0,011%); promedio efectivo 3,300 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX), libreria mlx |
| Tamano del repo | 0,5 GB (0,450 GiB de pesos, 0,483 GB) |
| Version de cuantizacion | oMLX v0.8.6rc1 (actualizada 2026-12-09) |

## Arquitectura y entrenamiento

La informacion proporcionada no incluye detalles sobre la arquitectura interna del modelo base LFM2-1.2B ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Lo unico documentado es el proceso de cuantizacion: se aplico oQ de oMLX v0.8.6rc1, que asigna precision de forma no uniforme segun la sensibilidad de cada tensor. La distribucion resultante concentra el 86,998% de los pesos logicos en affine 3-bit con grupo 128 (3,25 bits efectivos), reserva affine 3-bit grupo 64 para el 11,468% (3,50 bits efectivos) y eleva a 4-bit y 5-bit grupo 64 un 1,434% y un 0,090% respectivamente (4,50 y 5,50 bits efectivos). Solo el 0,011% permanece en BF16.

Esta estrategia de precision mixta busca minimizar la perdida de calidad en las capas mas sensibles (probablemente embeddings, normalizaciones o proyecciones de salida) mientras comprime agresivamente el resto. El checkpoint se actualizo el 2026-12-09 con la version rc1 de oMLX, y el autor recomienda volver a descargarlo si se tenia una copia anterior. No se documentan innovaciones de decodificacion especulativa, atencion lineal ni otras tecnicas de inferencia en la informacion disponible.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no se detalla en la model card.
- Razonamiento y codigo: no disponible; la model card no documenta capacidades especificas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- Ejecucion en Apple Silicon: capacidad confirmada por el formato MLX y la libreria declarada.

## Casos de uso

- Prototipado rapido en Mac con memoria unificada limitada: el checkpoint de 0,45 GiB permite cargar y probar un modelo de 1,170B en equipos con 8 GB de RAM unificada, ideal para experimentar con pipelines de generacion de texto sin GPU dedicada.
- Aplicaciones de escritorio on-device: al ejecutarse via MLX en Apple Silicon, encaja en herramientas locales que requieren inferencia sin conexion y baja huella de memoria, como asistentes de texto o autocompletado en editores.
- Evaluacion de tecnicas de cuantizacion: sirve como caso de estudio para comparar oQ (precision mixta) frente a cuantizaciones uniformes de 4-bit u 8-bit en terminos de calidad y tamano.
- Filtrado y clasificacion de texto en local: para tareas de etiquetado o moderacion de baja complejidad donde la latencia y el coste de memoria priman sobre la precision maxima.
- Educacion e investigacion: util para demostrar el funcionamiento de modelos cuantizados en MLX y para reproducir experimentos de compresion en entornos academicos con hardware Apple.
- Integracion en scripts de automatizacion ligeros: generacion de resumenes cortos, respuestas plantilla o transformaciones de texto en flujos locales donde no se justifica un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la distribucion de bits y el tamano de almacenamiento; no incluye metricas de calidad (perplejidad, MMLU, HumanEval, GSM8K) ni comparaciones con el modelo original sin cuantizar.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,45-0,6 GB para los pesos; con overhead de runtime MLX, se recomienda al menos 2-4 GB de memoria unificada disponible.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y posteriores) con memoria unificada; el formato MLX no esta pensado para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con chip Apple Silicon; no es compatible de forma nativa con RTX 4090, A100 o H100 sin conversion a otro formato.
- Opciones de despliegue: MLX (libreria declarada) y oMLX; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2-1.2B-MLX-oQ2.5e (este) | 1,170B | no disponible | Mixta 3,300 bits/peso | no disponible | safetensors MLX |
| LFM2-1.2B (original) | 1,170B | no disponible | BF16 | no disponible | no disponible |
| Otros modelos ~1B cuantizados en MLX | ~1B | variable | 4-bit u 8-bit uniforme | variable | safetensors MLX |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La comparacion se limita a parametros, formato y licencia; el contexto, los benchmarks y la calidad relativa no estan documentados.

## Limitaciones y advertencias

- Modelo de terceros: publicado por TiGa-RCE, no por Liquid AI; no hay garantia de fidelidad respecto al checkpoint original.
- Sin licencia declarada: no se especifica licencia, lo que impide confirmar si el uso comercial esta permitido. Verificar la licencia del modelo base LFM2-1.2B antes de cualquier uso en produccion.
- Sin idiomas declarados: no se puede confirmar el soporte multilingue ni la calidad en castellano.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad; el checkpoint no ha sido probado publicamente.
- Cuantizacion agresiva: 3,300 bits/peso promedio implica una perdida de calidad probable frente al modelo en BF16, especialmente en tareas de razonamiento o codigo; no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; sin benchmarks no se puede acotar.
- Dependencia de Apple Silicon: el formato MLX limita el despliegue a hardware Apple; no es portable a CUDA sin conversion.
- Actualizacion reciente: el autor recomienda re-descargar la version del 2026-12-09; copias anteriores pueden diferir en la distribucion de bits.
- Sin pipeline declarado: la ausencia de pipeline en Hugging Face puede complicar la integracion automatica con librerias estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TiGa-RCE/LFM2-1.2B-MLX-oQ2.5e
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
- Modelo base LFM2 de Liquid AI: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
