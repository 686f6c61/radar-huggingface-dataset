# ovi-distill/gemma3-distillation-students

## Resumen

`ovi-distill/gemma3-distillation-students` no es un modelo único, sino una colección de artefactos de investigación del proyecto ovi-distill, centrado en destilación on-policy de modelos de lenguaje. El repositorio agrupa decenas de ejecuciones de entrenamiento que comparan dos métodos: OVI denso frente a GKD (Generalized Knowledge Distillation) y sus variantes de referencia, usando como estudiante variantes de Gemma 3 de 1B y 4B y como profesor una copia local de Gemma 3 12B en modo texto.

El propósito declarado por el autor es exclusivamente permitir la reevaluación de los experimentos; los pesos no están ajustados para ningún uso práctico. Cada carpeta corresponde a una ejecución nombrada con el patrón `<grupo>__<celda>__s<semilla>`, y dentro de cada una el subdirectorio `global_step_<N>/actor/huggingface/` contiene el estudiante en formato Hugging Face, con las LoRA fusionadas cuando existe `lora_merged.json`.

Por tanto, se trata de material de reproducibilidad para investigar metodologías de destilación (con y sin LoRA, distintos learning rates, semillas y datasets de evaluación como GSM8K y MATH), no de un modelo listo para producción. Su relevancia es metodológica: permite auditar y replicar comparativas entre destilación on-policy densa y destilación clásica sobre la familia Gemma 3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Gemma 3) |
| Parámetros totales | 1B y 4B según la ejecución (estudiantes); profesor de 12B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (formato Hugging Face, transformers) |

## Arquitectura y entrenamiento

Los estudiantes son variantes de Gemma 3 (1B y 4B) en tres configuraciones de partida: `google/gemma-3-1b-it`, `gemma-3-4b-it-text` y checkpoints SFT intermedios (`gemma-3-1b-pt-sft-lr1e-4-e3`, `gemma-3-4b-pt-sft`). El profesor es siempre una copia local de `gemma-3-12b-it-text`. El entrenamiento combina destilación on-policy densa (OVI, con parámetro `eta1`) frente a GKD con divergencia forward-KL sobre top-128 tokens (`gkd_fkl_top128`), sobre los conjuntos GSM8K y MATH, con learning rates entre 3e-6 y 3e-4 y múltiples semillas (s0, s1, s2) para medir varianza.

El repositorio incluye metadatos de entrenamiento (`data.pt`, `fsdp_config.json`, `lora_train_meta.json`) y pesos con LoRA fusionada cuando procede. El entrenamiento se realizó presumiblemente con FSDP (por la presencia de `fsdp_config.json`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni detalles de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento matemático, heredadas del modelo base Gemma 3.
- Resolución de problemas de GSM8K y MATH, que son los objetivos de destilación del proyecto.
- No se documenta soporte explícito de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de lo que aporta el modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking, visión, audio) en estos artefactos.

## Casos de uso

- Reproducción de experimentos de destilación: cargar cada carpeta `global_step_<N>/actor/huggingface/` con transformers para replicar las comparativas OVI frente a GKD sobre GSM8K y MATH.
- Auditoría metodológica: analizar la varianza entre semillas (s0, s1, s2) para evaluar la estabilidad de cada método de destilación.
- Estudio de LoRA en destilación: comparar ejecuciones con y sin `lora_merged.json` para medir el impacto de la fusión de adaptadores.
- Investigación sobre learning rates: las ejecuciones cubren un rango de 3e-6 a 3e-4, lo que permite estudiar la sensibilidad del estudiante al ritmo de aprendizaje.
- Comparativa de checkpoints de partida: contrastar estudiantes que parten de modelos IT frente a checkpoints SFT intermedios para aislar el efecto del preentrenamiento.
- Base para nuevas investigaciones: reutilizar los estudiantes destilados como punto de partida en experimentos propios de destilación o ajuste fino, siempre respetando la licencia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el estudiante de 1B requiere aproximadamente 2-3 GB en fp16 y en torno a 1 GB en cuantización de 4 bits; el de 4B, unos 8-9 GB en fp16 y 3-4 GB en 4 bits (estimaciones orientativas, no confirmadas en la información).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) para el 1B; RTX 4090 o A100 para el 4B en fp16.
- Cabe en GPU consumer: sí, ambos tamaños en cuantización adecuada.
- Opciones de despliegue: transformers (formato nativo del repositorio); vLLM, llama.cpp u Ollama requerirían conversión previa, no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ovi-distill/gemma3-distillation-students | 1B / 4B | no disponible | no disponible | gemma | Hugging Face |
| google/gemma-3-1b-it | 1B | no disponible en la información | referencia base | gemma | Hugging Face |
| google/gemma-3-4b-it | 4B | no disponible en la información | referencia base | gemma | Hugging Face |
| gemma-3-12b-it-text (profesor) | 12B | no disponible en la información | referencia base | gemma | Hugging Face |

## Limitaciones y advertencias

- Los artefactos son material de investigación y no están ajustados para ningún uso práctico, según advierte el propio autor.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al derivar de Gemma 3, heredan los sesgos del modelo base.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que impone restricciones y obligaciones específicas.
- No hay información sobre cuantizaciones publicadas ni sobre conversión a formatos como GGUF.
- El repositorio contiene decenas de ejecuciones; es necesario seleccionar cuidadosamente la carpeta concreta y el paso (`global_step_<N>`) adecuados.
- No se han publicado métricas de rendimiento que permitan validar la calidad de los estudiantes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ovi-distill/gemma3-distillation-students
- Repositorio complementario de copias locales: `ovi-distill/*-local-model-copies` (referenciado en la model card, sin URL directa disponible)
- Modelo base Gemma 3 1B: https://huggingface.co/google/gemma-3-1b-it
- Modelo base Gemma 3 4B: no disponible URL directa en la información
- Modelo profesor Gemma 3 12B: no disponible URL directa en la información
