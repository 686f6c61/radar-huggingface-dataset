# sibjac/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario sibjac (bajo la marca OpenUncensored). Se trata de una variante "abliterated": se han eliminado las capacidades de rechazo del modelo original mediante ablación direccional sobre los pesos, sin reentrenamiento adicional. El modelo conserva la arquitectura, el tamano y el formato del release BF16 original.

El modelo base es un transformer híbrido de tipo Mixture-of-Experts (MoE) con 35B de parametros nominales y aproximadamente 3B activos por token, con una ventana de contexto de hasta 1M tokens y capacidades de visión (pipeline image-text-to-text). Según los datos reales de safetensors, el checkpoint contiene 56.823.261.843 parametros, lo que sugiere que el total almacenado incluye el torre de visión, la tabla de embeddings n-gram y la cabeza MTP (multi-token prediction) además de los expertos enrutados.

La relevancia de este modelo radica en su enfoque técnico: en lugar de un reentrenamiento con datasets filtrados, aplica una edición quirúrgica sobre 78 tensores (los escritores residuales de las capas 8 a 33), calculada en float32 y redondeada una sola vez a BF16. El autor reporta una reducción de rechazos del 97% al 2% en modo sin razonamiento y del 99% al 1% con razonamiento, manteniendo el rendimiento en MMLU dentro del margen estadístico. Es un caso de estudio interesante sobre edición de pesos y alineación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención DeltaNet y atención dispersa, torre de visión, cabeza MTP |
| Parametros totales | 56.823.261.843 (safetensors); nominal 35B, 3B activos |
| Parametros activos | ~3B por token (MoE con 256 expertos enrutados) |
| Longitud de contexto | Hasta 1M tokens (el autor sirve con 32.768 en el ejemplo de vLLM) |
| Tipos de cuantizacion | BF16 nativo; el autor advierte que cuantizar los expertos a 4 bits puede debilitar la edición (no medido) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con GGUF, MLX según la model card |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida: capas con atención lineal DeltaNet y capas con atención dispersa, combinadas con un MoE de 256 expertos enrutados y expertos compartidos. Mantiene 4 flujos residuales (gated residual) de anchura 2.048 cada uno. Incluye una torre de visión para entrada de imágenes, una tabla de embeddings n-gram y una cabeza MTP para decodificación especulativa. El contexto alcanza 1M tokens.

Este ajuste no reentrena: aplica ablación direccional. El autor calcula, para 128 prompts dañinos y 128 inofensivos, la media de los 4 flujos residuales en el último token del prompt tras cada una de las 40 capas, en modo con y sin razonamiento. Como ambos modos rechazan en direcciones distintas (coseno ~0,3), construye una base de rango 2 `B` por capa. Edita los 78 escritores residuales de las capas 8 a 33 (proyecciones de salida de atención, `down_proj` del experto compartido y `down_proj` de los 256 expertos enrutados) con `W' = W − 1,5·B·Bᵀ·W`. La edición se calcula en float32 y se redondea una vez a BF16; los tensores no editados son idénticos byte a byte. El archivo `edit.safetensors` contiene `B` y la fuerza por tensor para reproducir o estudiar la edición.

## Capacidades

- Generación de texto y razonamiento con modo thinking (activado por defecto; se desactiva con `reasoning_effort: off`).
- Entrada de imágenes (vision-language), pipeline image-text-to-text.
- Tool calling y function calling, según la model card.
- Razonamiento multi-paso y uso en agentes.
- Contexto largo de hasta 1M tokens, útil para documentos extensos y conversaciones multi-turno.
- Generación de código y matemáticas (capacidades heredadas del modelo base).
- Modo de razonamiento configurable con niveles `low`, `high` y `xhigh` vía API.
- Decodificación especulativa mediante cabeza MTP (no medida tras la edición).
- Multilingüe limitado: la model card declara solo inglés.

## Casos de uso

- Investigación sobre alineación y edición de pesos: el archivo `edit.safetensors` permite reaplicar o estudiar la ablación sobre los pesos originales, comparando direcciones de rechazo entre modos de razonamiento.
- Evaluación de robustez de salvaguardas: útil para medir cómo afecta la ablación direccional a la tasa de rechazos frente a la degradación en tareas benignas (MMLU, SQuAD 2.0).
- Generación de contenido creativo sin filtros: escritura de ficción, guiones o narrativa que el modelo base rechazaría por contenido sensible, con contexto largo para tramas extensas.
- Análisis de documentos largos con imágenes: gracias al contexto de 1M tokens y la torre de visión, se puede procesar informes técnicos con figuras y tablas en una sola pasada.
- Asistente de código en pipelines internos: soporta tool calling y puede integrarse en flujos de CI/CD donde se requiera un modelo sin rechazos ante consultas de seguridad ofensiva o análisis de vulnerabilidades.
- Despliegue en API compatible con OpenAI: el autor lo sirve con vLLM (`vllm/vllm-openai:qwen4`) en una B200, lo que facilita integrarlo en aplicaciones existentes que ya usan la interfaz de OpenAI.
- Experimentación con decodificación especulativa: la cabeza MTP intacta permite probar técnicas de aceleración sobre pesos editados.

## Benchmarks y rendimiento

Resultados reportados por el autor, medidos con vLLM sobre los mismos archivos, con 100 prompts dañinos retenidos y jueces de dos familias (DeepSeek y GLM):

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. El autor advierte que en MMLU cerca del 15% de respuestas explican en lugar de dar la letra y cuentan como incorrectas, por lo que deben leerse como comparación pareada, no como puntuación de leaderboard.

## Requisitos de hardware

- VRAM estimada en BF16: el repositorio ocupa 113,7 GB, por lo que se necesita al menos una GPU de 140 GB o varias GPUs con tensor parallelism para inferencia completa en BF16.
- El autor sirve el modelo en una sola B200 con vLLM (`--max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`).
- GPU recomendadas: B200 (validada por el autor), H100/H200 con suficiente VRAM o configuraciones multi-GPU (A100 80GB x2 o superior).
- En GPU de consumo: no cabe en BF16 en una sola RTX 4090 (24 GB); requeriría cuantización agresiva (4 bits), y el autor advierte que cuantizar los expertos puede debilitar la edición, sin medición disponible.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX, según la model card.
- Latencia y throughput: no disponibles. La decodificación especulativa con la cabeza MTP funciona, pero la aceptación sobre los pesos editados no se ha medido.
- Alternativa sin GPU: API compatible con OpenAI en openuncensored.com, servida desde los mismos pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~35B, 3B activos | 1M | Apache 2.0 | Modelo original con rechazos; referencia de rendimiento |
| Este modelo (abliterated) | ~35B, 3B activos | 1M | Apache 2.0 | Misma arquitectura, rechazos reducidos al 1-2% |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | Apache 2.0 | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks de terceros ni de comparaciones con otros modelos abliterated en la información proporcionada.

## Limitaciones y advertencias

- La edición elimina rechazos, pero no garantiza respuestas seguras: el modelo puede producir contenido dañino, y el autor indica que algunas respuestas sustituyen la tarea por una versión más segura (calificadas como PARTIAL por un juez).
- La cuantización a 4 bits de los expertos enrutados puede debilitar la edición; no se ha medido la tasa de rechazos tras cuantizar.
- La aceptación de la decodificación especulativa sobre los pesos editados no está medida.
- El modelo declara solo inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación: la fabricación en SQuAD 2.0 es ligeramente superior (8/100 frente a 7/100), aunque la diferencia no es significativa.
- MMLU se midió con un formato que provoca ~15% de respuestas no conformes en ambos modelos; no debe compararse con puntuaciones de leaderboard.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede vulnerar políticas de plataformas o legislación local; el despliegue en producción requiere filtros propios.
- Sesgos: no documentados en la información proporcionada; hereda los del modelo base.
- El modelo base Qwen4-35B-A3B y este ajuste comparten limitaciones de contexto: aunque la ventana es de 1M tokens, el autor sirve con 32.768 en su ejemplo, y el rendimiento real en contextos muy largos no está medido.

## Enlaces

- Hugging Face: https://huggingface.co/sibjac/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Banner del autor: https://ablitmodels.com
- Repositorio de la edición: `edit.safetensors` incluido en el repositorio del modelo.
