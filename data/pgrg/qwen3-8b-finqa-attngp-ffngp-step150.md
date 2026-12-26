# PGRG/Qwen3-8B-FinQA-AttnGp-FFNGp-step150

## Resumen

Qwen3-8B-FinQA-AttnGp-FFNGp-step150 es un checkpoint ensamblado por el usuario PGRG a partir de tensores en BF16 copiados de otros checkpoints públicos, orientado a estudios de atribución de módulos. No se ha entrenado como un modelo independiente: se construye combinando las proyecciones de atención (Q, K, V, O y normas Q/K) y las proyecciones FFN (gate, up y down) de PGRG/Qwen3-8B-FinQA-Gp-step150 (revisión `53f45d65...`) con el resto de parámetros (embeddings, layer norms y LM head), tokenizer y configuración de Qwen/Qwen3-8B (revisión `b968826d...`).

Con 8.190.735.360 parámetros en pesos completos y un repositorio de 16,4 GB en safetensors, el checkpoint mantiene la arquitectura Qwen3-8B y la licencia Apache 2.0. Su relevancia es metodológica más que de producto: permite aislar el efecto de los módulos de atención y FFN de un ajuste fino sobre FinQA frente a la base Qwen3-8B sin contaminación cruzada de capas.

Dado que el autor declara explícitamente que no es un modelo entrenado como entidad separada, no debe tratarse como un modelo de producción, sino como un artefacto de análisis experimental. La información disponible sobre idiomas, cuantizaciones y benchmarks es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B); atención y FFN reconstruidos por copia de tensores |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de la configuración de Qwen/Qwen3-8B) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en BF16 safetensors) |
| Idiomas soportados | No disponible en los metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), biblioteca transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-8B: transformer denso con proyecciones de atención Q, K, V, O y normas Q/K por capa, más un bloque FFN con proyecciones gate, up y down. El ensamblaje sustituye atención y FFN por los del checkpoint PGRG/Qwen3-8B-FinQA-Gp-step150 (revisión `53f45d655bd485df339ccc3d3926b7267f4229d1`), mientras que embeddings, layer norms, LM head, tokenizer y configuración provienen de Qwen/Qwen3-8B (revisión `b968826d9c46dd6066d109eabc6255188de91218`).

No se ha realizado entrenamiento adicional sobre este checkpoint: es un compuesto de pesos copiados íntegros en BF16. No hay información disponible sobre el dataset de FinQA utilizado en el ajuste original, el número de tokens ni el uso de RLHF o DPO. El sufijo `step150` indica que las porciones copiadas provienen del paso 150 del ajuste fino del modelo fuente.

## Capacidades

- Generación de texto conversacional en formato transformers (pipeline text-generation).
- Compatible con text-generation-inference y endpoints compatibles según los tags del Hub.
- Hereda las capacidades del ajuste FinQA de Qwen3-8B en tanto que atención y FFN proceden de ese checkpoint, aunque no se documentan de forma explícita en la model card.
- Uso previsto: estudios de atribución de módulos (aislar atención y FFN frente a embeddings/LM head).
- Soporte de tool calling, agentes, visión o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en los metadatos del Hub.

## Casos de uso

- Estudios de atribución de módulos: comparar el comportamiento de este checkpoint con Qwen3-8B y con Qwen3-8B-FinQA-Gp-step150 para medir la contribución aislada de atención y FFN.
- Análisis de ablación de componentes: evaluar si las ganancias del ajuste FinQA residen en las proyecciones Q/K/V/O y gate/up/down o en otras capas.
- Investigación de interpretabilidad: trazar diferencias de activaciones entre capas de atención y FFN frente a la base sin entrenamiento adicional.
- Validación de pipelines de ensamblaje de checkpoints: comprobar que la combinación de tensores de distintos repositorios produce un modelo ejecutable en transformers y TGI.
- Reproducibilidad de experimentos: servir como referencia fijada por revisión (`53f45d65...` y `b968826d...`) para replicar resultados de atribución.
- Evaluación comparativa de benchmarks de razonamiento numérico y FinQA: medir el impacto de sustituir atención y FFN en tareas financieras, siempre que se disponga de los conjuntos de evaluación.
- Despliegue experimental en entornos de investigación con GPU única para inspección de pesos y activaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 16-18 GB para pesos más overhead de activaciones y KV cache (8.190.735.360 parámetros × 2 bytes ≈ 16,4 GB solo de pesos).
- En cuantización de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 4-5 GB (estimación a partir del tamaño de parámetros, no documentada por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con BF16; en GPUs de 12-16 GB requeriría cuantización.
- Opciones de despliegue: transformers, text-generation-inference (tags del Hub) y endpoints compatibles; llama.cpp/Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PGRG/Qwen3-8B-FinQA-AttnGp-FFNGp-step150 | 8,19 B | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| PGRG/Qwen3-8B-FinQA-Gp-step150 | No disponible | No disponible | No disponible | No disponible | Hugging Face (fuente de atención y FFN) |
| Qwen/Qwen3-8B | 8,19 B | No disponible en la información proporcionada | No disponible | Apache 2.0 | Hugging Face (fuente de embeddings, norms, LM head y config) |

## Limitaciones y advertencias

- No es un modelo entrenado de forma independiente: el autor indica que solo sirve para estudios de atribución de módulos, por lo que su uso en producción no está respaldado.
- Al mezclar tensores de dos checkpoints con revisión fija, cualquier cambio posterior en los repositorios fuente no se refleja en este artefacto.
- Riesgo de alucinación y sesgos: no documentados; al heredar pesos de Qwen3-8B y de un ajuste FinQA, caben los sesgos de ambas fuentes, pero no hay evaluación publicada.
- Idiomas soportados no disponibles en los metadatos del Hub; no se garantiza cobertura multilingüe más allá de la de Qwen3-8B.
- Longitud de contexto no documentada explícitamente en la model card; debe consultarse la configuración heredada de Qwen/Qwen3-8B.
- No se distribuyen cuantizaciones GGUF o de 8/4 bits; habría que generarlas localmente.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento conocido.
- Licencia Apache 2.0 permite uso comercial según los términos de la licencia, pero el propósito declarado del checkpoint es experimental.

## Enlaces

- Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-FinQA-AttnGp-FFNGp-step150
- Modelo fuente de atención y FFN: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Gp-step150/tree/53f45d655bd485df339ccc3d3926b7267f4229d1
- Modelo base (embeddings, norms, LM head, tokenizer, config): https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
