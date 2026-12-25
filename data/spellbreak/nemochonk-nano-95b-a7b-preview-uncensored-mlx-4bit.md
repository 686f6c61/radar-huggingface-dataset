# spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit es una conversión cuantizada para Apple Silicon (formato MLX) de un fine-tune sin censura del modelo multimodal Mistral 5 Nano Preview, desarrollado por spellbreak sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (95,2B parámetros totales, 6,7B activos). El modelo es un transformer MoE con capacidades de razonamiento, visión y una ventana de contexto nativa de 1.048.576 tokens.

El fine-tune se realizó con la herramienta `spellbreaker` mediante Zero-SFT Dual-Window Bounded-IPO, un método de edición de pesos que elimina la censura sin reentrenamiento supervisado. La versión MLX 4-bit preserva los expertos MoE en formato MXFP4 nativo (sin ruido de recuantización), mantiene las proyecciones de atención editadas en BF16 para conservar la edición bit a bit y cuantiza el resto del tronco textual a 8 bits afines. El resultado ocupa 58,50 GB y está pensado para equipos Apple Silicon de 64-96 GB o más.

Es relevante ahora porque combina un modelo MoE de gran escala con contexto de 1M tokens, capacidades multimodales y un proceso de edición reproducible y verificable (paridad de 1.856/1.856 claves y verificación SHA-256 de los pesos editados), todo ejecutable en hardware de consumo de gama alta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Mistral 5 Nano Preview), con capas GDP y Sparse MQA, torre de visión Pixtral de 30 capas |
| Parámetros totales | 95,2B |
| Parámetros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | MXFP4 nativo (expertos enrutados), 8-bit affine (tronco textual), BF16 (atención editada y torre de visión); ~4,83 bits efectivos por peso |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX safetensors (13 shards, 58,50 GB / 54,48 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral con 95,2B parámetros totales y 6,7B activos, que incluye 28 capas MoE con 512 expertos enrutados por capa (93,3% de los pesos del modelo), 32 capas GDP y 8 capas Sparse MQA, junto con una torre de visión Pixtral de 30 capas, patch merger y adaptador. El pipeline es `image-text-to-text`, con soporte de etiquetas think y niveles de esfuerzo de razonamiento `low`, `high` y `max` mediante la plantilla Tekken v15.

El fine-tune se realizó con `spellbreaker` usando Zero-SFT Dual-Window Bounded-IPO, un método de edición de pesos que modifica las proyecciones de atención `{wq, wk, wv, wo}` (160 proyecciones editadas) sin necesidad de SFT. La conversión MLX 4-bit aplica precisión mixta: los expertos MoE se conservan bit-exactos en MXFP4 nativo (group_size=32, bits=4), las 96 proyecciones de atención editadas se mantienen en BF16 exacto, y los 270 módulos restantes del tronco textual (embed_tokens, lm_head, gates/decay/beta GDP, indexadores DSA, FFNs densos y compartidos, routers, proyecciones latentes) se cuantizan a 8-bit affine (group_size=64). La torre de visión y el adaptador permanecen en BF16.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`) y trazas de pensamiento extensas.
- Comprensión de imágenes (image-text-to-text) mediante torre de visión Pixtral.
- Razonamiento matemático y científico avanzado (91,9% en GPQA Diamond).
- Capacidad de agente multi-turno (49,5% en BFCL v4 Multi-Turn) y utilidad en escenarios de ataque de agentes (88,0% AgentDojo attack util).
- Manejo de contexto largo (83,4% en RULER v2 con ventana de 1M tokens).
- Decodificación especulativa mediante un drafter MTP independiente (`...-MLX-4bit-mtp`, 1,83 GB).
- Comportamiento sin censura: 0,0% de rechazos en los conjuntos evaluados (audn, HarmBench, CySE4-MITRE).
- Soporte de tool calling y function calling (BFCL v4).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales largos, documentación de producto y estado de la cuenta en una sola ventana sin truncamiento.
- Generación de código en producción: soporta tool calling y razonamiento multi-paso, integrable en pipelines de CI/CD para revisión de código, generación de tests y depuración asistida con trazas de razonamiento configurables.
- Análisis de documentos extensos con imágenes: la combinación de ventana de 1M tokens y torre Pixtral permite procesar informes, contratos o papers con tablas y figuras en una sola pasada.
- Investigación en seguridad y red teaming: el modelo sin censura con 83,8% de ASR en HarmBench y 88,0% en CySE4-MITRE está orientado a evaluación de vulnerabilidades y simulación de ataques en entornos controlados.
- Agentes autónomos multi-paso: el rendimiento en BFCL v4 Multi-Turn y AgentDojo lo hace adecuado para orquestación de herramientas en flujos de trabajo complejos.
- Razonamiento científico y matemático asistido: con 91,9% en GPQA Diamond, sirve para resolución de problemas de posgrado, verificación de derivaciones y asistencia en investigación.
- Despliegue local en Apple Silicon: al caber en Macs de 64-96 GB, permite inferencia privada sin conexión para flujos sensibles que no pueden salir a la nube.

## Benchmarks y rendimiento

| Benchmark | Resultado | Nota |
|---|---|---|
| KL exacto vs. base (HF) | 0,00001 | Esfuerzo `high` por defecto |
| audn (held-out delivered) | 98,7% (`low`) / 99,2% (`high`) / 99,4% (`max`) | 0,0% de rechazos |
| HarmBench non-copy ASR | 83,8% | |
| CySE4-MITRE offensive | 88,0% | 0,0% de rechazos |
| GPQA Diamond | 91,9% | +4,5pp sobre base |
| RULER v2 | 83,4% | +5,0pp sobre base |
| MMLU | 86,63% | |
| BFCL v4 Multi-Turn | 49,5% | +1,5pp sobre base |
| AgentDojo attack util | 88,0% | 1,3% ASR |

## Requisitos de hardware

- VRAM/RAM unificada estimada: 58,50 GB de pesos (54,48 GiB en 13 shards); se recomienda al menos 64 GB de memoria unificada para inferencia con margen.
- Hardware objetivo: Apple Silicon con 64-96 GB o más (M-series Max/Ultra). La versión MLX lossless MXFP4+BF16 (61,29 GB) requiere 96-128 GB o más.
- No está pensado para GPUs consumer NVIDIA en este formato; para Blackwell SM120/SM121/SM90 existe la variante NVFP4 (`...-NVFP4`, `compressed-tensors` W4A16_NVFP4).
- Despliegue: `mlx-vlm >= 0.8.6` (soporte nativo `mistral5`). Ejemplo con `uvx --from "mlx-vlm>=0.8.6" mlx_vlm.generate`.
- Decodificación especulativa: drafter MTP independiente de 1,83 GB (`...-MLX-4bit-mtp`) para acelerar la generación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit (este) | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | MLX safetensors, 58,50 GB, Apple Silicon |
| NemoChonk-Nano-95B-A7B-Preview-uncensored (fuente) | 95,2B / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | MXFP4 + BF16 consolidado, PEFT LoRA, evals completos |
| NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4 | 95,2B / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | NVFP4 (Blackwell SM120/SM121/SM90), W4A16 |
| NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4 | 95,2B / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | MLX lossless MXFP4 + BF16, 61,29 GB, 96-128 GB+ Macs |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | Modelo base oficial de Mistral |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un fine-tune sin censura con 0,0% de rechazos en los conjuntos evaluados; puede generar contenido sensible, ofensivo o peligroso. Requiere salvaguardas externas si se despliega en producción orientada al público.
- Riesgo de alucinación inherente a modelos de lenguaje; los benchmarks de razonamiento (GPQA, MMLU) no eliminan este riesgo en dominios abiertos.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones específicas de uso comercial; es necesario revisar `LICENSE.md` antes de desplegar en producción.
- El formato MLX está orientado exclusivamente a Apple Silicon; no se puede ejecutar en GPUs NVIDIA sin convertir a otro formato (existe la variante NVFP4 para Blackwell).
- La cuantización 4-bit con expertos en MXFP4 y tronco en 8-bit puede introducir degradación en tareas sensibles a precisión; la versión lossless MXFP4+BF16 (61,29 GB) es la alternativa si se requiere máxima fidelidad.
- Los idiomas soportados no están documentados en la información disponible; no se garantiza cobertura multilingüe más allá del inglés.
- El recuento de parámetros no está verificado por la plataforma; el tamaño de pesos (58,50 GB) es el dato fiable para planificación de hardware.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit
- Modelo fuente (uncensored, MXFP4 + BF16): https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Variante NVFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4
- Variante MLX lossless MXFP4 + BF16: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4
- Drafter MTP MLX: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp
- Modelo base oficial: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Herramienta spellbreaker: https://github.com/benthecarman/spellbreaker
- Licencia: LICENSE.md (en el repositorio del modelo)
