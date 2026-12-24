# tennr1/Muse-Glimmer-1.5-30B-oQ6e

## Resumen
Muse-Glimmer-1.5-30B-oQ6e es una cuantizacion en formato MLX del modelo Muse-Glimmer 1.5 de 30B de parametros, publicada por el usuario tennr1. El checkpoint emplea la tecnica oQ (mixed-precision quantization) implementada en oMLX v0.8.9, una herramienta de cuantizacion mixta para modelos convertidos a MLX, el framework de Apple para ejecutar redes neuronales en silicio de Apple (M1/M2/M3/M4).

El modelo combina un componente de lenguaje de 27.855B de parametros con un modulo de vision de 1.922B, lo que apunta a un modelo multimodal (texto e imagen). El repo pesa 27,2 GB y distribuye los pesos en tres precisiones distintas (6 bits, 8 bits y BF16) segun la sensibilidad de cada tensor, con un promedio efectivo de 7.301 bits por peso. Es relevante porque permite ejecutar un modelo de 30B en equipos con memoria unificada de Apple de forma local, reduciendo el tamano frente al BF16 original.

Esta ficha se escribe a partir de la informacion disponible en Hugging Face, que es limitada: no hay model card del modelo base, ni licencia, ni datos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repo tiene componente de lenguaje y modulo de vision segun el desglose de almacenamiento) |
| Parametros totales | 29.777B (25.069B en 6 bits, 2.785B en 8 bits, 1.923B en BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX oQ mixed-precision: affine 6-bit grupo 64, affine 8-bit grupo 64 y BF16; promedio efectivo 7.301 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento
No hay informacion publica sobre la arquitectura del modelo base Muse-Glimmer 1.5: no se especifica si es transformer denso o MoE, ni el numero de capas, cabezas o dimensiones. El desglose de almacenamiento del checkpoint cuantizado indica dos componentes: un modelo de lenguaje de 27.855B de parametros logicos (23.330 GB en almacenamiento) y un modulo de vision de 1.922B (3.844 GB). Esto sugiere un modelo multimodal con codificador visual, pero no se detalla el tipo de codificador ni como se fusiona con el decodificador de texto.

Tampoco hay datos sobre el entrenamiento: numero de tokens, composicion del dataset, fases de post-entrenamiento (SFT, RLHF, DPO) o innovaciones tecnicas. La unica informacion tecnica disponible corresponde a la cuantizacion: se aplico oQ (oMLX v0.8.9) con cuantizacion afina de grupo 64, asignando 6 bits al 84.189% de los pesos logicos, 8 bits al 9.352% y manteniendo en BF16 el 6.459% restante, presumiblemente capas mas sensibles a la precision.

## Capacidades
- Generacion de texto y razonamiento en lenguaje natural (asumido por la presencia del componente de lenguaje, sin confirmacion de la model card).
- Procesamiento de imagenes o vision por computador (el checkpoint incluye un modulo de vision de 1.922B de parametros).
- Capacidades de codigo y matematicas: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (thinking mode), audio u otras capacidades especiales: no disponibles.

## Casos de uso
- Inferencia local en Mac con Apple Silicon: el formato MLX y el promedio de 7.301 bits/peso permiten cargar el checkpoint en equipos con memoria unificada de 32 GB o superior (25.307 GiB de pesos mas overhead de activaciones y KV cache), sin depender de GPUs dedicadas.
- Prototipado multimodal en escritorio: el modulo de vision integrado permite experimentar con tareas de imagen y texto en local, por ejemplo clasificacion o descripcion de imagenes, aunque las capacidades exactas no estan documentadas.
- Evaluacion comparativa de cuantizacion: el checkpoint sirve para medir la perdida de calidad de oQ frente al modelo original en BF16, dado que el autor publica la distribucion exacta de bits por tensor.
- Desarrollo de aplicaciones en el ecosistema MLX: la libreria `mlx` y MLX-LM permiten integrar el modelo en scripts de Python para macOS con GPU unificada, util en entornos de investigacion sin acceso a CUDA.
- Investigacion sobre modelos de 30B cuantizados: el repo documenta el reparto de parametros por componente (lenguaje y vision) y por precision, lo que facilita estudiar el impacto de la cuantizacion mixta en modelos multimodales.
- Despliegue offline en entornos sin conectividad: al ser un checkpoint descargable de 27,2 GB, puede usarse en maquinas aisladas para tareas de analisis de texto o imagen sin enviar datos a servicios externos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria: el almacenamiento de pesos del checkpoint es de 25.307 GiB (27.174 GB); se necesita esa cantidad mas el overhead de activaciones y KV cache, por lo que se recomienda al menos 32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (M1/M2/M3/M4 con memoria unificada); no es compatible de forma nativa con GPUs NVIDIA sin conversion a otro formato.
- GPUs de consumo: no cabe en GPUs de consumo con 16 GB o menos; en Apple Silicon, los equipos de 32 GB o mas (MacBook Pro M2/M3 Max, Mac Studio) son el objetivo natural.
- Opciones de despliegue: MLX (libreria declarada), MLX-LM y el propio oMLX; llama.cpp, vLLM o TGI no son compatibles directamente con pesos MLX sin conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No hay informacion sobre el modelo base ni sobre alternativas cuantizadas directamente comparables en la documentacion proporcionada.

## Limitaciones y advertencias
- La model card del modelo base Muse-Glimmer 1.5 no esta incluida en la informacion disponible; se desconocen datos basicos como arquitectura, contexto maximo, idiomas y entrenamiento.
- La licencia no esta declarada en el repo: no se puede asumir uso comercial permitido. Verificar la licencia del modelo original antes de cualquier uso en produccion.
- El checkpoint proviene de un autor individual (tennr1) con 0 descargas y 0 likes; el alcance de los parametros aparece marcado como no verificado en la propia metadata de Hugging Face.
- El aviso de la model card indica que se re-cuantizo el 2026-12-23 con oMLX v0.8.9 y que las copias anteriores deben volver a descargarse; pueden existir versiones obsoletas circulando.
- La cuantizacion a 6 bits en el 84% de los pesos puede introducir degradacion de calidad frente al BF16 original, especialmente en razonamiento y codigo; no hay evaluaciones publicadas que lo cuantifiquen.
- Riesgo de alucinacion y sesgos: no disponibles, al no existir documentacion del modelo base.
- Restriccion de plataforma: los pesos en formato MLX no se ejecutan en GPUs NVIDIA/AMD sin conversion a safetensors estandar o GGUF.

## Enlaces
- Hugging Face: https://huggingface.co/tennr1/Muse-Glimmer-1.5-30B-oQ6e
- Repositorio de oQ/oMLX: https://github.com/jundot/omlx
