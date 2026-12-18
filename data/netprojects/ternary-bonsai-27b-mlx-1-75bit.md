# netprojects/Ternary-Bonsai-27B-mlx-1.75bit

## Resumen

Ternary-Bonsai-27B-mlx-1.75bit es un reempaquetado sin pérdida (lossless) del modelo prism-ml/Ternary-Bonsai-27B-mlx-2bit de PrismML, publicado por netprojects (Paris Michalas) para Apple silicon. El modelo original es un transformer ternario de 27B parámetros cuyos pesos empaquetados toman valores -1, 0 o +1 multiplicados por una escala por grupo; PrismML los almacena como códigos de 2 bits y este repack los comprime a 5 pesos por byte (1,75 bits por peso incluyendo la escala fp16 por grupo), reduciendo la descarga un 20 % (6,83 GB frente a 8,49 GB).

La relevancia de esta ficha radica en que demuestra una técnica de compresión de pesos ternarios aplicable a modelos grandes en hardware de consumo: el repack no recuantiza nada, los pesos empaquetados son exactamente los originales y las métricas de calidad del modelo base se mantienen. El pipeline declarado es image-text-to-text, por lo que conserva la torre de visión del modelo original, y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario (familia qwen3_5), pesos empaquetados en valores -1/0/+1 con escala por grupo |
| Parametros totales | 27B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria empaquetada a 1,75 bits por peso (5 pesos por byte + escala fp16 por grupo); capas empaquetadas: 498 (incluida la de embedding); torre de visión y normas sin modificar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); runtime `mlx_ternary_pack_model.py` incluido en el repo; manifiesto `trit-manifest.json` con SHA-256 por fichero y tensor |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de la familia qwen3_5 con pesos ternarios: cada peso empaquetado es -1, 0 o +1 multiplicado por una escala por grupo. PrismML distribuye el modelo en formato MLX con códigos de 2 bits; este repack aplica el esquema `mlx-ternary-pack`, que almacena 5 pesos por byte (1,75 bits por peso contando la escala fp16 por grupo), reduciendo las capas empaquetadas un 22 % (498 capas, incluida la de embedding) mientras mantiene intactas la torre de visión y las normas.

No se ha recuantizado nada: el autor verificó bit a bit cada capa empaquetada contra el original (0 diferencias) y comprobó que los primeros 32 tokens greedy coinciden con el modelo original en ambos modos de ejecución. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esos datos pertenecen al modelo base de PrismML y no se detallan en esta ficha.

La innovación técnica destacable es el propio esquema de empaquetado ternario: permite dos modos de ejecución con los mismos ficheros. En modo `small` (por defecto) los pesos permanecen empaquetados en memoria (menor consumo); en modo `fast` se desempaquetan a 2 bits estándar de MLX al cargar (velocidad y memoria del 2-bit original). El repo incluye el runtime como `mlx_ternary_pack_model.py`, de modo que `mlx-lm` 0.32.2 o superior puede cargarlo con `--trust-remote-code`.

## Capacidades

- Generación de texto conversacional en formato chat.
- Entrada de imagen (pipeline image-text-to-text): la torre de visión se conserva sin cambios y se usa mediante el subcomando `vlm-generate` de `mlx-ternary-pack`.
- Razonamiento y generación de código: capacidades heredadas del modelo base qwen3_5, sin métricas publicadas en esta ficha.
- Servidor compatible con la API de OpenAI mediante `mlx-ternary-pack server --port 8080`.
- Ejecución en Apple silicon con dos modos de memoria/velocidad (`small` y `fast`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el repack reduce la descarga a 6,83 GB y, en modo `small`, mantiene los pesos empaquetados en memoria, lo que permite cargar un modelo de 27B en equipos Apple silicon con menos RAM que el 2-bit original.
- Asistente conversacional con imagen en escritorio: mediante `mlx-ternary-pack vlm-generate` se puede describir o analizar una imagen localmente sin enviar datos a la nube, usando la torre de visión conservada.
- Servicio local compatible con OpenAI: `mlx-ternary-pack server` expone un endpoint OpenAI-compatible para integrar el modelo en aplicaciones existentes que ya hablan ese protocolo.
- Evaluación de técnicas de compresión ternaria: el repo sirve como referencia reproducible (manifiesto SHA-256 y verificación bit a bit) para investigadores que quieran medir el impacto del empaquetado a 1,75 bits frente a 2 bits.
- Prototipado de pipelines de visión-lenguaje en local: útil para desarrolladores que necesitan probar prompts multimodales en Apple silicon antes de desplegar en infraestructura mayor.
- Integración con `mlx-lm`: al incluir el runtime en el repo, se puede usar con `mlx_lm.generate --trust-remote-code` en scripts existentes sin instalar el paquete adicional.
- Benchmarking de velocidad en Apple silicon: el autor reporta 55 tok/s en modo `small` y 60 tok/s en modo `fast` en una prueba corta sobre M5 Max, lo que permite comparar modos de ejecución en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que todas las métricas de calidad del modelo original (prism-ml/Ternary-Bonsai-27B-mlx-2bit) aplican sin cambios, y reporta únicamente una comprobación de velocidad: 55 tok/s en modo `small` y 60 tok/s en modo `fast` en una prueba corta sobre M5 Max.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 12,8 GB en disco; los ficheros de pesos suman 6,83 GB (frente a 8,49 GB del 2-bit original). El consumo en memoria depende del modo: `small` mantiene los pesos empaquetados (menor huella); `fast` los desempaqueta a 2 bits estándar de MLX al cargar (huella similar al original).
- GPU recomendadas: hardware Apple silicon (el autor probó en M5 Max); no se especifican otros aceleradores.
- Cabe en GPU de consumo: sí, en Apple silicon con memoria unificada suficiente; no hay datos para GPUs NVIDIA/AMD.
- Opciones de despliegue: `mlx-ternary-pack` (CLI `generate`, `chat`, `server` OpenAI-compatible, `vlm-generate` para visión, `verify` para comprobar integridad) y `mlx-lm` 0.32.2 o superior con `--trust-remote-code` (solo texto).
- Latencia y throughput: 55 tok/s en modo `small` y 60 tok/s en modo `fast` en una prueba corta sobre M5 Max (dato del autor, no un benchmark exhaustivo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Ternary-Bonsai-27B-mlx-1.75bit | 27B (no verificado) | no disponible | Ternaria 1,75 bits (5 pesos/byte) | Apache 2.0 | Hugging Face, formato MLX |
| prism-ml/Ternary-Bonsai-27B-mlx-2bit | 27B (no verificado) | no disponible | Ternaria 2 bits | Apache 2.0 | Hugging Face, formato MLX |
| Modelos qwen3_5 estándar | no disponible | no disponible | fp16/bf16 y cuantizaciones habituales | no disponible | no disponible |

La comparativa principal es con el modelo base del que deriva: el repack reduce el tamaño de descarga un 20 % (6,83 GB frente a 8,49 GB) y las capas empaquetadas un 22 %, sin cambios en los pesos ni en la calidad. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (27B) no está verificado y procede del nombre del modelo; no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- El modelo está orientado a Apple silicon y al formato MLX; no hay soporte documentado para GPUs NVIDIA/AMD ni para llama.cpp, vLLM o TGI.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que se conservan la licencia y los avisos originales del modelo base de PrismML; conviene revisar el repo del modelo base para condiciones adicionales.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto; estos datos deben consultarse en la model card del modelo base.
- El modo `fast` desempaqueta los pesos a 2 bits al cargar, por lo que pierde la ventaja de memoria del modo `small`.
- El uso con `mlx-lm` requiere `--trust-remote-code`, ya que el repo incluye código de runtime (`mlx_ternary_pack_model.py`).
- Las cifras de velocidad (55 y 60 tok/s) provienen de una prueba corta del autor en M5 Max y no de un benchmark sistemático.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un repack reciente (creado el 17 de diciembre de 2026) sin validación independiente publicada.
- La torre de visión y las normas no se han reempaquetado, por lo que el ahorro de tamaño no aplica a esas partes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-27B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-27B-mlx-2bit
- Herramienta de empaquetado: https://github.com/internet-projects/mlx-ternary-pack
- Sitio del autor: https://netprojects.com
