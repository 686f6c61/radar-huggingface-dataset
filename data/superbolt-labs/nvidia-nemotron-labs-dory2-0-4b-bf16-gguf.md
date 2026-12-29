# superbolt-labs/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-GGUF

## Resumen

SuperBolt Labs publica una familia de cuantizaciones GGUF dinámicas del modelo NVIDIA Nemotron Labs Dory 2.0 4B (base en BF16), un transformer con bucles recurrentes ("looped transformer") de aproximadamente 4.116 millones de parámetros. La particularidad de esta familia es que las cuantizaciones son conscientes del número de bucles (`num_loops`), manteniendo en precisión alta los tensores de condicionamiento global, los adaptadores por capa y las compuertas de decaimiento, además de incluir un borrador de autodecodificación especulativa (`k=1`) emparejado con el objetivo (`k=3`).

El paquete ofrece seis niveles de cuantización que van de 2,36 GiB a 4,09 GiB, con métricas de divergencia KL verificadas frente a la referencia BF16 (0,00079 nats en `SB-Q8_0`) y un conteo elástico de bucles que se puede cambiar en tiempo de ejecución sin volver a descargar el modelo. Se distribuye en formato GGUF listo para `llama.cpp` y `llama-server`, con recetas de despliegue publicadas en el repositorio de SuperBolt Labs.

Su relevancia actual está en que combina dos técnicas poco habituales en un modelo de 4B: la arquitectura con capas recurrentes desplegadas en hasta 100 capas "virtuales" y la decodificación especulativa integrada, con incrementos medidos de hasta el 34 % en hardware limitado por ancho de banda (DGX Spark GB10).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles recurrentes (looped transformer) y malla híbrida SSM/atención; por defecto `k=3` bucles que despliegan 100 capas virtuales (14 de entrada + 24×3 recurrentes + 14 de salida) |
| Parametros totales | 4.116.202.816 (4,116B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No indicada de forma explícita; el modelo citado en la model card alcanza hasta ~1,07M tokens con KV en Q8_0 (según tabla de disponibilidad de KV) |
| Tipos de cuantizacion | SB-Q8_0, SB-Q6_K_XL, SB-Q5_K_XL, SB-Q4_K_XL, SB-IQ4_XS, SB-Q3_K_XL (dinámicas con imatrix); borrador `k=1` en IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base NVIDIA Nemotron Labs Dory 2.0 4B emplea una arquitectura de transformer con bucles recurrentes: una pila de bloques recurrentes (indicada como bloque 14..37) se ejecuta repetidamente `k` veces sobre los estados ocultos, de modo que con `k=3` se materializan 100 capas lógicas. Incluye seis capas de atención completa global (índices 5, 13, 19, 26, 33 y 42) y componentes híbridos de tipo SSM con compuertas de decaimiento (`ssm_alpha`/`ssm_beta`), además de condicionamiento global por número de bucle (`loop_*`) y compuertas `loop_adapter_gate`.

Las cuantizaciones de SuperBolt Labs aplican precisión dinámica dependiente del bucle: mantienen los tensores globales `loop_*` y `loop_adapter_gate` en BF16 completo, protegen los adaptadores por capa, `state_update` y las compuertas SSM en Q8_0/Q6_K, y promueven las proyecciones `ssm_out` del bloque recurrente y las capas de atención completa. El número de bucles se puede sobrescribir en tiempo de ejecución con `--override-kv dory2.num_loops=int:1|2|3|4`.

La model card no detalla el volumen de tokens de entrenamiento ni si hubo RLHF o DPO. Se documenta que las cuantizaciones se eligieron con calibración imatrix y verificación KLD sobre cinco dominios disjuntos (`agentic_coding`, `math_reasoning`, `tool_use`, `deep_long_context`, `broad_chat`).

## Capacidades

- Generación de texto conversacional en modo `text-generation`.
- Decodificación especulativa nativa con borrador `k=1` emparejado (`--spec-type draft-simple --spec-draft-n-max 4`), con tasas de aceptación medidas de hasta el 90,1 % en `SB-Q8_0`.
- Número de bucles elástico en tiempo de ejecución (`k=1` a `k=4`), lo que permite intercambiar velocidad por calidad sin redescargar.
- Capacidades orientadas a dominios agénticos, matemáticas, uso de herramientas y contexto largo, según la evaluación 5-domain KLD del autor.
- Funcionamiento con `llama.cpp` y `llama-server`, con recetas de lanzamiento publicadas.
- Malla híbrida con componentes SSM/atención global que favorece el manejo de secuencias largas.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Despliegue en hardware de ancho de banda limitado (DGX Spark GB10): emparejando `SB-Q8_0` con el borrador `k=1`, se alcanzan 38,5 tok/s frente a 28,7 tok/s sin especulación, con calidad casi sin pérdida (KLD 0,00079).
- Inferencia local en GPU de consumo: las variantes `SB-IQ4_XS` (2,52 GiB) y `SB-Q3_K_XL` (2,36 GiB) caben en tarjetas de 8 GB o menos con contexto amplio y ofrecen hasta 145 tok/s en RTX 5090 nativo.
- Servicio de chat conversacional multi-turno: la ventana de contexto de hasta ~1,07M tokens (con KV en Q8_0 y presupuesto de 32 GB) permite mantener conversaciones muy largas sin truncar.
- Evaluación comparativa de calidad de cuantizaciones: la tabla con KLD medio, Top-1 % y disponibilidad de KV sirve para decidir el equilibrio tamaño/calidad en pipelines de investigación.
- Uso como objetivo de decodificación especulativa en servidores `llama-server`: se puede configurar con `--spec-type draft-simple --spec-draft-n-max 4` para reducir latencia por token sin degradar la distribución del modelo.
- Integración en pipelines agénticos y de generación de código atenidos a tool calling: aunque los benchmarks estándar no están publicados, los dominios evaluados (`agentic_coding`, `tool_use`) indican idoneidad para tareas de uso de herramientas.
- Prototipado de razonamiento matemático y de contexto largo en entornos con VRAM limitada: la variante `SB-Q6_K_XL` (3,42 GiB) mantiene Top-1 % del 98,37 % cercano al de Q8_0 con menor huella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona métricas internas de fidelidad a la referencia BF16 y rendimiento en hardware:

| GGUF | Tamano | KLD medio | Top-1 % | RTX 5090 nativo (tok/s) | DGX Spark GB10 base/spec (tok/s) | Aceptacion `k=1` | KV Q8_0 (8G / 32G+draft) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SB-Q8_0 | 4,09 GiB | 0,00079 | 98,82 % | 114,4 (62,9 spec · 5.863 pp) | 28,7 / 38,5 (1.872 pp) | 90,1 % | 124K / 1,00M |
| SB-Q6_K_XL | 3,42 GiB | 0,00205 | 98,37 % | 124,1 (56,8 spec · 5.526 pp) | 32,1 / 34,8 (1.669 pp) | 77,4 % | 151K / 1,03M |
| SB-Q5_K_XL | 3,11 GiB | 0,00432 | 97,74 % | 130,5 (55,5 spec · 5.681 pp) | 34,7 / 36,8 (1.744 pp) | 79,8 % | 164K / 1,04M |
| SB-Q4_K_XL | 2,81 GiB | 0,01153 | 95,82 % | 136,3 (60,1 spec · 5.661 pp) | 37,0 / 36,4 (1.740 pp) | 78,8 % | 176K / 1,06M |
| SB-IQ4_XS | 2,52 GiB | 0,01864 | 95,44 % | 145,7 (74,1 spec · 5.939 pp) | 42,6 / 39,9 (1.854 pp) | 82,1 % | 187K / 1,07M |
| SB-Q3_K_XL | 2,36 GiB | 0,03980 | 93,20 % | 136,3 (64,9 spec · 5.681 pp) | 40,3 / no disponible | no disponible | no disponible |

## Requisitos de hardware

- FP16/BF16 (referencia): 7,68 GiB; las cuantizaciones van de 2,36 GiB (Q3_K_XL) a 4,09 GiB (Q8_0).
- VRAM adicional para KV: con KV en Q8_0, los requisitos permiten hasta 124K–187K tokens con 8 GB y entre ~1,00M y ~1,07M tokens con 32 GB + borrador.
- GPU recomendadas: RTX 5090 (1,79 TB/s) para máxima velocidad nativa (114–146 tok/s generación, ~5.400–5.939 tok/s pp2048); DGX Spark GB10 (273 GB/s) donde la especulación aporta hasta +34 %.
- Cabe en GPU de consumo: sí, todas las variantes caben en tarjetas de 8 GB o superiores (la cuantización más pequeña ocupa 2,36 GiB).
- Despliegue: `llama.cpp` (`llama-server`), recetas de SuperBolt Labs; opciones genéricas como vLLM, TGI o Ollama no están documentadas para esta arquitectura en la información disponible.
- Latencia/throughput: se reportan 114–146 tok/s nativo en RTX 5090 y 28,7–42,6 tok/s en DGX Spark GB10 según variante y especulación.

## Comparativa con modelos similares

No hay en la información disponible datos de modelos comparables de la misma categoría (llama.cpp/nemotron-labs/Dory2 con cuantizaciones dinámicas loop-aware). No disponible.

## Limitaciones y advertencias

- No hay datos sobre sesgos conocidos ni sobre tendencia a la alucinación en la model card.
- No se listan idiomas soportados: la evaluación multilingüe no está documentada.
- En RTX 5090 la decodificación especulativa con dos modelos ralentiza respecto a `k=3` nativo (55–86 tok/s frente a 114–146 tok/s) por el coste de reversión del estado recurrente; se recomienda usar `k=3` nativo en ese hardware hasta que `llama.cpp` incorpore autospeculación con un solo conjunto de pesos.
- La licencia es OpenMDW-1.1 ("other"); verificarla antes de uso comercial, aunque la model card la enlaza en openmdw.ai.
- El comportamiento de la cuantización depende del número de bucles configurado; cambiar `dory2.num_loops` altera el equilibrio tamaño/calidad y debe re-evaluarse.
- No hay benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparación objetiva con otros modelos; la evaluación del autor se limita a KLD y Top-1 frente a BF16.
- La cuantización `SB-Q3_K_XL` presenta la mayor KLD (0,03980) y Top-1 % del 93,20 %; su uso en producción conlleva mayor riesgo de degradación.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Colección SuperBolt Labs de la familia: https://huggingface.co/collections/superbolt-labs/nvidia-nemotron-labs-dory20-4b-6b2afc74a8f48b1cb26d6a37
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
