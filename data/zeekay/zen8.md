# zeekay/zen8

## Resumen

Zen 8 Genesis es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation, con esta variante publicada por Zach Kelling (zeekay) como edición de investigación personal derivada del checkpoint canónico `zenlm/zen8`. El modelo resuelve tareas de generación de texto e imagen-texto-a-texto con un checkpoint BF16 de 56.823.261.843 parámetros totales y una arquitectura híbrida MoE con 256 expertos enrutados de los que 8 permanecen activos por token.

Su relevancia actual reside en que se presenta como la primera release de investigación de "inteligencia que evoluciona en red" de Hanzo AI y Zoo Labs, con soporte para evolución federada opt-in sobre `zoo.network` mediante el stack `hanzo-evo`. Además, el checkpoint declara una longitud máxima de 1.048.576 posiciones en `config.json` y una separación estricta de pistas de evaluación (`weight_only`, `system_track`, `adaptive_zen8`), lo que permite comparar capacidades estáticas frente a configuraciones con memoria adaptativa y aprendizaje continuo.

La licencia es Apache 2.0 y el formato de pesos es safetensors BF16, con 33 shards indexados y un artefacto complementario de bucle de recurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido multimodal (`qwen4_moe`), 256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]` |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | 8 expertos activos por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 1.048.576 posiciones máximas en `config.json` |
| Tipos de cuantizacion | BF16 canónico; cuantizaciones adicionales no disponibles (se menciona una variante MLX 4-bit externa) |
| Idiomas soportados | `en`, `zh`, `multilingual` |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (33 shards indexados, BF16); artefacto complementario `extras/zen7_loop_weights.safetensors` |

## Arquitectura y entrenamiento

Zen 8 Genesis emplea una arquitectura multimodal híbrida MoE con 256 expertos enrutados y 8 activos por token, definida bajo el identificador de arquitectura `qwen4_moe` en los metadatos de Transformers. El `config.json` declara una ventana máxima de 1.048.576 posiciones y un parámetro `ple_layer_ids = [2]`, lo que indica un mecanismo de capa PLE (probablemente de memoria o expansión adaptativa) aplicado en la capa 2. El checkpoint incluye además un artefacto de bucle de recurrencia (`extras/loop_manifest.json` y `extras/zen7_loop_weights.safetensors`) heredado de la línea declarada `zenlm/zen7-35b-a3b`, lo que sugiere un componente recurrente auxiliar sobre el tronco transformer-MoE.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La model card menciona `rlvr` (reinforcement learning con verificación) y `federated-evolution` entre las etiquetas, y describe una dinámica de evolución federada opt-in mediante el stack `hanzo-evo`, con agregación resistente a bizantinos, atestación post-cuántica `ML-DSA-65` y filtrado por norma, similitud coseno y mediana geométrica. El entrenamiento adaptativo continuo se asocia a `HMEM`, `PLE` y `TTT` activos, con bancos `.plebank` en NVMe mapeados en memoria y `BitDelta` de 1 bit.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de entrada imagen-texto (pipeline `image-text-to-text`) para respuesta multimodal.
- Razonamiento y tareas de código y matemáticas (según uso genérico de la familia; sin benchmarks publicados en la información disponible).
- Soporte de tool calling y MCP mediante el `system_track` con herramientas verificadas y recuperación.
- Capacidades de agente y razonamiento multi-paso cuando se ejecuta en modo `system_track` o `adaptive_zen8`.
- Multilingüe con soporte declarado de inglés, chino y otros idiomas.
- Memoria adaptativa y aprendizaje continuo (`HMEM`, `PLE`, `TTT`) en el runtime `adaptive_zen8`.
- Participación en evolución federada opt-in sobre `zoo.network` mediante `hanzo-evo`.
- Separación explícita de pistas de evaluación `weight_only`, `system_track` y `adaptive_zen8` (HIP-0311).

## Casos de uso

- Atención al cliente multi-turno: el modelo puede gestionar conversaciones largas aprovechando la ventana declarada de 1.048.576 posiciones y el modo `system_track` con herramientas MCP para consultas a sistemas internos.
- Asistentes de código en producción: puede integrarse en pipelines con tool calling para generar, revisar y verificar cambios de código, apoyándose en el modo `adaptive_zen8` para memoria continua de repositorios.
- Análisis de documentos e imágenes: el pipeline `image-text-to-text` permite extraer información de capturas, facturas o diagramas y responder preguntas sobre ellos en inglés o chino.
- Investigación federada distribuida: operadores que ejecuten `hanzo-evo federate --network zoo.network --model zeekay/zen8 --opt-in` pueden contribuir deltas firmados con `ML-DSA-65` sin enviar datos crudos fuera de su nodo.
- Evaluación comparativa de checkpoints: la separación en tres pistas de evaluación permite medir el impacto de `HMEM`, `PLE` y `TTT` manteniendo idéntica la decodificación especulativa.
- Despliegue en Apple Silicon: existe una variante externa `zenlm/zen8-mlx-4bit` para servir el modelo localmente en hardware de Apple.
- Inferencia en GPU de consumo con VRAM limitada: mediante `hanzo-engine` y bancos `.plebank` mapeados en NVMe sobre RAM del host, con `0.0 GiB` extra de VRAM para los bancos de memoria adaptativos.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card enlaza a `zenlm.io/benchmarks` para la pista HIP-0311 (SEI v1.0 y RSI Bench), a `zenlm.io/witness` para diagnósticos Satori (`Cl(4,1)` y Cayley-Dickson) y a `proofs.hanzo.ai` para pruebas formales verificadas por máquina, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia BF16 completa: 105.86 GiB en disco entre pesos principales y artefacto complementario, lo que implica varios nodos o GPU con más de 80 GiB por dispositivo en configuración teórica.
- GPUs recomendadas: no indicadas en la información disponible. Por tamaño, cabría esperar H100 80GB en multi-GPU o A100 80GB en configuraciones multi-nodo, aunque la model card no confirma estas opciones.
- GPU de consumo: el checkpoint BF16 no cabe en una RTX 4090 (24 GiB). La model card indica dos rutas alternativas: la variante MLX 4-bit para Apple Silicon y el modo `hanzo-engine` con bancos `.plebank` en NVMe y offload a RAM del host para entornos con menos de 4 GB o menos de 8 GB de VRAM.
- Opciones de despliegue documentadas: `hanzo-engine serve -m zeekay/zen8 --port 36900` y `vllm serve zeekay/zen8 --dtype bfloat16 --trust-remote-code`. No se mencionan llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| zeekay/zen8 | 56.82B totales (MoE 256 expertos, 8 activos) | 1.048.576 posiciones | Apache-2.0 | Checkpoint BF16 multimodal con evolución federada opt-in |
| zenlm/zen8 | No disponible en la información | No disponible | Apache-2.0 (según referencias) | Checkpoint canónico del que deriva esta variante |
| zenlm/zen7-35b-a3b | 35B totales, 3B activos (según el nombre del artefacto) | No disponible | No disponible | Línea declarada de procedencia del tronco |
| zenlm/zen8-mlx-4bit | No disponible | No disponible | No disponible | Variante MLX de 4 bits para Apple Silicon |

No se dispone de información sobre modelos de otras familias comparables (por ejemplo, Mixture-of-Experts abiertos con contexto superior a 1M) en los datos proporcionados, por lo que la comparativa se limita a la propia familia Zen.

## Limitaciones y advertencias

- No hay resultados de benchmarks numéricos en la información disponible, por lo que el rendimiento real no puede verificarse sin consultar los enlaces externos.
- El modelo es una edición de investigación personal (`zeekay-edition`) con 0 descargas y 0 likes en el momento de la consulta, lo que no ofrece validación comunitaria.
- La participación en `zoo.network` requiere opt-in explícito y las actualizaciones federadas se aplican sobre pesos del modelo; los operadores deben revisar la integridad mediante firmas `ML-DSA-65` antes de aceptar deltas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo generativo de gran tamaño, debe asumirse riesgo y aplicar verificaciones en producción.
- Soporte de idiomas declarado limitado a inglés, chino y etiqueta genérica `multilingual`; el rendimiento en castellano no está documentado.
- Aunque la licencia es Apache-2.0, el uso de `--trust-remote-code` en vLLM implica ejecutar código remoto y debe validarse antes de desplegar en entornos sensibles.
- La carga en BF16 exige recursos muy superiores a una GPU de consumo; las rutas alternativas (MLX 4-bit o `hanzo-engine` con offload) no documentan calidad tras cuantización.
- Se requiere fijar `--revision <commit-sha>` y verificar `SHA256SUMS` para reproducibilidad de investigación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zeekay/zen8
- Checkpoint canónico: https://huggingface.co/zenlm/zen8
- Línea declarada: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen8-mlx-4bit
- SHA256SUMS: https://huggingface.co/zenlm/zen8/raw/main/SHA256SUMS
- Historial de commits: https://huggingface.co/zenlm/zen8/commits/main
- Licencia: https://huggingface.co/zenlm/zen8/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen8/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red de evolución federada: https://zoo.network
- Red Hanzo: https://hanzo.network
- Blog de Zach Kelling: https://blog.zeekay.io
- Sitio de Zach Kelling: https://zeekay.io
- Benchmarks: https://zenlm.io/benchmarks
- Satori Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
