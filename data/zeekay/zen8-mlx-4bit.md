# zeekay/zen8-mlx-4bit

## Resumen

Zen 8 Genesis MLX 4-bit (edición de investigación de Zach Kelling, `zeekay`) es un checkpoint cuantizado en formato MLX affine de 4 bits derivado del modelo canónico `zenlm/zen8-mlx-4bit`, desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation. Se distribuye como un finetune de un modelo multimodal híbrido MoE de tipo Qwen4-MoE, pensado para ejecución en Apple Silicon (librería `mlx`) con un peso en disco de 29,43 GiB repartido en siete shards `.safetensors` más un artefacto compañero de bucle de recurrencia.

El modelo resuelve un problema de despliegue: ofrecer un MoE multimodal grande (256 expertos enrutados, 8 activos por token, hasta 1.048.576 posiciones declaradas en `config.json`) en un formato 4-bit consumible en hardware de consumo, con la posibilidad de servir pesos adicionales fuera de la GPU mediante `hanzo-engine` y bancos `.plebank` mapeados en NVMe.

Es relevante ahora por su propuesta de "Public Live Research": un esquema opcional de evolución federada en `zoo.network` con deltas firmados con ML-DSA-65 (NIST FIPS 204) y agregación tolerante a bizantinos, junto con tres pistas de evaluación separadas (`weight_only`, `system_track`, `adaptive_zen8`) para evitar comparaciones engañosas entre pesos estáticos y sistemas aumentados con herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrido (familia Qwen4-MoE), 256 expertos enrutados y 8 activos por token; `ple_layer_ids = [2]` |
| Parametros totales | No disponible (el recuento de parámetros de la tarjeta no está verificado) |
| Parametros activos | No disponible (etiquetas indican 8 expertos activos por token, sin cifra de parámetros activos) |
| Longitud de contexto | 1.048.576 posiciones máximas declaradas en `config.json` |
| Tipos de cuantizacion | MLX affine 4-bit con `group_size=64` |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (7 shards indexados) + artefacto de bucle de recurrencia en `extras/` |

## Arquitectura y entrenamiento

El checkpoint se construye sobre una arquitectura MoE multimodal híbrida declarada en la línea de `zenlm/zen7-35b-a3b` (Zen 7 hacia Zen 8 Genesis): 256 expertos enrutados con 8 activos por token, una capa PLE identificada (`ple_layer_ids = [2]`) y un máximo de 1.048.576 posiciones. El pipeline declarado es `image-text-to-text`, de modo que el modelo acepta entradas de imagen y texto en conversación. La cuantización aplicada es MLX affine 4-bit con `group_size=64`, sobre un checkpoint canónico de entrenamiento en 16-bit BF16 (`zenlm/zen8`), descrito como formato principal 7 shards `.safetensors` con un artefacto compañero de bucle de recurrencia (`extras/loop_manifest.json`, `extras/zen7_loop_weights.safetensors`).

En cuanto al entrenamiento, la información disponible menciona las etiquetas `rlvr` (refuerzo con recompensas verificables) y `federated-evolution`, pero no detalla el número de tokens, la composición del dataset ni si hubo DPO/RLHF. Sí describe un mecanismo de aprendizaje continuo opcional en tres pistas: `weight_only` (checkpoint estático sin memoria externa ni herramientas), `system_track` (pesos más herramientas verificadas/MCP y recuperación) y `adaptive_zen8` (memoria externa `HMEM`, `PLE` y `TTT` activados, con `.plebank` cifrado/firmado mapeado desde NVMe). La evolución federada (`hanzo-evo federate --network zoo.network --model zenlm/zen8 --opt-in`) declara que no salen datos crudos del nodo, que las actualizaciones se firman con ML-DSA-65 y que se validan con cribas de normas, similitud coseno y medias recortadas.

## Capacidades

- Generación de texto conversacional multi-turno con ventana declarada de 1.048.576 posiciones.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento y generación de código: la tarjeta no publica resultados, pero el etiquetado `rlvr` apunta a entrenamiento con recompensas verificables.
- Soporte multilingüe: inglés, chino y cobertura multilingüe declarada.
- Integración con herramientas verificadas y MCP en la pista `system_track` (no en el checkpoint estático `weight_only`).
- Memoria externa adaptativa (PLE/HMEM) y bucle de recurrencia mediante el artefacto `extras/zen7_loop_weights.safetensors` cuando se usa el runtime `adaptive_zen8`.
- Ejecución en Apple Silicon mediante MLX y en servidor mediante `hanzo-engine`.
- Participación opcional en evolución federada con verificación criptográfica de deltas.

## Casos de uso

- Asistente multimodal en Mac con Apple Silicon: ejecución local del checkpoint 4-bit con `mlx_lm.generate` o `hanzo-engine serve`, sin necesidad de GPU dedicada, para tareas de imagen y texto sobre documentos.
- Servidor de chat con contexto muy largo: aprovechar la ventana declarada de 1.048.576 posiciones para ingerir corpus extensos y mantener conversaciones coherentes; conviene validar la longitud efectiva antes de producción.
- Investigación reproducible de cuantización: comparar el 4-bit MLX con el BF16 canónico `zenlm/zen8` fijando la revisión (`--revision`) y verificando los ficheros con `SHA256SUMS`.
- Evaluación de sistemas con herramientas: usar la pista `system_track` para medir el impacto de la recuperación y de las herramientas MCP sobre los pesos estáticos.
- Investigación sobre aprendizaje continuo: activar `adaptive_zen8` con `.plebank` en NVMe para analizar cómo afecta la memoria externa al rendimiento y al consumo de VRAM (la tarjeta declara 0,0 GiB de VRAM extra para los bancos).
- Experimentos de evolución federada: operadores que acepten explícitamente el opt-in pueden contribuir deltas firmados y recibir actualizaciones verificadas sin exportar datos privados.
- Evaluación comparada de rendimiento MoE: servir el 4-bit con `hanzo-engine` en entornos de consumo (la tarjeta cita objetivos de `< 4 GB` y `< 8 GB` de VRAM) para medir latencia y throughput con offloading a NVMe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta enlaza a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench), `zenlm.io/witness` y `proofs.hanzo.ai`, pero no incluye cifras reproducibles en el propio repositorio. Tampoco hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma precisa. El peso en disco del checkpoint es de 29,43 GiB (siete shards `.safetensors` más el compañero de recurrencia, en 4-bit MLX), lo que suele requerir al menos esa memoria unificada con margen para la caché KV dado el contexto declarado de hasta 1.048.576 posiciones.
- La tarjeta menciona objetivos de servicio en `< 4 GB` y `< 8 GB` de VRAM mediante `hanzo-engine` con pesos MoE cuantizados, `.plebank` mapeado en NVMe y offloading a RAM del host (0,0 GiB adicionales de VRAM para los bancos de memoria adaptativos).
- GPU recomendadas: Apple Silicon para MLX; para el runtime `hanzo-engine` la tarjeta no detalla GPU compatibles. No se ofrecen recomendaciones concretas de A100, H100 o RTX 4090.
- ¿Cabe en GPU de consumo? La tarjeta apunta a configuraciones de menos de 8 GB de VRAM con offloading, pero no confirma el modelo exacto de GPU.
- Opciones de despliegue: `mlx_lm` (macOS/Apple Silicon) y `hanzo-engine serve -m zeekay/zen8-mlx-4bit --port 36900`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura / tamano | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `zeekay/zen8-mlx-4bit` | MoE multimodal híbrido, 256 expertos (8 activos), parámetros no publicados | 1.048.576 posiciones declaradas | MLX affine 4-bit, `group_size=64` | Apache-2.0 | Fork de investigación de `zenlm/zen8-mlx-4bit` |
| `zenlm/zen8-mlx-4bit` | Igual (modelo base) | 1.048.576 posiciones declaradas | MLX 4-bit | Apache-2.0 | Checkpoint canónico del que deriva este finetune |
| `zenlm/zen8` | Igual, 16-bit BF16 | No disponible en la información | BF16 (safetensors) | Apache-2.0 (según atribución) | Checkpoint de entrenamiento de referencia |
| `zenlm/zen7-35b-a3b` | MoE de la línea anterior (denominación 35B-A3B) | No disponible | No disponible | No disponible | Linaje declarado de Zen 8 |

No se han incluido otros modelos de la misma categoría porque la información disponible no aporta datos comparables verificables.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo en la tarjeta; el entrenamiento con datos multilingües (en/zh) puede presentar desequilibrios entre idiomas.
- Riesgo de alucinación: no se aportan tasas de evaluación; el etiquetado `rlvr` no garantiza ausencia de alucinaciones en producción.
- Contexto: la ventana máxima declarada (1.048.576 posiciones) debe validarse empíricamente; el coste de memoria KV a esa longitud puede superar con creces el peso de los parámetros, especialmente con 8 expertos activos por token.
- Cuantización: el formato MLX affine 4-bit con `group_size=64` degrada habitualmente el rendimiento frente al BF16, y no se aportan cifras de la pérdida.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar `NOTICE` para atribuciones de terceros.
- Integración con herramientas: las capacidades de herramientas/MCP solo están documentadas para la pista `system_track`, no para el checkpoint estático.
- Recuento de parámetros: la tarjeta advierte de que el recuento de parámetros no está verificado y pide no inferir tamaño de pesos ni VRAM a partir de él.
- Formatos de inferencia: el checkpoint es específico de MLX (Apple Silicon); para GPU CUDA habría que usar conversiones o el runtime `hanzo-engine`, sin datos confirmados de rendimiento.
- Repositorio de baja actividad: 0 descargas y 0 likes en el momento de la captura, y creación y actualización el mismo día; la validación a largo plazo del fork es baja.
- Evolución federada: el opt-in envía deltas entrenados sobre el checkpoint; aunque se afirma que no sale datos crudos, requiere revisión propia de las garantías antes de adoptarlo en entornos sensibles.
- Advertencia general: no se han publicado benchmarks en el repositorio; cualquier afirmación de calidad debe validarse con evaluaciones propias contra `zenlm/zen8` en BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zeekay/zen8-mlx-4bit
- Modelo base canónico: https://huggingface.co/zenlm/zen8-mlx-4bit
- Checkpoint BF16 de entrenamiento: https://huggingface.co/zenlm/zen8
- Linaje declarado: https://huggingface.co/zenlm/zen7-35b-a3b
- Fichero de verificación: https://huggingface.co/zenlm/zen8-mlx-4bit/raw/main/SHA256SUMS
- Historial de commits: https://huggingface.co/zenlm/zen8-mlx-4bit/commits/main
- Licencia: https://huggingface.co/zenlm/zen8-mlx-4bit/raw/main/LICENSE
- Aviso legal: https://huggingface.co/zenlm/zen8-mlx-4bit/raw/main/NOTICE
- Benchmarks: https://zenlm.io/benchmarks
- Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red de evolución federada: https://zoo.network
- Hanzo Network: https://hanzo.network
- Blog del autor: https://blog.zeekay.io
- Sitio del autor: https://zeekay.io
