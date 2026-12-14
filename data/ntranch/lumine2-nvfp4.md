# NTRanch/Lumine2-NVFP4

## Resumen

Lumine2-NVFP4 es una cuantización de tipo NVFP4 (W4A16, formato compressed-tensors) del modelo base LumineResearch/Lumine2, publicada por el usuario NTRanch. No se trata de un modelo entrenado desde cero, sino de un espejo (mirror) del artefacto de cuantización que el autor denomina "the estate" produjo el 8 de diciembre de 2026 para su banco de evaluación de Lumine2. El repositorio se creó el 13 de diciembre de 2026 con el objetivo declarado de permitir la re-descarga de los shards sin necesidad de mantener espacio en disco primario.

El modelo base pertenece a la familia Qwen 3.5, según la etiqueta `qwen3_5` del repositorio, y la cuantización reduce el peso a 4 bits por peso con activaciones en 16 bits (W4A16). El repositorio ocupa 9,4 GB repartidos en dos shards safetensors. La licencia declarada es Apache-2.0, heredada del modelo base.

La relevancia de esta ficha es limitada: se trata de un artefacto de cuantización de un modelo del que no se dispone de model card propia, sin benchmarks publicados, sin idiomas declarados y con cero descargas. Toda la información técnica disponible proviene de la model card del mirror y de las etiquetas del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, según etiqueta `qwen3_5`); detalles no disponibles |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (W4A16) vía compressed-tensors; 8-bit declarado en tags |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards: 4.812.815.684 y 4.557.236.700 bytes) |

## Arquitectura y entrenamiento

La arquitectura del modelo base no está documentada en la información disponible. La etiqueta `qwen3_5` sugiere que LumineResearch/Lumine2 deriva de la familia Qwen 3.5, pero no se especifican número de capas, dimensión oculta, mecanismo de atención ni si emplea Mixture of Experts. Tampoco se dispone de datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Lo único documentado es el proceso de cuantización: una ejecución NVFP4 con formato compressed-tensors (W4A16) realizada por el autor el 8 de diciembre de 2026, cuyo registro se incluye como `quantization-run.json` con un SQNR medio de 20,47 dB. El repositorio incluye además un manifiesto de checksums `SHA256SUMS`. Los ficheros companion del modelo base (config, tokenizer, chat template, processor configs, índice safetensors) se copiaron sin modificar del árbol fuente, revisión `64536d015fde3c5b519b05b314ada4c64beb646f`.

## Capacidades

- No se documentan capacidades específicas en la información disponible.
- Por herencia del modelo base (familia Qwen 3.5) cabría esperar generación de texto, razonamiento y código, pero no hay confirmación en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- La cuantización NVFP4 W4A16 preserva el grafo computacional del modelo base, por lo que las capacidades funcionales deberían ser equivalentes, con la pérdida de precisión asociada a la cuantización (SQNR medio 20,47 dB).

## Casos de uso

- Evaluación comparativa de cuantizaciones: el repositorio incluye el registro de la ejecución de cuantización y el SQNR medio, lo que permite reproducir y comparar la pérdida de calidad frente a otros esquemas (FP8, AWQ, GPTQ) sobre el mismo modelo base.
- Despliegue en hardware con soporte NVFP4: al ser W4A16, está pensado para GPUs con soporte nativo de FP4 (arquitecturas Blackwell de NVIDIA), donde reduce el footprint de pesos frente a FP16.
- Re-descarga y archivado: el propósito declarado del mirror es permitir recuperar los shards bajo demanda sin mantenerlos en disco primario, útil para pipelines de CI que reconstruyen entornos de evaluación.
- Reproducibilidad de evaluaciones: los checksums SHA256 de ambos shards permiten verificar la integridad del artefacto en entornos de investigación que exigen trazabilidad.
- Base para cuantizaciones posteriores: al estar en formato compressed-tensors, puede servir como punto de partida para derivar versiones GGUF o servir con vLLM si este soporta el esquema NVFP4.
- Integración en el "lumine2 evaluation seat" del autor: el repositorio está pensado para ese banco de evaluación concreto, por lo que su uso principal es interno al entorno que lo generó.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es el SQNR medio de la cuantización: 20,47 dB.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. El tamaño del repositorio es de 9,4 GB en safetensors; a título orientativo, los pesos NVFP4 W4A16 ocupan aproximadamente la mitad que una versión FP16 equivalente, pero no se debe inferir el tamaño del modelo a partir del recuento de parámetros no verificado.
- GPU recomendadas: no disponible. El formato NVFP4 requiere soporte hardware de FP4 para máximo rendimiento (generación Blackwell de NVIDIA); en GPUs sin soporte nativo la decuantización a FP16/BF16 añade overhead.
- ¿Cabe en GPU consumer? No disponible; depende del tamaño real del modelo base, que no se especifica.
- Opciones de despliegue: vLLM y TensorRT-LLM son los backends con soporte más maduro para NVFP4/compressed-tensors; llama.cpp y Ollama no soportan NVFP4 de forma nativa. No confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre el modelo base LumineResearch/Lumine2 (parámetros, contexto, benchmarks) ni sobre cuantizaciones alternativas del mismo, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El repositorio no incluye la model card, los README ni los assets de imagen del modelo base; solo los ficheros companion (config, tokenizer, chat template, processor configs, índice).
- No se declaran idiomas soportados, lo que impide evaluar cobertura multilingüe.
- No hay benchmarks publicados: no se puede afirmar nada sobre la calidad del modelo base ni sobre la degradación introducida por la cuantización más allá del SQNR de 20,47 dB.
- El recuento de parámetros no está verificado; no se debe inferir el tamaño del modelo ni la VRAM a partir del tamaño del repositorio.
- Cero descargas y cero likes: el artefacto no ha sido validado por la comunidad.
- La cuantización NVFP4 W4A16 puede degradar tareas sensibles a la precisión numérica (matemáticas, código, razonamiento de cadena larga); conviene validar en el caso de uso concreto.
- Licencia Apache-2.0 permite uso comercial, pero al tratarse de un derivado conviene verificar los términos del modelo base LumineResearch/Lumine2, que no están incluidos en este mirror.
- El SQNR medio de 20,47 dB es un indicador agregado; no garantiza un comportamiento uniforme por capa ni por tarea.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NTRanch/Lumine2-NVFP4
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Revisión del modelo base citada: `64536d015fde3c5b519b05b314ada4c64beb646f`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
