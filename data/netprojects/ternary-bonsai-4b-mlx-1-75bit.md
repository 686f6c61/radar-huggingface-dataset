# netprojects/Ternary-Bonsai-4B-mlx-1.75bit

## Resumen

Ternary-Bonsai-4B-mlx-1.75bit es un reempaquetado sin pérdida (lossless) del modelo prism-ml/Ternary-Bonsai-4B-mlx-2bit de PrismML, publicado por netprojects. Se trata de un modelo ternario (cada peso empaquetado vale -1, 0 o +1 multiplicado por una escala por grupo) derivado de Qwen3, orientado a generación de texto conversacional y ejecutado sobre Apple silicon mediante la librería MLX.

La aportación principal de este repositorio no es un nuevo entrenamiento, sino un cambio de formato: pasa de códigos de 2 bits por peso a un empaquetado de 5 pesos por byte (1,75 bits por peso incluyendo la escala fp16 de grupo), lo que reduce el tamaño de los ficheros de pesos un 22% (0,88 GB frente a 1,13 GB). Los pesos empaquetados son idénticos bit a bit a los originales, por lo que todas las métricas de calidad del modelo base se mantienen.

Es relevante porque demuestra que es posible reducir el espacio en disco y en memoria de modelos ternarios sin re-cuantizar ni degradar la salida, algo útil para despliegues en portátiles y equipos con memoria unificada de Apple (M-series), donde el almacenamiento y el ancho de banda de memoria son el cuello de botella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3), pesos ternarios (-1, 0, +1 con escala por grupo) |
| Parametros totales | 848.499.916 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria empaquetada a 1,75 bits por peso (5 pesos por byte + escala fp16 de grupo); modo alternativo de 2 bits estándar de MLX al cargar |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (empaquetado MLX, librería mlx) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de la familia Qwen3 con pesos ternarios: cada peso empaquetado toma uno de tres valores (-1, 0, +1) multiplicado por una escala fp16 por grupo. PrismML distribuye esos pesos como códigos de 2 bits en su build de MLX; este repositorio los reempaqueta a 5 pesos por byte, logrando 1,75 bits por peso efectivos. El repositorio incluye 253 capas empaquetadas, entre ellas el embedding de tokens; las capas no empaquetadas (por ejemplo, las normas) se conservan tal cual.

No se ha realizado ninguna re-cuantización: los pesos empaquetados coinciden bit a bit con los originales (0 diferencias verificadas) y los primeros 32 tokens en decodificación greedy coincidieron con el modelo original en ambos modos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable es el formato de empaquetado `mlx-ternary-pack`, que ofrece dos modos de ejecución: `small` (pesos empaquetados en memoria, menor uso de memoria) y `fast` (desempaquetado a 2 bits estándar de MLX al cargar, con la velocidad y memoria del formato original).

## Capacidades

- Generación de texto conversacional en modo chat y completado.
- Razonamiento y generación de código heredados del modelo base Qwen3 (no se detallan métricas específicas en la información disponible).
- Ejecución local en Apple silicon mediante MLX, con servidor compatible con la API de OpenAI incluido en `mlx-ternary-pack`.
- Dos modos de inferencia seleccionables (`small` y `fast`) sobre los mismos ficheros.
- Compatibilidad con `mlx-lm` 0.32.2 o superior permitiendo código del checkpoint (`--trust-remote-code`).
- Verificación de integridad mediante `trit-manifest.json` con SHA-256 por fichero y por tensor.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en portátiles Apple silicon: el modelo ocupa 0,88 GB en disco y puede cargarse en memoria unificada de equipos M-series, permitiendo ejecutar un modelo de ~848M parámetros sin GPU dedicada.
- Servidor local compatible con OpenAI: `mlx-ternary-pack server` expone un endpoint OpenAI-compatible para integrar el modelo en aplicaciones existentes que ya consumen esa API.
- Prototipado de aplicaciones conversacionales: el modo chat permite iterar sobre prompts y flujos multi-turno en local con latencias de ~262-288 tok/s en un M5 Max según la model card.
- Despliegue con restricciones de almacenamiento: el ahorro del 22% en ficheros de pesos (0,88 GB frente a 1,13 GB) es útil en entornos con cuotas de disco ajustadas o distribución de modelos a muchos nodos.
- Evaluación de técnicas de cuantización ternaria: investigadores pueden comparar el comportamiento de pesos ternarios empaquetados a 1,75 bits frente a 2 bits sin diferencias de calidad, gracias a la verificación bit a bit incluida.
- Integración en pipelines de `mlx-lm`: al incluir el runtime `mlx_ternary_pack_model.py`, el modelo se carga con `mlx_lm.generate` estándar, facilitando su uso en scripts existentes.
- Verificación de integridad en producción: el manifiesto SHA-256 permite auditar que los pesos descargados no han sido alterados antes de servir el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de rendimiento de inferencia: 262 tok/s en modo `small` y 288 tok/s en modo `fast` en una prueba corta sobre un M5 Max, y la coincidencia de los primeros 32 tokens greedy con el modelo original.

## Requisitos de hardware

- VRAM/memoria estimada: los ficheros de pesos ocupan 0,88 GB; el repositorio completo pesa 1,8 GB. El modo `small` minimiza el uso de memoria al mantener los pesos empaquetados; el modo `fast` usa la memoria del formato 2-bit estándar de MLX.
- GPU recomendadas: Apple silicon (M-series) con memoria unificada; la model card cita un M5 Max como referencia de rendimiento. No se indica soporte para GPU NVIDIA.
- Cabe en consumer GPU: no aplica en el sentido habitual; está diseñado para Apple silicon, no para CUDA.
- Opciones de despliegue: `mlx-ternary-pack` (comandos `generate`, `chat`, `server` con API OpenAI-compatible) o `mlx-lm` 0.32.2+ con `--trust-remote-code`.
- Latencia y throughput: 262 tok/s (modo `small`) y 288 tok/s (modo `fast`) en decodificación, medidos en una prueba corta sobre M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Ternary-Bonsai-4B-mlx-1.75bit | 848.499.916 | No disponible | Ternaria 1,75 bits | Apache-2.0 | Hugging Face, MLX |
| prism-ml/Ternary-Bonsai-4B-mlx-2bit | No disponible | No disponible | Ternaria 2 bits | Apache-2.0 (heredada) | Hugging Face, MLX |
| Modelos Qwen3 estándar (base arquitectónica) | No disponible | No disponible | fp16/bf16 y cuantizaciones estándar | No disponible | Hugging Face |

La diferencia clave frente al modelo base de PrismML es el tamaño en disco (0,88 GB frente a 1,13 GB) con pesos idénticos bit a bit. Frente a los modelos Qwen3 sin cuantizar, la ventaja es el menor footprint a costa de la precisión propia de la cuantización ternaria.

## Limitaciones y advertencias

- Es un reempaquetado, no un modelo nuevo: hereda todas las limitaciones y sesgos del modelo base prism-ml/Ternary-Bonsai-4B-mlx-2bit y de Qwen3.
- La cuantización ternaria implica pérdida de precisión respecto al modelo original en fp16/bf16; no se han publicado evaluaciones de calidad en esta ficha.
- Requiere Apple silicon y MLX; no es ejecutable en GPU NVIDIA ni en CPU convencional con las herramientas indicadas.
- El uso con `mlx-lm` exige `--trust-remote-code`, lo que implica ejecutar código del repositorio.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni sesgos específicos.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los ficheros de licencia y aviso originales incluidos en el repositorio.
- El modelo tiene ~848M parámetros, por lo que su capacidad de razonamiento y conocimiento es limitada en comparación con modelos de mayor tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-4B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-4B-mlx-2bit
- Repositorio mlx-ternary-pack: https://github.com/internet-projects/mlx-ternary-pack
- NetProjects: https://netprojects.com
