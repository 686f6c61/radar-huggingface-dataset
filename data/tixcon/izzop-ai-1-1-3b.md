# tixcon/izzop-ai-1.1-3b

## Resumen

izzop-ai-1.1-3b es un ajuste fino (fine-tune) de Qwen/Qwen2.5-3B-Instruct publicado por el usuario tixcon, con la colaboración de lowyk, y orientado a conversación en ruso e inglés. El modelo conserva la arquitectura Qwen 2.5 de 3B parámetros, con 3.085.938.688 parámetros totales según los metadatos del Hub, y se distribuye bajo licencia Apache 2.0.

El repositorio incluye los pesos completos en FP16 (safetensors) junto con tres cuantizaciones GGUF (Q8_0, Q6_K y Q4_K_M) pensadas para su uso con Ollama y llama.cpp. Su relevancia radica en ofrecer una alternativa ligera y de código abierto para despliegues conversacionales en entornos con recursos limitados, especialmente para usuarios que necesitan soporte de ruso además de inglés.

No se ha publicado información detallada sobre el proceso de entrenamiento, los datos utilizados ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen 2.5, familia Qwen2) |
| Parametros totales | 3.085.938.688 (3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16, GGUF Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16), GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-3B-Instruct, un transformer de tipo decoder-only con 3.000 millones de parámetros. Al ser un fine-tune directo del modelo instruct de Qwen, hereda su arquitectura, tokenizador y mecánica de atención. La model card no detalla innovaciones técnicas adicionales ni modificaciones estructurales respecto al modelo base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO durante el ajuste fino. Tampoco se documentan técnicas específicas como decodificación especulativa o atención lineal. El único dato de proceso disponible es que el modelo fue creado por el equipo tixcon junto con lowyk.

## Capacidades

- Generación de texto y conversación multi-turno en ruso e inglés.
- Razonamiento y respuesta a instrucciones, heredado del modelo instruct base Qwen2.5-3B.
- Generación de código y matemáticas básicas (capacidades heredadas del modelo base, no verificadas específicamente en este fine-tune).
- Ejecución local mediante Ollama y llama.cpp gracias a las cuantizaciones GGUF incluidas.
- Compatibilidad con transformers y text-generation-inference según las etiquetas del Hub.
- No se documenta soporte de tool calling, function calling, agentes ni visión.

## Casos de uso

- Asistente conversacional en ruso para atención al cliente: el modelo puede gestionar diálogos multi-turno en ruso, un idioma con menos cobertura en modelos ligeros, con pesos cuantizados de 2-3 GB que caben en GPUs de consumo.
- Chatbot local en estaciones de trabajo con GPU de gama media: la versión Q4_K_M (~2 GB) permite inferencia en tarjetas con 4-6 GB de VRAM mediante Ollama, ideal para prototipos y demos.
- Generación de texto en aplicaciones de escritorio: al integrarse con llama.cpp, puede embeberse en aplicaciones offline sin conexión a la nube.
- Traducción y asistencia bilingüe ru-en: el soporte declarado de ambos idiomas permite tareas de reescritura y asistencia en documentos bilingües.
- Prototipado de pipelines con transformers: la versión FP16 en safetensors permite cargar el modelo con la librería transformers para experimentación e investigación.
- Educación e investigación en PLN: modelo pequeño y de licencia permisiva (Apache 2.0) adecuado para experimentos de fine-tuning adicional o evaluación comparativa en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6-7 GB en FP16; ~3,5 GB en Q8_0; ~2,8 GB en Q6_K; ~2,2 GB en Q4_K_M (incluyendo overhead de contexto).
- GPU recomendadas: cualquier GPU con 8 GB o más para FP16 (RTX 3060 Ti, RTX 4070, A10); para cuantizaciones Q4/Q6 basta con 4-6 GB (RTX 3050, GTX 1660, RTX 4060).
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más usando cuantización Q4_K_M.
- Opciones de despliegue: Ollama (`ollama run hf.co/tixcon/izzop-ai-1.1-3b:Q4_K_M`), llama.cpp, transformers, text-generation-inference.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| izzop-ai-1.1-3b | 3B | no disponible | ru, en | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-3B-Instruct | 3B | 32K (según documentación de Qwen) | multilingüe | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | 3B | 128K | multilingüe | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B | 2B | 8K | multilingüe | Gemma Terms of Use | Hugging Face |

El modelo se posiciona como un fine-tune especializado en ruso de Qwen2.5-3B-Instruct; frente al original, no se documentan mejoras verificables en benchmarks, pero se ofrece con cuantizaciones GGUF listas para Ollama y un enfoque conversacional en ruso.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-3B, hereda los sesgos del modelo base, no evaluados en este fine-tune.
- Riesgo de alucinación: presente como en cualquier modelo de 3B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada en la model card; el soporte declarado se limita a ruso e inglés, sin garantías en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validación comunitaria; no se han publicado benchmarks ni detalles del dataset de entrenamiento, lo que dificulta evaluar su calidad frente al modelo base. Se recomienda validación propia antes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tixcon/izzop-ai-1.1-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
