# ponzles/Qwen4-35B-A3B-DFlash2-Q4_K_M-MIX-GGUF

## Resumen

Qwen4-35B-A3B-DFlash2-Q4_K_M-MIX-GGUF es una cuantizacion en formato GGUF de un modelo base de la familia Qwen4 con arquitectura Mixture of Experts (MoE), publicado por el usuario ponzles en Hugging Face. El modelo base, RadixArk/Qwen4-35B-A3B-Dflash2, es un modelo de 35 mil millones de parametros totales con aproximadamente 3 mil millones de parametros activos por token, y esta etiquetado como modelo de borrador (draft model) para decodificacion especulativa. Esta version concreta aplica una cuantizacion Q4_K_M en un empaquetado "MIX", pensada para su uso en llama.cpp y LM Studio.

La relevancia de esta ficha radica en que combina dos tendencias actuales del ecosistema open source: los modelos MoE de gran tamano con pocos parametros activos, que ofrecen un buen equilibrio entre calidad y coste de inferencia, y la decodificacion especulativa, que acelera la generacion al usar un modelo pequeno como borrador y uno grande como verificador. Al estar cuantizado a 4 bits, el modelo puede desplegarse en hardware de consumo, aunque el repo ocupa 1,7 GB, un tamano muy inferior al esperado para 35B parametros, lo que sugiere que los pesos publicados corresponden probablemente a un subconjunto o a un empaquetado parcial.

La informacion disponible es limitada: no hay datos de benchmarks, idiomas ni detalles de entrenamiento en la model card, que esta dominada por estilos CSS. Por tanto, esta ficha distingue explicitamente entre lo que se puede afirmar con certeza y lo que queda como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la nomenclatura A3B del modelo base |
| Parametros totales | 35B (segun nombre del modelo); metadatos del Hub indican 395.158.784 parametros en los pesos publicados |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits, mezcla de precision por tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | RadixArk/Qwen4-35B-A3B-Dflash2 |
| Uso previsto | Draft model para decodificacion especulativa, generacion de texto |
| Tamano del repo | 1,7 GB |
| Descargas | 6744 |
| Fecha de creacion | 2026-12-05 |

## Arquitectura y entrenamiento

El modelo base sigue la nomenclatura de la familia Qwen4, con un diseno MoE de 35B parametros totales y aproximadamente 3B activos por token. El sufijo "DFlash2" y la etiqueta "speculative-decoding" indican que el modelo esta orientado a actuar como modelo borrador en esquemas de decodificacion especulativa, donde un modelo pequeno propone tokens que un modelo mayor verifica. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card no los detalla.

La innovacion principal de esta publicacion es la cuantizacion Q4_K_M en un empaquetado "MIX", que combina precisiones por tensor para reducir el tamano manteniendo la calidad. El repo de 1,7 GB es notablemente pequeno para un modelo de 35B, lo que sugiere que los pesos publicados no corresponden al modelo completo o que se trata de un subconjunto (por ejemplo, solo las capas del draft model). Esta discrepancia debe tenerse en cuenta antes de usarlo en produccion.

## Capacidades

- Generacion de texto conversacional, segun el tag "conversational".
- Actuacion como modelo borrador en decodificacion especulativa, segun los tags "speculative-decoding" y "draft-model".
- Compatibilidad con llama.cpp y LM Studio para inferencia local.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Aceleracion de inferencia con decodificacion especulativa: el modelo puede usarse como borrador que propone tokens rapidamente, verificados por un modelo mayor, reduciendo la latencia en pipelines de generacion de texto.
- Despliegue local en estaciones de trabajo: al estar cuantizado a Q4_K_M y ocupar 1,7 GB, puede cargarse en llama.cpp o LM Studio en equipos con recursos moderados.
- Prototipado rapido de asistentes conversacionales: su naturaleza conversacional permite integrarlo en demos de chat sin infraestructura de GPU dedicada.
- Evaluacion de la familia Qwen4 MoE: sirve para probar el comportamiento de un MoE de 35B/3B activos en entornos con limitaciones de VRAM.
- Integracion en pipelines de CI/CD para generacion de texto auxiliar: su formato GGUF y compatibilidad con endpoints facilitan su inclusion en flujos automatizados.
- Investigacion sobre cuantizacion y decodificacion especulativa: el empaquetado MIX y la cuantizacion Q4_K_M son utiles para estudiar el impacto de la precision reducida en la calidad del borrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repo ocupa 1,7 GB, por lo que la huella de memoria de los pesos publicados es reducida, pero un modelo de 35B completo en Q4_K_M requeriria aproximadamente 20 GB.
- GPU recomendadas: no disponible. Para un modelo de 35B en Q4 se recomienda al menos 24 GB de VRAM (RTX 3090/4090, A100, H100), pero esta recomendacion es generica y no procede de la model card.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repo, en GPUs con 8-24 GB, aunque no hay confirmacion oficial.
- Opciones de despliegue: llama.cpp, LM Studio, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ponzles/Qwen4-35B-A3B-DFlash2-Q4_K_M-MIX-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Cuantizado Q4_K_M, draft model |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Modelo base sin cuantizar |
| Otros MoE de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

No se dispone de informacion suficiente para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no proporciona informacion sobre sesgos, composicion del dataset ni evaluaciones de seguridad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen.
- El repo de 1,7 GB es inconsistente con un modelo de 35B completo en Q4_K_M (que rondaria los 20 GB), por lo que los pesos publicados podrian ser un subconjunto; verificar antes de usar en produccion.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita su uso en tareas que requieran ventanas largas.
- No se dispone de informacion sobre idiomas soportados; el rendimiento en castellano es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de un modelo base, deben respetarse tambien las condiciones del modelo original.
- El modelo esta pensado como draft model; su uso como modelo principal de generacion no esta validado por la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ponzles/Qwen4-35B-A3B-DFlash2-Q4_K_M-MIX-GGUF
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
