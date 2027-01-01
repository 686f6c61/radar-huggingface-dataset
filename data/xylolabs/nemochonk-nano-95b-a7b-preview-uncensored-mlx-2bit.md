# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit

## Resumen
NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit es una cuantización de 2 bits en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Xylolabs. El nombre del repositorio indica que se trata de una variante derivada que combina dos modificaciones sobre el modelo base: un proceso de "abliteration" para retirar los mecanismos de rechazo del modelo (etiquetada como uncensored) y una cuantización extrema a 2 bits pensada para ejecución con MLX, el framework de Apple para Apple Silicon.

El modelo de origen aparece en la metadata como perteneciente a la familia "mistral_large5" con la etiqueta de arquitectura MoE, dado que el nombre incluye la nomenclatura "-A7B", propia de modelos de mezcla de expertos con 7.000 millones de parámetros activos. Sin embargo, no se han publicado en la información disponible los parámetros totales verificados ni la configuración arquitectónica concreta. El pipeline declarado es image-text-to-text, lo que indica capacidades de entrada de imagen y texto.

Su relevancia actual reside en que permite ejecutar un modelo de gran tamaño (el sufijo del nombre sugiere 95.000 millones de parámetros totales, dato no verificado) en hardware Apple Silicon mediante una cuantización de 2 bits que reduce el peso de los archivos a un repositorio de 32,5 GB. La licencia asociada es la mistral-5-ecosystem-open-weight-license y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) inferida por nomenclatura "-A7B"; detalle formal no disponible |
| Parametros totales | No disponible (el nombre sugiere 95B, no verificado) |
| Parametros activos | No disponible (el nombre sugiere 7B, no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 2-bit (formato MLX) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
No se ha publicado en la información disponible la arquitectura detallada, el número de capas, la configuración del enrutador de expertos ni la composición del dataset de entrenamiento. Los metadatos indican que el modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, que esta variante se ha modificado mediante abliteration (eliminación de direcciones de activación asociadas al rechazo) y que se ha cuantizado a 2 bits para MLX. No hay información sobre RLHF, DPO, datos de entrenamiento o innovaciones técnicas específicas del modelo base.

La cuantización MLX en 2 bits reduce drásticamente el peso de los archivos (32,5 GB en el repositorio), pero introduce una pérdida de precisión considerable. La abliteration altera el comportamiento del modelo, eliminando mecanismos de negativa, pero puede degradar capacidades de instrucción, seguridad y coherencia en dominios sensibles. El pipeline image-text-to-text sugiere la integración de un codificador de visión y un decodificador multimodal, aunque no se detalla su arquitectura.

## Capacidades
- Generación de texto multimodal (image-text-to-text), con entrada de imágenes y texto según el pipeline declarado.
- No se dispone de información sobre el soporte de tool calling o function calling.
- No se dispone de información sobre soporte de agentes o razonamiento multi-paso.
- No se dispone de información sobre los idiomas soportados.
- Capacidad de respuesta sin filtros de seguridad por la abliteration, aunque no se detalla el alcance real de esta modificación.
- Cuantización de 2 bits para ejecución local en Apple Silicon mediante MLX.

## Casos de uso
- Inferencia local en Apple Silicon: el formato MLX y la cuantización 2-bit permiten cargar el modelo en equipos con chips de la serie M (con 32 GB o más de memoria unificada), facilitando pruebas de modelos de gran tamaño sin GPUs dedicadas. La reducción de peso a 32,5 GB hace viable su ejecución en Mac Studio o MacBook Pro de gama alta.
- Experimentación con modelos sin filtros (abliterated): útil para investigación sobre alineación, estudio de sesgos y pruebas de robustez en entornos controlados donde se requiere explorar respuestas no restringidas.
- Evaluación de compresión extrema: permite medir el impacto de la cuantización 2-bit en la calidad de generación y en tareas multimodales, comparando con el modelo base en precisión completa.
- Desarrollo de prototipos multimodales (image-text-to-text) en entornos de desarrollo con Apple Silicon, antes de desplegar en infraestructura de producción con cuantizaciones menos agresivas.
- Exploración de eficiencia energética en dispositivos Apple: MLX aprovecha la memoria unificada y el Neural Engine, permitiendo ejecutar modelos grandes con menor consumo que soluciones en GPU convencionales.
- Investigación en privacidad local: al ejecutarse en dispositivo, los datos de imagen y texto no salen del equipo, lo que permite analizar contenido sensible sin enviar información a servicios en la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repositorio ocupa 32,5 GB en disco; la carga en memoria necesita al menos 32 GB de memoria unificada, con recomendación de 48-64 GB para margen operativo y caché KV. La cifra exacta depende de la arquitectura real del modelo base (no verificada).
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o más (M1 Max, M2 Ultra, M3 Max, M4 Max, Mac Studio, MacBook Pro de gama alta). No es compatible con GPUs NVIDIA/AMD en este formato MLX.
- Cabe en consumer GPU: no en GPUs convencionales con 24 GB de VRAM, ya que el peso en 2-bit supera 24 GB; se necesita al menos 32 GB de memoria unificada en Apple Silicon o GPUs con 48 GB+ si se convierte a otro formato (no probado).
- Opciones de despliegue: MLX (librería mlx / mlx-lm y mlx-vlm para multimodal). No se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI en formato MLX 2-bit sin conversión previa.
- Latencia y throughput: no disponibles; la cuantización 2-bit aumenta la velocidad frente a mayor precisión pero degrada la coherencia. No hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit | No verificado (nombre sugiere 95B total / 7B activos) | No disponible | mistral-5-ecosystem-open-weight-license | Gated en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Base model |
| Alternativas equivalentes en MLX 2-bit | No disponible | No disponible | No disponible | No disponible |

No se dispone de information suficiente para comparar con modelos concretos de la misma categoría; no hay datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Cuantización 2-bit: la compresión extrema a 2 bits introduce pérdida de precisión significativa en razonamiento, coherencia y conocimiento factual. No se recomienda para producción sin validación exhaustiva.
- Abliteration: la eliminación de mecanismos de rechazo puede incrementar la generación de contenido inapropiado, sesgado o dañino, y no garantiza una eliminación completa de los filtros del modelo base. Requiere supervisión humana y políticas de uso adecuadas.
- Sesgos conocidos: no se dispone de información sobre sesgos específicos del modelo base o de la variante modificada.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización 2-bit aumenta la probabilidad de errores y fabricación de datos.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia: mistral-5-ecosystem-open-weight-license, con acceso gated; es necesario aceptar términos en Hugging Face. No se detallan restricciones comerciales en la información proporcionada, pero la licencia debe consultarse antes de uso comercial.
- Compatibilidad: el formato MLX 2-bit es específico de Apple Silicon; la conversión a otros formatos (GGUF, safetensors en precisión superior) no está garantizada sin herramientas adicionales.
- Repositorio con 0 likes y 85 descargas: comunidad reducida, sin validación externa publicada.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-2bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
