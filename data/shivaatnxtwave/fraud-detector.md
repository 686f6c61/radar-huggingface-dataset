# shivaatNXTWAVE/fraud-detector

## Resumen

fraud-detector es un ajuste fino (fine-tuning) del modelo Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario shivaatNXTWAVE en Hugging Face. Se ha entrenado mediante SFT (supervised fine-tuning) con la librería TRL, según indica la model card generada automáticamente por el framework. El nombre sugiere un propósito de detección de fraude, aunque la model card no documenta el conjunto de datos, el dominio ni el formato de las etiquetas empleadas.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con aproximadamente 1500 millones de parámetros y una ventana de contexto de 32768 tokens (característica de la familia Qwen2.5). Al estar construido sobre una versión Instruct, parte de una base ya alineada para seguir instrucciones y mantener conversaciones multi-turno, lo que reduce el esfuerzo de ajuste para tareas específicas.

La relevancia de esta ficha es limitada: se trata de un modelo experimental con cero descargas y cero likes en el momento de la consulta, sin métricas publicadas ni documentación del entrenamiento. Resulta útil como ejemplo de pipeline SFT con TRL sobre un modelo pequeño, pero no debe considerarse un sistema de detección de fraude validado para producción sin una evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | ~1.5 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (heredada del modelo base Qwen2.5) |
| Tipos de cuantizacion | no disponible en la model card; el modelo base admite GPTQ, AWQ, GGUF e INT8/INT4 en el ecosistema |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen2.5 soporta principalmente ingles y chino, con cobertura parcial de otros idiomas |
| Licencia | no disponible (la model card indica "licence: license" sin especificar; el modelo base Qwen2.5-1.5B-Instruct se distribuye bajo Apache 2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer decoder-only Qwen2.5-1.5B-Instruct. La model card no detalla cambios arquitectónicos respecto al modelo base, por lo que se asume que conserva la misma estructura: atención con RoPE, normalización RMSNorm y las modificaciones de Qwen2.5 (por ejemplo, atención con sesgo QKV y embeddings atados). No se especifica si se congelaron capas ni si se aplicó LoRA o un ajuste completo.

El entrenamiento se realizó con SFT mediante TRL 1.19.0, sobre Transformers 5.27.0, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3. No se indica el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO posterior ni hiperparámetros como la tasa de aprendizaje o el número de épocas. Tampoco se documenta ninguna innovación técnica adicional. El ejemplo de uso de la model card plantea una pregunta genérica sobre viajes en el tiempo, lo que sugiere que la plantilla de la model card no se ha adaptado al dominio de fraude.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Instruct.
- Seguimiento de instrucciones en inglés (y parcialmente en chino, según el modelo base).
- Razonamiento básico y respuesta a preguntas, limitado por el tamaño de 1.5B parámetros.
- Capacidad potencial de clasificación o etiquetado de texto si el ajuste SFT se orientó a ello, aunque no está documentado.
- Soporte de tool calling y function calling: no disponible en la model card; el modelo base Qwen2.5-1.5B-Instruct lo soporta parcialmente.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste.
- Capacidades multilingües: no documentadas; dependen del modelo base.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Clasificación experimental de transacciones o mensajes sospechosos: el modelo podría emplearse para etiquetar texto como fraudulento o legítimo si el SFT se entrenó con ese formato, aunque no hay evidencia documentada de ello.
- Prototipado de asistentes de compliance: serviría como base para generar explicaciones en lenguaje natural sobre alertas de fraude, siempre que se valide su comportamiento con datos propios.
- Extracción de entidades en reclamaciones: con un prompt adecuado, podría identificar importes, fechas o entidades en textos de siniestros, aprovechando la ventana de contexto de 32768 tokens.
- Generación de resúmenes de casos: resumir conversaciones o informes de investigación de fraude para revisión humana.
- Filtrado previo en pipelines de moderación: clasificar mensajes de usuarios como sospechosos antes de una revisión manual, como capa de triaje de bajo coste.
- Base para investigación académica en SFT: reproducir el pipeline TRL sobre Qwen2.5-1.5B para estudiar el efecto del ajuste en dominios especializados.
- Chatbot interno de soporte a analistas: responder preguntas frecuentes sobre procedimientos antifraude, con la advertencia de que requiere validación y control de alucinaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3 GB de pesos, más overhead de activaciones y caché KV; en la práctica, unos 4-6 GB para secuencias cortas.
- VRAM estimada en cuantización INT8: alrededor de 1.5-2 GB; en INT4/GGUF Q4: alrededor de 1 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070) para FP16; A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6-8 GB o más, especialmente con cuantización.
- Opciones de despliegue: transformers (pipeline), vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF), así como endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| shivaatNXTWAVE/fraud-detector | ~1.5B | 32768 | no disponible | Hugging Face, 0 descargas | Ajuste SFT sin benchmarks |
| Qwen/Qwen2.5-1.5B-Instruct | ~1.5B | 32768 | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base, con benchmarks publicados por Qwen |
| meta-llama/Llama-3.2-1B-Instruct | ~1.2B | 131072 | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar, con restricciones de uso |
| microsoft/Phi-3-mini-4k-instruct | ~3.8B | 4096 | MIT | Hugging Face | Mayor tamaño, contexto más corto |

## Limitaciones y advertencias

- No hay documentación del dataset de entrenamiento ni del dominio real de aplicación; el nombre "fraud-detector" no está respaldado por métricas publicadas.
- Riesgo elevado de alucinación y de falsos positivos/negativos si se usa para decisiones reales de fraude sin evaluación independiente.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Qwen2.5-1.5B-Instruct.
- Limitaciones de idioma: no se especifican; el modelo base está orientado principalmente a inglés y chino.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base (Apache 2.0) y contactar con el autor.
- El repositorio tiene 0 GB y 0 descargas, lo que sugiere que los pesos podrían no estar subidos o que el modelo es meramente experimental.
- La model card es la plantilla automática de TRL y no aporta información sobre el caso de uso previsto.
- No apto para producción en entornos regulados (banca, seguros) sin auditoría, validación con datos propios y revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shivaatNXTWAVE/fraud-detector
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl
- Documentación de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
