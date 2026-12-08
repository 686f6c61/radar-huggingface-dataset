# nikeshthapa255/somi-adversarial-review-decision

## Resumen

`somi-adversarial-review-decision` es un paquete de modelos de decisión y auditoría visual orientados al control de calidad (QA) de activos 3D generados por IA. Lo publica el usuario nikeshthapa255 como componente de la etapa 5 (Stage-5) de un pipeline llamado Local 3D Asset Production Harness, cuyo objetivo es evaluar automáticamente si una reconstrucción 3D (por ejemplo, de TripoSR o Hunyuan3D-2mini) es correcta, está completa, coincide con el prompt original y no presenta artefactos visuales como desbordamiento UV o sobreexposición de brillos.

El repositorio no contiene un único modelo, sino una familia de cuatro artefactos: un ajuste fino con LoRA sobre `LiquidAI/d1-omni-600M` (un modelo multimodal de 587M parámetros con tronco LFM2.5 bidireccional, torre visual SigLIP2 NaFlex y torre de audio), una cabeza de decisión sobre `google/siglip2-large-patch16-512`, una cabeza recortada sobre Gemma-4-Vision y un módulo de escalado de un token (PixelJev Tier-2). Todos comparten el mismo propósito: emitir una decisión estructurada de aprobación o rechazo sobre un render 3D con latencia muy baja.

La relevancia actual reside en su enfoque de eficiencia: el autor reporta inferencia en 6 GB de VRAM (1,37 GB en el caso del modelo d1-omni ajustado), latencias de 0,19 a 0,52 segundos y cero tokens de salida en el modelo principal, lo que lo sitúa como un auditor multimodal de un solo paso pensado para integrarse en bucles de producción automatizados y no como un chatbot generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal: tronco LFM2.5 bidireccional + torre visual SigLIP2 NaFlex + torre de audio; LoRA + proyector + cabeza de decisión sobre `LiquidAI/d1-omni-600M` |
| Parametros totales | 587M en el modelo base d1-omni-600M (381M tronco + 94M visión + 112M audio); parámetros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (mencionado para `somi-adversarial-review-Q4_K_M.gguf`); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 0,3 GB), `.pt` para `siglip2_decision_head.pt`, GGUF para la variante cuantizada, `.py` para el módulo PixelJev |

## Arquitectura y entrenamiento

El componente principal es un ajuste fino local de `LiquidAI/d1-omni-600M`, un modelo multimodal de 587M parámetros que combina un tronco LFM2.5 bidireccional de 381M, una torre visual SigLIP2 NaFlex de 94M y un módulo de audio de 112M. Sobre esta base se aplicó LoRA con rango r=8 en el encoder, en el proyector visual (`vision.projector`) y en una cabeza de decisión (`DecisionHead`) añadida, entrenada en una RTX 4050 de 6 GB con un pico de 2.254 MB de VRAM. El entrenamiento empleó `dataset_v5`, compuesto por 316 hojas de contacto sintéticas de 3×3 y 62 renders reales de Img23D (47 reconstrucciones de TripoSR y Hunyuan3D-2mini, más 15 pares reales con desajuste entre prompt y resultado), etiquetados con cuatro preguntas de grading suave calibradas.

Los otros componentes son cabezas de clasificación entrenadas sobre modelos visuales existentes: `siglip2_decision_head.pt` es un ensemble de tres semillas sobre SigLIP2-Large-512 (v4a), y `gemma4_vision_tok70` es una cabeza recortada a 70 tokens sobre Gemma-4-Vision. El módulo `pixeljev_tier2.py` implementa un esquema de escalado de un solo token con KV compartida que se ejecuta sobre el GGUF cuantizado mediante `llama-server.exe --reasoning off`, evitando la generación JSON completa. No se detalla en la información disponible si hubo RLHF o DPO; el entrenamiento se describe como supervisado con etiquetas suaves.

## Capacidades

- Auditoría visual de activos 3D: evalúa orientación, completitud, coincidencia con el prompt y artefactos visuales sobre hojas de contacto 3×3.
- Detección de artefactos específicos: `missing_material`, `glare_blowout` y `uv_border_flash` (el primer backbone neuronal del conjunto que detecta este último según el autor).
- Decisión estructurada de aprobación/rechazo sin generación de tokens de salida en el modelo principal (`0` output tokens).
- Procesamiento multimodal de imagen (y audio en la arquitectura base, aunque no se documenta su uso en este ajuste).
- Ensemble y escalado: la cabeza SigLIP2 usa tres semillas y el módulo PixelJev permite escalar a un token adicional cuando la confianza es baja.
- Integración con pipeline mediante configuración `[models.somi_d1_omni]` en `harness.toml`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible como tal; el diseño es de un solo paso con escalado opcional.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Control de calidad automatizado en pipelines de generación 3D: el modelo recibe renders de activos producidos por TripoSR o Hunyuan3D-2mini y emite una decisión de aprobación o rechazo en 0,32 s, lo que permite filtrar lotes completos sin intervención humana.
- Detección de desajuste entre prompt y resultado: con un 90,0 % de precisión reportada en `prompt_match`, se puede usar para descartar activos que no corresponden a la descripción textual solicitada antes de publicarlos.
- Verificación de orientación de modelos: con un 95,0 % de acierto (100 % en entradas reales a ciegas), es adecuado para comprobar que un activo exportado mantiene la orientación correcta en el espacio.
- Inspección de artefactos UV y materiales: los chequeos deterministas de 10 ms combinados con el modelo cubren `uv_border_flash`, `missing_material` y `glare_blowout`, útiles en herramientas de revisión de assets para motores de juego.
- Auditoría de bajo consumo en estaciones de trabajo modestas: al requerir 1,37 GB de VRAM en el modelo principal y 0,49 GB en la variante Gemma-4, puede desplegarse en GPUs consumer como la RTX 4050 usada en el entrenamiento.
- Triaje por niveles en producción: usar primero la cabeza rápida de Gemma-4 (0,19 s) y escalar a d1-omni o al módulo PixelJev cuando la confianza sea baja, equilibrando coste y precisión.
- Validación en pipelines de CI/CD de contenido 3D: la salida estructurada y la baja latencia permiten integrar el modelo como paso de verificación automática antes de empaquetar activos.

## Benchmarks y rendimiento

Datos reportados por el autor sobre `eval.jsonl` ciego (n=80) y `real_inputs_val.jsonl` (n=5):

| Modelo | Precision eval ciega | Alucinaciones limpias (n=40) | Aciertos reales directos (n=5) | Latencia | VRAM de inferencia |
|---|---:|---:|---:|---:|---:|
| Gemma 4 E2B Run 5 (`Q4_K_M` JSON) | 67,50 % | 5,00 % | 3/5 | 5,86 s | ~4,10 GB |
| `d1-omni-600M` zero-shot | 55,00 % | 20,00 % | 1/5 | 0,30 s | 1,37 GB |
| `d1-omni-600M` v2 (LoRA local + Img23D real) | 76,25 % | 15,0 % (12,5 % cal) | 1/5 | 0,32 s | 1,37 GB |
| SigLIP2-Large-512 v4a (3 semillas) | 82,50 % | 2,50 % | 0/5 directos | 0,52 s | 0,83 GB |
| Gemma-4-Vision (`tok=70`) | 81,25 % | 15,00 % | 4/5 directos + 1/5 escalado | 0,19 s | 0,49 GB |

Métricas adicionales del modelo d1-omni v2: 95,0 % en orientación (100,0 % en entradas reales ciegas), 93,75 % en completitud, 90,0 % en `prompt_match` y 2/3 en `uv_border_flash`. El módulo PixelJev Tier-2 reporta 0,72 s (8,15× más rápido que la generación JSON completa). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: 1,37 GB para d1-omni-600M v2, 0,83 GB para la cabeza SigLIP2 y 0,49 GB para la cabeza Gemma-4-Vision.
- Entrenamiento validado en una RTX 4050 de 6 GB con un pico de 2.254 MB; el autor declara compatibilidad con entornos de 6 GB de VRAM.
- GPU recomendadas: no se especifican modelos de gama alta; por los requisitos, cualquier GPU consumer con 4-6 GB (RTX 3050, 4050, 4060, etc.) sería suficiente para inferencia.
- Cabe en GPU consumer: sí, con amplio margen.
- Despliegue: `llama-server` (para el GGUF `somi-adversarial-review-Q4_K_M.gguf` con `--reasoning off`), scripts Python propios del harness y pesos Safetensors/PyTorch. Soporte de vLLM, Ollama o TGI no disponible.
- Latencia: 0,19 s (Gemma-4), 0,32 s (d1-omni v2), 0,52 s (SigLIP2), 0,72 s (PixelJev escalado). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision eval ciega | VRAM | Licencia |
|---|---|---:|---:|---:|---|
| d1-omni-600M v2 (este repo) | 587M | no disponible | 76,25 % | 1,37 GB | Apache 2.0 |
| SigLIP2-Large-512 v4a (este repo) | no disponible | no disponible | 82,50 % | 0,83 GB | Apache 2.0 |
| Gemma-4-Vision tok=70 (este repo) | no disponible | no disponible | 81,25 % | 0,49 GB | Apache 2.0 |
| Gemma 4 E2B Run 5 (`Q4_K_M`) | no disponible | no disponible | 67,50 % | ~4,10 GB | no disponible |

La comparación se limita a los componentes del propio repositorio y a la línea base Gemma 4 E2B; no se dispone de datos de modelos externos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de evaluación es muy reducido (n=80 ciego y n=5 reales), por lo que las cifras de precisión tienen alta varianza y no deben extrapolarse sin validación propia.
- El modelo d1-omni v2 muestra un 15,0 % de alucinaciones limpias (12,5 % calibradas), superior al 2,5 % de la cabeza SigLIP2, lo que desaconseja su uso como único filtro en decisiones críticas.
- Solo detecta 1 de cada 5 aciertos reales directos en el conjunto real de validación; su utilidad en entradas reales fuera de distribución está poco demostrada.
- El entrenamiento se realizó con datos sintéticos mayoritariamente (316 hojas sintéticas frente a 62 renders reales), lo que puede limitar la generalización a otros generadores 3D o estilos visuales.
- Idiomas soportados y comportamiento multilingüe no documentados.
- Longitud de contexto no disponible; el diseño está orientado a una sola imagen por inferencia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `LiquidAI/d1-omni-600M` y SigLIP2 tienen sus propias condiciones que deben verificarse por separado.
- Dependencia de un harness concreto (`harness.toml`, `--model-tier somi_d1_omni`) y de scripts propios; la portabilidad a otros entornos no está garantizada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nikeshthapa255/somi-adversarial-review-decision
- Repositorio del harness: https://github.com/sharanya19/3d-model-harness
- Modelo base principal: https://huggingface.co/LiquidAI/d1-omni-600M
- Modelo base visual: https://huggingface.co/google/siglip2-large-patch16-512
