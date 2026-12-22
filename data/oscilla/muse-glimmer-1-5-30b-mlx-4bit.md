# Oscilla/Muse-Glimmer-1.5-30B-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-4bit es una cuantización en 4 bits del modelo multimodal Muse-Glimmer-1.5-30B-INT4, publicada por el usuario Oscilla y orientada a la librería MLX de Apple para ejecución en silicio de Apple (chips de la serie M). El modelo original pertenece a meta-models y está etiquetado como `image-text-to-text`, lo que indica que acepta entradas de imagen y texto para generar respuestas conversacionales.

La versión aquí descrita se distribuye en formato safetensors con cuantización int4 y se apoya en entrenamiento con conciencia de cuantización (quantization-aware-training), según las etiquetas de la model card. Su relevancia práctica radica en que permite ejecutar un modelo de aproximadamente 30.000 millones de parámetros en equipos Apple Silicon con memoria unificada, un escenario donde las alternativas en formato GGUF o safetensors estándar resultan menos eficientes.

La información pública disponible es escasa: la model card se limita a describir la cuantización y a incluir avisos legales de LM Studio, sin detallar arquitectura interna, datos de entrenamiento ni resultados de evaluación. Esta ficha refleja únicamente los datos verificables y marca como "no disponible" todo aquello que no aparece en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; arquitectura interna no especificada) |
| Parametros totales | 30B segun el nombre del modelo (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (4 bits), quantization-aware-training |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base. La etiqueta `image-text-to-text` y el pipeline asociado indican que se trata de un modelo multimodal capaz de procesar imágenes y texto conjuntamente, pero no se especifica si emplea un transformer estándar con codificador visual, una arquitectura híbrida o algún otro diseño. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica documentada se limita al proceso de cuantización: el modelo base `meta-models/Muse-Glimmer-1.5-30B-INT4` ya se distribuye en int4, y esta versión lo convierte al formato MLX mediante `mlx_vlm`, una herramienta del ecosistema MLX de Apple Machine Learning Research. La model card menciona que la cuantización MLX fue realizada por el equipo de LM Studio y que el modelo se integra en el programa Community Models de LM Studio. No se detallan técnicas adicionales como decodificación especulativa, atención lineal o mecanismos de razonamiento explícito.

## Capacidades

- Generación de texto conversacional en formato multi-turno, según la etiqueta `conversational`.
- Procesamiento de entradas imagen-texto para generar respuestas textuales (pipeline `image-text-to-text`).
- Ejecución optimizada en Apple Silicon mediante la librería MLX.
- Cuantización int4 con entrenamiento con conciencia de cuantización, orientada a reducir el uso de memoria.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think), visión avanzada o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede integrarse en aplicaciones de escritorio para Apple Silicon que reciben una imagen y una pregunta del usuario y devuelven una descripción o respuesta textual, aprovechando la cuantización int4 para caber en memoria unificada de equipos con 32 GB o más.
- Análisis de capturas y documentos escaneados: en un flujo de trabajo local, el modelo puede procesar imágenes de facturas, formularios o capturas de pantalla y extraer información textual, sin enviar datos a servicios en la nube.
- Prototipado de asistentes conversacionales con contexto visual: útil para desarrolladores que quieren evaluar un modelo de 30B en formato MLX antes de decidir un despliegue en producción, gracias a la integración con LM Studio.
- Accesibilidad y descripción de imágenes: generación de descripciones textuales de imágenes para aplicaciones de lectura asistida, ejecutándose íntegramente en el dispositivo.
- Investigación en cuantización: el modelo sirve como referencia para estudiar el impacto de la cuantización int4 con quantization-aware-training en tareas imagen-texto, comparando su comportamiento frente al modelo base en int4.
- Evaluación de pipelines MLX: desarrolladores que trabajan con `mlx_vlm` pueden usar este repositorio como ejemplo funcional de un modelo multimodal de 30B cuantizado para medir latencia y consumo de memoria en distintos chips de Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 17,4 GB en disco, por lo que se requiere al menos esa cantidad de memoria unificada disponible para cargar los pesos; se recomienda margen adicional para el contexto y las activaciones (orientativamente 24-32 GB en total, estimación no confirmada por el autor).
- GPU recomendadas: chips de Apple Silicon (serie M) con memoria unificada suficiente; el modelo está optimizado para MLX y no está pensado para GPU NVIDIA.
- Compatibilidad con GPU de consumo: sí, en equipos Apple Silicon con 32 GB o más de memoria unificada; no aplica a GPU de consumo NVIDIA en este formato.
- Opciones de despliegue: LM Studio (integración directa según la model card), librería MLX y `mlx_vlm`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oscilla/Muse-Glimmer-1.5-30B-MLX-4bit | 30B (sin verificar) | no disponible | safetensors (MLX, int4) | apache-2.0 | Hugging Face, LM Studio |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B (sin verificar) | no disponible | safetensors (int4) | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (multimodales de aproximadamente 30B en formato MLX) en la documentación proporcionada, por lo que no es posible establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: la model card de LM Studio advierte explícitamente de que los Community Models pueden producir contenido ofensivo, dañino, inexacto o engañoso.
- Limitaciones de contexto o idioma: no se documentan ni la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia declarada es apache-2.0, que permite uso comercial; sin embargo, la model card incluye un descargo de responsabilidad de LM Studio que no garantiza la exactitud, fiabilidad ni idoneidad del modelo.
- Caveats para producción: el modelo está orientado exclusivamente a Apple Silicon mediante MLX; no hay soporte documentado para otros backends. El recuento de parámetros (30B) no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él. El repositorio tiene 0 descargas y 1 like, lo que indica una validación comunitaria mínima. La model card no documenta datos de entrenamiento, evaluación ni alineación, lo que dificulta la evaluación de riesgos en entornos productivos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Oscilla/Muse-Glimmer-1.5-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Creador del modelo original: https://huggingface.co/meta-models
- LM Studio: https://lmstudio.ai
- Discord de LM Studio: https://discord.gg/aPQfnNkxGC
- Librería mlx_vlm: https://github.com/Blaizzy/mlx-vlm
- MLX (Apple Machine Learning Research): https://github.com/ml-explore/mlx
