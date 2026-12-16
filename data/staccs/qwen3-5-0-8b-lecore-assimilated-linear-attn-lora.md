# staccs/Qwen3.5-0.8B-lecore-assimilated-linear-attn-lora

## Resumen

`staccs/Qwen3.5-0.8B-lecore-assimilated-linear-attn-lora` es un adaptador LoRA de rango 16 derivado de un ajuste fino completo del modelo base `Qwen/Qwen3.5-0.8B`. El adaptador no representa un ajuste fino general, sino la diferencia exacta entre el modelo base y la variante `staccs/Qwen3.5-0.8B-lecore-assimilated` en las capas de atención lineal (`linear_attn.in_proj_a` e `in_proj_b`), extraída mediante truncamiento SVD por tensor.

El adaptador está orientado al ecosistema `expert-pools`, una red de expertos donde este LoRA funciona como candidato a experto convertido. Su relevancia es acotada: el repositorio tiene 0 descargas y 0 likes, fue creado en diciembre de 2026 y su tamaño es de 0,0 GB (el fichero `adapter_model.safetensors` pesa 1.203.592 bytes). Es útil como pieza técnica reutilizable para quien quiera reproducir o integrar el delta de atención lineal sin cargar el modelo completo ajustado.

Al ser un adaptador PEFT, no se ejecuta de forma autónoma: requiere cargar el modelo base `Qwen/Qwen3.5-0.8B` (hash fijado `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) y aplicar el LoRA sobre las capas de atención lineal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.5-0.8B; módulos objetivo `linear_attn.in_proj_a` e `in_proj_b` |
| Parametros totales | No disponible (adaptador de 1.203.592 bytes; 36 claves PEFT en F32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en F32; la cuantizacion dependería del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador se obtiene mediante `diff_to_lowrank` (truncamiento SVD por tensor, script `expert_pools/ingest.py`) aplicado a la diferencia entre el modelo base fijado y el ajuste fino completo `staccs/Qwen3.5-0.8B-lecore-assimilated`. Se modifican exactamente 18 tensores: cuatro `linear_attn.in_proj_a.weight` y catorce `linear_attn.in_proj_b.weight`, todos con forma `[16, 1024]`. El rango 16 coincide con la dimensión interna, por lo que la reconstrucción es exacta (residuo 0.0).

La configuración PEFT usa `r=16`, `alpha=32` y `target_modules` limitados a `in_proj_a` e `in_proj_b`. Los tensores MLP son byte-idénticos entre el modelo base y el ajuste fino (0 de 75 difieren), de modo que este LoRA no contiene delta de MLP alguno. No se documenta en la información disponible el proceso de entrenamiento del ajuste fino original (número de tokens, composición del dataset, RLHF/DPO u otras técnicas).

## Capacidades

- Aplicación de un delta de atención lineal sobre el modelo base Qwen3.5-0.8B.
- Reutilización del ajuste fino `lecore-assimilated` sin redistribuir el modelo completo.
- Integración como experto candidato en la red `expert-pools` (requiere reclamación del propietario y stake > 0 antes del enrutado en el registro).
- Las capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes y multilingüismo dependen íntegramente del modelo base `Qwen/Qwen3.5-0.8B`; no se documentan capacidades específicas en la información disponible.
- No se documentan capacidades especiales (modo thinking, visión, audio) en la información proporcionada.

## Casos de uso

- Reproducción del delta de atención lineal: cargar el modelo base con el hash fijado y aplicar el LoRA para obtener exactamente el comportamiento de `linear_attn` del ajuste fino `lecore-assimilated`, útil para auditoría o comparación de variantes.
- Integración en `expert-pools`: registrar el adaptador como experto candidato en el registro de `expert-pools` una vez cumplidos los requisitos de reclamación y stake.
- Investigación sobre adaptadores de rango exacto: el caso sirve como ejemplo reproducible de conversión de un ajuste fino completo a LoRA de rango igual a la dimensión interna con residuo 0.0.
- Evaluación de cambios localizados en atención lineal: permite aislar el efecto de las modificaciones en `in_proj_a` e `in_proj_b` sin interferencia de cambios en MLP.
- Pipeline de destilación o fusión de expertos: el adaptador puede combinarse con otros deltas del mismo modelo base para construir variantes especializadas.
- Control de versiones de modelos: al ser un fichero de 1,2 MB con hash SHA-256 documentado, facilita el versionado y la verificación de integridad de variantes del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen3.5-0.8B (0,8B parámetros) y de la cuantización elegida.
- GPU recomendadas: no disponible; el modelo base de 0,8B es compatible con GPU de consumo, pero no se documenta en la información proporcionada.
- Cabe en consumer GPU: previsiblemente sí por el tamaño del modelo base (0,8B), aunque no se confirma en la información disponible.
- Opciones de despliegue: PEFT (librería declarada en el repositorio) sobre el modelo base; no se documentan opciones adicionales como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA de atención lineal sobre Qwen3.5-0.8B u otros expertos de `expert-pools`).

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere el modelo base `Qwen/Qwen3.5-0.8B` con el hash fijado `c202236235762e1c871ad0ccb60c8ee5ba337b9a`; usar otro hash puede invalidar la correspondencia exacta del delta.
- Solo cubre 18 tensores de atención lineal (`in_proj_a` e `in_proj_b`); no incluye cambios en MLP ni en otras capas.
- Es un experto candidato en `expert-pools`: necesita reclamación del propietario y stake > 0 antes del enrutado en el registro.
- No es un "Qwencoin in-weight bake"; los sidecars Qwencoin/Leanify de esta build viven en `staccs/Qwen3.5-0.8B-lecore-assimilated`.
- No se documentan sesgos, riesgos de alucinación, limitaciones de contexto o idioma específicos del adaptador; hereda los del modelo base, no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del ajuste fino de origen.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria.
- El pipeline no está definido en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-lecore-assimilated-linear-attn-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Ajuste fino de origen: https://huggingface.co/staccs/Qwen3.5-0.8B-lecore-assimilated
- Código: https://github.com/staccDOTsol/expert-pools
- Registro: https://huggingface.co/datasets/staccs/expert-pools-registry
