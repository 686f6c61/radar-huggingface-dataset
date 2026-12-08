# yashsaxena21/meteora

## Resumen

METEORA es un adaptador LoRA sobre Qwen2.5-7B-Instruct que implementa un generador de razonamientos (rationales) para selección de evidencia en pipelines de generación aumentada por recuperación (RAG). En lugar de retener un número fijo de pasajes mejor rankeados, el modelo genera instrucciones de búsqueda breves para una pregunta y las utiliza para decidir qué fragmentos pasar al modelo de respuesta, permitiendo seleccionar cantidades variables de evidencia según la consulta. Lo desarrolla un equipo académico (ICML 2026) con afiliaciones en University of Maryland Baltimore County, The Ohio State University y eBay Inc.

El checkpoint publicado es específicamente el generador de razonamientos afinado con DPO sobre el dataset legal MAUD (The Atticus Project). No incluye los pesos del verificador. El modelo base Qwen2.5-7B-Instruct aporta una ventana de contexto de 32.768 tokens y capacidades multilingües, aunque el adaptador está entrenado y evaluado únicamente en inglés.

Su relevancia radica en que propone sustituir el re-ranking tradicional por un mecanismo de selección adaptativa de evidencia, con mejoras medibles en recall sobre dominios sensibles como el legal. El repositorio es de tamaño mínimo (adaptador LoRA en safetensors) y se distribuye junto a un paquete PyPI (`meteora-rag`) para su uso directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA |
| Parametros totales | 7.000 millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card (el adaptador se publica en safetensors) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros. El adaptador se entrena con DPO (Direct Preference Optimization) para la tarea de generación de razonamientos de selección de evidencia, usando el dataset legal MAUD (The Atticus Project). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni hiperparámetros del adaptador.

La innovación técnica es el paradigma "ranking-free": en lugar de aplicar un re-ranker sobre un top-k fijo de pasajes, el generador produce razonamientos cortos que actúan como instrucciones de búsqueda y se usan para seleccionar un número variable de fragmentos por consulta. En la evaluación, el generador DPO seleccionó una media de 3,76 fragmentos por consulta en ContractNLI frente a 3,30 del baseline coseno. La selección se realiza sin límite superior de top-k y sin usar el verificador.

## Capacidades

- Generación de razonamientos de selección de evidencia para preguntas en dominio legal.
- Selección adaptativa de pasajes: distinto número de fragmentos según la consulta.
- Integración en pipelines RAG como sustituto del re-ranking.
- Generación de texto en inglés (capacidad heredada del modelo base).
- Soporte de tool calling y function calling (heredado de Qwen2.5-7B-Instruct, no validado específicamente para este adaptador).
- Capacidades multilingües del modelo base (no entrenadas ni evaluadas en el adaptador).
- No incluye capacidades de visión ni audio.
- No incluye pesos de verificador; solo el generador de razonamientos.

## Casos de uso

- Selección de evidencia en RAG legal: el modelo genera razonamientos que deciden qué cláusulas o fragmentos de contratos pasar al modelo de respuesta, reduciendo el ruido en dominios sensibles donde la precisión es crítica.
- Análisis de contratos y due diligence: con chunks de 512 palabras y solapamiento de 51, el generador selecciona las secciones relevantes de un contrato para responder consultas concretas, como se demuestra en el quickstart sobre un contrato de muestra.
- Sustitución de re-rankers en pipelines existentes: al integrarse vía `meteora-rag`, permite reemplazar un top-k fijo por selección adaptativa sin reentrenar el modelo de respuesta.
- Transferencia a otros dominios documentales: el checkpoint entrenado en MAUD logró 99,20% de recall en ContractNLI sin entrenamiento específico, lo que sugiere utilidad en selección de evidencia sobre documentos con estructura similar.
- Preguntas y respuestas sobre documentación extensa: la ventana de 32.768 tokens del modelo base permite procesar consultas con contexto amplio durante la generación de razonamientos.
- Investigación en recuperación de información: el adaptador sirve como baseline reproducible para estudiar selección frente a ranking en RAG, con código y paper publicados.
- Evaluación comparativa de generadores: el flag `--base-only` del quickstart permite comparar el generador afinado contra el no afinado en el mismo pipeline.

## Benchmarks y rendimiento

Recall medio de fragmentos de soporte recuperados por consulta (chunks de 512 palabras con 51 de solapamiento; sin verificador):

| Benchmark | Consultas | Top-k coseno | Recall coseno | METEORA sin DPO | METEORA afinado en MAUD |
|---|---:|---:|---:|---:|---:|
| MAUD held-out | 214 | 9 | 50,02% | **58,14%** | 57,11% |
| ContractNLI (transferencia) | 188 | 4 | 98,54% | 97,61% | **99,20%** |

En ContractNLI, el generador afinado en MAUD seleccionó 3,76 fragmentos por consulta de media frente a 3,30 del baseline coseno. En MAUD, el generador sin afinar obtuvo el mejor recall. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; como referencia, el modelo base de 7.000 millones requiere aproximadamente 14-16 GB en FP16 y 4-6 GB en cuantización de 4 bits, más el adaptador LoRA.
- GPU recomendadas: no especificadas; por tamaño del modelo base, una A100 40 GB, H100 o RTX 4090 24 GB son suficientes en FP16.
- Cabe en GPU de consumo: sí, el modelo base de 7B cabe en RTX 3090/4090 (24 GB) en FP16 y en GPUs de 8-12 GB con cuantización de 4 bits.
- Opciones de despliegue: el paquete `meteora-rag` (PyPI) para el pipeline de selección; el adaptador es compatible con PEFT y por tanto con vLLM, TGI y llama.cpp tras conversión, aunque no se documentan integraciones específicas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| METEORA (este) | 7B (LoRA) | 32.768 | Selección de evidencia RAG | CC BY 4.0 | Hugging Face + PyPI |
| Qwen2.5-7B-Instruct (base) | 7B | 32.768 | Generación general | Apache 2.0 | Hugging Face |
| Re-rankers tipo BGE-reranker | variable | variable | Re-ranking de pasajes | MIT/Apache | Hugging Face |

No se dispone de comparativas directas con otros generadores de razonamientos para selección de evidencia en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; el adaptador no está validado en otros idiomas aunque el modelo base sí los soporte.
- Dominio de entrenamiento limitado al legal (MAUD); el rendimiento fuera de ese dominio no está garantizado más allá de la transferencia observada a ContractNLI.
- No incluye pesos de verificador, por lo que el pipeline completo requiere componentes adicionales.
- Riesgo de alucinación inherente al modelo base Qwen2.5-7B-Instruct; los razonamientos generados pueden no corresponder a evidencia real.
- Las evaluaciones usan splits derivados de LegalBench-RAG con contratos disjuntos, no el benchmark completo; los resultados no son directamente comparables con otras publicaciones.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar la autoría y el paper.
- Repositorio sin descargas ni likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.
- El trabajo se declara no relacionado con el rol de un coautor en eBay; verificar términos de atribución en el checkpoint guide.

## Enlaces

- Hugging Face: https://huggingface.co/yashsaxena21/meteora
- Paper (ICML 2026, PMLR): https://proceedings.mlr.press/v306/saxena26a.html
- Registro del paper en Hugging Face: https://huggingface.co/papers/2505.16014
- Web del proyecto: https://yashsaxena21.github.io/METEORA-web/
- GitHub: https://github.com/YashSaxena21/METEORA
- PyPI: https://pypi.org/project/meteora-rag/
- Dataset MAUD: https://huggingface.co/datasets/theatticusproject/maud
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- LegalBench-RAG: https://github.com/ZeroEntropy-AI/legalbenchrag
- Checkpoint guide: https://huggingface.co/yashsaxena21/meteora/tree/main/checkpoints/validated/qwen2.5-7b-maud-dpo
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
