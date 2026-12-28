# zenlm/zen5-pro-gguf

## Resumen
Zen 5 Pro · GGUF es una ficha de especificación (listing de documentación) publicada por Zen LM, proyecto co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation. El repositorio **no contiene pesos `.gguf` descargables** en su revisión actual: el propio autor indica que la publicación de pesos está pendiente de completar la alineación canónica a 16 bits BF16 y una recepción independiente `hanzo-gate` de 12/12 PASS. El tamaño del repositorio (604,1 GB) no corresponde a pesos publicados según la model card.

La model card identifica DeepSeek-V4-Flash como referencia upstream de esta especificación y no reporta ni pesos GGUF alineados ni recepción Blind SEI para este listing. Zen 5 Pro se sitúa dentro de la línea Zen 1–8 de Zen LM, donde la release descargable de la generación Zen 5 es **Zen 5 Nano 9B** (`zenlm/zen5`, MLX 4-bit, 9,39 GB, Blind SEI v1.0 = 25,51). Es relevante ahora porque permite consultar la especificación declarada y el linaje de releases Apache-2.0 de Zen LM, pero **no** ofrece artefactos ejecutables para evaluación de un modelo "Pro".

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (la model card describe la generación Zen 5 como "9B Nano hybrid GDN + MoE specs"; no detalla la arquitectura de Zen 5 Pro) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (formato declarado en el ID del repositorio; sin ficheros de pesos publicados); no disponible el detalle de tipos de cuantización |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (atribuciones upstream en el fichero `NOTICE`) |
| Formato de pesos | GGUF (declarado, 0 B de pesos descargables en la revisión actual); pesos upstream de referencia en BF16 según la model card |

## Arquitectura y entrenamiento
La model card no documenta la arquitectura de Zen 5 Pro más allá de señalar que el *listing* toma **DeepSeek-V4-Flash** como referencia upstream en el fichero `NOTICE`. Para la generación Zen 5, el autor describe únicamente la variante descargable como "9B Nano hybrid GDN + MoE specs", sin detallar capas, número de expertos, ratio de activación ni dimensiones de atención.

No se proporcionan datos de entrenamiento: ni número de tokens, ni composición del corpus, ni indicación de RLHF, DPO u otras fases de post-entrenamiento. La model card menciona un proceso de control de calidad previo a la publicación de pesos basado en alineación a BF16 canónico y una verificación `hanzo-gate` de 12/12 PASS, así como una recepción Blind SEI v1.0 en otras releases (Zen 5 Nano 9B: 25,51), pero no hay páginas técnicas ni paper liberado que describan el entrenamiento de esta especificación.

## Capacidades
- No hay pesos ejecutables en este repositorio, por lo que no es posible verificar capacidades mediante inferencia.
- La model card no declara capacidades concretas para Zen 5 Pro (razonamiento, código, matemáticas, visión) ni sugiere modos de *thinking* ni etiquetas think.
- No se documenta soporte de *tool calling* ni *function calling*.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta cobertura multilingüe (campo de idiomas "no disponible").
- La posición del autor dentro de la familia sitúa Zen 5 como "compact reasoning with Nano" en la colección oficial, pero esa etiqueta corresponde a la colección, no a una descripción funcional verificable de Zen 5 Pro.

## Casos de uso
- **Consulta de especificación y planificación de despliegue:** el repositorio sirve como punto de entrada documental para equipos que quieran evaluar si Zen 5 Pro encaja en su infraestructura antes de que los pesos estén publicados, comparando su declaración de formato GGUF con las releases activas de Zen LM.
- **Selección de alternativas ejecutables dentro de la misma familia:** la model card enlaza Zen 5 Nano 9B (`zenlm/zen5`, MLX 4-bit, 9,39 GB) como la release ejecutable de la generación Zen 5; equipos con presupuesto de VRAM contenido pueden usarla para prototipos de razonamiento compacto.
- **Cadenas de sustitución en pipelines GGUF:** si el equipo tiene integrado un *runner* compatible con GGUF (llama.cpp, Ollama), este listing permite fijar el identificador de artefacto y la licencia Apache-2.0 antes de que aparezcan los pesos, evitando cambios de licencia o de formato posteriores.
- **Trazabilidad de licencias y atribuciones en productos derivados:** el fichero `NOTICE` identifica DeepSeek-V4-Flash como referencia upstream; el repositorio sirve para auditar atribuciones antes de incorporar cualquier artefacto derivado en un producto comercial.
- **Referencia para verificación de integridad:** el protocolo declarado (alineación BF16 canónico + `hanzo-gate` 12/12 PASS + Blind SEI) puede adoptarse como requisito de aceptación por equipos que integren modelos de terceros en producción, comprobando que la release elegida cumple esos criterios.
- **Estudio comparativo de linaje de modelos abiertos:** la tabla de Zen 1–7 de la model card documenta tamaños y roles por generación (7B denso, 7,6B razonamiento y código, 8,2B, 80B-A3B MoE, 9B Nano, 27B denso, 35B-A3B MoE con 56,82B totales y 20,50B en PLE), lo que permite análisis de evolución técnica por generación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas (MMLU, HumanEval, GSM8K ni otras) para Zen 5 Pro y declara explícitamente que no existe recepción Blind SEI para este listing.

## Requisitos de hardware
- **VRAM para inferencia:** no calculable. No hay pesos publicados ni parámetros declarados, por lo que no se puede estimar VRAM a 4, 8 o 16 bits.
- **GPU recomendadas:** no disponible. La model card no indica ningún perfil de hardware objetivo.
- **Cabeza en GPU de consumo:** no determinable con los datos disponibles. La única release ejecutable citada de la generación Zen 5 es Zen 5 Nano 9B en MLX 4-bit (9,39 GB), formato orientado a Apple Silicon, aunque la model card no detalla requisitos mínimos de memoria.
- **Opciones de despliegue:** el identificador y los tags indican formato GGUF, compatible en principio con llama.cpp, Ollama y runners GGUF, pero al no existir ficheros `.gguf` descargables no hay despliegue posible en la revisión actual.
- **Latencia y throughput:** no disponible; no se han publicado medidas.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| **Zen 5 Pro · GGUF** (`zenlm/zen5-pro-gguf`) | no disponible | no disponible | sin benchmarks ni Blind SEI | Apache-2.0 | No: 0 B de pesos, solo spec |
| Zen 5 Nano 9B (`zenlm/zen5`) | 9B declarados | no disponible | Blind SEI v1.0 = 25,51; `eval_receipts/` completos | Apache-2.0 | Sí, MLX 4-bit (9,39 GB) |
| Zen 6 (`zenlm/zen6` · `zenlm/zen6-gguf`) | 27B denso (además de Nano 0,8B–9B y Mini PTQ1_0) | no disponible | no disponible | Apache-2.0 | Sí, pesos y GGUF |
| Zen 7 (`zenlm/zen7-35b-a3b`) | 35B-A3B MoE (56,82B totales: 20,50B PLE + 36,32B core) | no disponible | no disponible | Apache-2.0 | Sí (incluye GGUF, NVFP4 y MLX 4-bit) |
| DeepSeek-V4-Flash (referencia upstream declarada) | no disponible | no disponible | no disponible | no disponible en esta información | no disponible |

## Limitaciones y advertencias
- **No existen pesos descargables:** la revisión actual contiene 0 B de `.gguf`. El repositorio no permite ejecutar, evaluar ni integrar el modelo; cualquier uso productivo queda bloqueado hasta la publicación de una release verificada.
- **Tamaño de repositorio engañoso:** el repositorio ocupa 604,1 GB según los metadatos de Hugging Face, pero la model card afirma que no hay pesos publicados; conviene no inferir el tamaño del modelo a partir de ese dato.
- **Ausencia total de especificaciones técnicas:** no hay parámetros, contexto, arquitectura, idiomas ni cuantizaciones detalladas; la evaluación técnica no es posible con la documentación disponible.
- **Sin benchmarks ni verificación de calidad:** no hay métricas publicadas ni recepción Blind SEI para este listing, a diferencia de otras releases del propio autor (Zen 5 Nano 9B), lo que impide comparar rendimiento.
- **Riesgo de alucinación no evaluable:** no se han publicado tasas de error ni pruebas de fiabilidad; no debe suponerse el comportamiento de la generación Zen 5 a partir de otros modelos de la familia.
- **Referencia upstream con implicaciones de licencia:** el `NOTICE` identifica DeepSeek-V4-Flash como referencia upstream; aunque el listing declara Apache-2.0, es necesario revisar el `NOTICE` y la licencia del modelo upstream antes de cualquier uso comercial derivado.
- **Estado de publicación pendiente de controles:** la model card condiciona la publicación de pesos a la alineación BF16 canónica y a un resultado `hanzo-gate` 12/12 PASS; no hay fecha comprometida en la información disponible.
- **Ausencia de idiomas declarados:** el campo de idiomas está marcado como no disponible, por lo que no se garantiza soporte de castellano ni de otros idiomas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/zenlm/zen5-pro-gguf
- Colección Zen 5: https://huggingface.co/collections/zenlm/zen-5-compact-reasoning-with-nano
- Sitio del proyecto: https://zenlm.io
- Modelos: https://zenlm.io/models
- Documentación: https://docs.hanzo.ai/docs/models/zen
- Blog: https://zenlm.io/blog
- Investigación: https://zenlm.io/research
- Papers: https://papers.hanzo.ai
- Hanzo Factory: https://factory.hanzo.ai/zenlm
- HIP-0311 / HIP-0300: https://hips.hanzo.ai
- Zen 5 Nano 9B: https://huggingface.co/zenlm/zen5
- Zen 6: https://huggingface.co/zenlm/zen6
- Zen 6 GGUF: https://huggingface.co/zenlm/zen6-gguf
- Zen 7: https://huggingface.co/zenlm/zen7-35b-a3b
- Zen 7 GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Zen 7 NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Zen 7 MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Zen 7 Mini GGUF: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Zen 4: https://huggingface.co/zenlm/zen4
- Zen 3: https://huggingface.co/zenlm/zen3
- Zen 2: https://huggingface.co/zenlm/zen2
- Zen 1: https://huggingface.co/zenlm/zen1
- Zen 8 (preview): https://zenlm.io/zen8
- Organización en Hugging Face: https://huggingface.co/zenlm
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
