# sangpiri/Qwen3-0.6B-JSON-SFT-GRPO

## Resumen

`sangpiri/Qwen3-0.6B-JSON-SFT-GRPO` es un ajuste fino (fine-tune) del modelo Qwen3-0.6B, realizado por el usuario sangpiri a partir del checkpoint intermedio `NotoriousH2/Qwen3-0.6B-JSON-SFT`. El nombre indica una doble etapa de entrenamiento: primero un ajuste supervisado (SFT) orientado a generar salidas en formato JSON y, posteriormente, un refinamiento mediante GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo. El resultado es un modelo de 596 millones de parámetros orientado a generación de texto en inglés y publicado bajo licencia Apache 2.0.

El modelo hereda la arquitectura Qwen3 de la familia de Alibaba, aunque la model card no detalla la configuración exacta de capas, cabezas de atención ni longitud de contexto. Se distribuye en formato safetensors con un tamaño de repositorio de 1,2 GB, compatible con `transformers` y `text-generation-inference`. El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, lo que permitió acelerar el proceso de ajuste.

Su relevancia es limitada pero concreta: se trata de un experimento comunitario de ajuste especializado en salidas estructuradas JSON sobre un modelo pequeño, útil como referencia para quienes quieran reproducir pipelines de SFT + GRPO con Unsloth o evaluar modelos de menos de 1.000 millones de parámetros para tareas de extracción estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; configuración detallada no disponible) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de la familia Qwen3. Sobre esa base se aplicó primero un ajuste supervisado (SFT) que da lugar al checkpoint `NotoriousH2/Qwen3-0.6B-JSON-SFT`, orientado presumiblemente a la generación de respuestas en formato JSON. Posteriormente, sangpiri aplicó una etapa de GRPO (Group Relative Policy Optimization), un método de optimización por refuerzo que compara múltiples respuestas generadas para una misma entrada y actualiza el modelo hacia las de mayor recompensa.

El entrenamiento se llevó a cabo con Unsloth y TRL, según indica la propia model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, la función de recompensa empleada en GRPO ni si se aplicaron técnicas adicionales como DPO o decodificación especulativa. Tampoco se detalla la configuración de atención ni si se habilitó algún modo de razonamiento extendido.

## Capacidades

- Generación de texto en inglés con un modelo de 596 millones de parámetros.
- Generación de salidas estructuradas en formato JSON, presumiblemente reforzada por la etapa SFT y la optimización GRPO.
- Conversación multi-turno (etiqueta `conversational` en los metadatos del Hub).
- Compatibilidad con `transformers` y `text-generation-inference`.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.

## Casos de uso

- Extracción de datos estructurados: el modelo puede recibir texto libre en inglés y devolver un objeto JSON con campos predefinidos, aprovechando el ajuste específico en formato JSON para tareas de parsing de entidades, resúmenes estructurados o clasificación con esquema.
- Validación de pipelines de SFT + GRPO: sirve como caso de estudio reproducible para desarrolladores que quieran implementar un flujo de ajuste supervisado seguido de optimización por refuerzo con Unsloth y TRL sobre modelos pequeños.
- Prototipado rápido en local: con menos de 600 millones de parámetros, el modelo puede ejecutarse en GPU de consumo para experimentar con generación JSON antes de escalar a modelos mayores.
- Generación de respuestas de API simuladas: útil en entornos de desarrollo para producir payloads JSON de ejemplo en pruebas de integración, siempre que la calidad se valide antes de usarlos en producción.
- Clasificación y etiquetado con salida JSON: en tareas de moderación o categorización donde se requiere una respuesta estructurada y verificable por esquema.
- Educación y experimentación en RLHF/GRPO: como ejemplo práctico de cómo una etapa de refuerzo modifica el comportamiento de un modelo pequeño ya ajustado por SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 2,4 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: alrededor de 1,2 GB para pesos, más overhead; cómodo en GPUs con 4-8 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,6-0,8 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,4-0,6 GB (requiere generar la cuantización, no publicada).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de datacenter como A100 o H100, aunque están sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), y previsiblemente `llama.cpp` u Ollama si se convierte a GGUF (no se distribuyen cuantizaciones GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| sangpiri/Qwen3-0.6B-JSON-SFT-GRPO | 596 M | No disponible | Apache 2.0 | Fine-tune comunitario de Qwen3-0.6B con SFT + GRPO orientado a JSON |
| Qwen3-0.6B (base) | 0,6 B | No disponible en esta ficha | Apache 2.0 | Modelo original de Alibaba; capacidades generales, sin ajuste específico a JSON |
| NotoriousH2/Qwen3-0.6B-JSON-SFT | 596 M | No disponible | No disponible | Checkpoint intermedio del que deriva este modelo; solo etapa SFT |
| SmolLM2-360M / 1.7B | 0,36 B / 1,7 B | 8K (según versión) | Apache 2.0 | Alternativas pequeñas de Hugging Face para generación de texto en inglés |

Los datos de contexto y benchmarks de los modelos comparados no están disponibles en la información proporcionada; la comparativa se limita a parámetros, licencia y origen.

## Limitaciones y advertencias

- Modelo de 596 millones de parámetros: capacidad de razonamiento y conocimiento factual limitada en comparación con modelos de mayor tamaño; riesgo alto de alucinación en tareas abiertas.
- Entrenado y etiquetado únicamente en inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- No se documentan sesgos específicos, pero al derivar de Qwen3 y de un dataset de ajuste no especificado, puede heredar sesgos del modelo base y del corpus de SFT.
- La salida JSON puede no ser válida en todos los casos; se recomienda validación con un parser y reintentos controlados en producción.
- No se especifica la función de recompensa usada en GRPO ni el dataset de entrenamiento, lo que dificulta evaluar la robustez del ajuste.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de benchmarks y de documentación sobre el dataset de ajuste introduce incertidumbre sobre su idoneidad en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un modelo sin validación comunitaria.
- No se distribuyen cuantizaciones GGUF ni versiones optimizadas para llama.cpp; habría que generarlas manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/sangpiri/Qwen3-0.6B-JSON-SFT-GRPO
- Modelo base intermedio: https://huggingface.co/NotoriousH2/Qwen3-0.6B-JSON-SFT
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
