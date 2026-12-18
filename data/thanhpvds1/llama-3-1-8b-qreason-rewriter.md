# thanhpvds1/Llama-3.1-8B-QReason-Rewriter

## Resumen

Llama 3.1 8B QReason Rewriter es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario thanhpvds1, especializado en reescritura de consultas (query rewriting) para recuperación de información. Su función es transformar una pregunta conversacional en una consulta de búsqueda autónoma y concisa, orientada a dominios concretos como el legal y el biomédico en inglés. El checkpoint se distribuye ya fusionado (base + adaptador) en precisión BF16 y sin cuantizar.

El modelo resuelve un problema clásico en pipelines RAG: las preguntas de usuario suelen ser ambiguas, dependientes del contexto o poco adecuadas para un motor de búsqueda. Este checkpoint genera una consulta reescrita que se pasa después a un reranker (el autor referencia Llama QReason Qwen3 Reranker 0.6B). Con 8.030.261.248 parámetros y una ventana de contexto heredada de Llama 3.1 (128.000 tokens), es relevante porque permite integrar una etapa de reescritura de bajo coste en sistemas de recuperación documental sin necesidad de modelos de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino de Llama-3.1-8B-Instruct |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1; no se especifica en la model card) |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se documentan otras variantes |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B-Instruct, un transformer decoder-only denso de 8.000 millones de parámetros con atención por grupos (GQA) y ventana de contexto de 128.000 tokens. Sobre esa base se ha aplicado un ajuste fino con un adaptador (probablemente LoRA/QLoRA, aunque el tipo exacto no se detalla en la información disponible), que posteriormente se ha fusionado con los pesos base para producir un checkpoint autónomo en BF16. El pipeline declarado es text-generation y la tarea objetivo es query-rewriting para information-retrieval.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO adicionales. La model card únicamente indica que el modelo está pensado para reescritura de consultas en dominios legal y biomédico en inglés, y que debe usarse con una instrucción de sistema que describa el objetivo de recuperación.

## Capacidades

- Generación de texto en inglés orientada a reescritura de consultas de búsqueda.
- Reformulación de preguntas conversacionales en consultas autónomas y concisas.
- Preservación de nombres científicos y terminología técnica en el dominio biomédico.
- Soporte de chat mediante plantilla de conversación (apply_chat_template) con roles system/user.
- Generación determinista (do_sample=False) recomendada en el ejemplo de uso.
- Integración con pipelines de recuperación de información (RAG) y rerankers.
- Capacidad multilingüe: limitada al inglés según los metadatos.

## Casos de uso

- Reescritura de consultas en sistemas RAG biomédicos: el modelo convierte preguntas ambiguas de usuarios (por ejemplo, "¿qué estudios comparan dos tratamientos para la migraña?") en consultas de búsqueda autónomas que preservan los términos científicos, mejorando la recuperación en bases de datos como PubMed.
- Reescritura de consultas en dominios legales: transforma preguntas conversacionales en consultas de búsqueda que capturan la proposición jurídica relevante, para su uso en sistemas de recuperación de jurisprudencia o normativa.
- Etapa previa a un reranker: la consulta generada se pasa directamente a un modelo de reranking (como Llama QReason Qwen3 Reranker 0.6B) para ordenar los documentos recuperados, formando un pipeline de dos etapas.
- Atención al cliente con recuperación documental: en sistemas de soporte que necesitan consultar una base de conocimiento, el modelo normaliza las preguntas multi-turno en consultas de búsqueda limpias antes de la recuperación.
- Búsqueda empresarial interna: reescritura de consultas de empleados sobre documentación interna para mejorar la precisión de motores de búsqueda corporativos.
- Evaluación de pipelines de recuperación: generación de consultas reescritas controladas para comparar configuraciones de retrieval o reranking en experimentos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que este checkpoint no incluye resultados de pruebas independientes en esta release.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para los pesos (8.030 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 20-24 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto limitado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con contexto moderado; en GPUs de 16 GB sería necesario cuantizar (no se publican variantes cuantizadas).
- Opciones de despliegue: transformers (referenciado en la model card), text-generation-inference (tag text-generation-inference), endpoints compatibles; no se documentan variantes GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama 3.1 8B QReason Rewriter | 8.030 M | 128.000 tokens (heredado) | Query rewriting (legal/biomédico, inglés) | Llama 3.1 Community License | Hugging Face (thanhpvds1) |
| meta-llama/Llama-3.1-8B-Instruct | 8.030 M | 128.000 tokens | Instrucciones generales | Llama 3.1 Community License | Hugging Face (Meta) |
| Llama QReason Qwen3 Reranker 0.6B | 0.6 B (aprox.) | No disponible | Reranking de documentos | No disponible | Hugging Face (thanhpvds1) |

El modelo base Llama-3.1-8B-Instruct es la alternativa directa si se necesita un asistente generalista en lugar de un reescritor especializado; el reranker del mismo autor es el complemento natural en el pipeline de recuperación, no un sustituto.

## Limitaciones y advertencias

- Riesgo de alucinación: la model card advierte de que el modelo puede omitir matices, predecir una proposición legal incorrecta o introducir detalles no soportados.
- El texto generado debe tratarse como ayuda de búsqueda; es necesario verificar las fuentes recuperadas antes de confiar en ellas.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Llama 3.1, hereda los sesgos del modelo base.
- Limitación de idioma: solo inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- Restricciones de licencia: se aplica la Llama 3.1 Community License y la política de uso aceptable de Llama; es necesario revisar las condiciones para uso comercial.
- No se incluyen resultados de benchmarks independientes en esta release, por lo que el rendimiento real no está validado públicamente.
- El checkpoint está fusionado en BF16 (16,1 GB de repo), lo que implica requisitos de memoria elevados para despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/thanhpvds1/Llama-3.1-8B-QReason-Rewriter
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Reranker complementario: https://huggingface.co/thanhpvds1/Llama-QReason-Qwen3-Reranker-0.6B
- Política de uso aceptable de Llama 3.1: https://www.llama.com/llama3_1/use-policy/
