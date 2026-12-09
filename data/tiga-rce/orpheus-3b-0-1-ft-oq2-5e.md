# TiGa-RCE/orpheus-3b-0.1-ft-oQ2.5e

## Resumen

Orpheus-3b-0.1-ft-oQ2.5e es una cuantización mixta del checkpoint orpheus-3b-0.1-ft, publicada por el usuario TiGa-RCE en Hugging Face. El modelo base es un transformer de tipo Llama con 3.300.867.072 parámetros (aproximadamente 3,3 mil millones), y esta versión concreta ha sido recomprimida con la herramienta oQ de oMLX (v0.8.6rc1) para su uso en el framework MLX de Apple, lo que la orienta a la inferencia en hardware Apple Silicon.

La relevancia de esta ficha radica en su estrategia de cuantización: no aplica una precisión uniforme, sino una distribución mixta que concentra la mayoría de los pesos en 3 bits (grupo 128 y grupo 64) y reserva 4, 6 y 16 bits para una fracción mínima de tensores. El resultado es un checkpoint de 1,268 GiB con un promedio efectivo de 3,300 bits por peso, lo que permite ejecutar un modelo de 3,3B en equipos con memoria unificada modesta.

No se dispone de información sobre el modelo base original (autoría, dataset, licencia o idiomas) más allá de los metadatos del repositorio. Esta ficha documenta exclusivamente lo que consta en la model card y en los metadatos de Hugging Face, señalando explícitamente los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tag `llama`) |
| Parametros totales | 3.300.867.072 (3,301B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta oQ: affine 3-bit grupo 128 (84,531%), affine 3-bit grupo 64 (14,606%), affine 4-bit grupo 64 (0,762%), affine 6-bit grupo 64 (0,095%), BF16 (0,005%); promedio efectivo 3,300 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (cuantización MLX), librería `mlx` |

## Arquitectura y entrenamiento

La arquitectura del modelo base corresponde a un transformer tipo Llama, según la etiqueta `llama` del repositorio. No se dispone de información sobre el número de capas, dimensión oculta, cabezas de atención ni longitud de contexto del checkpoint original. Tampoco consta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO o ajuste fino supervisado; el sufijo `ft` del nombre sugiere un ajuste fino sobre un modelo previo, pero el autor no documenta el proceso.

La innovación técnica de esta publicación es la cuantización mixta con oQ (oMLX v0.8.6rc1). El checkpoint asigna precisión de forma no uniforme: el 84,531% de los pesos lógicos (2,790B) se almacena en affine 3-bit con grupo 128 (3,25 bits/peso efectivos), el 14,606% (0,482B) en affine 3-bit con grupo 64 (3,50 bits/peso), y solo una fracción residual (0,762% en 4-bit, 0,095% en 6-bit y 0,005% en BF16) recibe mayor precisión. El resultado son 1,268 GiB de almacenamiento para 3,301B de pesos lógicos, con un promedio de 3,300 bits/peso. La model card indica que el checkpoint fue recomprimido el 2026-12-09 y recomienda volver a descargarlo si se tenía una copia anterior.

## Capacidades

- Generación de texto autoregresiva propia de un modelo de lenguaje tipo Llama de 3,3B parámetros.
- Razonamiento y generación de código: capacidad esperable por su arquitectura, aunque no documentada por el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución nativa en MLX sobre Apple Silicon, gracias al formato de cuantización oQ.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint ocupa 1,268 GiB, por lo que cabe holgadamente en equipos Apple Silicon de 8 GB o más, permitiendo ejecutar un modelo de 3,3B sin GPU dedicada mediante MLX.
- Prototipado rápido de aplicaciones de texto en entornos de desarrollo sobre macOS: al cargarse con la librería `mlx`, se integra en scripts Python sin necesidad de servidores de inferencia externos.
- Evaluación de técnicas de cuantización mixta: útil como caso de estudio para comparar la pérdida de calidad de una distribución 3-bit dominante frente a cuantizaciones uniformes de 4 u 8 bits.
- Generación de texto en dispositivos con recursos limitados: su tamaño comprimido permite desplegarlo en portátiles sin GPU dedicada para tareas de redacción o resumen de baja exigencia.
- Base para ajuste fino ligero (LoRA) en local: al ser un checkpoint MLX de pequeño tamaño, sirve como punto de partida para experimentos de adaptación en hardware de consumo Apple.
- Pruebas de integración en pipelines MLX: permite validar flujos de carga, tokenización e inferencia con la librería `mlx` antes de migrar a checkpoints de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1,3 GB solo para los pesos (1,268 GiB); con overhead de activaciones y caché KV, un uso realista de 2-4 GB según longitud de contexto.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX está orientado a Apple Silicon (series M1, M2, M3, M4).
- ¿Cabe en consumer GPU? El checkpoint es compatible con GPUs de consumo por tamaño, pero el formato oQ/MLX requiere el runtime MLX, por lo que el despliegue práctico es en Apple Silicon.
- Opciones de despliegue: librería `mlx` (y ecosistema oMLX). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| orpheus-3b-0.1-ft-oQ2.5e | 3,301B | No disponible | Mixta oQ, 3,300 bits/peso | No disponible | safetensors (MLX) |
| Modelo base orpheus-3b-0.1-ft | 3,301B (presumible) | No disponible | No disponible | No disponible | No disponible |
| Alternativas de ~3B en MLX | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente sobre el modelo base ni sobre alternativas comparables en la documentación proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La cuantización a 3,300 bits/peso promedio es agresiva; es esperable una degradación de calidad frente al checkpoint original en tareas de razonamiento, matemáticas y código, aunque el autor no publica métricas de evaluación.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue en producción.
- No se documentan los idiomas soportados ni la longitud de contexto, lo que dificulta planificar su uso en aplicaciones multilingües o de contexto largo.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño, no cuantificado por el autor.
- Sesgos conocidos: no documentados.
- El formato oQ/MLX limita el despliegue al ecosistema Apple; no hay evidencia de compatibilidad con runtimes de GPU NVIDIA o servidores de inferencia estándar.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card es mínima; se trata de una publicación sin validación comunitaria.
- La model card advierte de que el checkpoint fue recomprimido el 2026-12-09 y que las copias anteriores deben descargarse de nuevo.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/orpheus-3b-0.1-ft-oQ2.5e
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
