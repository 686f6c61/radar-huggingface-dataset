# Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix

## Resumen

Nanbeige4.3-33B-Tenstorrent-Tensix es una distribucion cuantizada del modelo de lenguaje Nanbeige4.3-33B, publicada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix. No se trata de un modelo nuevo, sino de un artefacto de despliegue: los pesos originales en BF16 se han recodificado al formato block-floating-point bfloat4_b (BFP4) para las capas de atencion y MLP, manteniendo el resto en bf16. El resultado ocupa 22,07 GB empaquetados frente a los 66,24 GB del checkpoint original.

El modelo base, desarrollado por el equipo Nanbeige, es un transformer de 33.000 millones de parametros con licencia Apache 2.0 y soporte para ingles y chino. Esta version concreta esta pensada para el hardware de Tenstorrent (arquitectura Tensix) y utiliza las librerias tt-metal, ttnn y tt-forge, por lo que no es un sustituto directo del modelo original en GPU convencional, sino una via de despliegue en NPUs de esa plataforma.

La relevancia de esta ficha radica en que documenta un caso de cuantizacion especifica para hardware, con una metrica de fidelidad publicada (KL medio de 0,0702 frente a BF16 sobre 16.220 posiciones de texto en ingles y coreano) y una comparacion con Q4_K_M de llama.cpp (0,0608). Es util para equipos que evaluan alternativas de inferencia en aceleradores Tenstorrent y necesitan conocer el coste en calidad de la cuantizacion BFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-33B; detalles completos no disponibles en la informacion proporcionada) |
| Parametros totales | 33.000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; resto en bf16. Existe tambien referencia a Q4_K_M de llama.cpp como comparativa, no incluida en este repo |
| Idiomas soportados | Ingles (en) y chino (zh) segun los tags; la evaluacion KL incluye texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con metadatos `quant4.json` e indice `model.safetensors.index.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Nanbeige4.3-33B, un transformer denso de aproximadamente 33.000 millones de parametros. La model card de esta distribucion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion deberia consultarse en la model card del modelo base. El tag `llama` sugiere compatibilidad con la familia de arquitecturas Llama, aunque no se confirma explicitamente.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion block-floating-point implementado en el repositorio tensix-bfp-gptq v0.1.0. Las matrices de atencion y MLP se recodifican a bfloat4_b, un formato de bloque con exponente compartido pensado para las unidades Tensix. El repo incluye utilidades `pack_tensix.py` y `verify_grid.py` para empaquetar las matrices y verificar el round-trip en dispositivo. La fidelidad se mide con divergencia KL frente al checkpoint BF16 sobre 16.220 posiciones de WikiText-2 y Wikipedia en coreano, con un valor medio de 0,0702.

## Capacidades

- Generacion de texto en ingles y chino, heredadas del modelo base Nanbeige4.3-33B.
- Compatibilidad con plantillas de chat mediante `apply_chat_template` del tokenizer.
- Inferencia en aceleradores Tenstorrent Tensix mediante ttnn (bfloat4_b, bfloat8_b) y tt-forge.
- Carga en Transformers 5.22.2 o superior para ejecucion en GPU/CPU como referencia.
- No se documentan en la informacion proporcionada capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido; deben verificarse en la model card del modelo base.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: equipos con NPUs Tensix pueden servir el modelo en BFP4 reduciendo la huella de memoria a 22,07 GB empaquetados, lo que permite alojar el modelo completo en un unico dispositivo o en un numero reducido de ellos.
- Evaluacion comparativa de cuantizaciones: el par de metricas KL (0,0702 para BFP4 frente a 0,0608 para Q4_K_M) permite decidir si la perdida de calidad es aceptable para una tarea concreta antes de migrar un pipeline a hardware Tensix.
- Investigacion en formatos block-floating-point: los scripts `pack_tensix.py` y `verify_grid.py` sirven como referencia reproducible para estudiar el impacto de bfloat4_b en modelos de 33B.
- Generacion de texto bilingue ingles-chino: el modelo base cubre ambos idiomas, util para documentacion tecnica, resumenes o asistentes internos en organizaciones con equipos en esas lenguas.
- Prototipado de asistentes conversacionales: la compatibilidad con plantillas de chat y la licencia Apache 2.0 permiten integrar el modelo en demos y productos internos sin coste de licencia.
- Benchmarking de latencia en NPU: util para medir throughput de ttnn con matrices BFP4 en cargas de decoding autoregresivo y comparar con alternativas en GPU.

## Benchmarks y rendimiento

| Metrica | BFP4 (este repo) | BF16 (base) | Q4_K_M (llama.cpp) |
|---|---|---|---|
| Tamano empaquetado (GB) | 22,070 | 66,24 | 20,051 |
| KL medio vs BF16 | 0,0702 | 0 | 0,0608 |
| Posiciones evaluadas | 16.220 (WikiText-2 test + Wikipedia coreano) | - | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 22,07 GB empaquetados en BFP4; la carga en Transformers con `dtype="bfloat16"` y `device_map="auto"` expande los pesos a bf16 en memoria, por lo que se requiere capacidad equivalente al checkpoint BF16 (66,24 GB) salvo que se use el camino nativo ttnn.
- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix, mediante tt-metal y ttnn.
- GPU consumer: no es el objetivo de esta distribucion; el checkpoint original en BF16 o una cuantizacion GGUF Q4_K_M (20,051 GB) son mas adecuados para GPUs con 24 GB o mas.
- Opciones de despliegue: ttnn (nativo Tensix), tt-forge, Transformers 5.22.2 o superior para referencia, llama.cpp solo con el checkpoint Q4_K_M del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-Tenstorrent-Tensix (este) | ~33B | No disponible | BFP4 para Tensix, 22,07 GB | Apache 2.0 | Hugging Face, 199 descargas |
| Nanbeige4.3-33B (base) | ~33B | No disponible | BF16, 66,24 GB | Apache 2.0 | Hugging Face |
| Nanbeige4.3-33B Q4_K_M (llama.cpp) | ~33B | No disponible | GGUF Q4_K_M, 20,051 GB | Apache 2.0 | Derivado del base |

No se dispone de datos de benchmarks de tareas para comparar rendimiento funcional con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible frente a BF16 (KL 0,0702), ligeramente superior a la de Q4_K_M (0,0608); en tareas sensibles a la precision puede ser preferible el checkpoint original o Q4_K_M.
- La evaluacion de KL se realizo sobre texto en ingles y coreano, no en chino, pese a que el modelo declara soporte de chino; la fidelidad en ese idioma no esta cuantificada.
- El modelo esta disenado para hardware Tenstorrent Tensix; ejecutarlo en GPU requiere el checkpoint base o una cuantizacion GGUF, no estos pesos.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto en la informacion proporcionada; deben consultarse en la model card de Nanbeige4.3-33B.
- La licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE debe conservarse junto con las modificaciones.
- El repo tiene 199 descargas y 0 likes en el momento de la consulta, lo que indica adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix/blob/main/LICENSE
