# sfanm/sec52-1p5b-stage1-2ep

## Resumen

SFANM sec52-1p5b-stage1-2ep es un repositorio de archivo publicado por el usuario sfanm que contiene checkpoints intermedios de la fase 1 (Stage-1) de experimentos de entrenamiento unificado llevados a cabo con Nebius entre diciembre de 2026 y el 1 de enero de 2027. Se trata de un modelo de 1.500 millones de parámetros (1,5B), presumiblemente un transformer, entrenado en precisión bfloat16 y almacenado junto con ocho fragmentos FSDP2 en fp32/AdamW para permitir la reanudación del entrenamiento.

El repositorio no publica una model card funcional ni resultados de evaluación: es un backup de checkpoints (11 directorios de 20,11 GiB cada uno, 237,5 GB en total) destinado a trazabilidad y reproducibilidad de las corridas. Por ello la información disponible sobre contexto, idiomas, cuantizaciones o capacidades es muy limitada, y así debe reflejarse.

Su relevancia es metodológica más que de uso final: permite inspeccionar diferentes configuraciones de entrenamiento (con y sin SFT, annealing, mezclas de datos DOLCI) sobre un mismo tronco de 1,5B, lo que resulta útil para estudios de escalado y estabilidad de recetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no detallada en la información disponible) |
| Parametros totales | 1.500 millones (1,5B, según el nombre del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 y fragmentos fp32/AdamW FSDP2) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (bfloat16 HF weights) + 8 shards FSDP2 fp32/AdamW |

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de un modelo de 1,5B entrenado dentro de la familia de experimentos "unified-training" de Nebius, con checkpoints de Stage-1 guardados como pesos HF en bfloat16 y como ocho shards FSDP2 en fp32/AdamW. Los nombres de los directorios sugieren variantes de la receta: `trunk_272b`, `u2_mixed_434b`, `u2_nosft_432b`, `s2_staged_434b`, `u2a_anneal_434b`, `s2_nosft_fixed3e4_432b` y `s2_nosft_fixed3e4_dolci32m`. La nomenclatura apunta a diferencias en datos (p. ej. 272B frente a 432-434B de tokens o unidades de cómputo), uso o no de SFT, annealing y mezcla de corpus DOLCI a 32M.

No se especifica en la información disponible la arquitectura interna (atención estándar, GQA, SSM, híbrida), la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones técnicas concretas. Cualquier afirmación sobre estos puntos sería una inferencia no verificada.

## Capacidades

- Generación de texto: no confirmada en la información disponible (los checkpoints son de fase 1 y no hay model card de uso).
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (visión, audio, modo thinking): no disponible.
- Reanudación de entrenamiento: sí, gracias a los shards FSDP2 fp32/AdamW incluidos, que permiten retomar el estado del optimizador.

## Casos de uso

- Investigación de recetas de entrenamiento: comparar los distintos checkpoints del repo (`u2_mixed`, `u2_nosft`, `s2_staged`, `anneal`, `dolci32m`) para medir el efecto de cada configuración sobre la pérdida y la calidad, dado que todos parten del mismo tronco de 1,5B.
- Reanudación de entrenamiento en cluster: los shards FSDP2 fp32/AdamW permiten continuar el entrenamiento desde un paso intermedio (por ejemplo `step_0103474`) sin reiniciar el ciclo de optimización.
- Estudios de annealing: el checkpoint `u2a_anneal_434b/step_0103474` permite analizar el impacto de una fase de annealing sobre la perplejidad frente a otros checkpoints en el mismo paso.
- Comparativa con y sin SFT: los pares `u2_mixed` y `u2_nosft` en el mismo paso (`step_0083923` y `step_0103474`) permiten aislar el efecto del ajuste supervisado.
- Auditoría y trazabilidad de experimentos: el archivo actúa como copia de seguridad documentada de las corridas de Nebius entre 2026-12 y 2027-01-01, útil para reproducir resultados publicados.
- Servido experimental para evaluación temprana: los pesos HF en bfloat16 pueden cargarse con bibliotecas estándar (transformers, vLLM) para mediciones de perplejidad o pruebas de generación, siempre que la arquitectura esté soportada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3 GB solo para pesos (1,5B × 2 bytes), más caché KV y overhead; en cuantización 4 bits bajaría a unos 1 GB, pero no se distribuyen pesos cuantizados.
- VRAM para reanudar entrenamiento: los 8 shards FSDP2 fp32/AdamW suponen un consumo elevado; el repo ocupa 237,5 GB en total, por lo que la reanudación requiere almacenamiento y memoria distribuida acorde (varias GPUs).
- GPU recomendadas para inferencia: cualquier GPU con 8 GB o más de VRAM (RTX 3060/4070/4090, A10, L4, A100, H100). El modelo cabe en GPUs de consumo.
- GPU recomendadas para entrenamiento/reanudación: A100 (40/80 GB) o H100 en configuración multi-GPU con FSDP2.
- Opciones de despliegue: transformers para inspección; vLLM o TGI si la arquitectura está soportada; llama.cpp/Ollama solo si se generan conversiones GGUF (no disponibles en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sfanm/sec52-1p5b-stage1-2ep | 1,5B | no disponible | other | HF (archivo) | Checkpoints Stage-1, sin model card de uso |
| Modelos 1,5B abiertos (p. ej. Qwen2.5-1.5B, SmolLM2-1.7B) | ~1,5-1,7B | 32k / 8k según modelo | Apache 2.0 / otros | HF | Modelos finales con benchmarks públicos |
| Otros checkpoints Nebius unified-training | no disponible | no disponible | other | no disponible en la información | Misma familia de experimentos |

La comparativa con modelos abiertos equivalentes es solo orientativa: no hay datos de rendimiento del checkpoint para confrontarlos.

## Limitaciones y advertencias

- Es un checkpoint de fase 1: no hay evidencia de instrucción, alineamiento ni seguridad, por lo que no debe usarse directamente en producción conversacional.
- No se han publicado datos de sesgo, idiomas, contexto ni evaluación; cualquier uso requiere evaluación propia.
- Riesgo de alucinación y salidas incoherentes típico de checkpoints pre-entrenados sin ajuste.
- La licencia "other" no especifica términos: es imprescindible contactar con el autor antes de cualquier uso comercial.
- El repo es un backup de 237,5 GB; la descarga completa es costosa y probablemente solo interese recuperar un checkpoint concreto.
- No se proporciona conversión a GGUF ni pesos cuantizados, por lo que el despliegue en CPU/consumer requiere trabajo adicional.
- No hay información de seguridad, filtrado de contenido ni mitigaciones.
- Los nombres de directorio (p. ej. `434b`, `272b`) no están explicados; su interpretación es especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/sfanm/sec52-1p5b-stage1-2ep
- Model card (README del repo): https://huggingface.co/sfanm/sec52-1p5b-stage1-2ep/blob/main/README.md
- Autor: https://huggingface.co/sfanm
- Nebius (organización mencionada en el README, sin enlace directo en la información disponible): https://huggingface.co/Nebius
