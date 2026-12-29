# RockTheBoat/poziomka-instruct-Run15-PowerOPD-a10-90

## Resumen

Poziomka Instruct · Run15-PowerOPD-a10-90 es un modelo experimental de tipo MoE (mixture of experts) en polaco, publicado por el usuario RockTheBoat en el Hub de Hugging Face. Se trata de un fine-tuning derivado del modelo base `cpral/poziomka_instruct_eksperyment_bieg15_5214` mediante destilación de conocimiento con una variante denominada PowerOPD (alpha 10), aplicada durante 90 pasos sobre el Run15.

El modelo cuenta con aproximadamente 4.120 millones de parámetros totales según los metadatos del Hub y un tamaño de repositorio de 8,2 GB en formato safetensors con código personalizado (`bailing_moe`). Su interés es fundamentalmente experimental: no hay métricas de评测 publicadas, descargas ni licencia declarada, y la model card remite al código de entrenamiento en GitHub y advierte de revisar el código antes de confiar en `trust_remote_code`. Está pensado para investigación sobre destilación de modelos MoE en contextos de bajo presupuesto de cómputo (90 pasos de ajuste).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (`bailing_moe`, con código personalizado) |
| Parametros totales | 4.119.797.632 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | no disponible |
| Formato de pesos | safetensors (8,2 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia `bailing_moe`, una arquitectura de mezcla de expertos implementada con código personalizado que debe cargarse mediante `trust_remote_code`. Los metadatos del Hub indican que el modelo procede de un fine-tuning del checkpoint `cpral/poziomka_instruct_eksperyment_bieg15_5214` (Run15), sobre el que se aplicó un procedimiento de destilación de conocimiento llamado PowerOPD en su variante "sampled-token" con alpha 10 durante 90 pasos.

La model card es mínima y no detalla la composición del dataset de entrenamiento, el número de tokens procesados, si se empleó RLHF/DPO ni innovaciones técnicas concretas más allá del propio esquema PowerOPD. El código de entrenamiento está enlazado en el repositorio `adamo1139/OPRD-Link` de GitHub, que el autor recomienda revisar antes de habilitar la ejecución de código remoto. No se dispone de información sobre el número de expertos, su granularidad ni el mecanismo de enrutamiento.

## Capacidades

- Generación de texto en polaco (único idioma declarado en las etiquetas).
- Comportamiento "instruct" heredado del modelo base, orientado a seguir instrucciones.
- El procedimiento de destilación sugiere capacidad de imitar el comportamiento de un modelo profesor, aunque no se documentan detalles.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No se documenta capacidad multilingüe más allá del polaco.

## Casos de uso

- Evaluación de investigación sobre destilación MoE: el modelo sirve como punto de referencia para experimentos sobre PowerOPD y comparar el efecto de 90 pasos de ajuste sobre el checkpoint base.
- Ajuste fino posterior con datos propios en polaco: al estar basado en un instruct polaco y pesar ~4,1 B parámetros totales, puede ser un punto de partida para tareas de generación de texto específicas en ese idioma.
- Reproducción de entrenamiento: el código de `adamo1139/OPRD-Link` permite replicar el pipeline PowerOPD sobre otros checkpoints de la familia Poziomka.
- Estudio de cuantización y despliegue de MoE pequeños: el tamaño del repo (8,2 GB) permite experimentar con carga en GPUs de gama media en formato bfloat16 o cuantizado.
- Benchmarking interno de robustez en polaco: útil como baseline experimental ante modelos similares, aunque sin garantías de calidad por la falta de métricas.
- Análisis de riesgos de `trust_remote_code`: el modelo es un caso práctico para revisar cómo se cargan arquitecturas MoE personalizadas en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~8,2 GB para los pesos en safetensors a precisión completa (bf16/fp16 según el checkpoint original). No se dispone de ficheros GGUF ni cuantizaciones publicadas.
- GPU recomendadas: cualquier GPU con ≥12 GB de VRAM para inferencia en bf16 (RTX 3060 12 GB, RTX 4070, RTX 4090, A10, A100).
- En GPU consumer: cabe en tarjetas con 12-16 GB en fp16/bf16; en cuantizaciones de 8 o 4 bits (no publicadas) podría entrar en 6-8 GB, pero habría que cuantizarlo uno mismo.
- Opciones de despliegue: requiere soporte de `bailing_moe` con `trust_remote_code=True`; no hay información sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI. En principio, requiere transformers o un runtime que admita el código personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Poziomka Instruct · Run15-PowerOPD-a10-90 | 4,12 B totales (MoE) | no disponible | no disponible | Hub, experimental |
| `cpral/poziomka_instruct_eksperyment_bieg15_5214` | no disponible | no disponible | no disponible | Hub (base del modelo) |
| Alternativas MoE open en polaco | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con modelos comparables.

## Limitaciones y advertencias

- Modelo experimental: no hay benchmarks, descargas ni likes; su calidad no está validada.
- Licencia no disponible: no se conocen los términos de uso, incluido el uso comercial; conviene consultar la licencia del modelo base `cpral/poziomka_instruct_eksperyment_bieg15_5214`.
- Requiere `trust_remote_code`, con el riesgo de seguridad que implica ejecutar código no auditado; el autor recomienda revisar el código antes de habilitarlo.
- Idioma limitado al polaco; rendimiento en castellano u otros idiomas no documentado.
- Riesgo de alucinación desconocido al no existir evaluaciones publicadas.
- Longitud de contexto y número de parámetros activos no disponibles; esto dificulta estimar costes reales de inferencia.
- Entrenamiento muy corto (90 pasos): es razonable esperar cambios limitados respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-Run15-PowerOPD-a10-90
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
- Código de entrenamiento: https://github.com/adamo1139/OPRD-Link
