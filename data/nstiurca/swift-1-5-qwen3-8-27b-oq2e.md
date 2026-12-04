# nstiurca/Swift-1.5-Qwen3.8-27b-oQ2e

## Resumen

Swift-1.5-Qwen3.8-27b-oQ2e es una cuantizacion mixta del modelo Qwen3.8 de 27.000 millones de parametros, publicada por el usuario nstiurca en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una compresion del checkpoint original mediante oQ (oMLX v0.8.4), una herramienta de cuantizacion de precision mixta orientada al ecosistema MLX de Apple. El resultado es un checkpoint de 11,5 GB con un promedio efectivo de 3,368 bits por peso, lo que lo hace viable en equipos con memoria unificada relativamente modesta.

El modelo conserva la arquitectura del Qwen3.8 original, un transformer denso de 27.357 millones de parametros que incluye un componente de vision de 0,461B. La cuantizacion combina bloques afines de 2, 3 y 5 bits con distintos tamanos de grupo, ademas de una pequena porcion en BF16 (1,694% de los pesos), una estrategia que busca preservar la calidad de las capas mas sensibles mientras reduce drasticamente el peso de las demas.

Es relevante ahora porque demuestra que es posible llevar un modelo de casi 30B a un tamano manejable en hardware de consumo Apple Silicon, manteniendo una parte del modelo en mayor precision. La ficha se limita a lo que la model card y los metadatos de Hugging Face proporcionan; muchos datos tecnicos del modelo base no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5`); incluye modulo de vision |
| Parametros totales | 27.356.728.560 (27,357B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 2-bit (grupo 64), affine 3-bit (grupo 128 y 64), affine 5-bit (grupo 64) y BF16; promedio efectivo 3,368 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria `mlx`) |
| Tamano del repositorio | 11,5 GB (10,728 GiB) |
| Desglose de almacenamiento | Lenguaje: 26,896B / 10,597 GB; Vision: 0,461B / 0,921 GB |
| Fecha de publicacion | 2026-12-04 (re-cuantizado con oMLX v0.8.4) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.5 (tag `qwen3_5`), con 27.357 millones de parametros totales, de los cuales 26.896B corresponden al modelo de lenguaje y 0,461B a un componente de vision. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card no lo detalla.

La innovacion tecnica de esta publicacion es la cuantizacion mixta oQ aplicada con oMLX v0.8.4. La distribucion de bits es la siguiente: el 45,051% de los pesos logicos (12,324B) se almacena en affine 2-bit con grupo 64 (2,50 bits/peso efectivos); el 38,441% (10,516B) en affine 3-bit con grupo 128 (3,25 bits/peso); el 4,647% (1,271B) en affine 3-bit con grupo 64 (3,50 bits/peso); el 10,167% (2,781B) en affine 5-bit con grupo 64 (5,50 bits/peso); y el 1,694% (0,463B) se mantiene en BF16 (16 bits/peso). Esta asignacion por capas busca concentrar la precision en los pesos mas sensibles al ruido de cuantizacion. El checkpoint fue re-cuantizado el 2026-12-04, por lo que versiones anteriores deben descartarse.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3.8 base, aunque la cuantizacion agresiva a 2-3 bits puede degradar tareas de razonamiento complejo.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0,461B parametros, lo que sugiere soporte de entrada de imagenes (no confirmado en la model card).
- Codigo y matematicas: presumiblemente soportadas por la familia Qwen, sin datos especificos en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Modo thinking: no confirmado.
- Inferencia en Apple Silicon: disenado para la libreria MLX, lo que permite ejecucion nativa en chips M-series.

## Casos de uso

- Inferencia local en Mac con memoria unificada: al ocupar 11,5 GB en disco y un promedio de 3,368 bits/peso, el modelo puede cargarse en equipos Apple Silicon con 16-24 GB de memoria unificada, permitiendo asistentes locales sin conexion.
- Prototipado rapido de aplicaciones de lenguaje: util para desarrolladores que quieran probar un modelo de ~27B en su portatil antes de desplegar la version completa en la nube.
- Procesamiento de documentos con imagenes: si el modulo de vision funciona correctamente, podria usarse para extraer informacion de capturas o PDFs escaneados en local.
- Investigacion sobre cuantizacion: sirve como caso de estudio de la tecnica oQ y de como afecta la precision mixta a distintas familias de tareas.
- Generacion de texto creativo offline: para escritura asistida en entornos sin acceso a APIs externas.
- Evaluacion comparativa de calidad 2-bit vs. 4-bit: permite medir la perdida de calidad frente a cuantizaciones mas conservadoras del mismo modelo base.
- Educacion y experimentacion: entorno de bajo coste para estudiar el comportamiento de modelos grandes cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 11,5 GB solo para los pesos; se recomienda al menos 16 GB de memoria unificada para dejar margen al contexto y a la cache KV.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con 16 GB o mas). No es compatible de forma nativa con CUDA al estar empaquetado para MLX.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no se ha verificado en GPUs NVIDIA de consumo.
- Opciones de despliegue: libreria MLX (mlx-lm) en macOS. No se ha confirmado compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27b-oQ2e | 27,357B | No disponible | Mixta 2-5 bits (3,368 avg) | No disponible | Hugging Face (MLX) |
| Qwen3.8 base (27B) | ~27B | No disponible | BF16 original | No disponible | Referencia del autor |
| Otras cuantizaciones Qwen de ~27B | ~27B | No disponible | 4-bit / 8-bit tipicas | Segun autor | Hugging Face |

No se dispone de datos de rendimiento ni de modelos comparables verificados en la informacion proporcionada; la comparativa se limita a parametros y formato.

## Limitaciones y advertencias

- La cuantizacion a 2-3 bits en el 88% de los pesos puede provocar degradacion notable en razonamiento, matematicas y codigo frente al modelo base.
- No se han publicado evaluaciones de calidad; se desconoce la perdida real respecto al checkpoint BF16.
- Licencia no especificada: no se puede confirmar el uso comercial. Es imprescindible verificar la licencia del modelo Qwen3.8 original antes de cualquier despliegue productivo.
- Solo compatible con MLX (Apple Silicon); no es portable directamente a CUDA sin conversion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente amplificado por la baja precision.
- Idiomas soportados no documentados.
- Longitud de contexto no documentada; puede verse afectada por la cuantizacion.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad.
- El autor indica que versiones anteriores a la re-cuantizacion del 2026-12-04 deben descartarse.

## Enlaces

- Hugging Face: https://huggingface.co/nstiurca/Swift-1.5-Qwen3.8-27b-oQ2e
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
