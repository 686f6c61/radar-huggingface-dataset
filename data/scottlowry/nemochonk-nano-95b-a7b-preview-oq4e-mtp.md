# scottlowry/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp es una cuantización mixta en formato MLX del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario scottlowry. El checkpoint combina pesos en MXFP4 (grupo 32), cuantización afín de 8 bits (grupo 64) y BF16 sin cuantizar, con un promedio efectivo de 4,667 bits por peso para el total del checkpoint. El objetivo es ofrecer una versión reducida en memoria del modelo original para su ejecución en hardware Apple Silicon mediante el framework MLX.

El modelo base tiene la arquitectura mistral_large5 según las etiquetas del repositorio, con un identificador que sugiere 95B parámetros totales y 7B activos (probablemente un MoE). El checkpoint incluye el modelo de lenguaje (95,192B pesos lógicos), un módulo de visión (1,670B) y una cabeza MTP (Multi-Token Prediction, 3,300B), lo que suma 100,162B pesos lógicos empaquetados en 54,423 GiB (58,436 GB) de almacenamiento. La fecha de actualización (2026-12-24) indica una recuantización con oMLX v0.8.9.

La relevancia de esta ficha radica en que permite evaluar el coste real de memoria de un modelo de estas dimensiones en formato MLX cuantizado, y en advertir de que el autor no publica información sobre licencia, idiomas, benchmarks ni pipeline, por lo que la mayoría de parámetros de evaluación quedan como no disponibles.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta de modelo: mistral_large5; probable MoE según el identificador A7B) |
| Parámetros totales | 100,162B pesos lógicos en el checkpoint (98,412B sin la cabeza MTP; el modelo base se etiqueta como 95B) |
| Parámetros activos | No disponible (el identificador sugiere 7B, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP4 grupo 32, afín 8 bits grupo 64, BF16 sin cuantizar; promedio efectivo 4,667 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato MLX, librería mlx) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna más allá de la etiqueta mistral_large5 y del nombre del modelo, que sugiere una arquitectura Mixture of Experts con 95B parámetros totales y 7B activos. El repositorio es una cuantización, no un modelo entrenado desde cero: no se han publicado datos sobre corpus de entrenamiento, número de tokens, composición del dataset ni métodos de alineación como RLHF o DPO.

La innovación técnica documentada por el autor es la cuantización mixta realizada con oMLX v0.8.9. La distribución de bits es explícita: 93,416B pesos (93,264%) usan MXFP4 con grupo de 32, consumiendo 46,219 GiB a 4,25 bits/peso; 4,997B pesos (4,989%) usan cuantización afín de 8 bits con grupo de 64, consumiendo 4,945 GiB a 8,50 bits/peso; y 1,750B pesos (1,747%) permanecen en BF16, consumiendo 3,259 GiB a 16 bits/peso. El desglose por componente es: modelo de lenguaje con 95,192B pesos lógicos (53,282 GB / 49,623 GiB), módulo de visión con 1,670B lógicos (3,339 GB / 3,110 GiB) y cabeza MTP con 3,300B lógicos (1,815 GB / 1,690 GiB), que constituye una técnica de decodificación especulativa para agilizar la generación.

## Capacidades

- Generación de texto y razonamiento: capacidades inferidas del modelo base, no verificadas con benchmarks en esta ficha.
- Procesamiento de visión: el checkpoint incluye un módulo de visión de 1,670B pesos lógicos, compatible con tareas multimodales de imagen a texto si el modelo base las soporta.
- Decodificación especulativa mediante cabeza MTP (Multi-Token Prediction), pensada para acelerar la inferencia en MLX.
- Ejecución en hardware Apple Silicon mediante el framework MLX de Apple.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de pensamiento extendido o etiquetas think: no disponible.

## Casos de uso

- Inferencia local en Mac: el checkpoint está pensado para ejecutarse con MLX en Apple Silicon, permitiendo tener un modelo de ~100B parámetros lógicos en un Mac Studio de memoria alta sin GPU dedicada de NVIDIA.
- Prototipado de aplicaciones de razonamiento en local: al combinar cuantización de 4 bits y decodificación especulativa por MTP, es adecuado para probar flujos de razonamiento paso a paso en un portátil o escritorio Apple.
- Análisis de imágenes en local: la presencia del módulo de visión permite clasificar o describir imágenes sin enviar datos a la nube, siempre que el modelo base exponga esa capacidad.
- Evaluación de técnicas de cuantización: este checkpoint sirve como caso de estudio para investigar el impacto de la cuantización mixta MXFP4 + afín 8 bits + BF16 en la calidad de un modelo grande.
- Servido de bajo coste en entornos sin GPU: para equipos con Apple Silicon que necesitan un modelo de gran tamaño con una huella de memoria de ~54 GiB.
- Investigación de decodificación especulativa: la cabeza MTP incluida permite medir el impacto en throughput frente a la decodificación autoregresiva estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory mínima para cargar los pesos: aproximadamente 54,423 GiB (58,436 GB) según el desglose del autor; no se han publicado requisitos de contexto ni de caché KV.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (Mac Studio Ultra con 96 GB o 128 GB, o Mac Pro).
- GPU NVIDIA: no es el destino principal del formato MLX; no se han documentado pruebas en A100, H100 o RTX 4090.
- Cabida en GPU de consumo (RTX 3090/4090): no aplica directamente por formato MLX y tamaño de checkpoint; el desglose de pesos (54 GiB) excede la memoria de estas GPU.
- Opciones de despliegue: MLX (librería mlx) y oMLX v0.8.9 como herramienta de cuantización; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Estado en la ficha |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | ~100B lógicos (98B sin MTP), A7B sugerido | No disponible | No disponible | safetensors (MLX) | Este modelo |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B sugerido, A7B | No disponible | No disponible | No disponible | Modelo base del que deriva esta cuantización; no se dispone de sus especificaciones en la información proporcionada |
| Otros MoE cuantizados de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas comparables en la información disponible |

No se dispone de datos de comparación más allá del modelo base; se indica como no disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica si el modelo base o esta cuantización permiten uso comercial; se debe consultar la licencia del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview antes de desplegarlo.
- Idiomas no disponibles: no se documenta el soporte multilingüe del modelo base.
- Riesgo de degradación por cuantización mixta: el 93,264% de los pesos está a 4,25 bits/peso, lo que puede afectar a la precisión en tareas sensibles; no hay benchmarks que cuantifiquen esa pérdida en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones específicas ni tasas de error.
- Formato MLX exclusivo: la carga del checkpoint requiere la librería MLX y no es directamente portable a otros frameworks sin conversión.
- Recuento de parámetros sin verificar: el propio aviso del repositorio indica que el recuento no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- Recuantización reciente (2026-12-24): el autor recomienda volver a descargar si se tiene una copia anterior de oMLX v0.8.9; las copias antiguas pueden ser inconsistentes.
- Alcance de los datos: etiqueta de pipeline, idiomas, licencia y benchmarks no disponibles en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/scottlowry/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Herramienta de cuantización oMLX: https://github.com/jundot/omlx
