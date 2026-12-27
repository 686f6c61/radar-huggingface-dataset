# netprojects/Ternary-Bonsai-27B-mlx-1.75bit

## Resumen

Ternary-Bonsai-27B-mlx-1.75bit es un reempaquetado sin pérdida (lossless) del modelo prism-ml/Ternary-Bonsai-27B-mlx-2bit de PrismML, publicado por el usuario netprojects. El modelo original es un transformer ternario de 27B parámetros en el que cada peso empaquetado toma uno de tres valores (-1, 0, +1) multiplicado por una escala por grupo. Este reempaquetado almacena cinco pesos por byte (1,75 bits por peso incluyendo la escala fp16 de grupo) en lugar de los códigos de 2 bits del build de PrismML, lo que reduce la descarga un 20 % (6,83 GB frente a 8,49 GB).

El modelo está pensado exclusivamente para Apple Silicon mediante la librería MLX y el runtime mlx-ternary-pack. Su pipeline es image-text-to-text, por lo que conserva la torre de visión del modelo base (sin reempaquetar) y permite entrada de imágenes además de texto. No se ha recuantizado nada: los pesos empaquetados son exactamente los originales y el autor verificó bit a bit que no hay diferencias (0 diferencias) frente al modelo de PrismML, por lo que todos los números de calidad del original aplican sin cambios.

Es relevante porque demuestra que el empaquetado ternario a 1,75 bits reduce el espacio en disco y el uso de memoria (hasta 8,8 GB de pico en modo small) manteniendo la salida idéntica al modelo de 2 bits, algo útil para ejecutar modelos de 27B en portátiles y equipos con memoria unificada de Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario (pesos -1/0/+1 con escala por grupo; conserva torre de visión del modelo base) |
| Parametros totales | 27B segun el nombre del modelo (recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternario empacado a 1,75 bits por peso (5 pesos por byte, con escala fp16 de grupo); modo `fast` desempaca a 2 bits sin offset; modo `stock` usa capas 2-bit nativas de MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado (formato MLX), 498 capas empaquetadas incluyendo el token embedding; radio de descarga 6,83 GB (repo 12,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer ternario de 27B parámetros. Cada peso empaquetado es uno de tres valores (-1, 0 o +1) multiplicado por una escala por grupo. PrismML lo distribuye en MLX con códigos de 2 bits; este reempaquetado emplea la herramienta mlx-ternary-pack para almacenar cinco pesos por byte (1,75 bits por peso con la escala fp16), reduciendo las capas empaquetadas un 22 % y el total descargable un 20 %. No se ha recuantizado: los pesos son idénticos a los del build de 2 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esos datos pertenecen a la model card del modelo base de PrismML, no incluida aquí. La innovación técnica destacable es el empaquetado ternario de 1,75 bits y el runtime mlx-ternary-pack, que ofrece tres modos (small, fast y stock) con distinto equilibrio entre memoria y velocidad, además de una verificación bit a bit (`trit-manifest.json`) de cada tensor frente al original.

## Capacidades

- Generación de texto conversacional.
- Procesamiento de imagen y texto (pipeline image-text-to-text; la torre de visión se mantiene sin cambios y se invoca con `mlx-ternary-pack vlm-generate`).
- Ejecución en Apple Silicon mediante MLX con tres modos de decodificación (small, fast, stock).
- Servidor compatible con la API de OpenAI (`mlx-ternary-pack server`).
- Verificación de integridad bit a bit de los pesos empaquetados.
- No se dispone de información sobre tool calling, razonamiento multi-paso ni capacidades multilingües específicas.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta en Apple Silicon con 8,8 GB de pico en modo small, adecuado para portátiles con memoria unificada.
- Análisis de imágenes con descripción o preguntas: mediante `vlm-generate` se pueden describir fotos o responder preguntas sobre ellas manteniendo la torre de visión original.
- Despliegue como servidor compatible con OpenAI: usar `mlx-ternary-pack server` permite exponer el modelo a aplicaciones existentes que hablan el protocolo OpenAI.
- Experimentación en investigación sobre cuantización ternaria: al ser un reempaquetado verificado bit a bit, sirve para estudiar el rendimiento de pesos ternarios sin alterar la calidad del modelo original.
- Prototipado en entornos con poca memoria: el modo small reduce el consumo frente al build de 2 bits y permite probar un modelo de 27B en equipos de gama alta con memoria unificada de 16 GB o más.
- Evaluación comparativa de modos de decodificación: los modos small, fast y stock permiten medir latencia y memoria (51, 62 y 56 tok/s respectivamente) sobre el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que todas las cifras de calidad del modelo original de PrismML aplican sin cambios, pero no se incluyen valores numéricos en la información proporcionada.

Rendimiento de inferencia medido por el autor en un MacBook Pro M5 Max (mlx-ternary-pack 0.3.0, MLX 0.33.0, mlx-lm 0.32.2; decodificación greedy de 128 tokens tras un prompt de ~2.000 tokens, mediana de tres ejecuciones):

| Modo | Velocidad | Memoria pico |
|---|---|---|
| small | 51 tok/s | 8,8 GB |
| fast | 62 tok/s | 11,5 GB |
| stock (MLX 2-bit) | 56 tok/s | 11,9 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,8 GB de pico en modo small, 11,5 GB en fast y 11,9 GB en stock (medidas en M5 Max). No se infiere VRAM a partir del recuento de parámetros.
- GPU recomendadas: Apple Silicon (M-series); las mediciones del autor son en un MacBook Pro M5 Max. No hay soporte documentado para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (al menos ~12 GB para modo stock).
- Opciones de despliegue: mlx-ternary-pack (CLI `generate`, `chat`, `server` compatible con OpenAI), mlx-lm 0.32.2 o superior con `--trust-remote-code` usando el runtime incluido `mlx_ternary_pack_model.py`, o MLX nativo en modo stock. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 51 tok/s (small), 62 tok/s (fast) y 56 tok/s (stock) en M5 Max según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Tamaño de descarga |
|---|---|---|---|---|---|
| netprojects/Ternary-Bonsai-27B-mlx-1.75bit | 27B (sin verificar) | 1,75 bits ternario empacado | no disponible | Apache 2.0 | 6,83 GB |
| prism-ml/Ternary-Bonsai-27B-mlx-2bit | 27B (sin verificar) | 2 bits MLX | no disponible | Apache 2.0 (según este repo) | 8,49 GB |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no hay soporte documentado para CUDA ni otros backends.
- Los modos small y fast suman en distinto orden que las capas 2-bit de MLX, por lo que en respuestas largas pueden elegir una palabra distinta cuando dos están prácticamente empatadas; el modo stock reproduce exactamente la salida del build de 2 bits.
- El recuento de parámetros (27B) procede del nombre y no está verificado.
- No se dispone de datos sobre sesgos, idiomas soportados ni longitud de contexto.
- El uso de `--trust-remote-code` implica ejecutar código del repositorio; conviene verificar la integridad con `mlx-ternary-pack verify`.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los archivos de licencia y aviso originales de PrismML incluidos en el repo.
- Riesgo de alucinación: no se ha evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-27B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-27B-mlx-2bit
- Runtime mlx-ternary-pack: https://github.com/internet-projects/mlx-ternary-pack
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.25680871
- NetProjects: https://netprojects.com
