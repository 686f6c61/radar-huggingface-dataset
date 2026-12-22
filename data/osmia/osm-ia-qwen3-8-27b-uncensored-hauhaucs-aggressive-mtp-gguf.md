# OSMIA/OSM-IA-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF

## Resumen
OSM-IA-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF es una redistribución en formato GGUF del modelo Qwen3.8-27B de Qwen, publicada por el usuario OSMIA y basada en una cuantización previa de HauhauCS (variante "Aggressive"). Se trata de un modelo denso de 27 000 millones de parámetros con codificador de visión, orientado a tareas image-text-to-text, con la particularidad de incorporar un perfil de "desinhibición" (uncensored) y un sidecar de decodificación especulativa denominado HauhauCS FastMTP.

El modelo conserva las capacidades nativas de Qwen3.8-27B (texto, razonamiento, agentes, imagen y vídeo) y añade una cabeza MTP (Multi-Token Prediction) embebida junto con el sidecar FastMTP, que según la model card acelera la generación hasta 3,02x en modo documento y 1,93x en modo razonamiento frente a la versión sin MTP. El repositorio ocupa 172,5 GB y ofrece una escalera completa de cuantizaciones (desde Q8_K_P hasta IQ2_M) más un proyector de visión BF16 y el sidecar FastMTP-32K.

La relevancia actual reside en que combina tres tendencias del ecosistema open source: cuantizaciones GGUF optimizadas con perfiles específicos por modelo (K_P), decodificación especulativa ligera mediante cabezas MTP, y variantes "sin rechazo" para casos de uso donde el filtrado de seguridad del modelo base resulta limitante. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de visión; 64 capas de lenguaje, hidden size 5.120, FFN 17.408; 48 capas Gated DeltaNet y 16 capas de atención con compuerta; cabeza MTP embebida |
| Parametros totales | 27B (según nombre del modelo; no se detalla desglose) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el sidecar FastMTP se etiqueta como "32K") |
| Tipos de cuantizacion | Q8_K_P, Q8_0, Q6_K_P, Q6_K, Q5_K_P, Q5_K_M, Q4_K_P, Q4_K_M, IQ4_XS, Q3_K_P, Q3_K_M, IQ3_M, IQ3_XS, Q2_K_P, IQ2_M |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto), proyector de visión BF16 en GGUF, sidecar FastMTP en GGUF |

## Arquitectura y entrenamiento
El modelo es un transformer causal denso de 27B parámetros con 64 capas, hidden size de 5.120 y FFN de 17.408, con un vocabulario de 248.320 tokens (con padding). Una innovación estructural destacable es la mezcla de capas: 48 capas Gated DeltaNet (atención lineal de estado recurrente) combinadas con 16 capas de atención con compuerta, lo que reduce el coste de atención en contextos largos. Incorpora además una cabeza MTP (Multi-Token Prediction) nativa embebida en los tensores del modelo, que permite decodificación especulativa sin un modelo borrador externo.

El entrenamiento original de Qwen3.8-27B no se detalla en la información disponible (número de tokens, composición del dataset, uso de RLHF/DPO). La model card indica explícitamente que "no se han modificado datasets ni capacidades previstas": esta redistribución solo aplica el perfil de desinhibición "Aggressive" de HauhauCS, que según el autor logra 0/465 rechazos en su evaluación interna. El sidecar FastMTP-32K (903 MB) es una pieza adicional de aceleración calibrada sobre toda la escalera de cuantizaciones a máxima longitud de contexto nativa.

## Capacidades
- Generación de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) heredado de Qwen3.8.
- Capacidades agénticas y de uso de herramientas (tool calling / function calling) preservadas del modelo base.
- Comprensión de imagen y vídeo mediante el proyector BF16 separado (mmproj, 931 MB), con pipeline image-text-to-text.
- Capacidades multilingües, con foco declarado en inglés y chino.
- Decodificación especulativa mediante MTP nativa y sidecar FastMTP opcional.
- Perfil "Aggressive" de desinhibición: respuestas directas, sin preámbulos y con comportamiento de rechazo minimizado.
- Compatibilidad con endpoints y runtimes GGUF estándar (llama.cpp, LM Studio).

## Casos de uso
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con razonamiento y, si se activa el proyector de visión, puede procesar capturas o documentos enviados por el usuario; la ventana de contexto nativa de Qwen3.8-27B permite mantener historiales largos.
- Generación de código en producción: soporta tool calling y razonamiento multi-paso, por lo que puede integrarse en pipelines de CI/CD como asistente de revisión o generación de parches, ejecutando herramientas del entorno.
- Análisis de imágenes y vídeo en flujos de inspección: con el mmproj BF16 cargado, el modelo describe y razona sobre fotogramas o capturas, útil en triaje de tickets con adjuntos o moderación visual.
- Agentes autónomos de larga duración: la combinación de capas Gated DeltaNet (coste lineal de atención) y decodificación especulativa FastMTP reduce la latencia en tareas agénticas de muchos pasos, donde el throughput de generación es el cuello de botella.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ4_XS (15,71 GB) y Q4_K_P (17,92 GB) caben en GPUs de 24 GB, permitiendo inferencia local de un modelo de 27B con visión.
- Investigación sobre alineación y filtrado de seguridad: la variante "Aggressive" con 0/465 rechazos declarados sirve como caso de estudio para medir el impacto del perfil de desinhibición en utilidad frente a riesgo, comparándola con el modelo base.
- Servicio de generación de documentación técnica en inglés y chino: el vocabulario de 248.320 tokens y el soporte multilingüe facilitan tareas de traducción y redacción técnica bilingüe.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de aceleración del sidecar FastMTP: hasta 3,02x en throughput de generación (TG) en modo documento y 1,93x en modo razonamiento frente a la versión sin MTP; y hasta un 35,2 % más de TG en documento y un 21,1 % más en razonamiento frente al MTP embebido estándar. También declara 0/465 rechazos en la evaluación interna de desinhibición. No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware
- VRAM estimada para inferencia (solo pesos de texto, sin contar KV cache): IQ2_M ~10,32 GB; Q2_K_P ~10,68 GB; IQ3_XS ~12,18 GB; IQ3_M ~12,79 GB; Q3_K_P ~13,44 GB; IQ4_XS ~15,71 GB; Q4_K_P ~17,92 GB; Q5_K_P ~20,22 GB; Q6_K_P ~25,92 GB; Q8_K_P ~31,46 GB.
- Añadir ~931 MB si se carga el proyector de visión BF16 y ~903 MB si se carga el sidecar FastMTP-32K.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_K_P y contextos largos; RTX 4090 (24 GB) para IQ4_XS, Q4_K_P y, con margen ajustado, Q5_K_P; GPUs de 16 GB para IQ3_M o IQ3_XS; GPUs de 12 GB para IQ2_M o Q2_K_P con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantizaciones de 4 bits; en RTX 4080/4070 Ti (16 GB) con 3 bits; en GPUs de 12 GB solo con cuantizaciones de 2 bits y contexto corto.
- Opciones de despliegue: llama.cpp y LM Studio (soporte GGUF estándar); el autor indica compatibilidad con runtimes GGUF sin build especial. vLLM, TGI y Ollama no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo; solo los multiplicadores relativos de FastMTP indicados en la sección de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSM-IA-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF | 27B denso | No disponible | Sí (mmproj BF16) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B denso | No disponible | Sí | Apache 2.0 | Pesos originales en Hugging Face |
| HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF | 27B denso | No disponible | Sí | Apache 2.0 | GGUF en Hugging Face (origen de esta redistribución) |

La comparativa con modelos de otros fabricantes de tamaño similar (por ejemplo, la familia Llama o Mistral de ~27-32B) no está disponible en la información proporcionada. Respecto al modelo base, la diferencia principal es el perfil de desinhibición y el sidecar FastMTP; respecto al repositorio de HauhauCS, esta ficha es una re-subida con idéntico contenido técnico.

## Limitaciones y advertencias
- El perfil "Aggressive" elimina el comportamiento de rechazo (0/465 según el autor), lo que implica un riesgo elevado de generar contenido dañino, ilegal o inseguro; no es apto para despliegues orientados al público sin capas de moderación adicionales.
- El propio autor recomienda una variante "Balanced" para trabajo agéntico de contexto largo sensible a la fiabilidad; la variante Aggressive prioriza respuestas directas sobre la adherencia a instrucciones de seguridad.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de error factual.
- La model card no detalla la longitud de contexto nativa ni el impacto de las cuantizaciones de 2 y 3 bits en la calidad; las cuantizaciones IQ2_M y Q2_K_P son propensas a degradación notable.
- Los cuantos K_P pueden mostrarse como "?" en la columna de cuantización de LM Studio (problema de visualización, no de carga).
- El widget de compatibilidad de hardware de Hugging Face puede no reconocer los cuantos K_P; hay que usar "View variants" o "Files and versions".
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial de una variante desinhibida puede entrar en conflicto con políticas de plataforma o normativa sectorial; conviene revisar el marco legal aplicable.
- El repositorio ocupa 172,5 GB, lo que exige espacio en disco considerable si se descarga la escalera completa de cuantizaciones.
- No se dispone de información sobre sesgos específicos introducidos por el ajuste de desinhibición.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF
- Repositorio original de HauhauCS: https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Discord del autor: https://discord.gg/hKrYsatX9X
- Los resultados de búsqueda web para "OSMIA" corresponden a entidades no relacionadas (una empresa francesa de polinización, una marca de jabón y una revista de himenópteros) y no son relevantes para este modelo.
