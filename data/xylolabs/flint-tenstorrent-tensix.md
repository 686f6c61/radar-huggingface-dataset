# Xylolabs/flint-Tenstorrent-Tensix

## Resumen

flint-Tenstorrent-Tensix es una versión cuantizada del modelo base RecursiveSI/flint, publicada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El repositorio no contiene un modelo entrenado desde cero, sino un conjunto de pesos transformados mediante cuantización de bloque en coma flotante (block-floating-point, BFP) a formato bfloat4_b, empaquetados para las pilas tt-metal, ttnn y tt-forge de Tenstorrent. El objetivo es doble: reducir la huella de memoria del modelo base y permitir su despliegue nativo en hardware Tensix sin pasar por GPUs convencionales.

La relevancia de esta ficha radica en que ejemplifica una tendencia creciente en el ecosistema open source: la publicación de artefactos de cuantización específicos para aceleradores alternativos a NVIDIA. El repositorio ocupa 79,6 GB, aunque el conjunto empaquetado bfp4 se reduce a 23,299 GB. La model card reporta una divergencia media de KL de 0,374 frente a la referencia en BF16, calculada sobre 16.320 posiciones de texto en inglés y coreano.

No se dispone de información sobre el tamaño total de parámetros, la longitud de contexto ni la composición del dataset de entrenamiento del modelo base dentro de la información proporcionada. La licencia es Apache 2.0, heredada del modelo original, lo que facilita el uso comercial con las obligaciones habituales de atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base RecursiveSI/flint; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atención, MLP y expertos enrutados/compartidos; resto en BF16 |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para tt-metal/ttnn); incluye quant4.json, model.safetensors.index.json, pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: es una cuantización post-entrenamiento (PTQ) del modelo RecursiveSI/flint. La técnica aplicada es block-floating-point de 4 bits (bfloat4_b), un formato nativo de los NPU Tensix de Tenstorrent que agrupa bloques de valores con un exponente compartido y mantiene la mantisa reducida. Según la model card, se cuantizan a bfloat4_b las matrices de atención, las capas MLP y los expertos enrutados y compartidos, mientras que el resto de los tensores permanece en BF16. La mención a "expertos enrutados/compartidos" sugiere que el modelo base podría emplear una arquitectura de mezcla de expertos (MoE), aunque la información disponible no lo confirma de forma explícita.

El pipeline de empaquetado se apoya en las herramientas tt-metal, ttnn y tt-forge, e incluye scripts propios de Xylolabs (`pack_tensix.py` y `verify_grid.py`) que permiten empaquetar matrices en formato TILE_LAYOUT y verificar la ida y vuelta de los valores empaquetados. La validación de calidad se realiza mediante divergencia KL frente a la referencia BF16 sobre 16.320 posiciones de WikiText-2 y Wikipedia en coreano, con un límite de KL media fijado en 1,5 veces la referencia Q4_K_M. No se documentan detalles sobre RLHF, DPO ni composición del corpus de entrenamiento del modelo base.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base RecursiveSI/flint.
- Ejecución nativa sobre NPU Tenstorrent Wormhole y Blackhole mediante tt-metal/ttnn.
- Cuantización selectiva que preserva capas críticas en BF16 para limitar la degradación.
- Compatibilidad con Transformers 5.22.2 o superior para la carga rápida en CPU/GPU de referencia.
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Evaluación multilingüe parcial: inglés y coreano en el conjunto de validación KL.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el formato bfloat4_b y los scripts de empaquetado permiten servir el modelo directamente sobre NPU Wormhole o Blackhole, evitando la dependencia de GPUs NVIDIA en centros de datos con hardware Tensix.
- Inferencia de bajo consumo en edge servers: la reducción a 23,3 GB empaquetados frente a los 79,6 GB del repositorio completo facilita el alojamiento en nodos con memoria limitada, manteniendo la fidelidad medida por KL.
- Investigación en cuantización BFP: el repositorio sirve como referencia reproducible para estudiar el impacto de bfloat4_b en capas de atención y MLP, con scripts de verificación incluidos.
- Validación de pipelines tt-forge: los scripts `pack_tensix.py` y `verify_grid.py` permiten comprobar la corrección numérica del empaquetado antes de desplegar en producción.
- Chat multi-turno en inglés y coreano: la plantilla de chat y la evaluación KL sobre ambos idiomas respaldan su uso en asistentes conversacionales en esas lenguas.
- Benchmarking comparativo de cuantizaciones: la métrica de KL frente a Q4_K_M permite contrastar la calidad de BFP4 con otras técnicas de cuantización de 4 bits en el mismo modelo base.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (bfp4) | 23,299 GB |
| KL media frente a BF16 | 0,374 |
| Posiciones evaluadas | 16.320 (WikiText-2 test + Wikipedia coreano) |
| Limite de KL aceptado | 1,5x referencia Q4_K_M |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el conjunto bfp4 empaquetado ocupa 23,299 GB; el repositorio completo 79,6 GB.
- NPU objetivo: Tenstorrent Wormhole y Blackhole (arquitectura Tensix), con pila tt-metal/ttnn.
- GPU de referencia para validación: cualquier GPU con suficiente memoria para cargar el modelo en BF16 mediante Transformers 5.22.2+ (requiere aproximadamente el doble del tamaño empaquetado si se carga sin cuantización nativa).
- No se especifica compatibilidad con GPUs de consumo (RTX 4090, etc.) para el formato bfloat4_b nativo; la carga en Transformers se realiza en BF16.
- Opciones de despliegue: tt-metal, ttnn, tt-forge; Transformers para referencia; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/flint-Tenstorrent-Tensix | no disponible | no disponible | BFP4 (bfloat4_b) | Apache 2.0 | Tenstorrent Tensix |
| RecursiveSI/flint (base) | no disponible | no disponible | BF16 | Apache 2.0 | GPU/CPU genéricas |
| Referencia Q4_K_M (mencionada en model card) | no disponible | no disponible | Q4_K_M (GGUF) | no disponible | CPU/GPU con llama.cpp |

No se dispone de información suficiente para comparar con alternativas de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia media de KL de 0,374 frente a BF16; en tareas sensibles a precisión numérica puede degradar la calidad respecto al modelo original.
- El formato bfloat4_b es específico de hardware Tensix; no es portable a GPUs convencionales sin reconversión.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas específicas más allá de la cobertura de evaluación (inglés y coreano).
- La licencia Apache 2.0 permite uso comercial, pero obliga a conservar el aviso de licencia y el fichero NOTICE con los cambios realizados.
- El repositorio se renombró el 2026-11-27 (antes flint-Tenstorrent-Tensix-BFP4); scripts o enlaces antiguos pueden apuntar a rutas obsoletas.
- Requiere Transformers 5.22.2 o superior para el quickstart; versiones anteriores pueden fallar al cargar los pesos.
- No se garantiza compatibilidad con pipelines de inferencia estándar (vLLM, TGI, llama.cpp) en el formato nativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix/blob/main/LICENSE
- Aviso de cambios: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix/blob/main/NOTICE
