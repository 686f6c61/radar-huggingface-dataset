# PososAgapo/memfp-ckpt-open-llama-3b-v2

## Resumen

`memfp-ckpt-open-llama-3b-v2` es un repositorio de checkpoints de investigación publicado por el usuario PososAgapo sobre el modelo base `openlm-research/open_llama_3b_v2`. No se trata de un modelo entrenado y listo para uso, sino de una colección de instantáneas (weights only) resultantes de ejecuciones cortas de preentrenamiento continuado (continued pretraining), de unos pocos cientos de pasos cada una, organizadas en carpetas por ejecución y por paso.

El modelo base, OpenLLaMA 3B v2, es un transformer decoder-only de aproximadamente 3.200 millones de parámetros desarrollado por OpenLM Research, con licencia Apache 2.0 y una longitud de contexto de 2048 tokens. Este checkpoint hereda esas características arquitectónicas, pero el autor advierte explícitamente de que no está pensado como modelo utilizable.

Su relevancia es, por tanto, exclusivamente de investigación: sirve para estudiar la dinámica de entrenamiento, comparar estados intermedios entre pasos o reproducir experimentos de preentrenamiento continuado. No hay información pública sobre el dataset utilizado, la composición de los datos ni los hiperparámetros de esas ejecuciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de open_llama_3b_v2) |
| Parámetros totales | ~3.200 millones (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (modelo base) |
| Tipos de cuantización | No disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | No disponible (el modelo base está entrenado predominantemente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de OpenLLaMA 3B v2: un transformer decoder-only con normalización RMSNorm en la entrada de cada subcapa, activación SwiGLU en la MLP, rotary positional embeddings (RoPE) y atención causal estándar. El modelo base fue entrenado por OpenLM Research sobre una mezcla de datos derivada de RedPajama y otros corpus públicos, con un tokenizador basado en SentencePiece compartido con la familia LLaMA.

Sobre esa base, este repositorio contiene ejecuciones cortas de preentrenamiento continuado de unos pocos cientos de pasos. No se especifica en la model card el número exacto de tokens procesados, la composición del dataset de continuación, la tasa de aprendizaje ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales. Los checkpoints son únicamente pesos, sin tokenizador propio ni configuración de generación publicada de forma independiente.

## Capacidades

- Generación de texto autoregresiva, limitada por el estado de entrenamiento parcial de cada checkpoint.
- Razonamiento y conocimiento factual muy degradados respecto al modelo base, al tratarse de instantáneas intermedias de pocos pasos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el modelo base está orientado al inglés.
- No dispone de modo thinking, visión ni audio.
- Utilidad principal: inspección de estados intermedios de entrenamiento e investigación sobre dinámica de pesos.

## Casos de uso

- Investigación sobre dinámica de entrenamiento: cargar checkpoints de distintos pasos con `subfolder` para analizar cómo evolucionan los pesos y las activaciones durante el preentrenamiento continuado.
- Reproducibilidad de experimentos: comparar la pérdida o las representaciones internas entre ejecuciones cortas sobre el mismo modelo base.
- Estudio de olvido catastrófico: evaluar cuánto se degrada el conocimiento del modelo base tras unos cientos de pasos de continuación sobre un corpus distinto.
- Análisis de representaciones: extraer embeddings de capas intermedias para estudiar la evolución de espacios latentes durante el ajuste.
- Docencia y formación: usar checkpoints intermedios como ejemplo práctico de cómo se guardan y organizan estados de entrenamiento en Hugging Face.
- Pruebas de infraestructura: validar pipelines de carga con `AutoModelForCausalLM.from_pretrained` y subcarpetas antes de lanzar entrenamientos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 20,6 GB, lo que sugiere varios checkpoints completos en fp16 de un modelo de ~3B parámetros (cada checkpoint ronda los 6-7 GB).
- VRAM estimada para inferencia de un checkpoint individual en fp16: ~6-7 GB; en int8: ~3,5 GB; en int4: ~2 GB (estimaciones para el tamaño del modelo base, no verificadas para estos checkpoints).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 12 GB, RTX 4070, RTX 4090); A100 o H100 no son necesarias para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM para un único checkpoint.
- Opciones de despliegue: carga directa con `transformers` indicando la subcarpeta del checkpoint; no hay versiones GGUF publicadas para llama.cpp u Ollama, y no se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| memfp-ckpt-open-llama-3b-v2 | ~3,2B | 2048 | Apache 2.0 | Checkpoints de investigación | No usable como modelo final |
| openlm-research/open_llama_3b_v2 | ~3,2B | 2048 | Apache 2.0 | Modelo base completo | Punto de partida de este repositorio |
| TinyLlama-1.1B | ~1,1B | 2048 | Apache 2.0 | Modelo final entrenado | Menor tamaño, orientado a uso práctico |
| Llama-2-7B | ~6,7B | 4096 | Llama 2 Community License | Modelo final con RLHF | Mayor tamaño y contexto, licencia más restrictiva |

## Limitaciones y advertencias

- El autor indica explícitamente que estos checkpoints no están pensados como modelos utilizables; la calidad de generación será muy inferior a la del modelo base.
- No hay información sobre sesgos del dataset de continuación ni sobre el proceso de entrenamiento, por lo que no se pueden evaluar riesgos de sesgo de forma rigurosa.
- Riesgo elevado de alucinación y de texto incoherente, dado el estado parcial de entrenamiento.
- Contexto limitado a 2048 tokens heredado del modelo base.
- Idiomas no documentados; se espera un rendimiento pobre fuera del inglés.
- Licencia Apache 2.0 permite uso comercial, pero el estado del checkpoint hace inviable cualquier uso en producción.
- No se publican tokenizador, configuración de generación ni métricas de evaluación asociadas a cada subcarpeta.
- El repositorio no incluye instrucciones sobre qué subcarpetas existen ni qué paso corresponde a cada una.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-open-llama-3b-v2
- Modelo base: https://huggingface.co/openlm-research/open_llama_3b_v2
