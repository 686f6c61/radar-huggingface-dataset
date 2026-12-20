# supermimai/Qwen3.5-9B-source-oQ3h-mtp

## Resumen

Qwen3.5-9B-source-oQ3h-mtp es una cuantización mixta del modelo Qwen3.5-9B, publicada por el usuario supermimai en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado del Qwen3.5-9B original, convertido al formato MLX y comprimido mediante la herramienta oQ (oMLX v0.8.7) con una mezcla de cuantización afín y Trellis en precisiones de 3 a 6 bits, más una fracción en BF16.

El checkpoint ocupa 5,5 GB en disco y contiene 9.653B parámetros lógicos distribuidos en tres componentes: el modelo de lenguaje (8.954B), un codificador de visión (0.456B) y una cabeza MTP (multi-token prediction, 0.243B). La media efectiva es de 4,513 bits por peso, lo que reduce el espacio de almacenamiento respecto al modelo original en BF16 sin recurrir a una cuantización uniforme de baja precisión.

Su relevancia es práctica: permite ejecutar un modelo multimodal de ~9,6B parámetros en hardware Apple Silicon mediante MLX, con un equilibrio entre compresión y fidelidad numérica. Al estar orientado a MLX, su uso queda restringido al ecosistema de Apple (macOS y chips M-series).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + codificador de visión + cabeza MTP); detalles internos no disponibles |
| Parametros totales | 9.653B lógicos (8.954B lenguaje, 0.456B visión, 0.243B MTP) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín 3/4/5/6-bit (grupo 64) y Trellis 3/4/5/6-bit (escala por fila), más BF16; media efectiva 4,513 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No hay información sobre el entrenamiento del modelo base Qwen3.5-9B en la documentación proporcionada. El checkpoint aquí descrito es exclusivamente una cuantización del modelo original, realizada con oQ (oMLX v0.8.7), una herramienta de cuantización de precisión mixta para MLX.

La distribución de bits es heterogénea: el 39,76% de los pesos lógicos usa Trellis 4-bit (4,01 bits/peso efectivos), el 21,90% Trellis 3-bit (3,01 bits/peso), el 12,71% afín 4-bit (4,50 bits/peso) y el 10,54% afín 3-bit (3,50 bits/peso). Solo el 5,08% de los pesos permanece en BF16 (16 bits/peso), reservado probablemente para capas sensibles. Las capas de visión (0,849 GiB) y la cabeza MTP (0,172 GiB) se almacenan junto al modelo de lenguaje (4,049 GiB). La presencia de una cabeza MTP sugiere soporte para decodificación especulativa o predicción multi-token, aunque no se detalla su funcionamiento.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Qwen3.5-9B (no se detallan capacidades específicas en la model card).
- Procesamiento de imágenes: el checkpoint incluye un componente de visión de 0,456B parámetros.
- Predicción multi-token (MTP): la cabeza dedicada de 0,243B parámetros apunta a decodificación especulativa o generación acelerada.
- Soporte de tool calling, agentes, modo thinking o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y los 5,5 GB de checkpoint permiten cargar el modelo en equipos con memoria unificada de 16 GB o superior, sin necesidad de GPU dedicada.
- Prototipado de aplicaciones multimodales en macOS: el componente de visión integrado permite experimentar con tareas imagen-texto en local antes de desplegar en servidores.
- Evaluación de técnicas de cuantización mixta: útil para investigadores que quieran medir el impacto de la mezcla afín/Trellis en calidad frente a cuantizaciones uniformes de 4 bits.
- Generación de texto asistida en entornos con privacidad estricta: al ejecutarse en local, evita enviar datos a servicios en la nube.
- Aceleración mediante MTP: la cabeza de predicción multi-token puede aprovecharse en pipelines que requieran mayor throughput de generación, si la librería MLX lo soporta.
- Benchmarking de calidad post-cuantización: comparar las salidas de este checkpoint con el Qwen3.5-9B en BF16 para decidir si la compresión es aceptable en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~5,5 GB para los pesos en disco; en inferencia se añade la caché KV y overhead de MLX, por lo que se recomienda al menos 8-12 GB de memoria unificada.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX. No es compatible con CUDA de forma nativa.
- Cabe en consumer GPU: sí, en equipos Apple con 16 GB o más de memoria unificada; no está pensado para GPUs NVIDIA/AMD.
- Opciones de despliegue: librería MLX (mlx-lm / mlx-vlm según el caso); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-source-oQ3h-mtp | 9.653B lógicos (4,513 bits/peso) | no disponible | MLX safetensors | no disponible | Hugging Face (supermimai) |
| Qwen3.5-9B (original) | ~9B (según nombre) | no disponible | safetensors | no disponible | no disponible en esta ficha |
| Cuantizaciones MLX 4-bit uniformes de modelos ~9B | ~9B | no disponible | MLX safetensors | variable | Hugging Face |

La comparativa con alternativas concretas no está disponible en la información proporcionada. La diferencia principal de este checkpoint frente a una cuantización uniforme de 4 bits es la mezcla de precisiones (3 a 6 bits más BF16) con una media efectiva de 4,513 bits/peso.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base Qwen3.5-9B antes de usarlo en producción.
- Cuantización agresiva: con una media de 4,513 bits/peso y un 32% de pesos en 3 bits, es esperable cierta degradación de calidad frente al modelo en BF16, aunque no se han publicado métricas que lo cuantifiquen.
- Dependencia de MLX: el checkpoint solo es utilizable en el ecosistema Apple; no se puede cargar directamente en vLLM, llama.cpp ni TGI.
- Sin datos de benchmarks, idiomas ni contexto: no hay evidencia publicada de rendimiento, cobertura lingüística ni ventana de contexto.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni informes de uso.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay información específica sobre mitigaciones en este checkpoint.
- El recuento de parámetros no está verificado por la plataforma y no debe usarse para inferir tamaño de pesos o VRAM más allá de lo indicado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/supermimai/Qwen3.5-9B-source-oQ3h-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
