# NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-5.137bpw

## Resumen

Qwen4-35B-A3B-NeoQuant-EXL3-5.137bpw es una cuantización de precisión reducida del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba y publicado bajo licencia Apache 2.0. La cuantización la firma NeoAiLabs y emplea el formato EXL3 de ExLlamaV3 (versión 1.7.0), con una política de calibración `-hq` que deja el modelo en 5.137 bits por peso de almacenamiento lineal, mantiene el `lm_head` y el codificador de visión a 6 bits y el módulo MTP a 4 bits. El objetivo es ofrecer una variante que quepa en tarjetas gráficas de consumo con una pérdida de calidad mínima respecto al original en BF16.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de imagen a texto, según la etiqueta `image-text-to-text` del repositorio. El nombre comercial indica 35B de parámetros totales y 3B activos, aunque el recuento real de tensores en safetensors es de 12.367.027.840 parámetros; esta discrepancia sugiere que el nombre hace referencia a una convención de marketing del modelo base y no al recuento efectivo de pesos almacenados. La ficha del repositorio no aporta la arquitectura detallada, la longitud de contexto ni la composición del dataset de entrenamiento, por lo que esos datos se marcan como no disponibles.

La relevancia de esta ficha está en que permite ejecutar un modelo multimodal de la familia Qwen4 con unos 21.9 GiB de VRAM en inferencia de texto, gracias a que la tabla `ngram_embedding.safetensors` (8.0–15.7 GB) se transmite desde disco con `ngram_stream_from_disk=True` en lugar de cargarse entera en GPU. Para desarrolladores que quieren probar un MoE multimodal en una sola GPU de 24 GB o en un DGX Spark, esta cuantización es una de las pocas opciones publicadas del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal, según etiqueta `qwen4_moe`; detalles no disponibles |
| Parametros totales | 12.367.027.840 (recuento real en safetensors); el nombre indica 35B |
| Parametros activos | 3B según el nombre del modelo; no confirmado en la model card |
| Longitud de contexto | Hasta 1M según la model card (no se ha benchmarkeado a esa longitud); validación de prefill hasta 128k |
| Tipos de cuantizacion | EXL3 a 5.137 bpw lineal, `lm_head` a 6 bits, visión a 6 bits, MTP a 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (requiere ExLlamaV3 v1.7.0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales de imagen a texto, según las etiquetas del repositorio. La model card de esta cuantización no detalla el número de capas, la dimensión oculta, el número de expertos, la estrategia de enrutamiento ni la composición del dataset de entrenamiento; esa información remite a la model card original de Qwen/Qwen4-35B-A3B, que no se ha incluido en la información proporcionada. Tampoco se documenta si hubo RLHF, DPO u otra fase de alineación.

La innovación técnica de esta variante es la cuantización EXL3 con calibración propia: NeoQuant generó una traza canónica de 493.000 tokens en BF16 con el propio Qwen4-35B-A3B y la usó para calibrar los pesos cuantizados, en lugar de recurrir a un dataset genérico. El resultado se mide sobre una traza de validación retenida de 54.089 tokens, con una perplejidad de referencia en BF16 de 1.5385 y un suelo de ruido de 1.5411 de perplejidad y 0.0264 de divergencia KL. El modelo incluye además un módulo MTP (multi-token prediction) cuantizado a 4 bits, que puede habilitarse para decodificación especulativa, y una tabla de n-gramas empaquetada en `ngram_embedding.safetensors` que ExLlamaV3 puede transmitir desde disco.

## Capacidades

- Generación de texto y razonamiento en modo conversacional, con opción de desactivar el modo de pensamiento (`thinking off`) para reducir latencia.
- Procesamiento de imagen a texto: el pipeline declarado es `image-text-to-text`, con el codificador de visión cuantizado a 6 bits.
- Capacidades multimodales heredadas del modelo base Qwen4-35B-A3B, si bien la model card advierte que visión y contexto de 1M no se han validado por separado en esta cuantización.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card de esta variante; debe verificarse en la model card del modelo base.
- Razonamiento multi-paso y uso como agente: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa mediante el módulo MTP cuantizado a 4 bits.
- Streaming de la tabla de n-gramas desde disco para reducir la huella de VRAM.

## Casos de uso

- Despliegue local de un MoE multimodal en una GPU de 24 GB: con unos 21.9 GiB de VRAM en inferencia de texto y la tabla de n-gramas en disco, cabe en tarjetas como la RTX 4090 o la RTX 3090, lo que permite prototipar aplicaciones de imagen a texto sin infraestructura de centro de datos.
- Asistente de documentación técnica con imágenes: el modelo puede recibir capturas de pantalla o diagramas junto con texto y generar explicaciones, aprovechando su pipeline `image-text-to-text` y su ventana de contexto larga.
- Procesamiento por lotes de documentos largos: con prefill medido de 3.420 tok/s a 32k y 3.415 tok/s a 128k en un DGX Spark, es viable ingerir informes extensos y resumirlos o extraer entidades en una sola pasada.
- Evaluación comparativa de cuantizaciones: al existir variantes de 3.140, 4.139, 5.137 y 6.136 bpw del mismo modelo, este checkpoint sirve para medir el equilibrio entre calidad (PPL 1.5789 frente a 1.5385 en BF16) y velocidad (52.6 tok/s en decodificación C=1).
- Servicio de chat con concurrencia moderada: la decodificación agregada de 176.9 tok/s con concurrencia 8 en GB10 permite atender varias sesiones simultáneas en un único dispositivo.
- Investigación en eficiencia de modelos: la inclusión de `manifest.json` y `benchmark.json` con la procedencia completa facilita reproducir experimentos de cuantización y comparar políticas de calibración.
- Prototipado de agentes con contexto largo: la ventana de hasta 1M tokens (no validada a esa longitud) permite mantener historiales extensos, aunque conviene añadir unos 2.5 GB de caché KV a 128k.

## Benchmarks y rendimiento

Los datos publicados corresponden a validación solo de texto sobre una traza retenida de 54.089 tokens, con referencia BF16 de perplejidad 1.5385. Las velocidades se midieron en una NVIDIA GB10 (DGX Spark) con ExLlamaV3 v1.7.0, temperatura 0, modo de pensamiento desactivado y sin modelo borrador.

| Metrica | 3.140bpw | 4.139bpw | 5.137bpw (este) | 6.136bpw | BF16 referencia |
|---|---:|---:|---:|---:|---:|
| Almacenamiento (bpw) | 3.140 | 4.139 | 5.137 | 6.136 | 16 |
| Tamano en disco | 24.4 GB | 31.2 GB | 37.9 GB | 44.7 GB | no disponible |
| VRAM GPU en texto | ~14.2 GiB | ~18.1 GiB | ~21.9 GiB | ~25.9 GiB | no disponible |
| Smoke tests | 8/8 | 8/8 | 8/8 | 8/8 | no aplica |
| Perplejidad (menor mejor) | 1.7815 | 1.6289 | 1.5789 | 1.5568 | 1.5385 |
| KL media (menor mejor) | 0.1653 | 0.0798 | 0.0486 | 0.0344 | 0 (suelo 0.0264) |
| Decodificacion C=1 | 63.4 tok/s | 58.6 tok/s | 52.6 tok/s | 49.8 tok/s | no disponible |
| Decodificacion C=8 agregada | 207.0 tok/s | 195.9 tok/s | 176.9 tok/s | 189.0 tok/s | no disponible |
| Prefill 32k | 3.685 tok/s | 3.518 tok/s | 3.420 tok/s | 3.406 tok/s | no disponible |
| Prefill 128k | 3.666 tok/s | 3.507 tok/s | 3.415 tok/s | 3.418 tok/s | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Visión y contexto de 1M no se benchmarkearon por separado.

## Requisitos de hardware

- VRAM estimada para inferencia de texto: ~21.9 GiB de memoria pico asignada en PyTorch con `ngram_stream_from_disk=True`; añadir ~2.5 GB de caché KV para contexto de 128k.
- GPU recomendadas: NVIDIA GB10 (DGX Spark) es la plataforma de referencia de las mediciones; cualquier GPU con al menos 24 GB de VRAM debería poder alojar el modelo en texto.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como RTX 4090 o RTX 3090, siempre que se mantenga el streaming de la tabla de n-gramas desde disco. En GPUs de 16 GB no cabe esta variante; habría que recurrir a la de 3.140bpw (~14.2 GiB).
- Opciones de despliegue: ExLlamaV3 v1.7.0 es el runtime obligatorio para este formato EXL3. No es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversión previa.
- Latencia y throughput estimados: 52.6 tok/s en decodificación con concurrencia 1 y 176.9 tok/s agregados con concurrencia 8 en GB10; prefill de 3.420 tok/s a 32k y 3.415 tok/s a 128k.
- Almacenamiento: el repositorio ocupa 37.9 GB, de los cuales 8.0–15.7 GB corresponden a la tabla de n-gramas que se lee desde disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad / calidad | Licencia | Formato y runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NeoQuant-EXL3-5.137bpw (este) | 12.37B reales (nombre 35B-A3B) | hasta 1M (no validado) | PPL 1.5789, KL 0.0486 | Apache 2.0 | EXL3, ExLlamaV3 |
| Qwen4-35B-A3B-NeoQuant-EXL3-4.139bpw | 12.37B reales | hasta 1M | PPL 1.6289, KL 0.0798 | Apache 2.0 | EXL3, ExLlamaV3 |
| Qwen4-35B-A3B-NeoQuant-EXL3-6.136bpw | 12.37B reales | hasta 1M | PPL 1.5568, KL 0.0344 | Apache 2.0 | EXL3, ExLlamaV3 |
| Qwen/Qwen4-35B-A3B (BF16 original) | 12.37B reales (nombre 35B-A3B) | hasta 1M | PPL 1.5385 (referencia) | Apache 2.0 | safetensors BF16, transformers |

No se dispone de información sobre otros modelos de la misma categoría (MoE multimodal de ~35B con ~3B activos) en la documentación proporcionada, por lo que la comparación se limita a las variantes de cuantización del mismo modelo base.

## Limitaciones y advertencias

- La model card solo valida texto: 8/8 pruebas de humo, perplejidad y KL sobre traza retenida, y prefill hasta 128k. Las capacidades de visión y el contexto de 1M no se han benchmarkeado por separado, por lo que su comportamiento real es incierto.
- La perplejidad de 1.5789 frente a 1.5385 en BF16 implica una degradación medible de calidad; la KL media de 0.0486 está por encima del suelo de ruido de 0.0264, lo que indica divergencia respecto al original.
- El recuento real de parámetros (12.37B) no coincide con el nombre comercial (35B-A3B); conviene no asumir que el modelo tiene 35B de parámetros al planificar hardware o comparar con otros modelos.
- Riesgo de alucinación: no se documenta en la información disponible; aplicable el riesgo habitual de los modelos generativos, sin datos específicos de esta cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingüe sin consultar la model card del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base Qwen4-35B-A3B mantiene la misma licencia y que no existen términos adicionales en su model card.
- Dependencia de runtime: requiere ExLlamaV3 v1.7.0; no funciona en vLLM, llama.cpp, Ollama ni TGI sin conversión, lo que limita las opciones de despliegue en producción.
- El tokenizador debe ser el canónico de Qwen4 con `trust_remote_code=True`; usar un fallback Jinja genérico puede degradar la calidad.
- El streaming de la tabla de n-gramas desde disco exige almacenamiento local rápido; en entornos con I/O lento la latencia de arranque y la decodificación pueden verse afectadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación independiente por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-5.137bpw
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3.140bpw: https://huggingface.co/NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-3.140bpw
- Variante 4.139bpw: https://huggingface.co/NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-4.139bpw
- Variante 6.136bpw: https://huggingface.co/NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-6.136bpw
- Repositorio de ExLlamaV3: https://github.com/turboderp-org/exllamav3
