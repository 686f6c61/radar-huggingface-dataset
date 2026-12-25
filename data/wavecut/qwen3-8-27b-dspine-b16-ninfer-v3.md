# WaveCut/Qwen3.8-27B-DSpine-b16-NInfer-v3

## Resumen

Qwen3.8-27B-DSpine-b16-NInfer-v3 es un artefacto de decodificación especulativa (drafter) para el modelo Qwen3.8-27B de Tencent, empaquetado por WaveCut para el motor de inferencia NInfer en su variante NInfer-all. No es un modelo autónomo: cada ronda propone hasta 15 tokens que el modelo Qwen3.8-27B verifica, de modo que la respuesta final sigue siendo la del modelo base. Su función es acelerar la generación sin alterar la distribución de salida del modelo principal.

El drafter emplea la arquitectura DSpine (Zhang et al., arXiv 2609.36173), que redacta un bloque de 16 posiciones en una sola pasada mediante cinco capas Qwen3 con ventana deslizante de 8.192 tokens, causalidad interna al bloque, puentes de código de dimensión 1.024 (rango 512) y un refinamiento serial sobre los 16 mejores candidatos de la cabeza de salida. Cuenta con 2.025.912.064 parámetros y reutiliza el embedding de tokens y la cabeza de salida del modelo base.

El artefacto se distribuye como un único fichero `.ninfer` de 2,4 GB (2,27 GiB) con cuantización Q8 en las proyecciones de capa y feature (grupos de 32 con escalas FP16) y BF16 en el puente de código. Es relevante porque permite reducir la latencia de decodificación de Qwen3.8-27B en GPUs consumer, siempre que se use el fork NInfer-all, ya que el NInfer upstream no lee drafters DSpine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (5 capas Qwen3 como drafter DSpine) con ventana deslizante de 8.192 tokens, inyección causal entre posiciones y refinamiento serial de candidatos |
| Parametros totales | 2.025.912.064 |
| Parametros activos | No es MoE |
| Longitud de contexto | 8.192 tokens (ventana deslizante del drafter); el contexto efectivo lo determina el modelo base Qwen3.8-27B |
| Tipos de cuantizacion | Q8 (grupos de 32, escalas FP16) en proyecciones de capa y feature; BF16 en puente de código y tablas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (v3), fichero único de 2.434.027.008 bytes (2,27 GiB) |

## Arquitectura y entrenamiento

DSpine ("Draft in Parallel, Condition Through Depth: Adjacent Causal Injection for Speculative Decoding", arXiv 2609.36173) redacta un bloque de 16 posiciones en una sola pasada. El drafter lee los estados ocultos del modelo base en las capas 1, 16, 31, 46 y 61. Tras cada capa, un puente de código (códigos de dimensión 1.024, rango 512) inyecta en cada posición un mensaje procedente de la posición anterior, manteniendo la causalidad dentro del bloque. Una fase de refinamiento serial recorre los 16 mejores candidatos de la cabeza de salida para encadenar los borradores.

El artefacto no se ha entrenado desde cero: es una conversión de `tencent/Qwen3.8-27B-DSpine-b16` en la revisión `5f54174d301dbca65d9aa4448dc47e56732d9a12` mediante la receta `dspine_q8` del conversor de NInfer-all. En cada ronda de decodificación especulativa el drafter propone hasta 15 tokens que el modelo Qwen3.8-27B verifica; la corrección de rechazo garantiza que la salida final sea la del modelo base. La receta `dspine_bf16` (4.056.043.008 bytes) fue descartada porque, con siete borradores en una RTX 5090, decodificó un 9,1 % y un 7,8 % más lento en respuestas de código y prosa (254,1 y 155,3 tok/s frente a 279,5 y 168,5 tok/s en la misma sesión), sin mejorar el número de tokens aceptados por ronda.

## Capacidades

- Decodificación especulativa en bloque: propone hasta 15 tokens por ronda, redactando 16 posiciones en una pasada.
- Verificación garantizada: el modelo Qwen3.8-27B verifica cada propuesta, por lo que la distribución de salida permanece inalterada.
- Compatibilidad con artefactos NInfer de Qwen3.8-27B del mismo tamaño, vocabulario y número de capas, incluidos `neroued/Qwen3.8-27B-NInfer` (groupwise-int oficial) y `WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all`.
- Causalidad interna al bloque mediante inyección adyacente entre posiciones y puentes de código.
- Refinamiento serial sobre los 16 mejores candidatos de la cabeza de salida.
- No tiene capacidades generativas propias: no es un modelo de chat, código ni razonamiento autónomo.

## Casos de uso

- Aceleración de servicios de chat con Qwen3.8-27B: colocando el drafter junto al modelo base en NInfer-all, cada petición puede decodificar varios tokens por paso de verificación, reduciendo la latencia percibida en conversaciones multi-turno.
- Generación de código en entornos interactivos (asistentes de IDE, autocompletado): el emparejamiento con el artefacto groupwise-int oficial de Qwen3.8-27B permite mantener la calidad del modelo base y aumentar el throughput en carga de código.
- Despliegue en GPUs consumer: el artefacto Q8 ocupa 2,27 GiB, lo que lo hace viable junto a cuantizaciones agresivas del modelo base (por ejemplo, IQ3_S) en tarjetas como la RTX 5090.
- Evaluación de técnicas de decodificación especulativa: útil para investigadores que comparan el número de tokens aceptados por ronda y el coste de verificación con DSpine frente a otros drafters.
- Servido por lotes de textos largos en prosa: reduce el número de pasos de decodificación cuando el drafter mantiene tasas de aceptación estables en dominios distintos del código.
- Pruebas de integración de pipelines NInfer: sirve para validar la carga conjunta de modelo y drafter con `--spec dspine --draft-model` en entornos de desarrollo.

## Benchmarks y rendimiento

La model card no publica tablas de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). El único dato medido disponible es el rendimiento de decodificación en una RTX 5090 con siete borradores:

| Metrica | Q8 (.ninfer v3) | BF16 (descartado) |
|---|---|---|
| Tokens aceptados por ronda | Igual en ambas recetas | Igual en ambas recetas |
| Velocidad en codigo (tok/s) | 279,5 | 254,1 |
| Velocidad en prosa (tok/s) | 168,5 | 155,3 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM adicional para el drafter: 2,27 GiB en cuantización Q8, más el espacio de los estados intermedios y las tablas del puente de código en BF16.
- Dispositivo de referencia: el autor midió en una RTX 5090 con siete borradores, obteniendo 279,5 tok/s en código y 168,5 tok/s en prosa.
- GPUs compatibles: cualquier GPU que ejecute NInfer-all con el modelo base Qwen3.8-27B; el autor distribuye imágenes Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y `cuda12.9` para Pascal y Volta.
- Cabe en GPU consumer si el modelo base también cabe; el drafter por sí solo es compatible con tarjetas de gama media-alta.
- Opciones de despliegue: exclusivamente NInfer-all (build de `master`, con DSpine desde el PR #341). No hay soporte en NInfer upstream, vLLM, llama.cpp, Ollama ni TGI.
- Latencia: no disponible más allá de los datos de la RTX 5090.

## Comparativa con modelos similares

| Drafter | Parametros | Contexto | Licencia | Motor compatible |
|---|---|---|---|---|
| Qwen3.8-27B-DSpine-b16-NInfer-v3 | 2.025.912.064 | 8.192 (ventana deslizante) | Apache 2.0 | NInfer-all (master) |
| Qwen3.8-27B-DSpine-b16 (original de Tencent) | No disponible en la información proporcionada | No disponible | No disponible | NInfer-all |
| Otros drafters DSpine para Qwen3.8-27B | No disponible | No disponible | No disponible | NInfer-all |

No se dispone de alternativas comparables publicadas en la información facilitada.

## Limitaciones y advertencias

- No es un modelo independiente: no genera respuestas por sí solo ni debe usarse sin el modelo base Qwen3.8-27B.
- Compatibilidad estricta: NInfer rechaza el drafter si el modelo base difiere en anchura oculta, vocabulario o número de capas.
- Motor obligatorio: solo funciona con NInfer-all; el NInfer upstream no lee drafters DSpine.
- Fine-tunes: Tencent entrenó el drafter para el modelo base; su tasa de aceptación sobre fine-tunes (abliterados, HauhauCS, MXFP8-CRACK) no está medida.
- Rendimiento dependiente del dominio: la velocidad se midió únicamente en una RTX 5090 y con dos dominios (código y prosa); no hay datos para otras GPUs ni idiomas.
- Licencia Apache 2.0 en el artefacto; las condiciones de la licencia del modelo base (Qwen3.8-27B) deben revisarse por separado.
- El autor advierte de que el proyecto NInfer-all depende de financiación y compute para sostener rentas de GPU, lo que afecta a la continuidad del mantenimiento.
- Riesgo de alucinación: el drafter no introduce alucinaciones propias, ya que el modelo base valida cada token, pero el riesgo del modelo base no cambia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-27B-DSpine-b16-NInfer-v3
- Modelo base original: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Paper DSpine: https://arxiv.org/abs/2609.36173
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all: https://github.com/iamwavecut/ninfer-all
- Pull request DSpine en NInfer-all: https://github.com/iamwavecut/ninfer-all/pull/341
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Artefacto groupwise-int oficial: https://huggingface.co/neroued/Qwen3.8-27B-NInfer
- Artefacto IQ3_S de WaveCut: https://huggingface.co/WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all
- Contacto del autor (patrocinio): https://selit.ski/#contact
