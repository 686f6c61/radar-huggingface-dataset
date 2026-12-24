# tekneenes/RaceOfTech-Bilge-9B-Thinking-v1

## Resumen

RaceOfTech-Bilge-9B-Thinking-v1 es un modelo de razonamiento de 9.031.693.312 parámetros publicado por tekneenes sobre la base de BILGEM-AI/Bilge-9B-base (desarrollada por TÜBİTAK BİLGEM) y del modelo ajustado RaceOfTech-Bilge-9B-Instruct-v2.2. Está orientado a generación de texto en turco e inglés con modo de razonamiento híbrido: puede activar o desactivar el modo de pensamiento mediante `enable_thinking=True/False` con una plantilla de estilo Qwen3.

Su interés técnico principal reside en cómo se ha incorporado el modo de pensamiento: en lugar de ampliar el vocabulario, el autor ha renombrado dos filas reservadas del vocabulario de Bilge-9B-base (ID 10 como etiqueta think de apertura e ID 11 como etiqueta think de cierre, con `special=False`), manteniendo `vocab_size=144000`. El ajuste se ha hecho con SFT y una tasa de aprendizaje diferenciada: solo las filas `[0, 1, 10, 11]` de `embed_tokens` y `lm_head` se entrenaron con `lr=1.5e-4`, mientras que los adaptadores LoRA (`r=64, alpha=128`) usaron `lr=2e-5`.

El modelo se publica con métricas de evaluación transparentes sobre submuestras de 100 ejemplos de GSM8K en turco e inglés, y con ARC-Challenge sobre el conjunto completo (n=1.172). La versión GGUF para Ollama, LM Studio y llama.cpp está disponible en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Qwen3 (según etiqueta `qwen3`), con modo de razonamiento híbrido (thinking ON/OFF) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada; existe una versión GGUF publicada aparte, sin detalle de niveles en el repositorio principal |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Bilge Community License 1.0 (`bilge-community-1.0`), con LICENSE, NOTICE y TRADEMARK.md |
| Formato de pesos | safetensors (repositorio de 18,1 GB) |
| Vocabulario | 144.000 tokens, con ID 10 = etiqueta think de apertura e ID 11 = etiqueta think de cierre, marcados como `special=False` |
| Biblioteca | transformers; compatible con Text Generation Inference y endpoints-compatible |
| Estrategia de entrenamiento | SFT con LoRA (r=64, alpha=128) y tasa de aprendizaje diferenciada; `trainable_token_indices` sobre `embed_tokens` y `lm_head` con lr=1.5e-4 y capas LoRA con lr=2e-5 |
| Ajustes recomendados de inferencia | `repetition_penalty=1.0` (fijado en `generation_config.json`), `temperature=0.6`, `top_p=0.8`, `top_k=20`, `max_new_tokens>=2048`, `add_special_tokens=False` |

## Arquitectura y entrenamiento

El modelo parte de una backbone transformer de clase Qwen3 (según la etiqueta `qwen3` de la model card) con 9.031.693.312 parámetros totales y un vocabulario de 144.000 tokens heredado de Bilge-9B-base. La innovación más notable en el plano de la arquitectura del vocabulario es que no se ha ampliado la tabla de embeddings: se han reutilizado dos filas reservadas del vocabulario original (ID 10 e ID 11, no marcadas como especiales) para representar las etiquetas think de apertura y cierre. Esto permite al modelo emitir y detectar el bloque de razonamiento con un único token sin alterar el tamaño del vocabulario ni las matrices de embeddings.

El entrenamiento se ha realizado mediante SFT sobre la combinación de Bilge-9B-base e Instruct-v2.2, con LoRA de rango 64 y alpha 128, y una estrategia de tasas de aprendizaje diferenciadas: las filas `[0, 1, 10, 11]` de `embed_tokens` y `lm_head` se entrenaron con lr=1.5e-4 para consolidar los nuevos tokens de pensamiento, mientras que las capas LoRA usaron lr=2e-5. La model card menciona explícitamente una "tasa de aprendizaje diferencial" y el uso de `trainable_token_indices`. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO; tampoco se documentan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Razonamiento paso a paso con modo de pensamiento híbrido activable y desactivable (`enable_thinking=True/False`).
- Cierre controlado del bloque de razonamiento mediante el token ID 11 (etapa de cierre interna), con métricas publicadas del porcentaje de cierres.
- Resolución de problemas matemáticos de aritmética de varios pasos, evaluada en GSM8K en turco e inglés.
- Razonamiento de sentido común en preguntas de múltiple opción, evaluado en ARC-Challenge.
- No hay evidencia en la información disponible de soporte de tool calling, function calling, uso de agentes, visión, audio ni otras modalidades.
- Capacidad multilingüe limitada a turco e inglés según los metadatos.
- Alinear las recomendaciones de decodificación: `temperature=0.6`, `top_p=0.8`, `top_k=20`, `max_new_tokens>=2048` y `add_special_tokens=False` para el modo de pensamiento.

## Casos de uso

- Tutoría de matemáticas en turco: el modelo está optimizado para cadenas de razonamiento paso a paso en GSM8K-TR (66,0 % de acierto en modo Thinking ON con `max_new_tokens=2048`), lo que lo hace adecuado para asistencia educativa que explique el procedimiento y no solo el resultado final.
- Atención al cliente en turco: la combinación de conversación y razonamiento permite gestionar consultas que requieren descomposición lógica, activando el modo Thinking ON solo cuando la consulta lo exige y OFF para respuestas rápidas.
- Asistentes técnicos bilingües turco-inglés: para equipos que operan en ambos idiomas y necesitan un único modelo desplegado en lugar de dos modelos separados.
- Evaluación de cadenas de razonamiento en investigación: la disponibilidad de tokens dedicados para abrir y cerrar el bloque de pensamiento (ID 10 e ID 11) facilita extraer, separar y auditar el razonamiento del texto final en pipelines de evaluación automatizada.
- Generación de explicaciones didácticas en sentido común y ciencias, apoyándose en el rendimiento en ARC-Challenge (48,72 % en `acc_norm`, conjunto completo).
- Despliegue en local con Ollama, LM Studio o llama.cpp mediante la versión GGUF, útil para desarrolladores que quieran probar el modo de pensamiento en hardware de consumo sin levantar infraestructura de servidor.
- Servidores compatibles con OpenAI Through TGI: la model card indica compatibilidad con Text Generation Inference y con endpoints compatibles, por lo que puede integrarse en pilas existentes con cambios mínimos.

## Benchmarks y rendimiento

| Benchmark | Conjunto / nota | Modo | Precisión | Cierre de la etiqueta think (ID=11) | Precisión en respuestas cerradas |
|---|---|---|---|---|---|
| GSM8K-TR (`malhajar/gsm8k-tr`) | submuestra n=100, `max_new_tokens=2048` | Thinking ON | 66,0 % | 82,0 % | 76,8 % |
| GSM8K-TR (`malhajar/gsm8k-tr`) | submuestra n=100, `max_new_tokens=384` | Thinking OFF | 41,0 % | 0 % (fuga=0) | — |
| GSM8K-EN (`openai/gsm8k`) | submuestra n=100, `max_new_tokens=2048` | Thinking ON | 65,0 % | 81,0 % | 79,0 % |
| GSM8K-EN (`openai/gsm8k`) | submuestra n=100, `max_new_tokens=384` | Thinking OFF | 54,0 % | 0 % (fuga=0) | — |
| ARC-Challenge (`lm-eval`) | conjunto completo n=1.172, `acc_norm` | Base Log-Lik | 48,72 % (±1,46 %) | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible. Los resultados de GSM8K provienen de una submues​tra de 100 ejemplos según el propio autor, por lo que su variabilidad estadística es relevante y no deben tratarse como cifras de referencia estable.

## Requisitos de hardware

- VRAM estimada para inferencia en pesos completos (bf16/fp16): aproximadamente 18 GB, más el espacio de caché KV y buffers de decodificación; se recomienda reservar alrededor de 24 GB para `max_new_tokens=2048` con un prompt razonable.
- Cuantización en 8 bits: alrededor de 9-10 GB de pesos, apta para GPUs con 12-16 GB de VRAM. En 4 bits: alrededor de 5-6 GB, apta para GPUs de consumo con 8 GB o más, aunque la precisión en tareas de razonamiento puede degradarse.
- GPUs recomendadas: A100 de 40 GB o 80 GB, H100 (80 GB), L40S (48 GB) o A6000 (48 GB) para pesos completos con holgura. En GPUs de consumo, una RTX 4090 (24 GB) puede ejecutar pesos en bf16 con margen justo, y una RTX 3090/4080 (16-24 GB) funciona con cuantización de 8 bits.
- En tarjetas de 8-12 GB (RTX 3060 Ti de 12 GB, RTX 4070 de 12 GB) solo es viable la cuantización de 4-6 bits mediante GGUF.
- Opciones de despliegue: transformers, Text Generation Inference, y la versión GGUF publicada por el mismo autor para Ollama, LM Studio y llama.cpp, además de cualquier endpoint compatible con el formato OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda `max_new_tokens>=2048` para el modo Thinking ON, lo que implica que las respuestas con razonamiento completo tienen coste de generación significativo y pueden tardar varias veces más que una respuesta en modo Thinking OFF.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| RaceOfTech-Bilge-9B-Thinking-v1 | 9,03 B | No disponible | Bilge Community 1.0 | Modo de pensamiento híbrido ON/OFF, enfocado en turco e inglés, con métricas de GSM8K-TR/EN y ARC-Challenge publicadas |
| RaceOfTech-Bilge-9B-Instruct-v2.2 | No disponible (base heredada, 9 B por nomenclatura) | No disponible | Bilge Community 1.0 | Variante hermana sin modo de pensamiento explícito, recomendada por el autor para chat rápido |
| BILGEM-AI/Bilge-9B-base | 9 B (por nomenclatura) | No disponible | Licencia de TÜBİTAK BİLGEM (a confirmar en su repositorio) | Modelo base sobre el que se construye el Thinking-v1; el autor agradece las discusiones #23 y #24 sobre la técnica de renombrado de tokens reservados |
| Qwen3 (modelo de referencia de la arquitectura) | No disponible en esta ficha | No disponible | No disponible en esta ficha | La model card cita a Qwen3 como referencia para la plantilla y el estilo de los tokens de pensamiento, no como fuente de pesos |

No se dispone de cifras comparativas de benchmarks entre los modelos anteriores, salvo las declaraciones cualitativas del autor sobre cuándo usar cada variante.

## Limitaciones y advertencias

- Los resultados de GSM8K-TR y GSM8K-EN se han medido sobre una submues​tra de n=100, con márgenes de error amplios; el 66,0 % y el 65,0 % no equivalen a las cifras oficiales reportadas en el conjunto de test completo.
- La tasa de cierre de la etiqueta think (ID=11) es del 82,0 % en GSM8K-TR y del 81,0 % en GSM8K-EN con Thinking ON a 2048 tokens: aproximadamente uno de cada cinco razonamientos no cierra el bloque dentro del presupuesto de tokens. Con `max_new_tokens=384` el cierre cae al 0 %, lo que indica que un límite bajo de generación impide culminar el razonamiento.
- El modelo solo está entrenado y documentado para inglés y turco: no se recomienda su uso en otras lenguas sin evidencia.
- La licencia Bilge Community 1.0 exige revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de uso comercial o redistribución. No se ha verificado si se permite uso comercial sin restricciones.
- Los tokens ID 10 y 11 se marcan como `special=False` en el vocabulario y hay que configurar `add_special_tokens=False` en la inferencia para evitar problemas de tokenización.
- `repetition_penalty` está fijado a 1,0 en `generation_config.json`; modificarlo puede degradar la calidad del razonamiento.
- No hay evidencia de entrenamiento con RLHF o DPO, por lo que el alineamiento de seguridad se apoya únicamente en el modelo base y en SFT, con riesgo no medido de respuestas inapropiadas o sesgadas.
- Riesgo de alucinación: no hay evaluaciones de veracidad ni de fidelidad de las cadenas de razonamiento; las métricas disponibles son de exactitud final en problemas matemáticos.
- La longitud de contexto no está documentada, lo que limita el dimensionamiento de aplicaciones con conversaciones largas.
- Modelo con cero descargas y cero likes en el momento de la captura, por lo que su validación comunitaria es inexistente.

## Enlaces

- Repositorio principal: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Thinking-v1
- Versión GGUF para Ollama / LM Studio / llama.cpp: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Thinking-v1-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Modelo hermano Instruct: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2
- Consulta sobre la técnica de renombrado de tokens: https://huggingface.co/BILGEM-AI/Bilge-9B-base/discussions/23 y https://huggingface.co/BILGEM-AI/Bilge-9B-base/discussions/24
- Licencia de Bilge: https://bilge.gov.tr/license
- Dataset GSM8K-TR: https://huggingface.co/datasets/malhajar/gsm8k-tr
- Dataset GSM8K-EN: https://huggingface.co/datasets/openai/gsm8k
