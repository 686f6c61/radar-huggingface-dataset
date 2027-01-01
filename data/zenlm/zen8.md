# zenlm/zen8

## Resumen

Zen 8 Genesis es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (organización 501(c)(3)), publicado en Hugging Face bajo el identificador `zenlm/zen8`. Deriva de `zenlm/zen7-35b-a3b` y se distribuye como checkpoint canónico de entrenamiento en BF16 de 16 bits, pensado para investigación primaria y para evolución federada opt-in sobre `zoo.network`.

El modelo procesa entradas de texto e imagen (pipeline `image-text-to-text`) y declara una arquitectura híbrida multimodal MoE con 256 expertos enrutados, 8 activos por token, más una capa de "ple_layer_ids = [2]" y una longitud máxima configurada de 1.048.576 posiciones en `config.json`. El repositorio ocupa 113,7 GB (105,86 GiB según la model card) repartidos en 33 shards de safetensors, e incluye un artefacto complementario de bucle de recurrencia (`extras/loop_manifest.json` y `extras/zen7_loop_weights.safetensors`).

Su relevancia actual radica en dos factores: por un lado, un contexto declarado de más de un millón de posiciones combinado con capacidades multimodales; por otro, un marco de evaluación y entrenamiento continuo explícitamente separado en tres pistas (`weight_only`, `system_track` y `adaptive_zen8`) y un protocolo de federación con atestación post-cuántica ML-DSA-65 (NIST FIPS 204) y agregación resistente a fallos bizantinos. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrida (256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]`, capa recurrente complementaria) |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | 8 expertos activos por token; el número absoluto de parámetros activos no está publicado |
| Longitud de contexto | 1.048.576 posiciones (máximo declarado en `config.json`) |
| Tipos de cuantizacion | Checkpoint canónico en BF16; existe versión cuantizada MLX 4-bit (`zenlm/zen8-mlx-4bit`) y soporte de `BitDelta` 1-bit en el runtime adaptativo |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards indexados); artefacto complementario en safetensors |

Datos adicionales: tamaño del repositorio 113,7 GB (105,86 GiB en disco incluyendo el complementario); pipeline `image-text-to-text`; librería `transformers`; modelo base `zenlm/zen7-35b-a3b`; descargas 81 y 1 like en el momento de la consulta; creado el 2026-12-28 y actualizado el 2027-01-01.

## Arquitectura y entrenamiento

Zen 8 Genesis es un transformer multimodal de tipo Mixture-of-Experts con enrutamiento disperso: 256 expertos disponibles y 8 activados por token. La configuración incluye un mecanismo identificado como `ple_layer_ids = [2]`, que la model card asocia a la pista adaptativa `adaptive_zen8` (junto con `HMEM` y `TTT`, es decir, memoria externa por `mmap` sobre NVMe y test-time training). Además, el repositorio incluye un artefacto de bucle de recurrencia (`extras/zen7_loop_weights.safetensors` y su manifiesto), lo que sugiere una capa recurrente heredada del linaje Zen 7. El contexto máximo declarado es de 1.048.576 posiciones.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron etapas de RLHF o DPO. Los tags del repositorio mencionan RLVR (reinforcement learning with verifiable rewards) y "federated-evolution", lo que indica que el entrenamiento con recompensas verificables y la evolución federada forman parte del marco de desarrollo, pero sin cifras publicadas. La model card describe tres pistas de evaluación no intercambiables (HIP-0311): `weight_only` (checkpoint estático con `HMEM=OFF`, `PLE=OFF`, `TTT=OFF` y sin herramientas externas), `system_track` (pesos más herramientas verificadas, MCP según HIP-0300 y recuperación) y `adaptive_zen8` (con `HMEM=ON`, `PLE=ON` y `TTT=ON`, usando `.plebank` por `mmap` sobre NVMe con firma ML-DSA-65 y `BitDelta` de 1 bit). En comparaciones emparejadas se mantienen idénticos los ajustes de decodificación especulativa.

## Capacidades

- Generación de texto conversacional multilingüe (inglés, chino y otros idiomas).
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`).
- Razonamiento de múltiples pasos y soporte de agentes, según la pista `system_track` con herramientas verificadas y MCP.
- Integración con herramientas externas y recuperación (retrieval) bajo el protocolo HIP-0300.
- Contexto muy largo: hasta 1.048.576 posiciones declaradas en la configuración.
- Modo adaptativo con memoria externa (`HMEM`), capa `PLE` y test-time training (`TTT`) sobre `.plebank` en NVMe.
- Participación opt-in en evolución federada mediante el stack en Rust `hanzo-evo`, con atestación ML-DSA-65 y agregación bizantina-resiliente.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documenta en la información disponible soporte explícito de audio, ni de function calling con una sintaxis concreta, ni de modo "thinking" con etiquetas think.

## Casos de uso

- Análisis de documentos extensos con imágenes intercaladas: informes financieros, expedientes o manuales técnicos de cientos de miles de tokens, aprovechando el contexto declarado de 1.048.576 posiciones y la entrada multimodal.
- Atención al cliente multilingüe (inglés/chino): conversaciones multi-turno con historial muy largo, donde el modelo mantiene el estado de la conversación sin truncar.
- Investigación reproducible en evolución federada: nodos que ejecutan `hanzo-evo federate --network zoo.network --model zenlm/zen8 --opt-in` y contribuyen deltas firmados con ML-DSA-65 sin exportar datos crudos.
- Evaluación comparativa de pistas (`weight_only` frente a `system_track` frente a `adaptive_zen8`): útil para medir cuánto aportan las herramientas, la memoria externa y el test-time training frente al checkpoint estático.
- Despliegue en Apple Silicon con la variante MLX 4-bit (`zenlm/zen8-mlx-4bit`) para prototipado local de tareas imagen-texto.
- Inferencia en GPU de consumo con cuantización y offloading a RAM de host mediante `hanzo-engine` y `.plebank` mapeado en NVMe, orientado a escenarios con menos de 4 GB u 8 GB de VRAM según la model card.
- Servido en producción con vLLM (`vllm serve zenlm/zen8 --dtype bfloat16 --trust-remote-code`) o con `hanzo-engine serve` en el puerto 36900 para entornos de investigación internos.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card enlaza a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench), a `zenlm.io/witness` (diagnósticos `Cl(4,1)` y Cayley–Dickson) y a `proofs.hanzo.ai` (pruebas formales verificadas por máquina), pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni de otros conjuntos en el texto proporcionado. No se deben inferir valores a partir de esos enlaces.

## Requisitos de hardware

- VRAM para inferencia en BF16: con 56.823.261.843 parámetros totales, el checkpoint completo ocupa 105,86 GiB en disco; no se ha publicado una estimación oficial de VRAM en la información disponible.
- GPU recomendadas para el checkpoint BF16 completo: no disponible en la información proporcionada; por volumen de pesos, el despliegue en BF16 exige hardware de clase servidor con memoria agregada muy superior a la de una GPU de consumo.
- GPU de consumo: la model card indica que el stack `hanzo-engine` permite servir pesos cuantizados de Zen 8 con `.plebank` mapeado en NVMe y offloading a RAM de host, apuntando a escenarios de menos de 4 GB y menos de 8 GB de VRAM (0,0 GiB adicionales de VRAM para los bancos de memoria adaptativos).
- Apple Silicon: existe la variante `zenlm/zen8-mlx-4bit` para servicio local.
- Opciones de despliegue: `hanzo-engine serve -m zenlm/zen8 --port 36900`; vLLM con `--dtype bfloat16 --trust-remote-code`; stack `hanzo-evo` (Rust) para federación; MLX para Apple Silicon. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos del mismo linaje más allá de lo indicado, por lo que la comparativa se limita a los datos publicados en la información disponible.

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `zenlm/zen8` | 56.823.261.843 | 1.048.576 | Apache-2.0 | safetensors (BF16) | Modelo base: `zenlm/zen7-35b-a3b`; multimodal imagen-texto |
| `zenlm/zen7-35b-a3b` | no disponible | no disponible | no disponible | no disponible | Modelo base declarado de Zen 8; MoE con 35B totales y A3B activos según su nombre |
| `zenlm/zen8-mlx-4bit` | no disponible | no disponible | no disponible | MLX 4-bit | Variante cuantizada para Apple Silicon |
| Otros modelos comparables de tamaño y contexto similares | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado principalmente en inglés y chino, el comportamiento en otros idiomas está menos caracterizado.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de fidelidad; con contexto de más de un millón de posiciones el riesgo de degradación en la recuperación de información lejana no está cuantificado.
- Cobertura idiomática: los idiomas declarados son inglés, chino y multilingüe, sin listado exhaustivo ni evaluaciones por idioma.
- Licencia Apache-2.0: permite uso comercial con atribución; hay que revisar el archivo `NOTICE` para las atribuciones de terceros.
- Requisitos de confianza: el despliegue con vLLM exige `--trust-remote-code`, lo que implica ejecutar código del repositorio; conviene fijar una revisión concreta (`--revision <full-commit-sha>`) y verificar los ficheros con `SHA256SUMS`.
- Separación de pistas de evaluación: los resultados de `weight_only`, `system_track` y `adaptive_zen8` no son intercambiables; mezclarlos produce comparaciones inválidas.
- Pista adaptativa: `adaptive_zen8` depende de `HMEM`, `PLE`, `TTT`, `.plebank` sobre NVMe y `BitDelta` de 1 bit; el rendimiento en esa pista no representa el del checkpoint estático.
- Evolución federada: requiere opt-in explícito y el stack `hanzo-evo`; los nodos que participan deben asumir la verificación criptográfica de deltas.
- Estado del lanzamiento: repositorio con 81 descargas y 1 like, creado el 2026-12-28; es un lanzamiento de investigación ("Public Live Research") sin validación externa publicada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen8
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen8-mlx-4bit
- Manifiesto del bucle recurrente: https://huggingface.co/zenlm/zen8/blob/main/extras/loop_manifest.json
- Pesos del bucle recurrente: https://huggingface.co/zenlm/zen8/blob/main/extras/zen7_loop_weights.safetensors
- Configuración: https://huggingface.co/zenlm/zen8/blob/main/config.json
- Sumas de verificación: https://huggingface.co/zenlm/zen8/raw/main/SHA256SUMS
- Historial de commits: https://huggingface.co/zenlm/zen8/commits/main
- Licencia: https://huggingface.co/zenlm/zen8/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen8/raw/main/NOTICE
- Benchmarks: https://zenlm.io/benchmarks
- Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red de evolución federada: https://zoo.network
- Hanzo Network: https://hanzo.network
