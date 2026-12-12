# Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4

## Resumen

GLM-4.7-Flash-Tenstorrent-Tensix-BFP4 es una cuantización del modelo zai-org/GLM-4.7-Flash realizada por Xylolabs, orientada específicamente a la inferencia sobre NPUs Tensix de Tenstorrent (arquitectura Blackhole y Wormhole, con soporte declarado para TT-QuietBox 2). No se trata de un modelo nuevo, sino de una redistribución de pesos del modelo base de Z.ai cuantizados en formato BFP4 (block floating point de 4 bits, `bfloat4_b`), un formato nativo de la pila `tt-metal`/`ttnn` de Tenstorrent que reduce el peso del repositorio de decenas de gigabytes a 17,76 GB empaquetados.

El modelo base GLM-4.7-Flash pertenece a la familia GLM-4.5/4.7 de Z.ai, con arquitectura MoE ligera (`glm4_moe_lite`) y aproximadamente 31.221 millones de parámetros totales según los safetensors publicados. Está pensado para generación de texto, razonamiento agéntico y código, con soporte de inglés y chino. La relevancia de esta ficha concreta está en que permite ejecutar el modelo en hardware no-GPU (NPUs Tensix) con una pérdida de calidad medida: la divergencia KL media respecto a BF16 es de 0,093059 sobre 16.288 posiciones de texto en inglés y coreano.

La licencia es MIT, heredada del modelo original, lo que facilita su uso comercial. El repositorio incluye scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`) bajo Apache-2.0, además de un fichero `quant4.json` que describe el formato de cuantización por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE ligera (`glm4_moe_lite`), transformer con atención MLA |
| Parametros totales | 31.221.488.576 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en MLA, MLP densa, MLP enrutada y compartida; resto en bf16/float32 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetados en `bfp4/`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) ligera, identificado en los tags como `glm4_moe_lite`, que emplea atención multi-cabeza latente (MLA) en sus 47 capas de decodificador. Esta ficha no modifica la arquitectura ni el entrenamiento: solo aplica cuantización post-entrenamiento con GPTQ sobre bloques en formato block floating point de 4 bits. La cuantización cubre las proyecciones MLA, las MLP densas y las MLP enrutadas y compartidas; el resto de tensores se mantienen en bf16 o float32 para preservar precisión. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF/DPO) no se detallan en la información proporcionada.

La innovación técnica de esta ficha es el pipeline de cuantización y empaquetado para Tensix: los pesos se reordenan antes del empaquetado (permutación par/impar en los sufijos rotatorios de `q_b_proj` y `kv_a_proj_with_mqa` en cada una de las 47 capas) y se validan con un round-trip a `ttnn`. El script `verify_grid.py` comprueba la integridad del grid empaquetado. La model card advierte que aún no hay resultados principales publicados sobre Blackhole (TT-QuietBox 2).

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y resolución de problemas de varios pasos (herencia de la familia GLM-4.5/4.7 orientada a ARC: agéntico, razonamiento y código).
- Generación y asistencia de código, según la orientación del modelo base.
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Cuantización compatible con la pila `ttnn`/`tt-metal` para despliegue en NPUs Tensix.
- No se documentan en esta ficha capacidades de visión, audio, tool calling explícito ni modo de razonamiento con etiquetas think; consúltese la model card del modelo base para confirmarlo.

## Casos de uso

- Despliegue en NPUs Tenstorrent: usar el repo `bfp4/` para ejecutar GLM-4.7-Flash en TT-QuietBox 2 u otras máquinas Tensix sin GPU, aprovechando el formato `bfloat4_b` nativo de `ttnn`.
- Inferencia en entornos con restricciones de memoria: los 17,76 GB empaquetados permiten cargar el modelo en DRAM de NPU o en configuraciones de GPU con menos VRAM que la versión BF16 completa.
- Investigación en cuantización: el fichero `quant4.json` y el script `pack_tensix.py` sirven como referencia para replicar GPTQ con block floating point en otros modelos MoE.
- Generación de texto bilingüe inglés-chino en producción: chat multi-turno con plantilla de chat para asistentes y atención al cliente en esos dos idiomas.
- Asistencia de código en pipelines internos: al heredar las capacidades del modelo base GLM-4.7-Flash, puede integrarse en herramientas de autocompletado o revisión, siempre que se valide la pérdida de calidad por cuantización.
- Validación de hardware: usar `verify_grid.py` con `--device` para comprobar el round-trip de pesos empaquetados antes de desplegar en un cluster Tensix.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media a BF16 (BFP4) | 0,093059 |
| Posiciones evaluadas | 16.288 (WikiText-2 test + Wikipedia coreano, plantilla plana y chat) |
| Tamano empaquetado | 17,764 GB |
| Resultados en Blackhole (TT-QuietBox 2) | no disponible (sin resultado principal publicado) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo empaquetado ocupa 17,76 GB, por lo que se necesita al menos esa cantidad de memoria de dispositivo más overhead de activaciones y KV cache.
- Hardware objetivo: NPUs Tensix de Tenstorrent (Blackhole, Wormhole; TT-QuietBox 2 mencionado en la model card).
- GPU consumer: no confirmado; el tamaño empaquetado sugiere que podría caber en GPUs con 24 GB o más, pero no hay validación publicada.
- Despliegue: `transformers` 5.22.2 o superior para el quickstart en decoder; `ttnn`/`tt-metal` para ejecución en Tensix.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tenstorrent-Tensix-BFP4 | 31,2 B | no disponible | MIT | safetensors BFP4 | Cuantizado para Tensix |
| zai-org/GLM-4.7-Flash (base) | 31,2 B | no disponible | MIT | safetensors BF16 | Modelo original sin cuantizar |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia media de KL de 0,093059 frente a BF16; puede degradar tareas sensibles a precisión (matemáticas, código complejo).
- Solo se declaran idiomas inglés y chino; el rendimiento en castellano no está garantizado.
- No hay resultados principales publicados en Blackhole (TT-QuietBox 2), por lo que el rendimiento real en ese hardware es incierto.
- El pipeline de empaquetado exige reordenar `q_b_proj` y `kv_a_proj_with_mqa`; un uso incorrecto del orden rompe la equivalencia con el modelo base.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en esta ficha.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT permite uso comercial, pero el `NOTICE` identifica la revisión de origen y los cambios; conviene conservarlo.
- Los scripts `pack_tensix.py` y `verify_grid.py` tienen licencia Apache-2.0, distinta de la del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper citado (arXiv:2508.06471): https://arxiv.org/abs/2508.06471
- Benchmarks del repo: BENCHMARKS.md (en el propio repositorio de Hugging Face)
