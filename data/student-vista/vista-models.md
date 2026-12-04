# Student-vista/VISTA-models

## Resumen

VISTA-models es un repositorio de pesos que agrupa los cuatro componentes desplegados de un pipeline de vision-lenguaje orientado a la verificación de telemetría en vehículos aéreos no tripulados (UAV). No se trata de un modelo único, sino de una colección de cuatro artefactos entrenados por el autor (Student-vista): un estimador de densidad basado en el codificador visual de SmolVLM-256M, un adaptador LoRA de subtitulado sobre SmolVLM-256M-Instruct, y dos verificadores cruzados (self check y peer check) construidos sobre DeBERTa-v3-small.

El problema que aborda es la validación automática de descripciones generadas a partir de imágenes de UAV contra datos de telemetría, usando un esquema de comprobación en dos etapas: el modelo de subtitulado produce un relato y los cross-encoders verifican su consistencia. Es relevante para quienes investigan pipelines multimodales ligeros con verificación interna, ya que todos los componentes caben en hardware modesto (el adaptador LoRA pesa solo 11 MB y el backbone es de 256M de parámetros).

La información pública es escasa: el repositorio tiene cero descargas y cero likes, no declara pipeline ni idiomas, y la licencia figura como "other" sin texto adicional. Los datos técnicos disponibles provienen únicamente de la model card y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal: SmolVLM-256M (vision-language) + LoRA + dos cross-encoders DeBERTa-v3-small |
| Parametros totales | No disponible (backbone SmolVLM-256M: 256M; DeBERTa-v3-small: no disponible en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin variantes GGUF declaradas) |
| Idiomas soportados | No disponibles |
| Licencia | other (sin texto de licencia en la informacion) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El pipeline combina cuatro modelos. El estimador de densidad usa el codificador visual de SmolVLM-256M con una cabeza propia (358 MB, semilla 42). El adaptador de subtitulado es un LoRA de rango 16 sobre SmolVLM-256M-Instruct (11 MB), entrenado con un esquema "tier-first" en el que el tier se rellena previamente en inferencia. Los dos verificadores son cross-encoders basados en DeBERTa-v3-small (552 MB cada uno): el self check se entrena con mezcla de datos y el peer check añade negativos por "evidence-replay". Ambos usan semilla 42 como semilla desplegada, con resultados para las semillas 43 y 44 en `results/results_caption_stage2/`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. El adaptador requiere descargar el backbone `HuggingFaceTB/SmolVLM-256M-Instruct` de Hugging Face en el primer uso; los dos verificadores incluyen sus propios pesos y tokenizador.

## Capacidades

- Generación de subtítulos (captioning) de imágenes de UAV mediante el adaptador LoRA sobre SmolVLM-256M-Instruct.
- Estimación de densidad visual a partir del codificador de SmolVLM-256M con cabeza dedicada.
- Verificación de consistencia de descripciones frente a telemetría mediante dos cross-encoders (self check y peer check).
- Razonamiento en dos etapas: subtitulado seguido de comprobación cruzada con negativos de evidencia.
- Procesamiento de imágenes y texto (vision-language) en el componente de subtitulado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo thinking.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Verificación de informes de vuelo UAV: el pipeline genera un subtítulo de la imagen y los cross-encoders comprueban su coherencia con la telemetría, permitiendo detectar descripciones inconsistentes en auditorías automatizadas.
- Control de calidad de datasets de teledetección: el estimador de densidad y el captioner pueden preetiquetar imágenes aéreas y los verificadores filtrar anotaciones ruidosas antes de incorporarlas a un corpus de entrenamiento.
- Monitorización de flotas de drones en investigación: integración del adaptador LoRA (11 MB) en un servicio ligero que resuma escenas capturadas y marque discrepancias frente a los registros de sensores.
- Evaluación de alucinaciones en modelos visión-lenguaje pequeños: los dos cross-encoders sirven como mecanismo de referencia para medir si un caption se apoya en evidencia visual o en texto inventado.
- Prototipado académico con hardware limitado: el backbone de 256M y los verificadores de 552 MB permiten desplegar el pipeline completo en una GPU de consumo para experimentos de verificación multimodal.
- Reproducibilidad de experimentos: las semillas 42, 43 y 44 documentadas permiten replicar resultados y comparar variantes del esquema de verificación en publicaciones.
- Filtrado previo en pipelines de anotación humana: los verificadores pueden priorizar qué captions requieren revisión manual, reduciendo el coste de anotación en proyectos de visión aérea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los componentes (backbone de 256M, verificadores de 552 MB), el pipeline completo es viable en GPUs de consumo con 8-16 GB de VRAM en precisión completa o fp16.
- GPU recomendadas: no disponibles en la información; por tamaño, una RTX 3060/4060 o superior sería suficiente para el adaptador y los verificadores.
- Cabe en GPU de consumo: sí, previsiblemente, dado el reducido tamaño de todos los componentes.
- Opciones de despliegue: no se documentan en la información (no se mencionan vLLM, llama.cpp, Ollama ni TGI); el repositorio incluye scripts `models/download_models.py` y `code/setup/link_assets.sh` para la disposición de pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VISTA-models | 256M (backbone) + verificadores | No disponible | Captioning UAV + verificación | other | Hugging Face (0 descargas) |
| SmolVLM-256M-Instruct | 256M | No disponible en esta ficha | Vision-language general | No disponible en esta ficha | Hugging Face |
| DeBERTa-v3-small | No disponible en esta ficha | No disponible | Cross-encoder texto | No disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Repositorio con cero descargas y cero likes: no hay evidencia de validación por la comunidad ni de uso en producción.
- Licencia "other" sin texto: es imprescindible contactar con el autor antes de cualquier uso comercial.
- Idiomas no declarados: no se puede garantizar el comportamiento multilingüe del captioner ni de los verificadores.
- Longitud de contexto no documentada: limita la planificación de conversaciones o documentos largos.
- Riesgo de alucinación inherente al captioning visión-lenguaje, mitigado solo parcialmente por los cross-encoders de verificación.
- Los verificadores están entrenados específicamente para el dominio UAV y telemetría; su generalización a otros dominios no está documentada.
- El adaptador LoRA depende de descargar el backbone en el primer uso, lo que introduce una dependencia externa de red y de la disponibilidad del modelo base.
- Sesgos conocidos: no documentados en la información disponible.
- No se documentan limitaciones de cuantización ni requisitos de precisión para reproducir los resultados de las semillas 42, 43 y 44.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Student-vista/VISTA-models
- Modelo base del captioner: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct
- Modelo base de los verificadores: https://huggingface.co/microsoft/deberta-v3-small
