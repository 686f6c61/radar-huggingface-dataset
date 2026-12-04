# s-ds-hiro/qwen35-08b-matsuoken2-sft-v6

## Resumen

Qwen3.5-0.8B Matsuoken2 SFT v6 es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario s-ds-hiro en el marco del curso de LLM de Matsuo Lab (edición 2026). El modelo parte de la arquitectura original de Qwen3.5 sin modificaciones estructurales y aplica un LoRA que posteriormente se fusiona con los pesos base. Con 852.985.920 parámetros totales y un pipeline declarado de image-text-to-text, hereda la modalidad multimodal del modelo original, aunque el entrenamiento se centra en tareas de question answering sobre contexto documental en japonés.

El objetivo del ajuste es mejorar el rendimiento en tareas de QA con recuperación (retrieval-augmented QA) sobre corpus de Wikipedia japonesa, empleando varios datasets públicos de QA en japonés (auto-wiki-qa, JEMHopQA, JSQuAD/JGLUE, NIILC QA y JaQuAD). La contribución principal es la composición de datos: se rediseña el balance entre preguntas de un solo artículo y de dos artículos, se limita el número de preguntas por artículo y se construyen contextos de recuperación a partir de un conjunto de chunks de Wikipedia distribuido junto al curso.

El modelo es relevante como ejemplo de ajuste fino pequeño y reproducible en un contexto educativo, con licencia Apache 2.0 y pesos en safetensors compatibles con transformers. No obstante, su alcance es limitado: 0,85 mil millones de parámetros, un solo epoch de entrenamiento y una orientación clara hacia QA en japonés, lo que restringe su uso en producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen/Qwen3.5-0.8B); sin cambios estructurales tras el SFT |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible en la model card; los datos de entrenamiento son mayoritariamente en japonés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base Qwen/Qwen3.5-0.8B (revision `2fc06364715b967f1860aea9cf38778875588b17`), un transformer multimodal con pipeline image-text-to-text. El ajuste se realiza mediante LoRA con `r=32`, `lora_alpha=64`, `dropout=0.05`, `learning_rate=6e-05`, scheduler coseno, `weight_decay=0.01`, un único epoch, `seed=42` y `cid_loss_weight=1.5`. Tras el entrenamiento, el adaptador se fusiona con los pesos base sin alterar la arquitectura. No se documenta el número total de tokens de entrenamiento.

El corpus de entrenamiento combina cinco fuentes de QA en japonés: `cl-nagoya/auto-wiki-qa` (con preguntas de uno y dos artículos unidas por reglas de cadena de texto, sin intervención de un LLM), JEMHopQA (preguntas de tipo constructivo, no Yes/No), JSQuAD/JGLUE, NIILC QA y JaQuAD. La selección de preguntas se hace de forma mecánica mediante k-means sobre embeddings del modelo `cl-nagoya/ruri-v3-310m`, con límites por artículo de origen (`chain`: 3, `awq1`: 3, `jaquad`: 15, `jsquad`: 15) y un máximo agregado de 18. Los contextos de recuperación se construyen a partir de un conjunto de chunks de Wikipedia japonesa (`bumbuboon/llm-course-final-2026`). Se aplican repeticiones de fila (`rank2_repeat=2`, `jemhop_repeat=2`, `chain_repeat=2`). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto y respuesta a preguntas en japonés sobre contexto documental recuperado.
- QA multi-hop limitado: el entrenamiento incluye preguntas que combinan dos artículos de Wikipedia.
- Procesamiento de entradas image-text-to-text heredado del modelo base (pipeline declarado), aunque el entrenamiento se centra en texto.
- Capacidad conversacional (tag `conversational`).
- No se documenta soporte explícito de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del QA de dos saltos.
- No se documenta modo thinking ni capacidades de audio.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- QA sobre documentación interna en japonés: el modelo puede recibir fragmentos recuperados de un corpus y responder preguntas concretas, aprovechando el entrenamiento específico en contexto documental.
- Sistemas RAG educativos: útil como componente de respuesta en pipelines de recuperación aumentada para prácticas docentes, dado su bajo coste computacional y su licencia permisiva.
- Evaluación de técnicas de composición de datos: sirve como referencia reproducible para estudiar el efecto del balanceo entre preguntas de uno y dos artículos.
- Prototipado rápido en entornos con GPU de consumo: con menos de mil millones de parámetros, permite iterar en local sin infraestructura dedicada.
- Extracción de respuestas sobre Wikipedia japonesa: adecuado para tareas de lectura comprensiva acotadas al dominio de los datasets de entrenamiento.
- Base para nuevos ajustes finos: al estar en safetensors y transformers, puede servir como punto de partida para SFT adicional en dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 3 y 5 GB según longitud de contexto.
- En cuantización de 8 bits: alrededor de 1 GB de pesos; en 4 bits, en torno a 0,5 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en A100 y H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6-8 GB o más.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están documentados por el autor y requerirían conversión previa a los formatos correspondientes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| s-ds-hiro/qwen35-08b-matsuoken2-sft-v6 | 852.985.920 | no disponible | apache-2.0 | SFT para QA en japonés sobre Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | apache-2.0 | Modelo multimodal generalista |
| Otros SFT del curso Matsuo Lab | no disponible | no disponible | no disponible | Variantes educativas con distintos datasets |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente al modelo base ni frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenado con un solo epoch y un conjunto de datos acotado; el riesgo de sobreajuste a los dominios de QA japoneses es alto.
- Sesgos potenciales heredados de Wikipedia japonesa y de los datasets de QA utilizados, incluyendo sesgos culturales y de cobertura temática.
- Riesgo de alucinación en preguntas fuera del dominio de entrenamiento o cuando el contexto recuperado no contiene la respuesta.
- Idiomas soportados no documentados; el rendimiento fuera del japonés no está garantizado y probablemente sea inferior.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificación empírica.
- Aunque la licencia es Apache 2.0, los datasets de entrenamiento tienen licencias CC BY-SA (3.0 y 4.0), lo que puede afectar a la redistribución de derivados en determinados contextos.
- Modelo con 11 descargas y 0 likes en el momento de la ficha: no ha sido validado por la comunidad.
- No hay información sobre tool calling, agentes ni modo thinking; no debe asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de chunks: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JGLUE / JSQuAD: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
