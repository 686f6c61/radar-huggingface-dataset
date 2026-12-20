# netprojects/Ternary-Bonsai-1.7B-mlx-1.75bit

## Resumen

Ternary-Bonsai-1.7B-mlx-1.75bit es un reempaquetado sin pérdida (lossless) del modelo ternario prism-ml/Ternary-Bonsai-1.7B-mlx-2bit de PrismML, publicado por netprojects para Apple silicon mediante la herramienta mlx-ternary-pack. No es un modelo nuevo ni un reentrenamiento: los pesos empaquetados son exactamente los originales, pero se almacenan con 5 pesos por byte (1,75 bits por peso incluyendo la escala de grupo en fp16) en lugar de los códigos de 2 bits del build original de MLX.

El resultado es una descarga un 22 % menor (0,38 GB frente a 0,48 GB) manteniendo intactas todas las métricas de calidad del modelo base. El modelo subyacente es de arquitectura Qwen3 con pesos ternarios (-1, 0, +1 multiplicados por una escala por grupo), pensado para inferencia local en chips de Apple (serie M). Su relevancia radica en que reduce el coste de almacenamiento y memoria de un modelo ternario de 1,7B sin sacrificar fidelidad, con verificación bit a bit frente al original y un manifiesto SHA-256 por tensor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 con pesos ternarios empaquetados (5 pesos por byte) |
| Parametros totales | 362.916.208 (metadatos del Hub); el nombre comercial indica 1.7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria: 1,75 bits por peso (5 pesos/byte + escala fp16 por grupo); modo alternativo que desempaqueta a 2 bits estándar de MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), con manifiesto trit-manifest.json y SHA-256 por archivo y tensor |

## Arquitectura y entrenamiento

El modelo base es de arquitectura Qwen3 con cuantización ternaria: cada peso empaquetado toma el valor -1, 0 o +1 y se multiplica por una escala por grupo en fp16. El build original de PrismML para MLX almacena esos pesos como códigos de 2 bits; este repack los reorganiza a 5 pesos por byte, logrando 1,75 bits por peso efectivos. Las capas empaquetadas son 197, incluyendo el embedding de tokens; el resto de componentes (normas, etc.) se conservan sin cambios.

No se ha reentrenado ni recuantizado nada: los pesos empaquetados son idénticos a los originales y el autor verificó 0 diferencias bit a bit en todas las capas empaquetadas, además de coincidencia en los primeros 32 tokens greedy en ambos modos. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación (pipeline text-generation, tag conversational).
- Ejecución en dos modos sobre los mismos archivos: modo small (pesos empaquetados en memoria, menor uso de memoria) y modo fast (desempaquetado a 2 bits estándar de MLX al cargar, con velocidad y memoria del build original).
- Servidor compatible con la API de OpenAI mediante `mlx-ternary-pack server`.
- Carga con mlx-lm 0.32.2 o superior permitiendo código remoto (trust-remote-code), ya que el repo incluye el runtime como mlx_ternary_pack_model.py.
- Verificación de integridad del modelo mediante `mlx-ternary-pack verify` y trit-manifest.json.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple silicon: el modelo cabe en memoria unificada de equipos de gama media y se ejecuta con mlx-lm o mlx-ternary-pack, lo que permite prototipar chatbots locales sin GPU dedicada.
- Despliegue de servidor compatible con OpenAI: con `mlx-ternary-pack server --port 8080` se puede exponer el modelo como endpoint HTTP para integrarlo en aplicaciones existentes que ya hablan el protocolo de OpenAI.
- Evaluación de cuantización ternaria en investigación: al ser un repack lossless con verificación bit a bit, sirve para estudiar el impacto real de esquemas de empaquetado sub-2-bit sin confundirlo con pérdida de calidad.
- Pruebas de rendimiento y benchmarking en MLX: los dos modos (small y fast) permiten comparar en el mismo modelo el compromiso entre memoria y velocidad (397 tok/s frente a 478 tok/s en una prueba corta en un M5 Max).
- Prototipado de pipelines de generación de texto en entornos con restricciones de almacenamiento: la descarga de 0,38 GB facilita distribuir el modelo en CI o en dispositivos con poco espacio.
- Validación de integridad en producción: el manifiesto SHA-256 por tensor permite auditar que los pesos desplegados coinciden con los publicados antes de servir tráfico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que todas las métricas de calidad del modelo original aplican sin cambios, y aporta dos datos de velocidad en una prueba corta sobre un M5 Max: 397 tok/s en modo small y 478 tok/s en modo fast.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 0,38 GB en disco; en modo small los pesos permanecen empaquetados en memoria (menor huella), en modo fast se desempaquetan a 2 bits estándar de MLX (huella del build original, ~0,48 GB de pesos).
- GPU recomendadas: chips de Apple silicon (serie M); el autor reporta pruebas en un M5 Max. No se mencionan GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple silicon con memoria unificada; no aplica a GPU de consumo NVIDIA por el formato MLX.
- Opciones de despliegue: mlx-ternary-pack (generate, chat, server con API compatible OpenAI), mlx-lm 0.32.2+ con trust-remote-code, y variable de entorno MLX_TERNARY_MODE=fast para el modo rápido.
- Latencia y throughput: 397 tok/s (modo small) y 478 tok/s (modo fast) en una prueba corta de decodificación en un M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-1.7B-mlx-1.75bit (este) | 362,9 M según Hub (nombre 1.7B) | Ternaria 1,75 bits | no disponible | Apache 2.0 | Hugging Face, MLX |
| prism-ml/Ternary-Bonsai-1.7B-mlx-2bit | mismo modelo base | Ternaria 2 bits | no disponible | Apache 2.0 | Hugging Face, MLX |
| Otros modelos ternarios de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa documentada es frente al build 2-bit original de PrismML: este repack reduce el tamaño de 0,48 GB a 0,38 GB (22 % menos) con pesos idénticos y mismas métricas de calidad.

## Limitaciones y advertencias

- Exclusivo para Apple silicon y la librería MLX: no es directamente utilizable con vLLM, llama.cpp, Ollama ni TGI.
- Requiere instalar mlx-ternary-pack o usar mlx-lm 0.32.2+ con trust-remote-code, lo que implica ejecutar código del repositorio.
- Al ser un repack y no un modelo nuevo, hereda todas las limitaciones del modelo base; no se dispone de información sobre sesgos, alucinación ni idiomas soportados.
- La longitud de contexto no está documentada en la información disponible.
- El nombre indica 1.7B pero los metadatos del Hub reportan 362.916.208 parámetros de pesos completos; conviene verificar la cifra real antes de planificar recursos.
- El modo small mantiene los pesos empaquetados y es más lento que el modo fast (397 frente a 478 tok/s en la prueba del autor); el modo fast consume más memoria.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar los archivos de licencia y aviso originales del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-1.7B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-1.7B-mlx-2bit
- Herramienta de empaquetado: https://github.com/internet-projects/mlx-ternary-pack
- NetProjects: https://netprojects.com
