# Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4

## Resumen

Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Nanbeige4.3-33B, desarrollado por el equipo Nanbeige, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura NPU con soporte para tt-metal, ttnn y tt-forge). El modelo base es un transformer de 33.118.977.024 parametros (33B) con licencia Apache 2.0, orientado a generacion de texto y entrenado para los idiomas ingles y chino. Esta version concreta aplica cuantizacion de bloque en coma flotante (block floating point) con formato bfloat4_b sobre las capas de atencion y MLP, manteniendo el resto en bf16.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue especializado: permite ejecutar un modelo de 33B en hardware Tenstorrent con un peso empaquetado de 22,07 GB, frente a los 66,24 GB del BF16 original. La cuantizacion logra una divergencia media de KL de 0,0702 respecto al BF16, un valor comparable al 0,0608 de Q4_K_M de llama.cpp, lo que la situa como una alternativa competitiva para inferencia en NPU.

El modelo conserva la licencia Apache 2.0 del original y se distribuye en formato safetensors con un subdirectorio `bfp4/` que incluye scripts auxiliares (`pack_tensix.py`, `verify_grid.py`) para empaquetar y verificar las matrices en el formato nativo de Tensix. Es, por tanto, una pieza pensada para pipelines de despliegue en hardware especifico, no para uso general en GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Nanbeige4.3-33B), pesos etiquetados como llama |
| Parametros totales | 33.118.977.024 (33B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; resto en bf16; referencia Q4_K_M en llama.cpp |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 66,3 GB; subcarpeta `bfp4/` empaquetada de 22,07 GB) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-33B es un transformer autoregresivo de 33B parametros, segun los tags del repositorio asociado a la familia llama y la pipeline de text-generation. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica la longitud de contexto nativa ni innovaciones como decodificacion especulativa o atencion lineal.

La contribucion tecnica de esta version es la cuantizacion BFP4 para Tensix: las matrices de atencion y MLP se almacenan en formato block floating point bfloat4_b, mientras que el resto de pesos permanece en bf16. El proceso se realiza con la herramienta tensix-bfp-gptq v0.1.0, que incluye `pack_tensix.py` para empaquetar las matrices en el layout TILE_LAYOUT de ttnn y `verify_grid.py` para verificar la ida y vuelta de los valores empaquetados. La model card reporta una KL media de 0,0702 frente al BF16, calculada sobre 16.220 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), lo que da una medida cuantitativa de la perdida de fidelidad introducida por la cuantizacion.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento y conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Inferencia cuantizada en hardware Tenstorrent Tensix mediante ttnn y tt-metal.
- Empaquetado y verificacion de matrices en formato bfloat4_b con los scripts incluidos.
- Ejecucion en Transformers 5.22.2 o superior con `dtype="bfloat16"` y `device_map="auto"`.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo se empaqueta en `bfp4/` y se ejecuta sobre Tensix NPUs, apropiado para entornos que ya operan con tt-metal y buscan un LLM de 33B con huella de 22,07 GB.
- Investigacion en cuantizacion de bajo bit: sirve para estudiar el impacto de bfloat4_b en la calidad, usando la KL de 0,0702 como referencia frente a BF16 y Q4_K_M.
- Generacion de texto en ingles y chino: util para asistentes o pipelines bilingues que requieran un modelo de 33B con licencia permisiva.
- Validacion de pipelines de empaquetado: los scripts `pack_tensix.py` y `verify_grid.py` permiten verificar la integridad de las matrices antes de desplegar.
- Prototipado en Transformers: la carga con `AutoModelForCausalLM` y `device_map="auto"` facilita pruebas rapidas en GPU antes de migrar a NPU.
- Evaluacion comparativa de formatos: permite contrastar BFP4 frente a Q4_K_M de llama.cpp en terminos de KL y tamano empaquetado.
- Base para fine-tuning o destilacion: al mantener licencia Apache 2.0 y pesos en safetensors, puede servir como punto de partida para adaptaciones posteriores.

## Benchmarks y rendimiento

| Metrica | BFP4 (Tensix) | BF16 (base) | Q4_K_M (llama.cpp) |
|---|---|---|---|
| Tamano empaquetado (GB) | 22,070 | 66,24 | 20,051 |
| KL media vs BF16 | 0,0702 | 0 | 0,0608 |

La KL se calculo sobre 16.220 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso empaquetado BFP4 ocupa 22,07 GB; en BF16 el modelo requiere aproximadamente 66,24 GB.
- Hardware objetivo: aceleradores Tenstorrent Tensix con soporte tt-metal, ttnn y tt-forge.
- GPU convencionales: no se especifican requisitos; la carga en Transformers con `dtype="bfloat16"` implicaria al menos ~66 GB de memoria, fuera del alcance de GPUs de consumo.
- Cabe en GPU de consumo: no disponible; por el tamano, no es viable en GPUs consumer de 24 GB sin cuantizacion adicional.
- Opciones de despliegue: Transformers 5.22.2+, ttnn/tt-metal sobre Tensix, scripts `pack_tensix.py` y `verify_grid.py`; no se menciona soporte de vLLM, llama.cpp u Ollama para esta version.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4 | 33B | no disponible | BFP4 + bf16 (safetensors) | Apache 2.0 | Hugging Face, 202 descargas |
| Nanbeige4.3-33B (BF16) | 33B | no disponible | BF16 (safetensors) | Apache 2.0 | Hugging Face |
| Q4_K_M de Nanbeige4.3-33B (llama.cpp) | 33B | no disponible | GGUF Q4_K_M | Apache 2.0 | llama.cpp |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de informacion sobre alternativas de otros desarrolladores en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia de KL de 0,0702 frente a BF16, superior a la de Q4_K_M (0,0608); puede degradar tareas sensibles a precision.
- Solo se declaran idiomas en y zh; el rendimiento en castellano no esta documentado.
- No se especifica la longitud de contexto, lo que impide garantizar conversaciones de contexto largo.
- El artefacto esta orientado a hardware Tenstorrent; en GPU convencionales el uso practico es limitado por el tamano.
- Requiere Transformers 5.22.2 o superior; versiones anteriores pueden no cargar correctamente.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo base: no disponibles en la documentacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE por los cambios introducidos por Xylolabs.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion Tenstorrent: https://docs.tenstorrent.com
