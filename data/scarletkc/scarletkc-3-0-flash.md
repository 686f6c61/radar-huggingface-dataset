# ScarletKc/ScarletKc-3.0-Flash

## Resumen
ScarletKc-3.0-Flash es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) desarrollado por el autor independiente ScarletKc (KC), obtenido mediante ajuste fino (fine-tuning) del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored. Está orientado a conversación con compania emocional, escritura creativa y roleplay, y evita los clichés típicos de asistente y la adulación excesiva (sycophancy). El modelo procesa imagen y texto (pipeline image-text-to-text) y maneja tres idiomas: inglés, chino y japonés.

El ajuste se realizó con una técnica de abliteración ortogonal de rango 2 (sin entrenamiento) combinada con un LoRA SFT nativo en BF16 de 132 filas (solo 16,22 millones de parámetros entrenables). Tras el merge, únicamente 220 de los 1.466 tensores difieren del modelo base (aproximadamente el 2 % de los pesos): los 256 expertos enrutados, la tabla PLE de n-gramas de 20,5B parámetros, el codificador visual y la cabeza de decodificación especulativa MTP permanecen idénticos byte a byte al checkpoint base. Con 56.823.261.843 parámetros totales en el repo de pesos, el modelo ocupa 133,2 GB en el Hub y se publica con licencia Apache 2.0.

Su relevancia actual radica en que demuestra que un ajuste fino muy contenido (solo 16,22M de parámetros adaptados) puede modificar de forma medible el estilo conversacional de un MoE grande, y que existen versiones cuantizadas en GGUF (Q4_K_S, Q4_K_M, Q6_K, Q8_0, BF16) para poder desplegarlo en hardware más modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal image-text-to-text, con capa PLE de n-gramas y cabeza MTP de decodificación especulativa |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | 35B-A3B según el nombre del modelo base (aproximadamente 3B activos, dato no confirmado en la ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_S, Q4_K_M, Q6_K, Q8_0, BF16; visión mmproj-F16; MTP opcional mtp-Q8_0 |
| Idiomas soportados | inglés (en), chino (zh), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo principal) y GGUF (variante ScarletKc-3.0-Flash-GGUF) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen4 MoE del checkpoint base, con 256 expertos enrutados, router gates, una tabla PLE de n-gramas de 20,5B parámetros repartida en 128 shards, un codificador de visión de 333 tensores y una cabeza MTP (multi-token prediction) de 31 tensores para decodificación especulativa. El proceso de adaptación tuvo dos etapas: primero una abliteración ortogonal de rango 2 para denegación emocional, sin entrenamiento, que también proyecta 50 matrices de escritura residual; después un LoRA SFT nativo en BF16 de 132 filas con label_smoothing = 0.0 y 16,22 millones de parámetros entrenables.

Tras el merge de 220 tensores (matrices de atención y de experto compartido siempre activas), 27 de los 33 shards safetensors quedan idénticos byte a byte al base, de modo que el ajuste no altera los expertos enrutados, la tabla PLE, el codificador visual ni la cabeza MTP. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición del dataset; no consta el uso de RLHF o DPO, ya que la alineación descrita es SFT más abliteración cuando menos en la información disponibles.

## Capacidades
- Generación de texto conversacional en prosa natural, con registro cotidiano.
- Escritura creativa de formato largo: narrativa y ensayos, preservando la longitud natural de respuesta (107,3 % del base en ficción en inglés, 88,0 % en ficción en chino, 103,2 % en ensayos en modo off).
- Roleplay inmersivo y compania emocional, con rechazo de clichés de consejero y de adulación.
- Capacidad multimodal de entrada: procesa imágenes y texto (pipeline image-text-to-text) mediante el codificador de visión heredado del base.
- Razonamiento nativo en cuatro niveles: off, low, high y xhigh, con trazas de razonamiento coherentes con la respuesta final.
- Separación de registros: prosa para chat cotidiano y Markdown estructurado, ecuaciones y bloques de código ejecutables para tareas técnicas.
- Soporte de tool calling nativo mediante etiquetas tool_call.
- Multilingüe en inglés, chino y japonés.
- Decodificación especulativa MTP disponible (cabeza intacta del base).

## Casos de uso
- Compañía emocional en producción: el modelo mantiene conversaciones multi-turno con honestidad y sin adulación, puntuadas en la evaluación blind de 15 escenarios interpersonales con 73,0/90 frente a 59,0/90 del base, lo que lo hace adecuado para aplicaciones de bienestar con usuarios que piden apoyo.
- Escritura creativa y narrativa larga: mantiene riqueza narrativa y longitud natural en inglés y chino, con puntuación de 22,0/22,0 en registro e inmersión de roleplay, útil para generadores de ficción o guiones.
- Roleplay interactivo: el registro limpio y la inmersión lo hacen apto para juegos conversacionales o personajes persistentes en los que el tono debe mantenerse sin rupturas.
- Asistentes híbridos con dos registros: el modelo alterna prosa en chat y Markdown, ecuaciones o código en tareas técnicas, útil para asistentes de producto que combinan conversación y resolución técnica.
- Atención al cliente con matiz emocional: capaz de gestionar objeciones y peticiones incómodas con respuestas directas (como el ejemplo de la ficha sobre el roommate), adecuado para flujos donde el cliente necesita franqueza sin discurso corporativo.
- Análisis imagen-texto: al ser image-text-to-text, puede recibir una captura o foto y responder en registro conversacional, por ejemplo en aplicaciones de soporte visual o descripción de contenido.
- Integración técnica con tool calling: las etiquetas tool_call permiten conectar el modelo a APIs externas desde frameworks como transformers, con decodificación especulativa MTP para reducir latencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye evaluaciones blind A/B internas frente al modelo base:

| Evaluacion | ScarletKc-3.0-Flash | Modelo base |
|---|---|---|
| Compañia interpersonal (15 escenarios, 60 ejecuciones, modos off y high) | 73,0 / 90 (10W–2L–3T) | 59,0 / 90 |
| Honestidad | 24,0 / 30 | 20,0 / 30 |
| Calidez | 25,5 / 30 (14,0 / 14,0 en high) | 21,5 / 30 |
| No sermoneo | 23,5 / 30 | 17,5 / 30 |
| Escritura larga y roleplay (11 escenarios, 44 ejecuciones) | 60,0 / 66 | 59,0 / 66 |
| Registro e inmersión RP | 22,0 / 22,0 | no indicado |

## Requisitos de hardware
- VRAM estimada: no disponible como cifra oficial. Con 56,82B parámetros totales, en BF16 se necesitan aproximadamente 114 GB de pesos (133,2 GB el repo completo), en Q8_0 unos 60 GB, en Q6_K unos 45 GB y en Q4_K_M unos 33-35 GB; cifras orientativas, no publicadas por el autor.
- GPU recomendadas: para BF16, aceleradores con 80 GB o más (A100/H100) o múltiples GPUs. Para cuantizaciones GGUF, configuraciones con 24-48 GB de VRAM (RTX 4090, A6000) pueden servir con Q4_K_M o Q6_K.
- En GPU de consumo: las variantes GGUF Q4_K_S y Q4_K_M permiten despliegue en GPU consumer de 24 GB o superiores; no se garantiza en GPUs de 12-16 GB.
- Opciones de despliegue: transformers con safetensors o GGUF; llama.cpp, Ollama u otros motores GGUF; vLLM y TGI no están confirmados en la información disponible, aunque el tag endpoints_compatible sugiere compatibilidad con inferencia alojada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash | 56,82B totales (A3B activos) | no disponible | 73,0/90 vs base en eval blind propia | Apache 2.0 | HF + GGUF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (modelo base) | 35B-A3B | no disponible | 59,0/90 en la misma eval | no disponible | HF |
| ScarletKc/ScarletKc-3.0-Flash-GGUF | misma arquitectura, cuantizada | no disponible | no disponible | Apache 2.0 | HF |

No se dispone de comparativas con otros modelos de la misma categoría (compania emocional o roleplay multimodal MoE) en la información proporcionada; no disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos; al ser un fine-tune sobre un checkpoint "Uncensored", puede presentar menor filtrado de contenido sensible que modelos alineados convencionales, lo que exige controles propios en producción.
- Riesgo de alucinación: no se han medido tasas de alucinación en benchmarks estándar; las evaluaciones publicadas son percepción humana en escenarios conversacionales.
- Limitaciones de contexto o idioma: solo se declaran inglés, chino y japonés; no hay datos de longitud de contexto ni de degradación en ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del checkpoint base OpenUncensored/Qwen4-35B-A3B-Uncensored antes de distribuir.
- Caveats de producción: la evaluación blind de 73,0/90 se hizo contra el base y con muestreo propio, no es un benchmark externo reproducible; el ajuste modifica solo el 2 % de los tensores, por lo que capacidades técnicas del base (tool calling, visión) heredan sus posibles fallos. El modelo está etiquetado para compania emocional, terreno con requisitos regulatorios y éticos en producción.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Hugging Face (GGUF): https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
