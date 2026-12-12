# Newbiest/AGLET

## Resumen

AGLET (Anchor-Guided Listwise Expansion Tuning) es un reranker generativo de 4B parámetros especializado en recuperación de conversaciones. Lo desarrolla el autor Newbiest y se distribuye como un fine-tune de zstanjj/MemSifter-4B-Thinking, que a su vez deriva de la familia Qwen3. El modelo recibe una consulta (query) y una lista de sesiones candidatas, y genera directamente un objeto JSON con los índices de las sesiones ordenados por relevancia decreciente, en lugar de puntuar cada par consulta-documento por separado.

La propuesta resuelve un problema concreto de los rerankers listwise: la degradación del rendimiento cuando el número de candidatos crece ("expansion robustness"). AGLET aplica un ajuste guiado por ancla para mantener la calidad del ranking a medida que se amplía la lista de candidatos. El checkpoint publicado es el resultado de fusionar el adaptador LoRA entrenado con el modelo base MemSifter-4B-Thinking en los pesos finales.

Es relevante para pipelines de recuperación conversacional (memoria de agentes, historial de chat, búsqueda de sesiones) donde se necesita reordenar decenas de sesiones por relevancia con un único paso de generación. Con 4.022.468.096 parámetros y pesos en safetensors, encaja en GPU de consumo con cuantización y se integra en el ecosistema transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3 vía MemSifter-4B-Thinking) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el ejemplo usa `dtype="auto"`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (con avisos upstream: MemSifter MIT y Qwen3 Apache 2.0) |
| Formato de pesos | safetensors |
| Tarea (pipeline) | text-ranking (reranking listwise) |
| Modelo base | zstanjj/MemSifter-4B-Thinking |
| Tamaño del repo | 8.1 GB |
| Librería | transformers (probado con 4.57.6) |

## Arquitectura y entrenamiento

AGLET es un fine-tune de MemSifter-4B-Thinking, que hereda la arquitectura decoder-only de la familia Qwen3 con 4B parámetros. El entrenamiento consiste en un ajuste LoRA (Anchor-Guided Listwise Expansion Tuning) posteriormente fusionado en los pesos. El modelo opera como reranker generativo listwise: en lugar de emitir un score por documento, produce una secuencia JSON con los índices de las sesiones ordenados por relevancia, lo que permite reordenar toda la lista en una sola pasada de decodificación.

La innovación técnica central es el ajuste guiado por ancla para robustez ante la expansión de la lista de candidatos, según el título del paper asociado ("Lost in the Expansion: Anchor-Guided Tuning for Expansion-Robust LLM Reranking"). El prompt de evaluación emplea la etiqueta `/no_think` y una etiqueta think vacía, con decodificación greedy en el quickstart; para reproducir los resultados del paper se usa el evaluador AGLET vLLM, que muestrea con temperatura 0.6 y un JSON schema. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Reranking listwise de sesiones de conversación: genera un ranking JSON de índices ordenados por relevancia.
- Generación de JSON estructurado conforme a un esquema (`{"ranking":[i,j,...]}`).
- Manejo de listas de candidatos con top-k configurable (el ejemplo usa `min(10, len(sessions))`).
- Robustez ante la expansión del número de candidatos (objetivo declarado del ajuste AGLET).
- Modo de razonamiento heredado del modelo base (etiquetas think), desactivable con `/no_think`.
- Integración con transformers y con un evaluador vLLM específico.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Recuperación de memoria en agentes conversacionales: dado el historial de un agente y una consulta del usuario, AGLET reordena las sesiones previas por relevancia para inyectar solo las más útiles en el contexto, reduciendo tokens y ruido.
- Búsqueda en historial de chat de atención al cliente: reordena decenas de sesiones de un cliente para que el operador vea primero las conversaciones relacionadas con la incidencia actual.
- Reranking en pipelines RAG conversacionales: segunda etapa tras un retriever denso, donde AGLET reordena las sesiones candidatas y mejora la precisión del contexto final.
- Evaluación de sistemas de memoria de LLM: sirve como componente de referencia para medir la calidad de recuperación de sesiones en benchmarks de memoria conversacional.
- Deduplicación y priorización de conversaciones: ordena sesiones por relevancia para descartar las irrelevantes antes de pasarlas a un modelo mayor.
- Prototipado rápido de buscadores de conversaciones: al devolver JSON indexado, se integra directamente en aplicaciones que necesitan un orden de resultados sin postprocesar scores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 8 GB solo para pesos (4B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- Con cuantización de 8 bits: aproximadamente 4-5 GB de pesos; en 4 bits, en torno a 2-3 GB, más overhead.
- GPU recomendadas: A100 o H100 para evaluación a escala con vLLM; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más en bf16, y en 8-12 GB con cuantización.
- Opciones de despliegue: transformers (ejemplo oficial con 4.57.6), vLLM (evaluador AGLET), y cuantización compatible con el ecosistema transformers; llama.cpp/Ollama no confirmados en la información disponible.
- Latencia y throughput: no disponibles. El ejemplo limita la generación a 96 tokens nuevos con parada en `}`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AGLET | 4.022.468.096 | no disponible | Reranking listwise conversacional | MIT | Hugging Face (Newbiest/AGLET) |
| MemSifter-4B-Thinking (base) | 4B (aprox.) | no disponible | Memoria/razonamiento conversacional | MIT (según aviso incluido) | Hugging Face (zstanjj) |
| Rerankers listwise basados en Qwen3 | no disponible | no disponible | Reranking | según variante | no disponible |

No se dispone de datos de rendimiento comparativo entre AGLET y alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo se han publicado 18 descargas y 0 likes: modelo muy reciente y con poca validación comunitaria.
- No hay benchmarks publicados en la información disponible; el rendimiento real frente a alternativas no está verificado de forma independiente.
- El modelo genera JSON de índices; una salida mal formada o un índice fuera de rango requiere validación en producción.
- El quickstart usa decodificación greedy, mientras que los resultados del paper usan muestreo con temperatura 0.6 y JSON schema: los resultados pueden diferir.
- Idiomas soportados no declarados: el comportamiento multilingüe no está garantizado.
- Longitud de contexto no disponible: no se puede planificar el tamaño máximo de lista de candidatos sin pruebas empíricas.
- Riesgo de alucinación de índices o de omitir candidatos relevantes en listas largas.
- Licencia MIT para las modificaciones AGLET, pero la distribución incluye avisos upstream (MemSifter MIT y Qwen3 Apache 2.0) que deben respetarse en uso comercial y redistribución.
- No hay información sobre sesgos conocidos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Newbiest/AGLET
- Modelo base: https://huggingface.co/zstanjj/MemSifter-4B-Thinking
- Paper citado (referencia bibliográfica, sin URL en la información disponible): Zhu et al., "Lost in the Expansion: Anchor-Guided Tuning for Expansion-Robust LLM Reranking", 2026.
- Repositorio y demos adicionales: no disponibles en la información proporcionada.
