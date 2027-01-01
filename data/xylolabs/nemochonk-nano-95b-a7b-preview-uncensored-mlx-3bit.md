# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Xylolabs el 18 de diciembre de 2026. El modelo base es un release de Mistral AI con arquitectura de mezcla de expertos (MoE), 95.000 millones de parámetros totales y 7.000 millones de parámetros activos por token. Esta variante aplica técnicas de «abliteración» (eliminación del mecanismo de rechazo) y se distribuye en el formato nativo de Apple Silicon (MLX), pensada para ejecutarse en Macs con memoria unificada.

La relevancia de este lanzamiento radica en su combinación de tres factores: un modelo MoE de gran tamaño con 7B activos (lo que reduce el coste de inferencia), una cuantización agresiva a 3 bits que permite alojarlo en hardware de consumo, y la ausencia de filtros de contenido (uncensored/abliterated), algo demandado por ciertos flujos de investigación y generación creativa pero que elimina las salvaguardas estándar.

Es importante señalar que el alcance de parámetros indicado por el repositorio no está verificado y que el acceso al modelo está restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), según etiqueta `mistral_large5`; detalles de capas no disponibles |
| Parametros totales | 95B (según nombre del modelo; alcance sin verificar) |
| Parametros activos | 7B (según nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (MLX); cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia «other») |
| Formato de pesos | safetensors (formato MLX) |

Otros datos del repositorio: tamaño del repositorio 48,2 GB; biblioteca MLX; pipeline image-text-to-text; 104 descargas; 0 likes.

## Arquitectura y entrenamiento

El modelo base, mistralai/NemoChonk-Nano-95B-A7B-Preview, presenta una arquitectura de mezcla de expertos con 95B parámetros totales y 7B activos, lo que implica que en cada token solo se computa una fracción del total de parámetros, reduciendo el coste computacional por token a nivel de un modelo denso de ~7B. La etiqueta `mistral_large5` sugiere que se basa en la familia Mistral Large 5, aunque no se dispone de detalles sobre número de capas, dimensión de atención, número de expertos ni mecanismos de enrutamiento en la información proporcionada.

El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto). No hay datos disponibles sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. Esta variante concreta de Xylolabs añade dos modificaciones: cuantización a 3 bits mediante MLX y «abliteración» para eliminar el comportamiento de rechazo, pero no se documenta el método exacto empleado para ello.

## Capacidades

- Generación de texto y razonamiento en el modelo base (capacidades específicas de la variante cuantizada no documentadas).
- Procesamiento de entradas multimodal imagen-texto según el pipeline `image-text-to-text`.
- Modo «uncensored»/«abliterated»: ausencia de rechazo ante solicitudes que el modelo original filtraría.
- Soporte de tool calling / function calling: no disponible como dato verificado (las etiquetas no lo indican).
- Soporte de agentes y razonamiento multi-paso: no disponible como dato verificado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Investigación sobre seguridad y alineación: evaluar el efecto de la abliteración comparando respuestas de esta variante frente al modelo base en un banco de pruebas controlado, útil para estudiar cómo se distribuyen los mecanismos de rechazo en un MoE grande.
- Generación creativa de contenidos sin filtros editoriales: escritura de narrativa o guiones en entornos de creación donde el equipo controla manualmente la moderación posterior.
- Despliegue local en Apple Silicon para prototipado: al estar en MLX 3-bit, permite probar un modelo de 95B totales en un Mac con memoria unificada amplia (por ejemplo, un Mac Studio de 64-128 GB), usando el ecosistema `mlx` y `mlx_lm`.
- Experimentación multimodal en local: el pipeline image-text-to-text permite prototipar flujos de descripción o pregunta-respuesta sobre imágenes en hardware Apple sin GPU dedicada.
- Evaluación de cuantización agresiva: medir la degradación de calidad de 3 bits frente a versiones de mayor precisión del mismo modelo en tareas de razonamiento y codificación.
- Base para fine-tuning o LoRA experimental: dado el tamaño de repositorio (48,2 GB) y el acceso gated, sirve como punto de partida para adaptaciones sobre dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 48,2 GB en disco, lo que da una cota inferior aproximada de memoria de inferencia cercana a 50 GB más overhead de contexto; dado que el alcance de parámetros no está verificado, esta cifra es orientativa.
- Entorno nativo: Apple Silicon (MLX), presumiblemente Mac Studio o MacBook Pro con memoria unificada de 64 GB o superior.
- GPU recomendadas: no hay datos; MLX está optimizado para Apple Silicon, no para A100/H100.
- Cabida en consumer GPU: no disponible; por tamaño de repositorio no cabría en tarjetas de 24 GB (RTX 4090) sin una cuantización adicional.
- Opciones de despliegue: `mlx` / `mlx_lm` (biblioteca declarada); vLLM, llama.cpp, Ollama o TGI no constan como compatibles en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit (este) | 95B totales / 7B activos (sin verificar) | No disponible | mistral-5-ecosystem-open-weight-license (gated) | Cuantización MLX 3-bit, uncensored |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B | No disponible | mistral-5-ecosystem-open-weight-license | Versión original no abliterada, probablemente mayor precisión |
| Otras cuantizaciones 3-4 bits de modelos MoE con ~7B activos (p. ej. variantes GGUF) | Variable | No disponible | Variable | No disponibles en la información proporcionada |

La comparativa con alternativas concretas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo «uncensored»/«abliterated»: se ha eliminado total o parcialmente el comportamiento de rechazo, lo que aumenta el riesgo de contenido dañino o inapropiado; requiere moderación propia en producción.
- La cuantización a 3 bits degrada la calidad frente a precisiones mayores (fp16/8-bit), especialmente en razonamiento y matemáticas; no hay datos cuantitativos de esa degradación.
- Riesgo de alucinación inherente a modelos de lenguaje generativos; agravado por la cuantización y la falta de salvaguardas.
- Alcance de parámetros sin verificar en el repositorio; los 95B/7B proceden del nombre del modelo.
- Idiomas y longitud de contexto no documentados.
- Licencia `mistral-5-ecosystem-open-weight-license` con «other»: revisar las condiciones exactas de uso comercial antes de producción.
- Acceso gated: se requiere aceptar condiciones en Hugging Face para descargar.
- Dependencia de Apple Silicon/MLX: no es directamente portable a CUDA sin conversión o re-cuantización.
- Repositorio con 0 likes y 104 descargas: bajo grado de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
