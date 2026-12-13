# Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix

## Resumen

Nanbeige4.3-3B-Tenstorrent-Tensix es una distribución cuantizada y empaquetada del modelo Nanbeige4.3-3B, publicada por Xylolabs para su ejecución en hardware Tenstorrent mediante el formato de tiles TT-NN. No se trata de un modelo nuevo, sino de una conversión de pesos: el modelo base de Nanbeige (3B parámetros, revisión `2840e39d`) se ha cuantizado con un algoritmo de cuantización post-entrenamiento basado en Full-Hessian OBS y búsqueda de exponentes, y se ha empaquetado en tiles de 32x32 en los formatos `bfloat8_b` y `bfloat4_b` propios de la pila TT-NN de Tenstorrent.

El interés de esta ficha reside en su carácter de artefacto de despliegue: permite evaluar la precisión del modelo base tras una cuantización agresiva (BFP8 y BFP4) sobre aceleradores Tenstorrent, con verificaciones de exactitud en host (PyTorch + transformers sobre una H200) pero sin benchmarks en silicio Tenstorrent en el momento de la publicación. El autor advierte explícitamente de que `XylolabsInc/tensix-runner` todavía no soporta el bucle de decodificación recurrente (`num_loops=2`) del modelo Nanbeige4.3-3B, por lo que esta release es un paso intermedio de pesos empaquetados, no un paquete listo para producción en hardware Tenstorrent.

La relevancia actual es doble: por un lado, documenta una metodología de cuantización reproducible (2-loop joint Full-Hessian OBS) aplicada a un transformer de 3B; por otro, sirve como referencia de precisión (KL y top-1) frente al modelo BF16 de origen, un dato útil para quien planifique desplegar modelos pequeños en aceleradores de inferencia de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Nanbeige4.3-3B; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 3B (modelo base; el repo empaquetado ocupa 9,7 GB en total, con subcarpetas de 5,4 GB y 4,3 GB) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`, tiles 32x32) y BFP4 (`bfloat4_b` en proyecciones MLP, `bfloat8_b` en atencion) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados en formato `tensix-bfp-tiles v1` (tiles TT-NN 32x32), con `quant4.json`, `tensix_pack.json` y MANIFEST de checksums SHA-256 |

## Arquitectura y entrenamiento

El modelo base es Nanbeige4.3-3B, un transformer decoder-only de aproximadamente 3B parámetros. La model card de esta distribución no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; esa información correspondería a la model card upstream de Nanbeige. Lo que sí se documenta es un detalle arquitectónico relevante: el modelo emplea un bucle de decodificación recurrente con `num_loops=2`, un patrón poco común que el runtime `tensix-runner` de Xylolabs todavía no soporta.

El trabajo de Xylolabs consiste en una cuantización post-entrenamiento de las 154 proyecciones lineales del modelo, distribuidas en 22 capas físicas. La calibración usa 128 secuencias de 1024 tokens limpios (262.144 activaciones por capa) y acumula el Hessiano completo en dos pasadas conjuntas (`H = X_0^T X_0 + X_1^T X_1`), lo que permite ajustar los pesos de forma conjunta en lugar de capa a capa. Sobre esa base se aplica OBS con Hessiano completo para BFP8 y una búsqueda de exponente por bloque para BFP4. En la variante BFP4, las 66 proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) van en `bfloat4_b` mientras que las 88 proyecciones de atención se mantienen en `bfloat8_b`; los embeddings, `lm_head` y las normalizaciones permanecen en BF16. Los pesos se empaquetan en tiles de 32x32 compatibles con TT-NN y se verifican mediante `tensix_bfp.packed.load_bf16(check=True)`, que reconstruye la rejilla BF16 cuantizada de forma bit-idéntica.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Nanbeige4.3-3B.
- Razonamiento y respuesta conversacional (la model card incluye evaluaciones sobre textos de chat).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio, thinking mode): no disponibles en la información proporcionada.
- Ejecución en aceleradores Tenstorrent mediante el formato de tiles TT-NN, una vez que el runtime soporte el bucle de decodificación del modelo.

## Casos de uso

- Evaluación de precisión de cuantización BFP en transformers pequeños: usar las variantes BFP8 y BFP4 para medir la degradación (KL y top-1) frente al modelo BF16 de referencia antes de adoptar la cuantización en un pipeline de despliegue.
- Investigación en aceleradores Tenstorrent: servir como artefacto de partida para validar el soporte del bucle de decodificación recurrente (`num_loops=2`) en `tensix-runner` y en la pila TT-NN.
- Despliegue de bajo consumo en hardware Tenstorrent: la variante BFP4 (4,3 GB) reduce el peso en memoria aproximadamente un 20 % frente a BFP8 (5,4 GB), lo que resulta útil en aceleradores con memoria limitada una vez validado el runtime.
- Generación de texto en entornos con restricciones de memoria: el modelo base de 3B y sus pesos empaquetados caben en aceleradores de gama media, lo que permite prototipar asistentes conversacionales sin GPUs de gran formato.
- Reproducibilidad de metodologías de cuantización: el repositorio incluye MANIFEST con checksums SHA-256 y scripts de carga (`load_bf16`), lo que facilita replicar la calibración Full-Hessian OBS en otros modelos.
- Comparación de formatos de pesos: junto con las variantes GGUF, NVFP4 y MLX del mismo modelo base, permite contrastar precisión y tamaño entre formatos de despliegue (BFP frente a NVFP4 o MLX 4/6/8 bits).
- Integración en pipelines de CI de cuantización: usar las comprobaciones de exactitud en host (KL, top-1, respuestas greedy) como test de regresión al recalibrar o reempaquetar pesos.

## Benchmarks y rendimiento

Los datos publicados corresponden a evaluaciones de exactitud en host (PyTorch + transformers sobre una NVIDIA H200 de 141 GB), comparando los pesos empaquetados contra la referencia BF16 en tres textos compartidos (WikiText-2, Chat y Held-out, posiciones 256..510) y una comprobación greedy de 40 ítems (33+7).

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| BFP8-packed | 5,406 GB | 0,008688 | 97,10 % | 0,003542 | 97,91 % | 0,007847 | 97,07 % | 0,006692 | 24/33 + 6/7 |
| BFP4-packed | 4,316 GB | 0,130402 | 85,30 % | 0,072286 | 89,56 % | 0,127517 | 85,68 % | 0,110068 | 27/33 + 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni mediciones en silicio Tenstorrent en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño de los pesos empaquetados es de 5,4 GB (BFP8) y 4,3 GB (BFP4) en disco.
- GPU recomendadas: la verificación de exactitud se realizó en una NVIDIA H200 (141 GB) en host; no se especifican GPUs recomendadas para producción.
- Cabe en GPU de consumo: no confirmado. Los pesos BFP8 (5,4 GB) y BFP4 (4,3 GB) son compatibles en tamaño con GPUs de 8-12 GB, pero el formato de tiles TT-NN está pensado para aceleradores Tenstorrent, no para GPUs convencionales.
- Opciones de despliegue: runtime `XylolabsInc/tensix-runner` (soporte del bucle de decodificación `num_loops=2` pendiente en el momento de la publicación), pila TT-NN de Tenstorrent y carga en host mediante `tensix_bfp.packed.load_bf16(check=True)`.
- Latencia y throughput: no disponibles; no hay benchmarks en silicio Tenstorrent.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Tenstorrent-Tensix (este) | 3B | no disponible | TT-NN BFP8 / BFP4 | apache-2.0 | Hugging Face (Xylolabs) |
| Nanbeige4.3-3B (base) | 3B | no disponible | safetensors BF16 | apache-2.0 | Hugging Face (Nanbeige) |
| Nanbeige4.3-3B-GGUF (Xylolabs) | 3B | no disponible | GGUF | apache-2.0 | Hugging Face (Xylolabs) |
| Nanbeige4.3-3B-NVFP4 (Xylolabs) | 3B | no disponible | NVFP4 | apache-2.0 | Hugging Face (Xylolabs) |
| Nanbeige4.3-3B-MLX-4bit (Xylolabs) | 3B | no disponible | MLX 4-bit | apache-2.0 | Hugging Face (Xylolabs) |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las métricas de exactitud frente a BF16 publicadas para BFP8 y BFP4.

## Limitaciones y advertencias

- El runtime `tensix-runner` no soporta todavía el bucle de decodificación recurrente (`num_loops=2`) del modelo Nanbeige4.3-3B; esta release proporciona pesos empaquetados con verificación de exactitud en host, sin benchmark en silicio Tenstorrent.
- El formato `tensix-bfp-tiles v1` es específico de la pila TT-NN de Tenstorrent y no es directamente utilizable en GPUs convencionales ni en runtimes estándar de transformers sin herramientas de conversión.
- La variante BFP4 reduce la fidelidad de forma notable: KL medio de 0,110 frente a 0,0067 en BFP8, con top-1 medio en torno al 85-90 % frente a más del 97 % en BFP8. Para tareas sensibles a la precisión conviene usar BFP8.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; se heredan del modelo base Nanbeige4.3-3B.
- Idiomas soportados: no disponibles en la información proporcionada; conviene consultar la model card upstream.
- Longitud de contexto: no disponible; no se debe asumir una ventana concreta sin consultar la documentación de Nanbeige.
- Licencia apache-2.0 permite uso comercial, pero debe revisarse el archivo NOTICE por las modificaciones de Xylolabs y las condiciones del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revisión upstream: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
