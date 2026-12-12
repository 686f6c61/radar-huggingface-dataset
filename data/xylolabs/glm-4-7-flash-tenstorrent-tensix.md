# Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix

## Resumen

GLM-4.7-Flash-Tenstorrent-Tensix es una cuantización del modelo zai-org/GLM-4.7-Flash (familia GLM-4.5/GLM-4.7 del equipo GLM de Zhipu AI) realizada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix mediante la pila de software tt-metal/ttnn y tt-forge. No se trata de un modelo nuevo, sino de un artefacto de pesos empaquetados en formato block floating point de 4 bits (bfloat4_b) junto con capas densas y MLA en bf16/float32, pensado para desplegar un modelo MoE de gran tamano en hardware NPU no convencional.

El modelo base es un transformer de tipo Mixture-of-Experts con arquitectura glm4_moe_lite, orientado a generacion de texto, razonamiento, codigo y flujos agenticos. El repo ocupa 62,5 GB y los pesos cuantizados empaquetados en `bfp4/` suman 17,764 GB, lo que reduce drasticamente el espacio frente a una version en bf16. La licencia declarada es MIT, heredada de la model card original.

Su relevancia actual radica en que demuestra una ruta de cuantizacion especifica para NPUs Tensix (BFP4 con GPTQ), con una divergencia medida respecto a BF16 (KL media de 0,093059 sobre 16.288 posiciones de texto en ingles y coreano). Es un artefacto de nicho: util para quien despliegue sobre Tenstorrent, no para inferencia convencional en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (glm4_moe_lite), con atencion MLA |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE, pero no se detalla el numero de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: bfloat4_b en MLA, capas densas y MLP routed/shared; resto en bf16/float32 |
| Idiomas soportados | en, zh (segun metadatos); la evaluacion KL cubre ingles y coreano |
| Licencia | MIT (pesos); codigo `pack_tensix.py` y `verify_grid.py` bajo Apache-2.0 |
| Formato de pesos | safetensors con empaquetado Tensix (carpeta `bfp4/`), indice `model.safetensors.index.json` y `quant4.json` |
| Tamano del repo | 62,5 GB (pesos empaquetados BFP4: 17,764 GB) |
| Hardware objetivo | Tenstorrent Tensix (tt-metal, ttnn, tt-forge); Blackhole/TT-QuietBox 2 sin resultados publicados |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash es un transformer MoE con atencion Multi-head Latent Attention (MLA), segun se deduce de la nomenclatura de pesos mencionada en la model card (`q_b_proj`, `kv_a_proj_with_mqa` en 47 capas decodificadoras). La model card de esta cuantizacion no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO; esa informacion corresponderia a la model card del modelo base, que no se incluye aqui. La cita BibTeX remite al paper "GLM-4.5: Agentic, Reasoning, and Coding (ARC) Foundation Models" (arXiv:2508.06471).

La innovacion tecnica de este artefacto es el pipeline de cuantizacion BFP4 con GPTQ para Tensix: se empaquetan matrices en formato block floating point de 4 bits (bfloat4_b) y se reordenan los pesos de atencion rotatoria antes del empaquetado. Concretamente, en cada una de las 47 capas se reordena `q_b_proj` (conservando las primeras 192 filas por cabeza y permutando las ultimas 64 a filas pares seguidas de impares) y `kv_a_proj_with_mqa` (primeras 512 filas, misma permutacion par/impar en las ultimas 64). El resultado se valida con `pack_tensix.py` y `verify_grid.py`, que comprueban el round-trip de los valores empaquetados contra la representacion en torch.

## Capacidades

- Generacion de texto en ingles y chino, con soporte de plantilla de chat (`apply_chat_template`).
- Razonamiento y codigo, heredados de la familia GLM-4.5/GLM-4.7 orientada a tareas ARC (agentic, reasoning, coding).
- Inferencia sobre NPUs Tenstorrent Tensix mediante ttnn, con matrices empaquetadas en bfloat4_b.
- Ejecucion tambien en Transformers (version 5.22.2 o superior) con `dtype="bfloat16"` y `device_map="auto"`, para validacion en GPU/CPU.
- Capacidades de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada para esta cuantizacion concreta.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Despliegue en clusters Tenstorrent: cargar los pesos `bfp4/` en una NPU Tensix mediante ttnn para servir generacion de texto en ingles y chino sin depender de GPUs NVIDIA, aprovechando la reduccion a 17,764 GB empaquetados.
- Validacion de pipelines de cuantizacion: usar `pack_tensix.py` y `verify_grid.py` para comprobar el round-trip BFP4 antes de desplegar, integrandolo en CI para detectar regresiones en el empaquetado.
- Investigacion en cuantizacion de bajo bit: comparar la divergencia KL (0,093059) frente a BF16 sobre WikiText-2 y Wikipedia coreana para estudiar el impacto de bfloat4_b en modelos MoE con MLA.
- Prototipado en Transformers: ejecutar la variante `bfp4/` con Transformers 5.22.2+ en una maquina con GPU para evaluar respuestas en chat antes de portar el modelo a Tensix.
- Generacion de texto bilingue ingles/chino en entornos con restricciones de memoria: el empaquetado de 4 bits permite alojar el modelo en menos DRAM de la NPU que una version bf16.
- Reproducibilidad de artefactos: el `NOTICE` identifica la revision fuente y los cambios, lo que facilita auditar que revision de GLM-4.7-Flash se cuantizo y con que transformaciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 (BFP4) | 0,093059 |
| Cobertura de la evaluacion KL | 16.288 posiciones (WikiText-2 test, Wikipedia coreana), texto plano y plantilla de chat |
| Rendimiento en Blackhole (TT-QuietBox 2) | sin resultados publicados en la model card |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo principal: NPUs Tenstorrent Tensix (tt-metal, ttnn, tt-forge); Blackhole/TT-QuietBox 2 mencionado pero sin resultados publicados.
- Espacio en disco: 17,764 GB para los pesos empaquetados BFP4; el repo completo ocupa 62,5 GB.
- VRAM/RAM para validacion en Transformers: no disponible; el modelo se carga con `dtype="bfloat16"` y `device_map="auto"`, por lo que requiere memoria suficiente para la representacion bf16 completa, no indicada.
- GPU consumer: no disponible; no se documenta si cabe en RTX 4090 u otras.
- Opciones de despliegue: Transformers 5.22.2+ (validacion), ttnn/tt-metal sobre Tensix (produccion). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Tenstorrent-Tensix (este) | no disponible (MoE) | no disponible | BFP4 (bfloat4_b) + bf16/fp32 | MIT | Tenstorrent Tensix |
| zai-org/GLM-4.7-Flash (base) | no disponible (MoE) | no disponible | bf16 (original) | MIT | GPU generica |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre esta cuantizacion y el modelo base ni con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de nicho: los pesos estan empaquetados para Tensix; su uso fuera de esa pila requiere el camino de Transformers y no aprovecha el formato BFP4.
- Divergencia de cuantizacion: KL media de 0,093059 frente a BF16, lo que implica degradacion medible en la distribucion de salida.
- Idiomas: los metadatos declaran solo en y zh; la evaluacion KL incluye coreano, pero no se garantiza soporte oficial de ese idioma.
- Capacidades no documentadas: no hay informacion sobre tool calling, agentes, modo thinking, vision ni audio para esta cuantizacion.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion; al ser una cuantizacion, pueden amplificarse errores del modelo base.
- Licencia: MIT para pesos y Apache-2.0 para el codigo de empaquetado; el `NOTICE` debe conservarse al redistribuir.
- Estado del hardware: Blackhole/TT-QuietBox 2 no tiene resultados headline publicados, por lo que el rendimiento en esa plataforma es incierto.
- Transformers: requiere version 5.22.2 o superior para el quickstart del decodificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper GLM-4.5 (arXiv:2508.06471): https://arxiv.org/abs/2508.06471
- Benchmarks del repo: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix/blob/main/LICENSE
