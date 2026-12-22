# turkishai/Kumru-2B

## Resumen

Kumru-2B es un modelo de lenguaje de 2.375 millones de parámetros (~2,4B) desarrollado desde cero por VNGRS específicamente para el idioma turco. Esta ficha corresponde a la versión instruct (fine-tuned con supervisión), distribuida como espejo por la comunidad Turkish AI del repositorio original `vngrs-ai/Kumru-2B` bajo licencia Apache 2.0. El modelo está preentrenado sobre un corpus limpio y deduplicado de 500 GB durante 300B de tokens, y ajustado posteriormente con 1M de ejemplos supervisados.

Su relevancia radica en dos factores: por un lado, está entrenado nativamente para turco con un tokenizador BPE propio de 50.176 tokens, lo que según el autor reduce entre un 38% y un 98% el número de tokens necesarios frente a modelos multilingües con vocabularios mayores; por otro, su tamaño compacto (2,4B) permite ejecutarlo en GPUs de consumo. La arquitectura es de tipo transformer denso, con una longitud de contexto nativa de 8.192 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (tag `mistral` en el Hub) |
| Parámetros totales | 2.375.138.304 (~2,4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (nativa); contexto efectivo estimado por el autor entre 1.128 y 1.618 tokens frente a modelos multilingües |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 4,8 GB) |

## Arquitectura y entrenamiento

Kumru-2B es un transformer denso de tipo decoder-only, etiquetado en el Hub con la arquitectura `mistral`. El preentrenamiento se realizó sobre un corpus de 500 GB limpio y deduplicado durante 300B de tokens, usando el dataset `vngrs-ai/vngrs-web-corpus`. Posteriormente se aplicó un ajuste supervisado (SFT) sobre 1M de ejemplos para obtener la versión instruct que describe esta ficha.

La innovación técnica más destacable es su tokenizador: un BPE moderno con vocabulario de 50.176 tokens, regex de pre-tokenización y plantilla de chat integrada, diseñado específicamente para turco. El autor reporta que modelos open source comparables consumen entre un 38% y un 98% más de tokens para representar el mismo texto turco, lo que se traduce en menor coste y mayor velocidad de inferencia. No se especifica en la información disponible si hubo etapas de RLHF o DPO, ni el detalle de la composición del dataset más allá del corpus citado.

## Capacidades

- Generación de texto en turco con plantilla de chat (roles system, user y assistant).
- Razonamiento y respuesta conversacional multi-turno.
- Corrección de errores gramaticales en turco, tarea en la que el autor destaca su rendimiento.
- Resumen de textos (text summarization), también señalada como fortaleza.
- Soporte de código y matemáticas según la model card (tokenizador preparado para ello).
- Capacidad multilingüe: limitada al turco según el campo `language` del Hub.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- No se documenta decodificación especulativa ni atención lineal.

## Casos de uso

- Atención al cliente en turco: el modelo gestiona conversaciones multi-turno con una ventana de 8.192 tokens y una plantilla de chat nativa, adecuado para bots de soporte en mercados turcos donde el coste por token importa.
- Corrección gramatical y edición de textos: el autor lo señala como tarea fuerte; puede integrarse en herramientas de revisión de contenido turco para detectar y corregir errores.
- Resumen automático de documentos: útil para condensar noticias, informes o correos en turco, aprovechando su tokenizador eficiente para textos largos.
- Generación de contenido en turco: redacción de artículos, descripciones de producto o publicaciones para marketing con menor consumo de tokens que modelos multilingües.
- Asistente educativo en turco: explicación de conceptos, resolución de dudas y apoyo a estudiantes, con despliegue local en GPUs de consumo.
- Procesamiento de corpus turcos a escala: su eficiencia de tokenización reduce costes en pipelines de etiquetado, clasificación o generación masiva sobre el corpus `vngrs-web-corpus` u otros.
- Prototipado de chatbots en investigación: al ser Apache 2.0 y de 2,4B, permite experimentación académica sin restricciones comerciales.

## Benchmarks y rendimiento

El autor evalúa Kumru-2B (y Kumru-7B) en el benchmark Cetvel, un conjunto orientado a turco. La model card indica que Kumru supera a modelos significativamente mayores como LLaMA-3.3-70B, Gemma-3-27B, Qwen-2-72B y Aya-32B, destacando en corrección gramatical y resumen. Sin embargo, no se proporcionan cifras numéricas concretas en la información disponible, por lo que no se puede construir una tabla comparativa con valores.

No se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~4,8 GB de pesos, más overhead de activaciones y KV cache (aproximadamente 6-8 GB en total según longitud de contexto).
- En cuantización de 8 bits: ~2,4 GB de pesos; en 4 bits: ~1,2 GB.
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090, RTX 3090 o RTX 4080 para uso local.
- Cabe en GPUs de consumo: sí, en RTX 3060 12 GB o superiores en fp16; en RTX 4060 8 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte explícito de llama.cpp, Ollama o vLLM, aunque al ser safetensors y arquitectura mistral son compatibles con herramientas estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kumru-2B (este) | 2,4B | 8.192 | Turco | Apache 2.0 | Hugging Face (`vngrs-ai/Kumru-2B`) |
| Kumru-2B-Base | 2,4B | 8.192 | Turco | Apache 2.0 | Hugging Face (`vngrs-ai/Kumru-2B-Base`) |
| Kumru-7B | 7B (aprox.) | No disponible | Turco | No disponible | Demo en kumru.ai |
| Aya-32B | 32B | No disponible | Multilingüe | No disponible | Hugging Face |

El autor compara Kumru con LLaMA-3.3-70B, Gemma-3-27B, Qwen-2-72B y Aya-32B en el benchmark Cetvel, indicando que Kumru obtiene mejores resultados pese a su menor tamaño, aunque sin cifras numéricas en la información disponible. La ventaja diferencial de Kumru-2B frente a esos modelos es su tokenizador nativo para turco y su licencia Apache 2.0 permisiva.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para turco; su rendimiento en otros idiomas no está documentado y probablemente sea limitado.
- El contexto efectivo estimado por el autor (1.128-1.618 tokens) es mucho menor que la ventana nativa de 8.192, lo que puede afectar tareas que requieran contexto largo real.
- Riesgo de alucinación inherente a modelos de 2,4B; no se documentan mecanismos de mitigación.
- Sesgos conocidos: no disponibles en la información proporcionada; el corpus de entrenamiento (`vngrs-web-corpus`) puede introducir sesgos propios de datos web.
- Licencia Apache 2.0: permite uso comercial sin restricciones significativas, pero el repositorio es un espejo mantenido por la comunidad Turkish AI; se recomienda citar y usar el repositorio original `vngrs-ai/Kumru-2B`.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no debe asumirse su disponibilidad en producción.
- El modelo fue creado y actualizado en diciembre de 2026 según metadatos del Hub; verificar compatibilidad con versiones recientes de transformers.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/turkishai/Kumru-2B
- Repositorio original: https://huggingface.co/vngrs-ai/Kumru-2B
- Versión base: https://huggingface.co/vngrs-ai/Kumru-2B-Base
- Demo de la versión 7B: https://kumru.ai/
- Dataset de entrenamiento: https://huggingface.co/datasets/vngrs-ai/vngrs-web-corpus
- Cita: Turker, Meliksah; Ari, Erdi; Han, Aydin (2025), "Kumru", https://huggingface.co/vngrs-ai/Kumru-2B
