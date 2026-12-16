# scratchery/Qwen3.5-122B-A10B-OptiQ-2bit-mtp

## Resumen

`scratchery/Qwen3.5-122B-A10B-OptiQ-2bit-mtp` es una cuantización de 2 bits en formato MLX del modelo Qwen3.5-122B-A10B (arquitectura MoE, 122.000 millones de parámetros totales y 10.000 millones activos), publicada por el usuario scratchery. El repositorio toma como base la conversión OptiQ-2bit de mlx-community y le reinserta la cabeza de predicción multi-token (MTP) del checkpoint oficial de Qwen, que la conversión OptiQ elimina. Esta cabeza es necesaria para la decodificación especulativa, de modo que el modelo resultante puede acelerar la inferencia en Apple Silicon sin cambiar ningún otro peso.

La relevancia del modelo radica en que permite ejecutar un MoE de 122B en 2 bits con decodificación especulativa en Macs con al menos 64 GiB de memoria unificada. Según las mediciones del autor en un M5 Max, el borrador con la cabeza MTP eleva el rendimiento de 97,3 a 143,9 tokens por segundo (+48%), con una tasa de aceptación del 86,2% y 2,72 tokens redactados por paso de verificación. El modelo es multimodal (image-text-to-text) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 MoE (transformer con mezcla de expertos) con cabeza MTP; 256 expertos enrutados |
| Parametros totales | 122B (según el nombre del modelo base) |
| Parametros activos | 10B (según el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (cuerpo principal, OptiQ mixed-precision); cabeza MTP en 4 bits afín con grupo de 64; pesos de RMSNorm en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 9 shards de pesos + `model-mtp.safetensors` (1,32 GiB) + sidecar de visión |
| Tamano en disco | 44,1 GiB (42,8 GiB sin la cabeza MTP) |
| Libreria | mlx (mlx-lm) |
| Pipeline | image-text-to-text (visión) |
| Repo size (HF) | 91,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-122B-A10B es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados y 10B de parámetros activos por token. Esta cuantización conserva la arquitectura completa en 2 bits mediante el toolkit mlx-optiq (cuantización afín de MLX), mientras que la cabeza MTP reinsertada se cuantiza en 4 bits afín con grupo de 64 en todas las capas lineales, incluido el router y la puerta del experto compartido; los 256 expertos enrutados se apilan como `switch_mlp`. Las ganancias de RMSNorm se almacenan en bf16 en la forma de ganancia completa de MLX.

La cabeza MTP tiene 46 tensores denominados `language_model.mtp.*`, no dispone de embeddings ni de `lm_head` propios (usa los del modelo) y se construyó a partir del checkpoint oficial en bf16 mediante `tools/mtp_drafter.py`, que descarga solo los rangos de bytes de los 785 tensores `mtp.*` (4,7 GB), apila las proyecciones por experto, suma 1 a las ganancias de norma y cuantiza con `mx.quantize` (mlx 0.32.2). Después, `tools/add_mtp.py` injerta el resultado en los ficheros OptiQ. El resto de ficheros es idéntico byte a byte al repositorio OptiQ original (verificado con sha256). Se valida que la receta reproduce bit a bit la cabeza de un modelo distinto (Qwen3.6-35B-A3B) y que el orden de expertos es correcto comparando contra el checkpoint bf16 y contra otra cuantización independiente.

## Capacidades

- Generación de texto y razonamiento en un MoE de 122B con 10B activos.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, sidecar de visión incluido).
- Decodificación especulativa mediante cabeza MTP integrada: redacta 2,72 tokens por paso de verificación con 86,2% de aceptación en el modelo de 2 bits.
- Compatible con mlx-lm: la cabeza se carga con `strict=True` y una pasada forward es finita.
- Soporte de inferencia en Apple Silicon (Metal) mediante mlx-lm y la herramienta scratchy (`scr serve`).
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Inferencia local de un MoE de 122B en Macs con ≥ 64 GiB: gracias a la cuantización de 2 bits (44,1 GiB en disco) y a la decodificación especulativa con la cabeza MTP, el modelo cabe en memoria unificada de un Mac de gama alta y se ejecuta a 143,9 tok/s en un M5 Max.
- Servidor local de chat con visión: el pipeline image-text-to-text y el sidecar de visión permiten servir conversaciones con imágenes mediante `scr serve`, con carga directa desde el checkpoint sin configuración adicional de drafter.
- Aceleración de inferencia en pipelines existentes de mlx-lm: al reinsertar la cabeza MTP, cualquier flujo que use mlx-lm puede activar decodificación especulativa sobre este checkpoint sin cambiar el modelo base.
- Evaluación de cuantizaciones extremas (2 bits): útil para investigadores que estudian el impacto de la cuantización de 2 bits en la calidad de borrador de una cabeza MTP entrenada sobre estados ocultos de precisión completa.
- Generación de código y texto con memoria limitada: el modelo mantiene la arquitectura completa de Qwen3.5-122B en 2 bits, adecuado para tareas de generación larga donde el throughput importa y la memoria es la restricción principal.
- Reproducción y auditoría de recetas de cuantización: el repositorio incluye scripts (`tools/mtp_drafter.py`, `tools/add_mtp.py`, `tools/xcheck_source.py`, `tools/run-acceptance.sh`) para validar la construcción de la cabeza y medir la aceptación de borradores.

## Benchmarks y rendimiento

Rendimiento medido por el autor en un M5 Max con scratchy (`scr chat --bench`, mediana de tres rondas alternadas con decodificación simple):

| Modo | tok/s | TTFT | ITL p50 |
|---|---|---|---|
| Decodificación simple | 97,3 | 91,2 ms | 10,29 ms |
| Borrador con cabeza MTP (2 borradores por paso) | 143,9 (+48%) | 94,8 ms | 18,67 ms |

Tasa de aceptación: 86,2% (162 de 188 borradores), 2,72 tokens redactados por paso de verificación (`scr serve`, una petición greedy, 256 tokens).

Comparación de referencia del autor con `mlx-community/Qwen3.6-35B-A3B-4bit` y su drafter MTP-4bit, en los mismos prompts con k = 3 y vocabulario completo: 2,87 (código), 2,66 (historia) y 3,54 (repetición) tokens por paso de verificación.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 44,1 GiB en disco; se recomienda un Mac con ≥ 64 GiB de memoria unificada para cargar el modelo y ejecutar la decodificación especulativa (el oráculo de aceptación offline requiere ≥ 64 GiB).
- GPU recomendadas: Apple Silicon de gama alta (M5 Max medido por el autor); no está pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada suficiente (≥ 64 GiB); no en GPUs de consumo con VRAM estándar (24 GiB o menos).
- Opciones de despliegue: mlx-lm, scratchy (`scr serve`, con features `metal,serve,model/qwen3.5-122b-a10b,spec/mtp,quant/mlx-affine-b4-g64-qembed`), y el script de aceptación offline `tools/run-acceptance.sh`.
- Latencia y throughput: 143,9 tok/s con borrador MTP y 97,3 tok/s sin él en M5 Max; TTFT de ~91-95 ms; ITL p50 de 10,29 ms (simple) y 18,67 ms (con borrador).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scratchery/Qwen3.5-122B-A10B-OptiQ-2bit-mtp | 122B totales / 10B activos | no disponible | 143,9 tok/s con MTP en M5 Max | Apache 2.0 | MLX, HF |
| mlx-community/Qwen3.5-122B-A10B-OptiQ-2bit | 122B / 10B activos | no disponible | 97,3 tok/s sin MTP (mismo hardware) | Apache 2.0 | MLX, HF |
| mlx-community/Qwen3.5-122B-A10B-oQ4-mtp | 122B / 10B activos | no disponible | no disponible | Apache 2.0 | MLX, HF (4 bits, con cabeza MTP) |
| scaryrawr/Qwen3.5-122B-A10B-oQ2.5e-mtp | 122B / 10B activos | no disponible | no disponible | no disponible | MLX, HF (2,5 bits, con cabeza MTP) |

La diferencia clave frente a la versión OptiQ-2bit original es la presencia de la cabeza MTP, que habilita la decodificación especulativa y multiplica el throughput por 1,48 en el hardware medido. Frente a las versiones de 4 bits, esta ocupa menos memoria (44,1 GiB frente a una cuantización de 4 bits) a costa de mayor pérdida de precisión.

## Limitaciones y advertencias

- La cuantización de 2 bits introduce ruido apreciable: la validación del autor mide diferencias relativas de 0,091-0,098 frente al checkpoint bf16 en expertos de la cabeza, y la salida greedy con borrador puede diferir de la decodificación simple en un token casi empatado.
- La cabeza MTP se entrenó sobre estados ocultos del modelo en precisión completa; el modelo de 2 bits desplaza esos estados, aunque la tasa de aceptación medida sigue siendo del 86,2%.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales de un LLM de 122B cuantizado a 2 bits.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el enlace al LICENSE del modelo base.
- Solo funciona en Apple Silicon con MLX; no es portable a otros backends sin reconversión.
- Requiere ≥ 64 GiB de memoria unificada para el oráculo de aceptación; el modelo en disco ocupa 44,1 GiB.
- El repositorio tiene 31 descargas y 0 likes en el momento de la consulta; es una publicación de terceros, no oficial de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/scratchery/Qwen3.5-122B-A10B-OptiQ-2bit-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B/blob/main/LICENSE
- Repositorio OptiQ original: https://huggingface.co/mlx-community/Qwen3.5-122B-A10B-OptiQ-2bit
- Versión oQ4 con MTP: https://huggingface.co/mlx-community/Qwen3.5-122B-A10B-oQ4-mtp
- Cuantización independiente de 2,5 bits con MTP: https://huggingface.co/scaryrawr/Qwen3.5-122B-A10B-oQ2.5e-mtp
- Herramienta scratchy: https://github.com/AI-native-Systems-Research/scratchy
- PR de scratchy con soporte MTP: https://github.com/AI-native-Systems-Research/scratchy/pull/419
- mlx-optiq: https://mlx-optiq.com
- Modelo de referencia para validación de receta: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-MTP-4bit
- Modelo de comparación de aceptación: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit
