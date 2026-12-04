# TokenAI-zer/Qwen4-35B-A3B-abliterated-oQ6-mtp

## Resumen

Qwen4-35B-A3B-abliterated-oQ6-mtp es una cuantización de 6 bits en formato MLX del modelo Qwen4-35B-A3B, una variante "abliterated" (sin censura) publicada por TokenAI-zer. El modelo parte del repositorio orcarouter/Qwen4-35B-A3B-abliterated-GGUF y está orientado a ejecución en Apple Silicon mediante la librería MLX. Se trata de un modelo MoE (mixture of experts) multimodal de tipo image-text-to-text, con capacidades de decodificación especulativa (MTP, multi-token prediction).

El modelo declara 56.823.261.843 parámetros totales en sus pesos safetensors, aunque su denominación comercial indica 35B en total y 3B activos por token, lo que apunta a una arquitectura de mezcla de expertos con activación dispersa. El repositorio ocupa 48,7 GB y combina pesos MLX cuantizados con soporte para visión, lo que lo hace relevante para desarrolladores que quieran desplegar un modelo multimodal grande en hardware de Apple sin depender de CUDA.

La licencia es Apache 2.0, aunque el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face. Los idiomas declarados son inglés y chino. No se dispone de información sobre el entrenamiento original, los datos utilizados ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con soporte multimodal image-text-to-text y MTP (multi-token prediction) |
| Parametros totales | 56.823.261.843 (según safetensors); denominación comercial 35B-A3B |
| Parametros activos | 3B (según denominación del modelo; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (oQ6), formato MLX |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantización oQ6 |
| Libreria | mlx |
| Tamano del repo | 48,7 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo MoE con capacidades multimodales (pipeline image-text-to-text) y con soporte de MTP (multi-token prediction), una técnica de decodificación especulativa que permite predecir varios tokens por paso para acelerar la inferencia. El modelo base es una variante "abliterated", es decir, una versión en la que se han eliminado o atenuado los mecanismos de rechazo del modelo original, lo que da lugar a un modelo "uncensored".

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni las innovaciones técnicas del modelo original Qwen4-35B-A3B. Tampoco se detalla el proceso de cuantización oQ6 aplicado por TokenAI-zer más allá de que produce pesos MLX de 6 bits. La etiqueta "mtp" sugiere que el modelo conserva o incorpora cabezas de predicción multi-token para decodificación especulativa, pero no se especifica cómo se ha implementado en esta cuantización.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento multimodal image-text-to-text: acepta imágenes y texto como entrada.
- Decodificación especulativa mediante MTP (multi-token prediction).
- Ejecución en Apple Silicon a través de MLX.
- Modelo "abliterated": sin mecanismos de rechazo, orientado a usos sin censura.
- No se confirma soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se confirma soporte de audio ni otras modalidades distintas de imagen y texto.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización de 6 bits permiten ejecutar un modelo MoE multimodal de gran tamaño en equipos Mac con memoria unificada, sin necesidad de GPUs NVIDIA.
- Análisis de imágenes con descripción textual: al ser image-text-to-text, puede emplearse para generar descripciones, responder preguntas sobre imágenes o extraer información de documentos escaneados en inglés o chino.
- Investigación sobre modelos sin censura: la variante abliterated resulta útil para estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados de investigación.
- Prototipado de asistentes conversacionales multilingües (en/zh): adecuado para experimentar con conversaciones multi-turno en esos dos idiomas.
- Evaluación de decodificación especulativa: la inclusión de MTP permite medir el impacto de la predicción multi-token en latencia y throughput sobre MLX.
- Desarrollo de aplicaciones de visión por computador asistidas por lenguaje: clasificación, captioning o VQA en pipelines locales de Apple Silicon.
- Pruebas de cuantización: útil como referencia para comparar la calidad de la cuantización oQ6 frente a otros formatos (GGUF, etc.) del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 48,7 GB en cuantización de 6 bits, por lo que se necesita un equipo Apple Silicon con al menos 64 GB de memoria unificada para cargar el modelo con margen para el contexto y los buffers de inferencia.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4 Pro, Max y Ultra). El formato MLX no está pensado para GPUs NVIDIA o AMD.
- Cabe en GPU consumer: no aplica en el sentido tradicional; requiere Mac con memoria unificada suficiente (64 GB o más recomendable).
- Opciones de despliegue: MLX (librería nativa), mlx-lm y herramientas compatibles con MLX. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-oQ6-mtp | 56,8B (35B-A3B nominal) | no disponible | Apache 2.0 | MLX safetensors 6-bit | Multimodal, abliterated, MTP, gated |
| Qwen4-35B-A3B-abliterated-GGUF (modelo base) | 35B-A3B (nominal) | no disponible | Apache 2.0 | GGUF | Variante GGUF del mismo modelo abliterated |
| Modelos MoE multimodales de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas en términos de rendimiento o benchmarks.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargarlo.
- Modelo "abliterated": la eliminación de mecanismos de rechazo implica que puede generar contenido sensible, ofensivo o inapropiado; no es adecuado para producción orientada al público sin filtros adicionales.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- No se dispone de información sobre la longitud de contexto, lo que dificulta planificar aplicaciones con ventanas largas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos sobre su tasa en este modelo.
- La cuantización de 6 bits puede degradar la calidad respecto al modelo original en tareas sensibles.
- Compatibilidad limitada a MLX/Apple Silicon; no se confirma su uso en otros ecosistemas.
- No se confirma soporte de tool calling ni de agentes, por lo que no debe asumirse en producción.
- Licencia Apache 2.0 permite uso comercial, pero el carácter abliterated y la falta de benchmarks exigen validación previa.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-abliterated-oQ6-mtp
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
