# NotHereNorThere/QwasiLinear-0.8B

## Resumen

QwasiLinear-0.8B es una variante experimental del modelo Qwen3.5-0.8B creada por el usuario independiente NotHereNorThere, en la que se han sustituido cuatro de las seis capas de atención completa (full attention) del modelo original por capas nativas Gated DeltaNet (GDN) procedentes del propio Qwen3.5. El resultado es un checkpoint híbrido con 22 de sus 24 capas funcionando como atención lineal y únicamente dos capas (las capas 11 y 19) manteniendo atención completa, lo que reduce el tamaño del KV cache frente al modelo base manteniendo una calidad muy cercana en las pruebas realizadas por el autor.

El modelo resuelve un problema concreto en el despliegue de modelos con contexto largo: el coste y el crecimiento de la memoria KV cache. Al convertir capas de atención completa en capas GDN, el cache por secuencia baja de 66,8 MiB a 39,0 MiB en contexto de 4K y de 210,8 MiB a 87,0 MiB en 16K (en BF16), con una variante opcional de KV cache en 8 bits que reduce aún más esos valores. Es relevante porque demuestra que es posible eliminar la mayoría de las capas de atención completa en un modelo híbrido GDN/attention moderno sin destruir la capacidad de recuperación exacta a larga distancia, siempre que se conserven al menos dos capas.

Con 765 millones de parámetros, pesos en safetensors (BF16) más GGUFs complementarios, licencia Apache-2.0 y soporte directo en `transformers` mediante la clase `Qwen3_5ForCausalLM` sin código personalizado, es un checkpoint útil sobre todo para experimentación en mecanismos de atención híbrida y eficiencia de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido GDN (Gated DeltaNet) + full attention, basado en Qwen3.5-0.8B; 22 de 24 capas con atención lineal GDN (18 nativas + capas 3, 7, 15 y 23 convertidas) y 2 capas con full attention (11 y 19) |
| Parámetros totales | 765.203.904 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor oficial; el autor ha validado recuperación exacta hasta 16K tokens y el modelo base Qwen3.5-0.8B soporta contextos largos |
| Tipos de cuantización | BF16 en `model.safetensors`; GGUFs complementarios incluidos; KV cache opcional en FP8 (8 bits) para las dos capas de atención completa mediante `quant_kv.py` |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Qwen3.5 ya es de por sí un modelo híbrido entre Gated DeltaNet y atención completa. Este checkpoint parte de Qwen3.5-0.8B y sustituye las capas de atención completa 3, 7, 15 y 23 por módulos GDN nativos del propio Qwen, dejando intactas las capas 11 y 19. `config.json` es la fuente autoritativa: `layer_types` marca 11 y 19 como `full_attention` y el resto como `linear_attention`. El cache no es constante —de ahí el nombre "quasi": 23,0 MiB de estado GDN son fijos y las dos capas de atención restantes añaden 4 KiB por token (unos 2 KiB por token en 8 bits).

El método, bautizado por el autor como ALMOST (Attention Layer Modification via Optimized State Transplants), pasó por un análisis de interpretabilidad mecánica de las capas de atención para decidir su sensibilidad y función, pruebas con hedgehog attention y LoLCATs (que no funcionaron), sustitución iterativa de capas y calibración con Taylor. Las capas convertidas y el resto se ajustaron conjuntamente con pérdidas de profesor/respuesta, con una continuación de 458.752 tokens sobre ejemplos de 16K tokens de texto más recuperación. El intento de convertir también las capas 11 y 19 hizo explotar la perplejidad y colapsó la recuperación en contexto, por lo que se abandonó.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y recuperación de información en contexto largo: recuperación exacta de 4 dígitos y de opción múltiple validada a 1K, 4K, 8K y 16K tokens.
- Eficiencia de contexto: menor KV cache que el modelo base, reducción más pronunciada con el helper opcional de KV cache en 8 bits.
- Compatibilidad directa con `transformers` mediante `Qwen3_5ForCausalLM`, sin código de modelo personalizado.
- Compatibilidad esperada con llama.cpp (el autor indica que *debería* funcionar y que el convertidor de Qwen3.5 lee `layer_types`), aunque la conversión GGUF no se ejecutó en el espacio del autor.
- Tool calling, function calling, agentes, visión, audio y modo thinking: no disponible (modelo text-only de 0,8B sin datos al respecto).

## Casos de uso

- Procesado de documentos largos con presupuesto de memoria ajustado: el menor KV cache por secuencia permite procesar 16K tokens en 87,0 MiB (55,5 MiB con KV en 8 bits) frente a 210,8 MiB del stock, útil en entornos con vRAM limitada.
- Investigación en atención lineal y modelos híbridos: sirve como punto de partida reproducible para estudiar cuántas capas de full attention necesita realmente un modelo GDN/attention, con el método y los resultados documentados por el autor.
- Asistente conversacional ligero en inglés: con 765M parámetros y BF16 cabe en GPU de consumo y puede gestionar conversaciones multi-turno con historial largo moderado.
- Recuperación de datos exactos en contexto (números, registros, respuestas de opción múltiple): la recuperación exacta validada a 16K lo hace apto para tareas de extracción sobre prompts largos.
- Despliegue con cuantización GGUF en CPU o GPU de gama baja usando llama.cpp (compatibilidad esperada, no confirmada en el espacio del autor).
- Servir embebido como componente de un pipeline mayor de `transformers` que requiera menos memoria por petición concurrente gracias al cache reducido.
- Prototipado de destilación o comparación frente al Qwen3.5-0.8B stock usando los mismos parámetros y tokenizador.

## Benchmarks y rendimiento

Mediciones del autor frente a Qwen3.5-0.8B stock en pruebas fijas:

| Métrica | Stock | Este checkpoint |
|---|---:|---:|
| Perplejidad WikiText-103 @ 1K | 19,44 | 20,23 |
| Perplejidad WikiText-103 @ 4K | 15,42 | 16,67 |
| Recuperación exacta 4 dígitos, 4K / 8K / 16K | 12/12 en cada | 12/12 en cada |
| Recuperación 4 opciones, 1K / 4K / 8K | 12/12 en cada | 12/12 en cada |

Tamaño de cache por secuencia (KV attention en BF16, sin activaciones transitorias de prefill):

| Contexto | Stock | Este checkpoint | Este checkpoint + KV FP8 opcional |
|---:|---:|---:|---:|
| 4K | 66,8 MiB | 39,0 MiB | 31,2 MiB |
| 8K | 114,8 MiB | 55,0 MiB | 39,3 MiB |
| 16K | 210,8 MiB | 87,0 MiB | 55,5 MiB |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las pruebas de recuperación son una sonda sintética pequeña de 12 registros/preguntas por longitud, según advierte el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: con 765M parámetros, alrededor de 1,6-2 GB en BF16 para los pesos; el cache KV añade 39-87 MiB por secuencia en BF16 según contexto (31-55 MiB con KV en 8 bits), lejos de los 67-211 MiB del stock.
- GPU recomendadas: cualquier GPU moderna con 4 GB o más de VRAM; no requiere A100 ni H100. El modelo está pensado para ejecución ligera.
- Cabe en GPU de consumo: sí, con holgura en RTX 3060/4060 (8-12 GB) y similares, incluso en GPUs de 4 GB con cuantización GGUF.
- Opciones de despliegue: `transformers` con `Qwen3_5ForCausalLM` (vía documentada); llama.cpp con GGUFs (compatibilidad esperada, no verificada en el espacio del autor); otros servidores tipo vLLM o TGI no están mencionados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas de atención completa | Contexto validado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| QwasiLinear-0.8B | 765M | 2 (capas 11, 19) | Recuperación exacta hasta 16K | Apache-2.0 | Hugging Face (NotHereNorThere) |
| Qwen3.5-0.8B stock | ~0,8B | 6 | Modelo base de esta conversión | Apache-2.0 (según metadatos de la base) | Hugging Face (Qwen) |

No hay datos de otros modelos comparables en la información proporcionada; las alternativas de la misma categoría (híbridos GDN/attention de tamaño similar) no están documentadas en las fuentes disponibles.

## Limitaciones y advertencias

- Las pruebas de recuperación y perplejidad son sondas sintéticas pequeñas (12 registros/preguntas por longitud) y un conjunto fijo de WikiText-103; no constituyen una evaluación amplia.
- El checkpoint aumenta la perplejidad respecto al stock (20,23 frente a 19,44 a 1K; 16,67 frente a 15,42 a 4K), una degradación pequeña pero real.
- Solo inglés según los metadatos; no hay garantía de rendimiento multilingüe.
- El autor indica que la conversión GGUF no se ejecutó en su espacio y que llama.cpp "debería" funcionar; la compatibilidad con llama.cpp no está confirmada. Las capas recurrentes dependen de que el convertidor lea correctamente `layer_types` en `attention.recurrent_layers`.
- El helper de KV cache en FP8 (`quant_kv.py`) es código en tiempo de ejecución y no forma parte del checkpoint; en llama.cpp existen sus propias flags de cuantización de KV cache.
- Al ser un fine-tuning/continuación de solo 458.752 tokens sobre un modelo base sin evaluación amplia publicada aquí, hay riesgo de alucinación y de sesgos heredados del modelo base, no cuantificados.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la información; es un experimento de un autor independiente, no un modelo con soporte de producción.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar el cumplimiento de las condiciones de la licencia del modelo base y de los pesos derivados.
- No se han publicado resultados de tool calling, matemáticas, código ni agentes; no asumir esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/NotHereNorThere/QwasiLinear-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
