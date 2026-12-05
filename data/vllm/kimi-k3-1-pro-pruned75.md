# vllm/Kimi-K3.1-Pro-pruned75

## Resumen

Kimi-K3.1-Pro-pruned75 es un checkpoint derivado de moonshotai/Kimi-K3.1-Pro, publicado por el equipo de vLLM, en el que se han eliminado el 75 % de los expertos enrutados de cada capa de mezcla de expertos (MoE). El modelo base es un transformer MoE multimodal con torre de visión y un total de 737.611.524.480 parametros en el checkpoint podado, frente a los aproximadamente 1,5 TB del modelo original. La poda no utiliza datos de calibración y se aplica de forma independiente por capa, lo que reduce el peso del repositorio hasta unos 443 GB.

El objetivo declarado por el autor no es ofrecer un modelo de calidad, sino disponer de un artefacto para pruebas de humo de servicio y evaluación en vLLM con menos GPUs. La propia model card advierte de una regresión de calidad importante respecto al modelo fuente y desaconseja su uso en escenarios sensibles a la calidad. Su interés práctico es servir como banco de pruebas para validar pipelines de despliegue, cuantización y evaluación sobre una arquitectura MoE grande sin necesidad de un clúster de 1,5 TB.

La relevancia actual es doble: por un lado, demuestra el flujo de poda de expertos implementado en compressed-tensors con el convertidor MagnitudeExpertPruner; por otro, ilustra cómo vLLM puede servir variantes comprimidas de modelos frontera con tool calling y parser de razonamiento específicos de la familia Kimi K3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión), con capas de expertos enrutados y expertos compartidos |
| Parametros totales | 737.611.524.480 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 original en los expertos enrutados; etiqueta 8-bit en el repositorio; cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (other, ver enlace de licencia del modelo base) |
| Formato de pesos | safetensors, con código personalizado (custom_code) y compressed-tensors |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos (MoE) que incorpora una torre de visión, lo que justifica la etiqueta de pipeline image-text-to-text. Cada capa MoE del modelo fuente contiene 896 expertos enrutados; la poda reduce esa cifra a 224 en las 92 capas MoE del modelo, es decir, se eliminan 672 expertos por capa. La selección de expertos retenidos se realiza por capa mediante la suma con signo de la fila del router correspondiente a cada experto (`sum(router.weight[i])`), sustituyendo el criterio L1 por defecto del convertidor. Los índices de experto se renumeran y `text_config.num_experts` se ajusta a 224.

No se ha aplicado calibración: la poda es puramente de magnitud sobre los pesos del router. Permanecen intactos la atención, los expertos compartidos, la capa densa, la torre de visión y la cuantización MXFP4 original de los expertos enrutados. El proceso se ejecuta con el convertidor MagnitudeExpertPruner de compressed-tensors, con el patrón de routers `language_model\..*\.block_sparse_moe\.gate\.weight$` y el de expertos `language_model\..*\.block_sparse_moe\.experts\.\d+\.w[123]\.`. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Kimi-K3.1-Pro, con la calidad degradada que implica la poda.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión conservada.
- Soporte de tool calling y function calling en vLLM mediante `--enable-auto-tool-choice` y `--tool-call-parser kimi_k3`.
- Soporte de modo de razonamiento con parser específico `--reasoning-parser kimi_k3`, que interpreta las etiquetas think del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente para este checkpoint, aunque el modelo base las soporta.

## Casos de uso

- Pruebas de humo de despliegue en vLLM: el checkpoint permite validar configuraciones de tensor parallelism (TP=4 en la evaluación del autor) y parsers de tool calling y razonamiento sin reservar 1,5 TB de almacenamiento ni un clúster grande.
- Evaluación de pipelines de cuantización: al conservar la cuantización MXFP4 en los expertos enrutados y el formato compressed-tensors, sirve para verificar flujos de compresión y descompresión antes de aplicarlos al modelo completo.
- Benchmarking de infraestructura: útil para medir latencia y throughput de vLLM sobre arquitecturas MoE grandes en GPUs B300 o equivalentes, comparando el comportamiento con 224 expertos frente a 896.
- Desarrollo de integraciones de agentes: permite probar el parser kimi_k3 y el flujo de tool calling en un entorno de menor coste antes de pasar a producción con el modelo base.
- Validación de pipelines multimodales: la torre de visión intacta permite comprobar el enrutado image-text-to-text en entornos de integración continua.
- Docencia y experimentación académica: adecuado para estudiar el efecto de la poda de expertos sin calibración sobre la calidad, con una referencia cuantitativa (GSM8K 43,67 % frente al modelo fuente).
- Investigación sobre poda de MoE: el código de reproducción publicado permite replicar el criterio de suma con signo y compararlo con el criterio L1 por defecto.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| GSM8K (test, 5-shot, lm_eval local-completions, vLLM TP=4 en NVIDIA B300) | exact_match (flexible-extract) | 43,67 % ± 1,37 |
| GSM8K (test, 5-shot, lm_eval local-completions, vLLM TP=4 en NVIDIA B300) | exact_match (strict-match) | 43,06 % ± 1,36 |

El autor indica que el criterio de suma con signo obtuvo 43,7 % en GSM8K frente al 14,4 % del criterio L1 por defecto en este mismo modelo. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa unos 443 GB en safetensors, por lo que la inferencia en precisión original requiere al menos ese orden de magnitud repartido entre GPUs.
- GPU recomendadas: NVIDIA B300, usadas por el autor con tensor parallelism de 4 para la evaluación; también cabría en A100/H100 de 80 GB en configuraciones multi-GPU con TP≥8, aunque no está documentado.
- Cabe en GPU de consumo: no, el tamaño del checkpoint (443 GB) excede con holgura la VRAM de cualquier GPU consumer actual.
- Opciones de despliegue: vLLM es el motor de referencia (`vllm serve vllm-project/Kimi-K3.1-Pro-pruned75 --tensor-parallel-size 4 --trust-remote-code`). No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vllm/Kimi-K3.1-Pro-pruned75 | 737.611.524.480 | no disponible | 43,67 % (flexible-extract) | kimi-k3.1-pro (other) | Hugging Face, vLLM |
| moonshotai/Kimi-K3.1-Pro (modelo base) | no disponible en la información (aprox. 1,5 TB en disco) | no disponible | no disponible | kimi-k3.1-pro (other) | Hugging Face |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- Regresión de calidad importante: el propio autor advierte que el modelo no es apto para usos sensibles a la calidad y que debe esperarse una degradación grande respecto al modelo fuente.
- Poda sin calibración: la selección de expertos se basa solo en la magnitud del router, sin datos de calibración, lo que puede eliminar expertos relevantes para dominios específicos.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base, que tampoco se detallan.
- Riesgo de alucinación: no cuantificado, pero presumiblemente mayor que en el modelo fuente por la pérdida de capacidad.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: licencia "other" con nombre kimi-k3.1-pro; es necesario revisar el enlace de licencia del modelo base antes de cualquier uso comercial.
- Uso en producción: desaconsejado por el autor; está pensado para pruebas de humo y evaluación, no para cargas reales.
- Requiere `--trust-remote-code` en vLLM por el código personalizado del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vllm/Kimi-K3.1-Pro-pruned75
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia del modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Documentación vLLM: https://docs.vllm.ai/en/latest/
- Sitio web de vLLM: https://vllm.ai/
