# RomyR911/Terba

## Resumen

Terba es un modelo de lenguaje orientado al indonesio distribuido por RomyR911 (Romy Rianata) bajo licencia Apache-2.0. Su particularidad es que no incorpora pesos propios: el repositorio no contiene ningún fine-tuning, sino que el modelo consiste en Qwen3.5-2B cuantizado en Q4_K_M (1,28 GB) más un system prompt de identidad. Es, por tanto, un artefacto de empaquetado y configuración sobre el modelo base de Qwen, pensado para ejecución local en CPU mediante llama.cpp.

El interés del proyecto no reside en una mejora de capacidades, sino en la documentación de mediciones empíricas reales sobre una máquina sin GPU: rendimiento de decodificación, prefill, consumo de memoria y precisión en IndoMMLU, además de un análisis metodológico sobre el sesgo de letra en benchmarks de opción múltiple. El autor declara explícitamente que la identidad del modelo vive en el prompt y no en los pesos.

La relevancia actual es doble: por un lado, ofrece una receta reproducible para desplegar un modelo de 2B en CPU con contexto largo; por otro, documenta con rigor las limitaciones de añadir identidad o conocimiento mediante prompting y RAG sobre un modelo pequeño, incluyendo cifras de ablación que cuestionan prácticas habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-2B); no disponible el detalle interno |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; probado solo hasta 10.240 |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no documentadas en el repo |
| Idiomas soportados | Indonesio (id), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (no se alojan en el repo; se remiten a unsloth/Qwen3.5-2B-GGUF) |

## Arquitectura y entrenamiento

Terba no entrena ni ajusta pesos. La arquitectura es la del modelo base Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parámetros, del que no se detallan en la información disponible la composición del dataset, el número de tokens de entrenamiento ni si hubo RLHF o DPO. El autor indica que el modelo base es Apache-2.0 y que la cuantización GGUF Q4_K_M procede de Unsloth.

La "capa" añadida por Terba es un system prompt de identidad (contenido en `serve/identitas.txt`) que se inyecta como mensaje de sistema. Sin ese mensaje, el modelo responde como Qwen. El autor documenta además una innovación operativa: el uso de decodificación especulativa con `--spec-type ngram-mod`, que eleva la decodificación a 29,9 tok/s, frente a 28,80 tok/s con MTP `draft-mtp` (n_max=1) y valores inferiores con un draft de 0,8B (15,94 / 12,35 / 8,66 tok/s para n_max 3/5/8). También documenta que la velocidad está limitada por el ancho de banda de memoria de la CPU: el modelo Q4 lee ~1,19 GB por token.

## Capacidades

- Generación de texto en indonesio e inglés, con foco declarado en indonesio.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado en IndoMMLU no-E).
- Modo thinking del modelo base: el autor advierte que sin `-rea off` el modelo entra en modo razonamiento y deja `content` vacío, consumiendo todos los tokens en `reasoning_content`.
- Ejecución local en CPU mediante llama.cpp y llama-server.
- Gestión de contexto largo (hasta 262.144 tokens nativos, aunque solo validado hasta 10.240).
- Identidad personalizada vía system prompt (no persistente en pesos).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Despliegue local en CPU sin GPU: el modelo está pensado para ejecutarse en un Ryzen 7 5700G con 16 GB de RAM, consumiendo 1,19 GB de pesos y ~2,0 GB RSS, lo que lo hace adecuado para entornos sin acelerador.
- Asistente conversacional en indonesio con contexto largo: la ventana nativa de 262.144 tokens permite mantener conversaciones multi-turno extensas o procesar documentos largos, aunque el autor solo validó hasta 10.240.
- Prototipado y evaluación de pipelines de prompting: al ser un artefacto de configuración, sirve para probar system prompts de identidad y comparar protocolos (plantilla de chat frente a prompt crudo) con mediciones reproducibles.
- Benchmarking metodológico de modelos pequeños: el autor documenta cómo calibrar el sesgo de letra en IndoMMLU, útil para investigadores que evalúan modelos en tareas de opción múltiple.
- Servicio de generación de texto de bajo coste: con 29,9 tok/s de decodificación y 194 tok/s de prefill a 512 tokens, puede sostener cargas ligeras en un solo nodo CPU.
- Experimentación con decodificación especulativa: el repo incluye comparativas de `ngram-mod`, `draft-mtp` y `draft-simple`, útil para ingenieros que optimizan llama.cpp en CPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| IndoMMLU non-E, 1.000 preguntas (plantilla de chat) | 0,4984 |
| IndoMMLU non-E, prompt crudo | 0,4448 |
| IndoMMLU non-E tras calibración de prior de letra (plantilla / crudo) | 0,4656 / 0,4820 |
| Decodificación | 29,9 tok/s (`--spec-type ngram-mod`) |
| Chat end-to-end (incluye prefill) | 26,5 tok/s |
| Prefill | 194 tok/s @512 |
| Tamaño del modelo | 1,19 GB |
| RAM del servidor | 2,0 GB RSS, VmSwap 0 |

Contexto de referencia aportado por el autor: la probabilidad de acierto aleatorio en IndoMMLU es 0,2346 y la de un predictor constante "A" es 0,2473. La columna non-E se usa porque la columna "todas" está contaminada por el sesgo de la letra E (tasa base 8,5%). Los dos protocolos difieren 5,36 puntos en crudo (p=0,000186), pero la diferencia se invierte tras calibrar el prior de letra.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso documentado (ejecución CPU-only); el modelo Q4 ocupa 1,19 GB en disco y ~2,0 GB RSS en servidor.
- GPU recomendadas: no documentadas en la información disponible; el autor solo mide en CPU.
- ¿Cabe en GPU de consumo? No se aportan datos; por tamaño (2B en Q4_K_M, 1,28 GB de archivo) cabría en GPUs de consumo, pero no se ha validado en la información disponible.
- Opciones de despliegue: llama.cpp y llama-server (commit `0a59041`), con `-c 10240 -fa on -ctk f16 -ctv f16`, 5 hilos y `--spec-type ngram-mod`. No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: 29,9 tok/s de decodificación, 26,5 tok/s en chat end-to-end y 194 tok/s de prefill a 512 tokens, medidos en AMD Ryzen 7 5700G (8C/16T, AVX2, sin AVX-512), 16 GB DDR4-3200 dual-channel.
- Ajustes operativos relevantes: `-rea off` para evitar el modo thinking, `--cache-ram 0` para mitigar una fuga de ~3 MB por petición en llama-server (8,4 GB de VmSwap tras ~1.000 peticiones) y `prlimit --memlock=unlimited` para que `-lm mmap+mlock` surta efecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Terba | 2B (Qwen3.5-2B Q4_K_M) | 262.144 nativos (probado 10.240) | Apache-2.0 | Hugging Face (sin pesos propios) | Identidad vía system prompt; mediciones CPU documentadas |
| Qwen/Qwen3.5-2B | 2B | no disponible | Apache-2.0 | Hugging Face | Modelo base sin identidad Terba |
| unsloth/Qwen3.5-2B-GGUF | 2B | no disponible | Apache-2.0 | Hugging Face | Origen del GGUF Q4_K_M usado por Terba |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada; el autor solo aporta cifras de IndoMMLU para Terba y referencias metodológicas (Sahabat-AI con CPT sobre Gemma2-9B, +1,2 puntos IndoMMLU).

## Limitaciones y advertencias

- La identidad está en el prompt, no en los pesos: los clientes que no envíen el system prompt verán respuestas como Qwen.
- El conocimiento no se puede ampliar sin continued pretraining; el autor cita que Sahabat-AI usó 50.000 millones de tokens de CPT sobre Gemma2-9B y solo ganó +1,2 puntos en IndoMMLU.
- RAG no mejora el benchmark en este caso: sobre un índice de 847.408 fragmentos de Wikipedia en indonesio, el recall de recuperación fue del 15,4%, y la ablación en 461 ítems non-E dio baseline 0,5076, `rag` 0,5033 y `rag-shuffled` 0,4859, sin significación.
- Riesgo de alucinación: no cuantificado en la información disponible, pero propio de un modelo de 2B en tareas de conocimiento factual.
- Limitaciones de contexto: aunque el contexto nativo es de 262.144 tokens, solo se ha probado hasta 10.240.
- Sesgo de letra en evaluación: la columna "todas" de IndoMMLU está contaminada por la letra E (tasa base 8,5%); el autor recomienda usar la columna non-E y calibrar el prior de letra antes de comparar modelos.
- La velocidad está limitada por el ancho de banda de memoria de la CPU; la especulación apenas mejora el rendimiento.
- Fuga de memoria conocida en llama-server (~3 MB por petición) que requiere `--cache-ram 0`.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.

## Enlaces

- Repositorio del modelo: https://huggingface.co/RomyR911/Terba
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- No se han encontrado en la información disponible papers, blogs, repositorios de código o demos adicionales.
