# OverwhelmingFit/SOPO-SFT-RAGTruth-15k

## Resumen

SOPO-SFT-RAGTruth-15k es un ajuste fino (fine-tuning) supervisado del modelo Qwen3, publicado por el usuario OverwhelmingFit en Hugging Face. El identificador del repositorio sugiere que el entrenamiento se ha realizado sobre el conjunto de datos RAGTruth con aproximadamente 15.000 ejemplos, y el prefijo "SOPO" apunta a una metodología de optimización de preferencias (probablemente una variante de DPO o un esquema de preferencias sobre pares), aunque la model card no aporta detalles al respecto. El modelo cuenta con 4.411.424.256 parámetros en formato safetensors y un repositorio de 8,8 GB, lo que lo sitúa en la franja de modelos de aproximadamente 4B parámetros, coherente con la familia Qwen3.

La relevancia de este modelo radica en su especialización: RAGTruth es un corpus diseñado para evaluar y mitigar las alucinaciones en sistemas de generación aumentada por recuperación (RAG), de modo que este ajuste probablemente busca que el modelo sea más fiel al contexto recuperado y menos propenso a inventar información. No obstante, la información pública disponible es muy limitada: la model card no incluye descripción, datos de entrenamiento, benchmarks ni idiomas soportados, y el modelo apenas registra 19 descargas y ningún "like", lo que indica que es un experimento de investigación más que un artefacto listo para producción.

Por tanto, esta ficha se basa en los metadatos verificables del repositorio y en inferencias razonables a partir del nombre y de la arquitectura base Qwen3, marcando explícitamente como "no disponible" todo aquello que el autor no ha documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3; detalles no disponibles) |
| Parametros totales | 4.411.424.256 (4,41B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3, sin confirmar) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior a GGUF/AWQ/GPTQ, no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer decoder-only de la familia Qwen3, con 4,41 mil millones de parámetros en precisión completa (el repositorio ocupa 8,8 GB, consistente con pesos en bf16/fp16). No se dispone de información sobre el número de capas, dimensión oculta, cabezas de atención ni sobre el tamaño de contexto nativo, ya que la model card no incluye ningún detalle arquitectónico.

En cuanto al entrenamiento, el nombre del repositorio indica un ajuste fino supervisado (SFT) sobre el dataset RAGTruth con unos 15.000 ejemplos, y el prefijo "SOPO" sugiere una etapa de optimización de preferencias. RAGTruth es un corpus anotado a nivel de palabra para detectar alucinaciones en respuestas generadas en escenarios RAG, por lo que el objetivo del ajuste sería mejorar la fidelidad al contexto y reducir la fabricación de información. No se documentan hiperparámetros, composición exacta del dataset, número de tokens de entrenamiento, ni si se aplicó RLHF o DPO de forma explícita. Tampoco se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento general, heredados de la base Qwen3 (sin confirmar por el autor).
- Especialización probable en fidelidad a contexto recuperado y reducción de alucinaciones, dado el entrenamiento sobre RAGTruth.
- Generación de respuestas condicionadas a documentos o pasajes recuperados (uso típico en pipelines RAG).
- Soporte de tool calling / function calling: no disponible (no documentado; podría heredarse de Qwen3, pero no se confirma).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Respuestas fieles en sistemas RAG: el modelo puede emplearse como generador final en un pipeline de recuperación aumentada, donde se le pasa el contexto recuperado y debe responder citando solo la información presente, reduciendo alucinaciones gracias al ajuste sobre RAGTruth.
- Auditoría de alucinaciones: puede utilizarse como modelo de referencia para comparar la tasa de fidelidad frente a la base Qwen3 sin ajustar en tareas de question answering sobre documentos.
- Asistentes documentales internos: en escenarios de consulta sobre manuales, contratos o bases de conocimiento, el ajuste favorece respuestas ancladas al texto fuente, lo que es crítico en entornos corporativos.
- Evaluación de pipelines RAG: sirve como componente de un banco de pruebas para medir si las respuestas se apoyan en el contexto recuperado o lo inventan.
- Generación de resúmenes extractivos con control de fidelidad: útil en tareas donde se exige que cada afirmación esté respaldada por el pasaje de entrada.
- Investigación en mitigación de alucinaciones: al ser un checkpoint abierto con licencia Apache 2.0, permite reproducir experimentos y comparar metodologías SFT/DPO sobre RAGTruth.
- Prototipado rápido en hardware de consumo: con 4,41B parámetros, puede desplegarse en una GPU consumer (por ejemplo, RTX 4090) en cuantización de 8 o 4 bits para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 10-12 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB.
- VRAM estimada en cuantización de 4 bits (GGUF/AWQ/GPTQ): alrededor de 3-4 GB.
- GPU recomendadas: A100, H100 o L40S para producción con lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización de 4-8 bits; en 16 GB o más en bf16.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), Transformers con `device_map`.
- Latencia y throughput estimados: no disponible (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SOPO-SFT-RAGTruth-15k | 4,41B | no disponible | Apache 2.0 | Hugging Face (19 descargas) | Ajuste específico sobre RAGTruth; sin benchmarks publicados |
| Qwen3 (base, ~4B) | ~4B | depende de la variante | Apache 2.0 (según variante) | Amplia | Modelo base del que deriva; sin especialización en fidelidad RAG |
| Llama 3.2 3B Instruct | 3,21B | 128k | Llama 3.2 Community License | Amplia | Alternativa de tamaño similar con licencia más restrictiva |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Amplia | Buen rendimiento en razonamiento y código; sin ajuste específico en RAG |

## Limitaciones y advertencias

- La model card está prácticamente vacía: no hay descripción, datos de entrenamiento, evaluación ni instrucciones de uso, lo que dificulta validar su comportamiento real.
- Riesgo de alucinación: aunque el ajuste busca mitigarlo, no hay métricas publicadas que lo confirmen; el modelo podría seguir inventando información fuera del contexto.
- Sesgos conocidos: no documentados; al heredar de Qwen3, puede arrastrar sesgos de los datos de preentrenamiento de la base.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe adecuado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene auditar el modelo antes de integrarlo en producción.
- El nombre "SOPO" y la metodología de preferencias no están explicados, por lo que no se puede reproducir el entrenamiento a partir de la información pública.
- Escasa tracción (19 descargas, 0 likes): no hay evidencia de uso en producción ni de validación por la comunidad.
- Compatibilidad con tool calling y agentes: no confirmada, a pesar de que la base Qwen3 suele soportarlo.

## Enlaces

- Hugging Face: https://huggingface.co/OverwhelmingFit/SOPO-SFT-RAGTruth-15k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
