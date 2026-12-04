# Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix

## Resumen

Gemma 4 12B it Tenstorrent Tensix es una distribucion cuantizada del modelo multimodal google/gemma-4-12B-it, publicada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores Tenstorrent Tensix (arquitectura NPU con nucleos Tensix y pila de software tt-metal / ttnn / tt-forge). El modelo base es un transformer de 12.000 millones de parametros con capacidades any-to-any (texto, vision y audio) y plantilla de chat instructiva; esta distribucion no altera la topologia, sino que reempaqueta los pesos en formatos de coma flotante por bloques (block floating point, BFP) que el hardware Tensix procesa de forma nativa.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 12B con calidad cercana a BF16 en silicio no-GPU con un coste de memoria muy inferior. El repositorio ofrece dos variantes empaquetadas, `bfp4/` (8,146 GB) y `bfp8/` (13,596 GB), frente a los 23,81 GB del checkpoint BF16 original. La variante BFP8 conserva una divergencia KL media de solo 0,00183 y un top-1 del 98,35 % respecto a BF16, mientras que BFP4 baja a 0,12030 de KL y 87,96 % de top-1.

El paquete incluye utilidades de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) y se distribuye bajo licencia Apache 2.0, la misma que declara el modelo base. Es, por tanto, una pieza de infraestructura para quien despliegue Gemma 4 en hardware Tenstorrent y necesite una ruta de cuantizacion validada con metricas reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any: texto, vision, audio); clase `Gemma4UnifiedForConditionalGeneration` |
| Parametros totales | 12B (modelo base google/gemma-4-12B-it) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atencion y MLP; LM head, embeddings, normas, audio, vision y resto de tensores en BF16 |
| Idiomas soportados | no disponible en la model card (la evaluacion de KL/top-1 cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` / index de shards); carpetas `bfp4/` y `bfp8/` |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal unificado de 12B parametros que procesa texto, imagenes y audio en una sola pila (`Gemma4UnifiedForConditionalGeneration`), con torre de vision y torre de audio diferenciadas y un LM head atado a los embeddings. Esta distribucion no reentrena: parte del checkpoint instructivo de Google y aplica cuantizacion post-entrenamiento con la herramienta tensix-bfp-gptq de Xylolabs, que convierte los pesos de atencion y MLP a formatos block floating point (bfloat4_b o bfloat8_b) compatibles con los nucleos Tensix, manteniendo en BF16 los tensores sensibles (embeddings, LM head, normas, audio y vision).

El empaquetado se valida con dos scripts incluidos: `pack_tensix.py` empaqueta las matrices en tensores ttnn y `verify_grid.py` comprueba el round-trip. La model card reporta metricas de fidelidad frente a BF16 calculadas sobre 8.048 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), con la plantilla de chat aplicada. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento del modelo base, numero de tokens, ni si hubo RLHF/DPO; esos datos corresponden a la technical report de Gemma 4 (arXiv:2607.02770).

## Capacidades

- Generacion de texto y razonamiento conversacional en modo instructivo (chat template incluida).
- Procesamiento multimodal any-to-any: entrada de texto, imagen y audio, segun el pipeline declarado y las torres preservadas en BF16.
- Generacion de codigo y matematicas: capacidad heredada del modelo base de 12B; no se aportan benchmarks especificos en esta distribucion.
- Soporte de tool calling / function calling: no documentado en la model card de esta distribucion.
- Razonamiento multi-paso y uso como agente: no documentado en la model card de esta distribucion.
- Capacidades multilingues: no se declara lista de idiomas; la evaluacion cubre ingles y coreano.
- Modo thinking: no documentado en la model card de esta distribucion.
- Ejecucion nativa en NPU Tenstorrent Tensix mediante ttnn (bfloat4_b / bfloat8_b) y soporte de inferencia en PyTorch/Transformers 5.10.0 o superior con `accelerate`.

## Casos de uso

- Despliegue en servidores con aceleradores Tenstorrent: cargar la carpeta `bfp8/` en una NPU Tensix para servir un modelo de 12B con 13,6 GB de pesos y calidad casi identica a BF16 (top-1 del 98,35 %), reduciendo la huella de DRAM frente a los 23,81 GB del checkpoint original.
- Inferencia de bajo consumo en edge con BFP4: usar `bfp4/` (8,146 GB) cuando la prioridad sea minimizar memoria y el descenso de calidad (top-1 del 87,96 %) sea aceptable, por ejemplo en asistentes locales con recursos limitados.
- Pipeline multimodal de documentos: aprovechar las torres de vision y audio preservadas en BF16 para tareas de descripcion de imagenes o transcripcion combinada con texto, manteniendo la precision en las modalidades no cuantizadas.
- Evaluacion y benchmarking de hardware: emplear las dos variantes como referencia reproducible para medir latencia y throughput de tt-metal/ttnn en comparacion con BF16 y con Q4_K_M de llama.cpp.
- Investigacion en cuantizacion: usar los scripts `pack_tensix.py` y `verify_grid.py` y las metricas KL/top-1 publicadas como base para estudiar el impacto de BFP4 y BFP8 en modelos multimodales de 12B.
- Prototipado con Transformers: ejecutar la variante en PyTorch con `device_map="auto"` para validar prompts y plantillas de chat antes de portar el modelo a la NPU Tensix.
- Sustitucion de Q4_K_M en entornos Tensix: migrar desde llama.cpp (7,381 GB, KL 0,16924, top-1 85,52 %) a `bfp4/` cuando se busque mejor fidelidad con tamano de pesos comparable.

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 publicadas en la model card (8.048 posiciones, ingles y coreano, plantilla de chat):

| Formato | Tamano empaquetado (GB) | KL media vs BF16 | Top-1 (%) |
|---|---:|---:|---:|
| `bfp4/` | 8,146 | 0,12030 | 87,96 |
| `bfp8/` | 13,596 | 0,00183 | 98,35 |
| BF16 (original) | 23,81 | 0 | 100 |
| Q4_K_M (llama.cpp) | 7,381 | 0,16924 | 85,52 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco se aportan datos de latencia ni throughput en NPU Tensix.

## Requisitos de hardware

- VRAM/memoria: `bfp4/` ocupa 8,146 GB de pesos empaquetados; `bfp8/` ocupa 13,596 GB; BF16 requiere 23,81 GB. Hay que sumar memoria para KV cache y activaciones, no cuantificada en la model card.
- Hardware objetivo: NPUs Tenstorrent con nucleos Tensix (pila tt-metal / ttnn / tt-forge). La model card no especifica modelos de tarjeta concretos.
- GPU consumer: no es el destino de esta distribucion; los pesos BFP no son directamente compatibles con CUDA. Para GPU conviene usar el checkpoint BF16 original o una cuantizacion GGUF/AWQ.
- Inferencia en CPU/GPU via Transformers: posible cargando la carpeta con `dtype="bfloat16"` y `accelerate`, pero los tensores BFP se materializan en BF16, por lo que el ahorro de memoria no se traslada a ese backend.
- Opciones de despliegue: ttnn (nativo Tensix), Transformers 5.10.0 o superior con PyTorch y accelerate; llama.cpp solo como referencia comparativa (Q4_K_M), no para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs gemma-4-12B-it Tensix (BFP8) | 12B | no disponible | BFP8, 13,596 GB | Apache 2.0 | Top-1 98,35 % vs BF16; destino NPU Tensix |
| Xylolabs gemma-4-12B-it Tensix (BFP4) | 12B | no disponible | BFP4, 8,146 GB | Apache 2.0 | Top-1 87,96 % vs BF16; destino NPU Tensix |
| google/gemma-4-12B-it (BF16) | 12B | no disponible | BF16, 23,81 GB | Apache 2.0 | Referencia de calidad; requiere mas memoria |
| Q4_K_M (llama.cpp) del mismo checkpoint | 12B | no disponible | GGUF, 7,381 GB | Apache 2.0 | Top-1 85,52 %; orientado a CPU/GPU |

No se dispone de datos de benchmarks de tareas para comparar rendimiento funcional con otros modelos de 12B; la comparativa se limita a fidelidad, tamano y destino de hardware.

## Limitaciones y advertencias

- Distribucion especifica de hardware: los pesos BFP estan pensados para Tensix; fuera de esa pila pierden su ventaja de memoria y deben materializarse en BF16.
- Perdida de calidad en BFP4: KL media de 0,12030 y top-1 del 87,96 % implican degradacion perceptible frente a BF16; no recomendable para tareas de alta precision sin validacion previa.
- Evaluacion limitada: las metricas KL/top-1 cubren solo 8.048 posiciones de ingles y coreano; no hay evaluacion en castellano ni en tareas de razonamiento, codigo o matematicas.
- Idiomas: la model card no declara lista de idiomas soportados; el comportamiento multilingue del modelo base no esta verificado en esta distribucion.
- Riesgo de alucinacion: inherente al modelo base de 12B; la cuantizacion puede amplificarlo en BFP4.
- Sesgos: no documentados en la informacion disponible; heredados del modelo base de Google.
- Tool calling, modo thinking y agentes: no documentados para esta distribucion; conviene verificar en el modelo base antes de disenar pipelines que dependan de ellos.
- Licencia: Apache 2.0 segun la model card, con `NOTICE` de cambios; revisar las condiciones del modelo base de Google por si imponen restricciones adicionales de uso aceptable.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/5c52065fffec88021a0703a1bfe5266e4c674711
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/5c52065fffec88021a0703a1bfe5266e4c674711/tools
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper Gemma 4 Technical Report: https://arxiv.org/abs/2607.02770
- Licencia en el repositorio: https://huggingface.co/Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix/blob/main/LICENSE
