# TokenAI-zer/Qwen4-35B-A3B-abliterated-oQ4-mtp

## Resumen

Qwen4-35B-A3B-abliterated-oQ4-mtp es una cuantización de 4 bits en formato MLX del modelo Qwen4-35B-A3B en su variante "abliterated" (sin censura). Lo publica el usuario TokenAI-zer sobre el trabajo previo de orcarouter, y está pensado para ejecutarse en Apple Silicon mediante el framework MLX. El modelo base es un transformer de tipo Mixture of Experts (MoE) con arquitectura identificada como qwen4_moe, orientado a tareas de imagen-texto-a-texto (multimodal) y generación de lenguaje.

La ficha técnica declarada en el repositorio indica 56.823.261.843 parámetros totales según los tensores safetensors, aunque el nombre comercial del modelo es "35B-A3B", lo que sugiere 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token (patrón habitual en MoE con expertos dispersos). El repositorio ocupa 35,2 GB, coherente con una cuantización de 4 bits del checkpoint. Incluye la etiqueta mtp (multi-token prediction) y speculative-decoding, lo que apunta a módulos auxiliares para decodificación especulativa.

Es relevante para desarrolladores que trabajan en Mac con chip Apple Silicon y necesitan un modelo multimodal sin restricciones de contenido, con licencia Apache 2.0 y capacidad de decodificación especulativa. El acceso está restringido (gated): hay que aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (qwen4_moe) |
| Parametros totales | 56.823.261.843 (según safetensors); nombre comercial 35B-A3B |
| Parametros activos | aproximadamente 3B (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (oQ4), formato MLX |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantización oQ4 |
| Pipeline | image-text-to-text (multimodal) |
| Libreria | mlx |
| Tamano del repo | 35,2 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con visión integrada (pipeline image-text-to-text). La nomenclatura "A3B" indica activación de aproximadamente 3 mil millones de parámetros por token sobre un total nominal de 35 mil millones, patrón típico de MoE con enrutamiento disperso. La variante "abliterated" implica que se han eliminado o neutralizado direcciones de rechazo en el espacio de activaciones, dando lugar a un modelo sin censura alineada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada.

La cuantización oQ4 es una variante de 4 bits para MLX, y el sufijo mtp indica la presencia de módulos de multi-token prediction, utilizados para decodificación especulativa (speculative decoding), técnica que acelera la generación prediciendo varios tokens por paso y verificándolos en paralelo. No se dispone de detalles sobre la innovación concreta de atención ni sobre la estrategia de entrenamiento multimodal (número de pares imagen-texto, resolución de entrada, etc.).

## Capacidades

- Generación de texto y razonamiento general en inglés y chino.
- Comprensión de imágenes y respuesta multimodal (image-text-to-text).
- Decodificación especulativa mediante módulos MTP, orientada a reducir latencia en Apple Silicon.
- Cuantización de 4 bits optimizada para MLX, con menor huella de memoria.
- Variante abliterated: sin mecanismos de rechazo alineados, responde a solicitudes que modelos alineados rechazarían.
- No se confirma soporte de tool calling ni function calling en la información disponible.
- No se confirma soporte explícito de agentes o razonamiento multi-paso.
- Idiomas: inglés y chino; el castellano no está declarado como soportado.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantización de 4 bits permiten ejecutar el modelo en equipos con memoria unificada amplia, sin GPU dedicada.
- Investigación sobre alineación y seguridad: la variante abliterated sirve para estudiar el comportamiento de modelos sin rechazo y comparar con la versión alineada.
- Análisis de imágenes con descripción textual: al ser image-text-to-text, se puede usar para extraer descripciones, etiquetas o resúmenes de imágenes en pipelines locales.
- Prototipado de asistentes multilingües inglés-chino: útil para aplicaciones dirigidas a esos dos mercados sin depender de APIs externas.
- Evaluación de decodificación especulativa: los módulos MTP permiten medir ganancias de throughput frente a decodificación autoregresiva estándar en MLX.
- Generación de contenido sin restricciones en entornos controlados: para investigación creativa o red teaming, siempre con revisión humana posterior.
- Pruebas de cuantización: comparar la calidad de oQ4 frente a otras cuantizaciones del mismo modelo base en tareas de visión y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 35,2 GB en cuantización de 4 bits; se recomienda al menos 40-48 GB de memoria unificada para cargar el modelo con margen para el contexto y los buffers de visión.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Max con 48 GB o más, M4 Max). No está pensado para GPUs NVIDIA por el formato MLX.
- Cabe en consumer GPU: no en el sentido habitual (NVIDIA/AMD); en Apple Silicon de gama alta sí, siempre que la memoria unificada sea suficiente.
- Opciones de despliegue: framework MLX (librería declarada). No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la presencia de MTP sugiere optimización para decodificación especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-oQ4-mtp | 56,8B totales (nominal 35B-A3B) | no disponible | Apache 2.0 | MLX safetensors 4-bit | Multimodal, abliterated, MTP, Apple Silicon |
| Qwen4-35B-A3B-abliterated-GGUF (base) | 35B-A3B | no disponible | Apache 2.0 | GGUF | Mismo modelo base, formato GGUF para llama.cpp |
| Modelos MoE multimodales de la familia Qwen (versiones previas) | variable | no disponible | variable | safetensors/GGUF | Alternativas de referencia de la misma familia |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: elimina los mecanismos de rechazo, por lo que puede generar contenido dañino, ofensivo o inexacto sin filtros. Requiere moderación externa en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no especificada; no se puede planificar su uso en tareas de contexto largo sin verificación.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la distribución automatizada.
- Formato MLX: no es portable a GPUs NVIDIA ni a la mayoría de stacks de servidor; queda circunscrito a Apple Silicon.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza abliterated puede entrar en conflicto con políticas de contenido de plataformas o con obligaciones regulatorias.
- No se confirma soporte de tool calling ni de agentes; verificar antes de integrar en pipelines automatizados.
- La discrepancia entre el nombre comercial (35B) y los parámetros reales (56,8B) debe tenerse en cuenta al estimar requisitos de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/TokenAI-zer/Qwen4-35B-A3B-abliterated-oQ4-mtp
- Modelo base (GGUF): https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Framework MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
