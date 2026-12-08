# Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4

## Resumen

GLM-4.7-Flash-Tenstorrent-Tensix-BFP4 es una distribucion cuantizada del modelo zai-org/GLM-4.7-Flash, preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitectura tt-metal/ttnn/tt-forge). No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de pesos a formato block floating point bfloat4_b (BFP4) con el objetivo de reducir el peso en disco y permitir el despliegue en NPUs de Tenstorrent, manteniendo el resto de la red en bf16/float32.

El modelo base pertenece a la familia GLM-4.5/GLM-4.7 de Zhipu AI (Z.ai), orientada a razonamiento agéntico, codigo y tareas ARC (Agentic, Reasoning, Coding). La arquitectura declarada en los tags es glm4_moe_lite, un transformer con mezcla de expertos dispersos (MoE) y atencion multi-cabeza latente (MLA). El checkpoint cuantizado contiene 31.221.488.576 parametros totales, un tamano de repositorio de 62,5 GB y una carpeta bfp4/ empaquetada de 17,764 GB.

La relevancia de esta ficha radica en que ejemplifica el ecosistema emergente de pesos optimizados para hardware no-GPU (Tenstorrent), con una licencia MIT heredada del modelo original y una perdida de calidad medida (KL medio de 0,093059 frente a BF16 sobre 16.288 posiciones). Es una opcion a considerar si el objetivo es desplegar un MoE de ~31B en infraestructura Tensix, no en GPUs convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (tag glm4_moe_lite), 47 capas decodificadoras |
| Parametros totales | 31.221.488.576 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en MLA, MLP densa, MLP enrutada y compartida; resto en bf16/float32 |
| Idiomas soportados | en, zh (coreano usado solo en el conjunto de evaluacion KL) |
| Licencia | MIT |
| Formato de pesos | safetensors (carpeta bfp4/), con metadatos quant4.json e indice de safetensors |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash emplea una arquitectura transformer con mezcla de expertos (MoE) y atencion multi-cabeza latente (MLA), segun el tag glm4_moe_lite y la referencia al paper arXiv:2508.06471 (GLM-4.5: Agentic, Reasoning, and Coding Foundation Models). El checkpoint distribuido por Xylolabs conserva 47 capas decodificadoras y aplica cuantizacion block floating point de 4 bits (bfloat4_b) a las proyecciones MLA, a la MLP densa y a las MLP enrutada y compartida; el resto de tensores permanece en bf16 o float32. Esta decision reduce el peso empaquetado a 17,764 GB frente a los 62,5 GB del repositorio completo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineamiento (RLHF/DPO) en la informacion proporcionada. La model card unicamente documenta el proceso de cuantizacion: se reordenan q_b_proj y kv_a_proj_with_mqa en cada una de las 47 capas (conservando las primeras 192 y 512 filas respectivamente y permutando las 64 filas finales en orden par/impar) antes del empaquetado, y se incluyen los scripts pack_tensix.py y verify_grid.py para validar el round-trip de los valores empaquetados. La perdida de fidelidad se cuantifica con una divergencia KL media de 0,093059 respecto a BF16 sobre 16.288 posiciones de texto ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat.

## Capacidades

- Generacion de texto en ingles y chino, con soporte de plantilla de chat (apply_chat_template).
- Razonamiento y codigo heredados del modelo base GLM-4.7-Flash, orientado a tareas ARC (Agentic, Reasoning, Coding) segun la citacion del paper GLM-4.5.
- Ejecucion en Transformers 5.22.2 o superior mediante AutoModelForCausalLM con dtype bfloat16 y device_map auto.
- Despliegue nativo en Tenstorrent Tensix mediante ttnn (bfloat4_b, TILE_LAYOUT, DRAM_MEMORY_CONFIG) y scripts de empaquetado y verificacion.
- Compatibilidad con el formato block floating point bfloat4_b para las proyecciones MLA y MLP.
- Soporte de tool calling y modo agente: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: cargar la carpeta bfp4/ con ttnn.as_tensor en formato bfloat4_b permite ejecutar el MoE de ~31B en NPUs Tensix sin depender de GPUs NVIDIA, reduciendo el peso empaquetado a 17,764 GB.
- Prototipado en Transformers: usar AutoModelForCausalLM con dtype bfloat16 y device_map auto sirve para validar respuestas del checkpoint cuantizado antes de migrar a la ruta Tensix, con una perdida de fidelidad medida de KL 0,093059.
- Generacion de texto bilingue en/zh: el modelo conserva los idiomas originales y puede emplearse en asistentes conversacionales o resumenes para usuarios angloparlantes y sinohablantes.
- Investigacion en cuantizacion block floating point: los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y medir el impacto del formato bfloat4_b en las proyecciones MLA y MLP.
- Evaluacion de fidelidad de pesos cuantizados: el KL medio publicado frente a BF16 sobre 16.288 posiciones facilita comparar variantes de cuantizacion y decidir si el ahorro de memoria justifica la degradacion.
- Integracion en pipelines de inferencia con ttnn: el ejemplo de empaquetado de una matriz (model.layers.0.mlp.down_proj.weight) sirve como base para construir kernels personalizados sobre tt-metal y tt-forge.
- Fine-tuning ligero o evaluacion downstream: al estar en safetensors y licencia MIT, puede adaptarse o evaluarse en tareas de codigo y razonamiento, aunque el checkpoint esta pensado para inferencia en Tensix.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio a BF16 (BFP4) | 0,093059 |
| Posiciones evaluadas | 16.288 (WikiText-2 test y Wikipedia en coreano, plano y con plantilla de chat) |
| Tamano empaquetado bfp4/ | 17,764 GB |
| Tamano del repositorio | 62,5 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparacion completa de variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso empaquetado bfp4/ ocupa 17,764 GB, por lo que se requiere al menos esa cantidad de memoria en el acelerador, mas overhead de activaciones y KV cache.
- GPU recomendadas: no aplica de forma nativa; el checkpoint esta optimizado para Tenstorrent Tensix (tt-metal, ttnn, tt-forge).
- Compatibilidad con GPU de consumo: no confirmada; el ejemplo de Transformers usa dtype bfloat16 y device_map auto, lo que implicaria cargar pesos en bf16 y superar ampliamente la memoria de una RTX 4090 (24 GB).
- Opciones de despliegue: Transformers 5.22.2 o superior; ttnn sobre Tenstorrent Tensix; scripts pack_tensix.py y verify_grid.py incluidos en bfp4/.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-4.7-Flash-Tenstorrent-Tensix-BFP4 (este) | 31,2B totales | no disponible | MIT | Hugging Face, formato BFP4 para Tensix |
| zai-org/GLM-4.7-Flash (base) | no disponible en la informacion | no disponible | MIT | Hugging Face, pesos originales |
| GLM-4.5 (familia ARC) | no disponible en la informacion | no disponible | no disponible | paper arXiv:2508.06471 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La unica comparacion publicada es la divergencia KL de la version BFP4 frente a BF16 (0,093059).

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una degradacion medible (KL medio 0,093059 frente a BF16); no es un checkpoint lossless y puede afectar a tareas sensibles a precision.
- El checkpoint esta optimizado para Tenstorrent Tensix; su uso en GPUs convencionales requiere cargar pesos en bf16 y no esta validado en la informacion disponible.
- Idiomas soportados limitados a ingles y chino; el coreano solo aparece en el conjunto de evaluacion KL, no como idioma declarado.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- La longitud de contexto y el numero de parametros activos no estan disponibles, lo que limita la planificacion de despliegues con ventanas largas.
- El proceso de empaquetado exige reordenar q_b_proj y kv_a_proj_with_mqa en las 47 capas; una implementacion incorrecta del orden par/impar puede romper la coherencia de los pares rotatorios.
- Licencia MIT heredada del modelo base, apta para uso comercial, pero el NOTICE identifica la revision de origen y los cambios; conviene revisar ambos documentos antes de redistribuir.
- Los scripts pack_tensix.py y verify_grid.py tienen licencia Apache-2.0 (LICENSE-CODE), distinta de la del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Paper GLM-4.5 (arXiv): https://arxiv.org/abs/2508.06471
- Benchmarks de la variante: BENCHMARKS.md en el repositorio de Hugging Face
- Licencia del modelo: LICENSE en el repositorio de Hugging Face
- Licencia del codigo: LICENSE-CODE en el repositorio de Hugging Face
