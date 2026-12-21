# samurai-hps/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-Basalt es un empaquetado nativo en formato Basalt del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, una variante de Mistral 5 Nano Preview con los rechazos eliminados mediante ablación direccional. El modelo subyacente es un transformer MoE de 95.200 millones de parámetros totales con 6.700 millones activos por token, empaquetado en MXFP4 con decodificación especulativa mediante MTP (Multi-Token Prediction) y soporte de contexto de hasta 262.144 tokens.

Lo relevante de este pack es su estrategia de despliegue: el autor lo ha convertido directamente desde los safetensors consolidados (sin pasar por GGUF) manteniendo los expertos enrutados en MXFP4 bit-exacto y las proyecciones en MXFP8, de modo que el modelo cabe en una única GPU NVIDIA Blackwell con los expertos en RAM del sistema. Esto permite ejecutar un MoE de ~95B en hardware de consumo de gama alta (RTX 5090).

El pack es experimental: depende de la rama `mistral5` de Basalt en un PR no fusionado y no carga en lectores GGUF ni en Transformers. La licencia es la Mistral 5 Ecosystem Open Weight License, lo que introduce restricciones que conviene revisar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `mistral5`), con bloque MTP para decodificación especulativa |
| Parametros totales | 95,2B (95.2B según model card) |
| Parametros activos | 6,7B (6.7B activos por token) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de servidor) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, bit-exacto desde el release), MXFP8 (proyecciones), BF16 (routers, proyecciones latentes, embeddings, vision tower), F32 (norms, convoluciones, sesgos de router) |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Basalt (`.basalt`, 55,15 GiB / 59.214.119.861 B), no GGUF ni safetensors directos |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview, un transformer con mezcla de expertos (MoE) de 95,2B parámetros totales y 6,7B activos. El pack Basalt conserva la estructura del release: expertos enrutados en MXFP4 (nibbles E2M1 y escalas E8M0) empaquetados bit-exactos sin recuantizar, proyecciones en MXFP8 con un único redondeo desde BF16, y routers, proyecciones latentes, embeddings y vision tower en BF16. Incluye además el bloque MTP del release (`nextn_predict_layers = 1`, profundidad 3) que Basalt usa por defecto para decodificación especulativa con `--spec 4` (ancla más tres borradores).

La variante "Uncensored" del checkpoint base se obtiene mediante ablación direccional (directional ablation), una técnica que elimina direcciones del espacio de activaciones asociadas a comportamientos de rechazo, reduciendo la tendencia del modelo a negarse a responder. El pack incluye el tokenizer Tekken v15 con plantilla de chat, control de esfuerzo de razonamiento y soporte de herramientas del formato Mistral v15. También incorpora la torre de visión Pixtral de 30 capas, aunque la entrada de imagen no está habilitada ni probada en este pack (la paridad de visión figura como trabajo pendiente en el PR #3023).

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en formato conversacional con plantilla de chat Tekken v15.
- Razonamiento con control de esfuerzo configurable (`low`, `high` por defecto, `max`).
- Soporte de herramientas (tools) según el formato Mistral v15.
- Decodificación especulativa nativa mediante MTP (hasta 3 borradores con `--spec 4`).
- Capacidad de visión teórica (torre Pixtral de 30 capas presente en el pack), pero no habilitada ni probada en esta conversión.
- Comportamiento "uncensored": reducción de rechazos mediante ablación direccional.
- Compatibilidad de servidor con APIs OpenAI y Anthropic (`/v1/chat/completions`, `/v1/messages`, `/v1/responses`).
- Contexto largo de hasta 262.144 tokens con KV en FP8 o INT8.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con hasta 262.144 tokens de ventana, adecuado para análisis de documentos extensos o sesiones prolongadas con historial acumulado.
- Generación de código y razonamiento técnico: un MoE de 6,7B activos con soporte de tools puede integrarse en pipelines de asistencia a programadores, aunque la licencia debe revisarse antes de uso comercial.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, es útil para estudiar el efecto de la ablación direccional en el comportamiento del modelo y en sus tasas de rechazo.
- Despliegue en hardware de consumo de gama alta: el pack está diseñado para ejecutarse en una única RTX 5090 con expertos en RAM del sistema, lo que permite experimentar con un MoE de ~95B sin infraestructura de centro de datos.
- Servidor local compatible con OpenAI/Anthropic: el servidor Basalt expone endpoints compatibles, facilitando sustituir APIs externas en prototipos y pruebas internas.
- Evaluación de decodificación especulativa MTP: el pack incluye el drafter MTP del release, útil para medir ganancias de throughput con `--spec 4` frente a decodificación autoregresiva estándar.
- Experimentación con cuantización MXFP4/MXFP8: sirve como referencia para estudiar el impacto de MXFP4 bit-exacto en expertos enrutados frente a otras estrategias de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye una tabla de resultados de rendimiento de inferencia (prefill y decode tok/s, borradores MTP aceptados) en una RTX 5090, pero los valores concretos no están completos en la información proporcionada.

## Requisitos de hardware

- Tamaño del pack: 55,15 GiB (59.214.119.861 bytes) en formato `.basalt`.
- VRAM estimada para inferencia: el pack está diseñado para ejecutarse en una única GPU NVIDIA Blackwell con los expertos enrutados en RAM del sistema. En la prueba documentada, Basalt colocó 266 de 512 expertos por capa en una RTX 5090 (32 GB), con los 512 expertos con hogar en RAM fijada (~47,7 GiB).
- RAM del sistema: ~47,7 GiB en memoria fijada para los expertos, más overhead del sistema; la prueba se realizó con 96 GB de RAM.
- GPU recomendadas: RTX 5090 (32 GB, 575 W, PCIe 5.0 x16) como configuración probada; también se menciona funcionamiento en dos GPU (RTX 5090 + RTX 5070 Ti en Windows) con Basalt 0.10.0.
- Cabe en GPU de consumo: sí, en RTX 5090 con expertos en RAM; no está documentado en GPUs con menos VRAM.
- Opciones de despliegue: servidor Basalt (`basalt serve --config basalt.json`), con KV en FP8 o INT8 y decodificación especulativa MTP. No carga en lectores GGUF ni en Transformers.
- Latencia y throughput: la model card incluye una tabla de resultados de prefill y decode tok/s en RTX 5090, pero los valores no están completos en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-Basalt | 95,2B | 6,7B | 262.144 tokens | mistral-5-ecosystem-open-weight-license | Pack Basalt experimental, PR #3023 no fusionado |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (base) | 95,2B | 6,7B | no disponible | no disponible en la información | Checkpoint safetensors en HF |
| Qwen4-35B-A3B-UD-Q8_K_XL-Basalt (mismo autor) | 35B | 3B | no disponible | no disponible en la información | Pack Basalt, soportado en Basalt 0.10.0 |
| Cyber-Frost-35B-MLfix-v3.1-Basalt (mismo autor) | 35B | no disponible | no disponible | no disponible en la información | Pack Basalt, soportado en Basalt 0.10.0 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Experimental: el soporte de `mistral5` en Basalt está en el PR #3023, no fusionado ni publicado; una revisión posterior del PR puede cambiar el layout del pack y requerir reconversión.
- El pack no carga en el fork `nemochonk`, en lectores GGUF ni en Transformers; solo funciona con Basalt (0.10.0 o build del PR #3023).
- La entrada de imagen no está habilitada ni probada, aunque la torre de visión Pixtral esté presente en el pack; la paridad de visión figura como trabajo pendiente.
- Al ser una variante abliterated ("uncensored"), el modelo puede producir contenido que otros modelos rechazarían; no hay evaluación pública de seguridad ni de sesgos en la información disponible.
- Riesgo de alucinación no cuantificado: no se han publicado benchmarks en la información disponible.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingüe sin verificación.
- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia "other" con posibles restricciones de uso comercial; debe revisarse el archivo LICENSE.md antes de desplegar en producción.
- El despliegue requiere RAM del sistema significativa (~47,7 GiB en memoria fijada) además de la VRAM de la GPU, lo que limita el hardware viable.
- El modelo base es Mistral 5 Nano Preview, por lo que puede contener limitaciones propias de una versión preview.

## Enlaces

- Hugging Face: https://huggingface.co/samurai-hps/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-Basalt
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Revisión del checkpoint base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored/tree/ebe02149e9b716be26b00563031bbeed35c69ba2
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Release Basalt 0.10.0: https://github.com/jesdga95/basalt/releases/tag/v0.10.0
- PR #3023 (soporte mistral5): https://github.com/jesdga95/basalt/pull/3023
- PR #3049 (detección de visión en servidor): https://github.com/jesdga95/basalt/pull/3049
- Commit de conversión: https://github.com/jesdga95/basalt/commit/d2028fcb863f09a668ece90dad193a2fd0f1f2c4
- Pack Qwen4-35B-A3B-Basalt: https://huggingface.co/samurai-hps/Qwen4-35B-A3B-UD-Q8_K_XL-Basalt
- Pack Cyber-Frost-35B-Basalt: https://huggingface.co/samurai-hps/Cyber-Frost-35B-MLfix-v3.1-Basalt
