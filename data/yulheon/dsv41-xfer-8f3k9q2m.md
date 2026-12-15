# yulheon/dsv41-xfer-8f3k9q2m

## Resumen

`yulheon/dsv41-xfer-8f3k9q2m` es un checkpoint derivado de `deepseek-ai/DeepSeek-V4.1-Flash-1214` (MIT) y de la variante sin censura `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored` (MIT), publicado por el usuario yulheon. Se trata de un empaquetado en formato FITQ 1.0 que separa los expertos MoE del resto de tensores densos: por un lado un paquete `fitq-experts/` con 40 capas de tronco (`t3p5`, 384 expertos) y 3 capas MTP (`t4`, 128 expertos), y por otro `slim-dense/` con 1.617 tensores no-expertos en FP8/BF16, un fichero de ablación (`zz-abliterate-1214.safetensors`), configuración híbrida, tokenizador e índice `engram.safetensors.index.json`.

El modelo hereda la arquitectura y el entrenamiento del V4.1-Flash de DeepSeek, pero el repositorio no documenta parámetros totales, longitud de contexto, idiomas ni resultados de benchmarks. El tamaño del repositorio es de 256,5 GB, lo que sitúa el checkpoint en la categoría de modelos MoE de gran escala que requieren despliegue multigpu. Su relevancia es de nicho: sirve como referencia para experimentos de cuantización FITQ, ablación y transferencia de pesos sobre la familia DeepSeek V4.1, no como un modelo listo para producción sin trabajo adicional de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (herencia de DeepSeek-V4.1-Flash), con 40 capas de tronco y 3 capas MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 y BF16 en tensores densos; expertos en formato FITQ 1.0 (`t3p5` trunk / `t4` MTP) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FITQ 1.0 + slim non-expert pack) |

## Arquitectura y entrenamiento

El checkpoint es un derivado de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un transformer con mezcla de expertos (MoE) que en este empaquetado se organiza en 40 capas de tronco con 384 expertos cada una y 3 capas MTP (multi-token prediction) con 128 expertos. La variante FITQ 1.0 separa los expertos (`fitq-experts/`) de los tensores no-expertos (`slim-dense/`, 1.617 tensores en FP8/BF16), e incluye un fichero de ablación (`zz-abliterate-1214.safetensors`) que proviene de la variante `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas propias del autor del checkpoint más allá del propio formato FITQ y la separación de expertos. Las capas MTP sugieren decodificación especulativa nativa, pero el repositorio no lo confirma explícitamente. Los shards de Engram (`model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors`) deben descargarse directamente del repositorio base de DeepSeek, lo que implica que este checkpoint no es autocontenido.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base DeepSeek-V4.1-Flash (no verificadas en este checkpoint).
- Soporte de tool calling y function calling: no disponible en la documentación del checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo pensamiento, visión, audio): no disponible.
- Decodificación especulativa mediante capas MTP: presumible por la presencia de 3 capas MTP (`t4`, 128 expertos), aunque no confirmada en la model card.
- Ablación de comportamiento: el fichero `zz-abliterate-1214.safetensors` indica una modificación orientada a eliminar o reducir rechazos, sin detalles técnicos publicados.

## Casos de uso

- Experimentación con cuantización FITQ: el checkpoint permite evaluar el formato FITQ 1.0 sobre un MoE de gran escala, comparando la calidad de los expertos cuantizados frente al modelo base en tareas de generación y razonamiento.
- Investigación sobre ablación de comportamiento: el fichero `zz-abliterate-1214.safetensors` facilita estudios sobre cómo cambia la distribución de respuestas al eliminar mecanismos de rechazo, útil para análisis de seguridad y alineamiento.
- Benchmarking de transferencia de pesos: al derivar de dos checkpoints (base y uncensored), permite medir el impacto de la transferencia de pesos entre variantes sobre métricas estándar.
- Desarrollo de pipelines de decodificación especulativa: las 3 capas MTP habilitan pruebas de decodificación especulativa en entornos de investigación con infraestructura multigpu.
- Evaluación de separación expertos/densos: la división `fitq-experts/` y `slim-dense/` permite estudiar el impacto de cargar solo una parte del modelo o de mezclar cuantizaciones FP8/BF16 con expertos FITQ.
- Reproducción de experimentos de la comunidad: sirve como referencia para otros autores que quieran publicar checkpoints derivados de DeepSeek-V4.1-Flash con el mismo formato, dado que la licencia MIT lo permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 256,5 GB, por lo que la inferencia completa requiere al menos esa cantidad de memoria más overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la documentación; por el tamaño del checkpoint, se necesitan configuraciones multigpu (varias A100/H100 de 80 GB) o sharding agresivo.
- ¿Cabe en GPU de consumo? No con los datos disponibles; 256,5 GB excede la VRAM de cualquier GPU de consumo individual (RTX 4090 con 24 GB, por ejemplo).
- Opciones de despliegue: no documentadas en la model card. El formato FITQ 1.0 y la separación expertos/densos sugieren que no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| yulheon/dsv41-xfer-8f3k9q2m | no disponible (repo 256,5 GB) | no disponible | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MIT | Hugging Face |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en el repositorio; al derivar de un modelo base y de una variante sin censura, los sesgos pueden diferir entre ambos orígenes.
- Riesgo de alucinación: no evaluado en este checkpoint; no hay benchmarks publicados.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: MIT, permite uso comercial con atribución; sin embargo, el fichero de ablación y la variante uncensored pueden plantear consideraciones éticas y de responsabilidad adicionales.
- Dependencia externa: los shards de Engram (`model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors`) deben descargarse del repositorio base, por lo que el checkpoint no es autocontenido y su integridad depende de un tercero.
- Formato no estándar: FITQ 1.0 no es un formato ampliamente soportado por los runners habituales; se requiere trabajo de integración para producción.
- Sin validación publicada: no hay métricas, ni pipeline declarado, ni idiomas documentados; no se recomienda su uso en producción sin una evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/yulheon/dsv41-xfer-8f3k9q2m
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante sin censura: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
