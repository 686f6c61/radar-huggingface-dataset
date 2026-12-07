# WaveCut/Qwen3.8-27B-DSpine-b16-NInfer-v3

## Resumen

Qwen3.8-27B-DSpine-b16-NInfer-v3 es un artefacto de decodificación especulativa (speculative decoding) para el modelo Qwen3.8-27B de Tencent, empaquetado en formato NInfer v3 por el usuario WaveCut. No se trata de un modelo autónomo: es un *drafter* o modelo borrador que propone bloques de tokens que el modelo principal verifica, acelerando la inferencia sin alterar la distribución de salida final. Cada ronda propone hasta 15 tokens que el Qwen3.8-27B subyacente valida, de modo que la respuesta sigue siendo la del modelo grande.

El drafter implementa la técnica DSpine (Zhang et al., "Draft in Parallel, Condition Through Depth: Adjacent Causal Injection for Speculative Decoding", arXiv 2609.36173), que redacta un bloque de 16 posiciones en una sola pasada mediante cinco capas Qwen3 con ventana deslizante de 8.192 tokens. El artefacto pesa 2,27 GiB y está cuantizado en grupos de 8 bits para las proyecciones, con el puente de códigos en BF16.

Es relevante porque permite acelerar la decodificación de un modelo de 27B en hardware de consumo (se reportan 279,5 tok/s en código y 168,5 tok/s en prosa sobre una RTX 5090) manteniendo la fidelidad de la salida. Requiere el runtime NInfer-all compilado desde `master`, ya que las builds estándar de NInfer no leen drafters DSpine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpine drafter (5 capas Qwen3 con ventana deslizante de 8.192 tokens, inyección causal adyacente, puente de códigos de 1.024 dim y rango 512) |
| Parametros totales | 2.025.912.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 8.192 tokens; soporta `--max-context` de hasta 262.144 tokens en el modelo principal |
| Tipos de cuantizacion | Q8 en grupos de 32 con escalas FP16 para proyecciones; BF16 para el puente de códigos y tablas; receta alternativa `dspine_bf16` (todo BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.ninfer` (artefacto NInfer v3, 2.434.027.008 bytes / 2,27 GiB) |

## Arquitectura y entrenamiento

El drafter sigue la arquitectura DSpine descrita en arXiv 2609.36173. Consta de cinco capas Qwen3 con una ventana deslizante de 8.192 tokens que leen los estados ocultos del modelo principal en las capas 1, 16, 31, 46 y 61. Tras cada capa, un puente de códigos (códigos de 1.024 dimensiones, rango 512) escribe en cada posición un mensaje proveniente de la posición anterior, y un refinamiento serial sobre los 16 mejores candidatos de la cabeza encadena los borradores. El drafter toma prestados el embedding de tokens y la cabeza de salida del modelo Qwen3.8-27B, lo que explica que sus 2.025.912.064 parámetros no incluyan esos componentes.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados ni si hubo etapas de RLHF o DPO para el drafter. El autor indica que Tencent construyó el drafter para el modelo base, y que su tasa de aceptación sobre fine-tunes del mismo tamaño y vocabulario (abliterated, HauhauCS, MXFP8-CRACK) no está medida. La conversión a NInfer v3 se realiza con la receta `dspine_q8` desde el checkpoint de Tencent en la revisión `5f54174d301dbca65d9aa4448dc47e56732d9a12`.

## Capacidades

- Decodificación especulativa: propone hasta 15 tokens por ronda que el modelo principal verifica, preservando la distribución de salida.
- Borrador de bloques en paralelo: redacta 16 posiciones en una sola pasada mediante inyección causal adyacente.
- Compatibilidad con muestreo: las peticiones con sampling verifican la propuesta muestreada mediante rejection sampling, al estilo de DFlash2.
- Modo adaptativo: con `--adaptive-mtp` cada ronda redacta `--draft-tokens` o la mitad.
- Cabeza de propuesta alternativa: `--lm-head-draft` toma los 16 candidatos de la cabeza de propuesta del artefacto en lugar de la cabeza completa del modelo.
- Integración con NInfer-all: carga junto a cualquier artefacto NInfer de Qwen3.8-27B del mismo ancho oculto, vocabulario y número de capas.
- No es un modelo generativo autónomo: no produce respuestas por sí mismo, solo borradores para el modelo principal.

## Casos de uso

- Aceleración de inferencia en producción: desplegar el drafter junto al Qwen3.8-27B en `ninfer-serve` con `--spec dspine --draft-model` para aumentar el throughput de generación manteniendo la calidad del modelo grande.
- Servicio de código de baja latencia: usar `--draft-tokens 15` en respuestas largas de código, donde la medición del autor muestra que 15 borradores rinden mejor que 7.
- Generación de prosa interactiva: configurar `--draft-tokens 7` para respuestas de prosa, donde el autor midió 168,5 tok/s frente a 155,3 tok/s de la variante BF16.
- Despliegue en GPU de consumo: ejecutar el par drafter + modelo en una RTX 5090 con ventana de 16.384 tokens y KV en `bf16`, dejando 2,7 GiB menos libres que sin drafter.
- Servicio multi-petición con razonamiento: con ocho peticiones de razonamiento simultáneas, 7 borradores rinden más que 15; combinable con `--adaptive-mtp` para ajustar dinámicamente.
- Contexto largo: mantener la ventana completa de 262.144 tokens del modelo principal usando KV `rk4v4` o `rk8v4`, con el drafter añadiendo su propio anillo de claves y valores (160 MiB a 8.192 tokens de ventana).
- Evaluación comparativa de técnicas de decodificación especulativa: medir DSpine frente a DFlash2 y MTP en el mismo hardware, dado que el autor reporta el consumo de VRAM de cada alternativa.

## Benchmarks y rendimiento

| Escenario | DSpine Q8 | DSpine BF16 | Sin drafter (referencia) |
|---|---|---|---|
| Código, RTX 5090, 7 borradores | 279,5 tok/s | 254,1 tok/s | no disponible |
| Prosa, RTX 5090, 7 borradores | 168,5 tok/s | 155,3 tok/s | no disponible |
| Tokens aceptados por ronda (cabeza completa) | 5,43 | no disponible | no aplica |
| Tokens aceptados por ronda (`--lm-head-draft`) | 5,14 | no disponible | no aplica |
| VRAM adicional tras arranque (RTX 5090) | 2,7 GiB menos libres | no disponible | DFlash2: 2,5 GiB; MTP: 0,8 GiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, ya que el artefacto es un drafter y no un modelo evaluable de forma independiente.

## Requisitos de hardware

- VRAM del drafter: 2,27 GiB de pesos en la primera GPU del modelo.
- Tabla derivada de la cabeza de salida: 242,5 MiB (BF16, 512 × 248.320) generada al cargar.
- Anillo de claves y valores por petición: 160 MiB con ventana de 8.192 tokens; 40 MiB hasta 2.032 tokens y 80 MiB hasta 4.080 tokens.
- GPU probada: RTX 5090 con ventana de 16.384 tokens, KV `bf16` y una petición; deja 2,7 GiB menos libres que sin drafter.
- Contexto completo: la ventana de 262.144 tokens cabe usando KV `rk4v4` o `rk8v4`.
- Runtime: NInfer-all compilado desde `master` (DSpine disponible desde el PR #341); las builds estándar de NInfer no leen drafters DSpine.
- Throughput medido: 279,5 tok/s en código y 168,5 tok/s en prosa con 7 borradores en RTX 5090.
- Restricción de compatibilidad: NInfer rechaza el drafter junto a un modelo de distinto ancho oculto, vocabulario o número de capas.

## Comparativa con modelos similares

| Drafter | Técnica | VRAM adicional (RTX 5090) | Throughput relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSpine-b16 (este artefacto) | DSpine, bloque de 16 posiciones | 2,7 GiB menos libres | 279,5 tok/s (código) | apache-2.0 | Hugging Face, NInfer-all `master` |
| DFlash2 | Decodificación especulativa con rejection sampling | 2,5 GiB menos libres | no disponible | no disponible | no disponible |
| MTP | Multi-token prediction | 0,8 GiB menos libres | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre DSpine, DFlash2 y MTP más allá del consumo de VRAM reportado por el autor.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el Qwen3.8-27B principal no genera respuestas; solo produce borradores que el modelo verifica.
- Requiere NInfer-all desde `master`: las builds estándar de NInfer no leen drafters DSpine, lo que limita el despliegue a esa distribución.
- Compatibilidad estricta: rechaza cargarse junto a modelos con distinto ancho oculto, vocabulario o número de capas.
- Aceptación en fine-tunes no medida: el drafter se construyó para el modelo base; su tasa de aceptación en fine-tunes del mismo tamaño y vocabulario es desconocida.
- Consumo de VRAM no trivial: 2,27 GiB de pesos más 242,5 MiB de tabla más 160 MiB de KV por petición, lo que puede ser problemático en GPUs con poca memoria.
- Sin datos de sesgos ni alucinación: al no ser un modelo generativo independiente, no aplican evaluaciones de sesgo propias, pero hereda los del modelo principal.
- Idiomas no especificados: la model card no declara idiomas soportados.
- Sin benchmarks de calidad publicados: no hay métricas de MMLU, HumanEval ni GSM8K para este artefacto.
- Dependencia de la revisión del checkpoint: la conversión se realizó sobre una revisión concreta del modelo base; otras revisiones pueden no ser compatibles.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Qwen3.8-27B-DSpine-b16-NInfer-v3
- Modelo base (drafter de Tencent): https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Artefacto NInfer oficial del modelo: https://huggingface.co/neroued/Qwen3.8-27B-NInfer
- Artefacto GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-v3
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Pull request DSpine en NInfer-all: https://github.com/iamwavecut/ninfer-all/pull/341
- Paper DSpine: https://arxiv.org/abs/2609.36173
- Contacto del autor: https://selit.ski/#contact
