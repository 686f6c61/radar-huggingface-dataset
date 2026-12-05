# SAC-Flow/Qwen3.8-27B

## Resumen

SAC-Flow/Qwen3.8-27B es un modelo multimodal de tipo image-text-to-text publicado en Hugging Face por el usuario SAC-Flow bajo licencia Apache 2.0. El repositorio declara la arquitectura `qwen3_5` y un total de 27.781.427.952 parámetros (aproximadamente 27,8 mil millones), con pesos en formato safetensors y un tamaño de repositorio de 55,6 GB, lo que sugiere pesos en precisión bf16/fp16. Está etiquetado como compatible con endpoints y orientado a uso conversacional, lo que indica que puede desplegarse mediante la infraestructura de inferencia de Hugging Face.

El modelo se presenta como una variante de la familia Qwen 3.5 con capacidad de procesamiento conjunto de imagen y texto, es decir, acepta entradas multimodales y genera respuestas en lenguaje natural. El nombre "Qwen3.8-27B" sugiere una revisión o ajuste sobre una base Qwen de 27B, aunque no se dispone de documentación oficial que confirme la relación exacta con los modelos publicados por Alibaba Qwen. El acceso está restringido (gated): es necesario aceptar las condiciones en la página del repositorio antes de descargar los pesos.

La relevancia de esta ficha es limitada por la escasez de información publicada: el repositorio no incluye model card detallada, no declara idiomas soportados y no aporta resultados de benchmarks. Cualquier evaluación en producción debería basarse en pruebas propias y en la verificación de la procedencia de los pesos, dado que el autor no es el desarrollador original de la familia Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal image-text-to-text, según tag del repositorio) |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no se declara configuración MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio etiqueta el modelo con la arquitectura `qwen3_5` y el pipeline `image-text-to-text`, lo que indica un transformer multimodal con codificador de visión y decodificador de lenguaje, capaz de recibir pares imagen-texto y generar texto. El tamaño de 27,8B parámetros y los 55,6 GB de pesos son coherentes con un modelo denso en bf16 (27,8B × 2 bytes ≈ 55,6 GB), sin indicios de mezcla de expertos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de alineación (RLHF, DPO u otros) ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. Tampoco se documenta si el modelo es un ajuste fino, una fusión de pesos o un entrenamiento desde cero. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag `conversational`.
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text`): descripción de imágenes, respuesta a preguntas visuales y razonamiento sobre contenido gráfico.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`), lo que facilita el despliegue gestionado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede mantener diálogos multi-turno combinando texto e imágenes, adecuado para interfaces de chat donde el usuario adjunta capturas o fotografías.
- Descripción automática de imágenes para accesibilidad: generación de texto alternativo y descripciones detalladas a partir de imágenes, aprovechando el pipeline image-text-to-text.
- Extracción de información de documentos escaneados: lectura de facturas, formularios o tickets y conversión a texto estructurado mediante prompting.
- Moderación de contenido visual asistida: análisis de imágenes con preguntas guiadas para detectar elementos concretos, siempre con revisión humana.
- Soporte técnico con capturas de pantalla: el usuario envía una captura de un error y el modelo interpreta la interfaz y propone pasos de resolución.
- Prototipado rápido de aplicaciones VLM: al estar disponible vía transformers y ser compatible con endpoints, sirve para validar productos de visión-lenguaje antes de invertir en modelos mayores.
- Análisis de imágenes en investigación: experimentación académica con un VLM de 27B bajo licencia Apache 2.0, sin las restricciones de licencias propietarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 56 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 64-80 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 28-30 GB, viable en una A100 40GB o en dos RTX 4090.
- VRAM estimada en cuantización de 4 bits: alrededor de 15-18 GB, potencialmente ejecutable en una RTX 4090 (24 GB), aunque la cuantización no está publicada oficialmente y requeriría conversión propia.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para precisión completa; A100 40GB o 2× RTX 4090 para 8 bits.
- Cabe en GPU de consumo: solo con cuantización agresiva (4 bits) y asumiendo que las herramientas de cuantización soporten la arquitectura `qwen3_5`.
- Opciones de despliegue: transformers (librería declarada), endpoints de Hugging Face; vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura concreta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| SAC-Flow/Qwen3.8-27B | ~27,8B | no disponible | Apache 2.0 | Sí (image-text-to-text) | Gated en HF |
| Qwen2.5-VL-32B (Alibaba) | 32B | 128K (según model card pública) | Apache 2.0 | Sí | Público en HF |
| Gemma 3 27B (Google) | 27B | 128K (según model card pública) | Gemma License | Sí | Público en HF |
| InternVL2.5-26B | 26B | 32K (según model card pública) | MIT | Sí | Público en HF |

La comparación es orientativa: los datos de los modelos alternativos provienen de sus model cards públicas, mientras que para SAC-Flow/Qwen3.8-27B no se dispone de contexto declarado ni de benchmarks que permitan una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Ausencia de model card: no hay documentación sobre datos de entrenamiento, sesgos, idiomas ni evaluación, lo que dificulta auditar el modelo.
- Procedencia incierta: el autor (SAC-Flow) no es el desarrollador original de la familia Qwen; conviene verificar el origen de los pesos antes de usarlos en producción.
- Riesgo de alucinación: sin benchmarks ni evaluaciones publicadas, no puede cuantificarse la fiabilidad de las respuestas.
- Idiomas no declarados: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés.
- Contexto desconocido: no se especifica la ventana de contexto, lo que impide planificar casos de uso con documentos largos.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la automatización de despliegues.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad sobre posibles reclamaciones derivadas de los datos de entrenamiento no documentados.
- Cuantizaciones no publicadas: no hay GGUF ni AWQ oficiales, por lo que el despliegue en hardware de consumo requiere trabajo adicional y validación.
- Soporte de tooling incierto: no se confirma compatibilidad con vLLM, TGI o llama.cpp para la arquitectura `qwen3_5`.

## Enlaces

- Hugging Face: https://huggingface.co/SAC-Flow/Qwen3.8-27B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
