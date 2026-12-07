# WillWoo4Foo/Qwen4-35B-A3B-Uncensored-oQ6e-fp16-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ6e-fp16-mtp es una versión cuantizada del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.038B parámetros lógicos en el modelo de lenguaje, publicado por el usuario WillWoo4Foo en Hugging Face. La cuantización se ha realizado con la herramienta oQ (oMLX v0.8.6rc1) en precisión mixta, con un promedio efectivo de 6.984 bits por peso sobre el checkpoint completo, y está empaquetada en formato MLX para su ejecución en hardware Apple Silicon.

El modelo incorpora un cabezal MTP (Multi-Token Prediction) de 0.859B parámetros y un módulo de visión de 0.447B parámetros, además de una tabla de embeddings N-gram de 20.480B parámetros que representa el 36% del total del checkpoint. El nombre incluye la etiqueta "Uncensored", lo que indica que el autor ha aplicado algún tipo de modificación para reducir los mecanismos de rechazo del modelo base, aunque no se documenta el procedimiento.

La relevancia de esta ficha es limitada: se trata de una cuantización comunitaria sin model card sustantiva, sin licencia declarada, sin idiomas especificados y sin benchmarks publicados. Es útil para desarrolladores que quieran ejecutar un MoE de ~35B activos en Mac con memoria unificada suficiente, pero no debe considerarse una referencia oficial del modelo Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con cabezal MTP y modulo de vision |
| Parametros totales | 56.823.261.843 (56.823B) en el checkpoint |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta oQ: affine 6-bit group 64, affine 8-bit group 64/128, FP16, FP32, N-gram affine 6-bit group 32; promedio 6.984 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

Desglose de almacenamiento del checkpoint:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 35.038B | 27.187 GiB |
| Embedding N-gram | 20.480B | 16.690 GiB |
| Vision | 0.447B | 1.664 GiB |
| Cabezal MTP | 0.859B | 0.663 GiB |
| Total | 56.823B | 46.203 GiB |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), según el tag `qwen4_moe`, derivado del modelo Qwen4-35B-A3B. El checkpoint incluye tres componentes adicionales al tronco del lenguaje: un cabezal MTP (Multi-Token Prediction) de 0.859B parámetros que permite decodificación especulativa multi-token, un módulo de visión de 0.447B parámetros que habilita entrada multimodal, y una tabla de embeddings N-gram de 20.480B parámetros cuantizada a 6 bits con grupo 32. Esta tabla N-gram, que supone el 36% de los pesos lógicos, es probablemente un mecanismo de memoria o recuperación asociativa, pero la model card no lo describe.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de datos, ni si hubo RLHF, DPO u otras fases de alineación. El autor solo documenta el proceso de cuantización con oQ (oMLX v0.8.6rc1) y la distribución de bits por tensor. La modificación "Uncensored" no está descrita técnicamente: no se indica qué capas se modificaron ni con qué método.

## Capacidades

- Generación de texto y razonamiento: al derivar de Qwen4-35B-A3B, se espera capacidad de razonamiento general, aunque no hay benchmarks que lo confirmen en esta versión.
- Procesamiento de imágenes: el checkpoint incluye un módulo de visión de 0.447B parámetros, por lo que admite entrada multimodal (no se detalla resolución ni formato).
- Decodificación multi-token: el cabezal MTP de 0.859B parámetros permite generar varios tokens por paso, lo que puede aumentar el throughput en inferencia.
- Memoria asociativa N-gram: la tabla de 20.480B parámetros sugiere algún mecanismo de recuperación o memoria de patrones, sin documentación disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización a ~7 bits permiten ejecutar el modelo en Mac con memoria unificada de 64 GB o superior, usando la librería `mlx` directamente. Adecuado para desarrolladores que quieran probar un MoE de gran tamaño sin GPU dedicada.
- Prototipado de aplicaciones multimodales: el módulo de visión integrado permite experimentar con tareas imagen-texto en local, aunque sin garantías de calidad al no haber benchmarks.
- Investigación sobre cuantización mixta: el checkpoint es un caso de estudio de la herramienta oQ y de la distribución de bits por tipo de tensor, útil para quienes investigan técnicas de compresión.
- Evaluación de decodificación especulativa: el cabezal MTP permite medir la ganancia de throughput de la generación multi-token en comparación con decodificación autoregresiva estándar.
- Experimentación con modelos sin censura: para investigadores que estudian el comportamiento de modelos con mecanismos de rechazo reducidos, aunque sin documentación del método aplicado.
- Despliegue en pipelines de generación de texto de baja latencia en Mac: la combinación de MoE con pocos parámetros activos y MTP puede ofrecer latencias competitivas en hardware Apple, siempre que se valide la calidad con evaluaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 46.203 GiB en disco (49.610 GB). Para inferencia se necesita memoria unificada o VRAM suficiente para cargar los pesos más los estados de activación; se recomienda un mínimo de 64 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (M2 Ultra, M3 Ultra, M4 Max con 64 GB o más). No está pensado para GPUs NVIDIA por el formato MLX.
- ¿Cabe en consumer GPU? No en GPUs de consumo con 24 GB (RTX 4090); el checkpoint completo supera los 46 GiB. Solo cabe en configuraciones de memoria unificada alta o GPUs profesionales con 80 GB.
- Opciones de despliegue: librería `mlx` (MLX de Apple). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el formato MLX no es directamente portable a esos motores sin conversión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ6e-fp16-mtp (este) | 56.823B totales (35.038B LM) | no disponible | no disponible | MLX safetensors, ~7 bits | Cuantización comunitaria, sin benchmarks |
| Qwen4-35B-A3B (base) | ~35B (MoE) | no disponible | no disponible | safetensors | Modelo original del que deriva; sin datos verificados en esta ficha |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de información verificada para comparar |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no hay información sobre entrenamiento, datos, alineación ni evaluación.
- Licencia no declarada: no se puede confirmar el uso comercial; tratar como no apto para producción hasta verificar la licencia del modelo base Qwen4-35B-A3B.
- La etiqueta "Uncensored" implica que los mecanismos de seguridad del modelo base han sido modificados; no se documenta el método ni el alcance, lo que supone un riesgo para despliegues públicos.
- Riesgo de alucinación: sin benchmarks ni evaluaciones, no hay evidencia de fiabilidad.
- Idiomas no especificados: no se puede garantizar calidad en castellano ni en otros idiomas.
- Contexto no documentado: se desconoce la ventana máxima y si la cuantización la preserva.
- Cuantización mixta agresiva (~7 bits): puede degradar la calidad respecto al modelo base, especialmente en tareas de razonamiento y código.
- Formato MLX: no portable directamente a ecosistemas NVIDIA/CUDA sin conversión; limita el despliegue en servidores estándar.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria.
- El checkpoint incluye una tabla N-gram de 20.480B parámetros cuyo propósito no está documentado; podría afectar al comportamiento de formas no verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/WillWoo4Foo/Qwen4-35B-A3B-Uncensored-oQ6e-fp16-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Qwen4-35B-A3B: no disponible en la información proporcionada.
