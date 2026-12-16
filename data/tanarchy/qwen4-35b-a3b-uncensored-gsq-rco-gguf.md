# tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF es una cuantizacion GGUF de Qwen4-35B-A3B, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, desarrollado originalmente por Qwen (Alibaba) y cuantizado por ISTA-DASLab. Esta variante concreta, publicada por el usuario tanarchy, aplica una edicion de "abliteracion" (proyeccion de direcciones de rechazo fuera de las capas de atencion) para eliminar el comportamiento de rechazo del modelo original, manteniendo la cuantizacion GSQ-RCO de ISTA.

El modelo resuelve el problema de los rechazos excesivos en tareas legitimas de generacion, reduciendo las negativas de 76-93 por cada 100 prompts a 5-7 por cada 100, con una divergencia KL de solo 0,056-0,070 respecto a la cuantizacion sin editar. Es relevante porque demuestra que es posible modificar el comportamiento de rechazo de un modelo MoE de 35B sin degradar significativamente la calidad, tocando solo 28 de 911 tensores (27 escritores de atencion y la capa de salida para la correccion de idioma CJK).

El repositorio ocupa 241,9 GB e incluye cuatro cuantizaciones (IQ2_S, Q2_K_XL, IQ3_XXS e IQ3_S) con tamanos de 13,4 a 16,6 GB, pensadas para caber en GPU de 16-24 GB. Mantiene la decodificacion especulativa nativa mediante MTP (Multi-Token Prediction) y conserva intactos los 256 expertos enrutados, el router, los embeddings y la tabla n-gram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (atencion completa + atencion lineal/SSM) con MTP |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B (A3B, aproximadamente 3.000 millones) |
| Longitud de contexto | Hasta 262K tokens (segun pruebas con llama.cpp y KV en f16); 196K en 24 GB con el graft de Unsloth |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (GSQ-RCO) |
| Idiomas soportados | No disponibles (correccion especifica para filas CJK en la capa de salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 241,9 GB (incluye las cuatro cuantizaciones) |
| Tamano por cuantizacion | 13,4-16,6 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Cuantizacion base | ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF |
| Libreria | gguf / llama-cpp |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo subyacente Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados mas un experto compartido, combinando capas de atencion completa con capas de atencion lineal/SSM (state space model). La variante GSQ-RCO de ISTA-DASLab aplica una cuantizacion especifica que preserva el rendimiento: segun los benchmarks de ISTA, el IQ3_XXS sin editar alcanza el 100,2 % del promedio de tareas del modelo base. El modelo incluye una capa MTP (Multi-Token Prediction) que habilita decodificacion especulativa nativa con `--spec-type draft-mtp`.

La edicion de abliteracion de tanarchy proyecta direcciones de rechazo fuera de lo que escriben las capas de atencion, en un rango de capas 8-34 con banda pico en 16-21. Las intensidades aplicadas varian por rango: 2,7-3,5 en L16-21, 1,8-2,1 en L22-27 y 1,1-1,5 en L28-34, con 0,38-0,40 en L8-15. Las capas de atencion completa 19, 23, 27 y 31 reciben intensidades de 1,26, 1,26, 1,26 y 0,38 respectivamente. Se aplican 1-3 direcciones por capa. Los componentes objetivo son `attn_output` (capas de atencion completa), `ssm_out` (capas de atencion lineal) y `output.weight` (solo filas de tokens CJK, para la correccion de idioma). Desde la version v1.2 se elimino la edicion del experto compartido, reduciendo los tensores modificados de 54 a 28. Los 256 expertos enrutados, el router, los embeddings, la tabla n-gram y la capa MTP quedan byte a byte identicos a los de ISTA.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en contexto largo (hasta 262K tokens segun pruebas).
- Razonamiento y matematicas (el modelo base Qwen4-35B-A3B esta orientado a tareas de razonamiento).
- Generacion de codigo.
- Comportamiento "uncensored": reduce los rechazos de 76-93/100 a 5-7/100 en el conjunto de prompts de prueba.
- Decodificacion especulativa nativa mediante MTP (`--spec-type draft-mtp`).
- Soporte multilingue con correccion especifica para evitar caracteres chinos en respuestas no inglesas (filas CJK de `output.weight`).
- Compatibilidad con llama.cpp.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de rechazo y las direcciones de abliteracion en un MoE de 35B, comparando directamente con la version sin editar de ISTA-DASLab mediante la divergencia KL reportada.
- Generacion creativa sin restricciones excesivas: escritura de ficcion, guiones o contenido narrativo donde los rechazos del modelo original interrumpen el flujo creativo, con la ventaja de mantener la calidad del modelo base (KL de 0,056-0,070).
- Procesamiento de documentos tecnicos y legales: analisis de textos que contienen terminologia sensible (seguridad, medicina, derecho penal) donde un modelo censurado rechazaria peticiones legitimas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye cuatro cuantizaciones (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S) con datos de KL divergence medidos, lo que permite seleccionar el equilibrio optimo entre tamano (13,4-16,6 GB) y fidelidad al modelo original.
- Despliegue en GPU de consumo: con 13,4-16,6 GB por cuantizacion, el modelo cabe en GPU de 16-24 GB (RTX 4090, RTX 4080, A5000) y soporta contextos de hasta 196K-262K tokens con KV en f16.
- Servicio de generacion de texto autoalojado: mediante llama.cpp con decodificacion especulativa MTP, adecuado para entornos donde se requiere control total sobre el comportamiento del modelo y no se depende de APIs externas.
- Reproduccion y auditoria de la edicion: el repositorio incluye parches que reconstruyen los archivos desde los originales de ISTA-DASLab, permitiendo verificar exactamente que tensores se modificaron (28 de 911).

## Benchmarks y rendimiento

| Cuantizacion | KL divergence | Rechazos (este modelo) | Rechazos (original) | Medido en |
|---|---|---|---|---|
| IQ2_S | 0,0562 | 7/100 | 93/100 | T |
| IQ3_XXS | 0,139 | no disponible | no disponible | T |
| IQ3_S | 0,115 | no disponible | no disponible | T |

Tabla de comparacion de fidelidad (KL vs original, wikitext, 16 x 2048 tokens, BF16 n-gram table):

| Archivo | Tamano | KL vs original |
|---|---|---|
| ISTA IQ3_XXS, sin editar | 15,5 GB | 0,125 |
| Este repo, IQ3_XXS (T) | 15,5 GB | 0,139 |
| Este repo, IQ3_S (T) | 16,6 GB | 0,115 |
| Unsloth UD-IQ3_XXS, sin editar | 17,2 GB | 0,077 |
| Unsloth UD-IQ3_XXS + edicion, graft (T) | 17,3 GB | 0,094 |

Segun ISTA-DASLab, el IQ3_XXS sin editar alcanza el 100,2 % del promedio de tareas del modelo base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor menciona que el graft de Unsloth es aproximadamente un 8 % mas lento en prosa corta en Strata y necesita unos 2,4 GiB mas de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,4-16,6 GB segun cuantizacion (IQ2_S a IQ3_S), mas la memoria del contexto KV.
- Cabe en GPU de consumo de 16-24 GB: RTX 4090 (24 GB), RTX 4080 (16 GB), A5000 (24 GB).
- Con KV en f16 en llama.cpp, el modelo cabe en 24 GB con contexto de 196K (graft de Unsloth) o 262K (GSQ-RCO).
- El graft de Unsloth necesita aproximadamente 2,4 GiB mas de VRAM que los archivos GSQ-RCO.
- Opciones de despliegue: llama.cpp (soporte nativo de GGUF y decodificacion especulativa MTP con `--spec-type draft-mtp`), Strata (mencionado en las pruebas de velocidad del autor).
- Latencia y throughput: no se proporcionan cifras absolutas; el autor indica que el graft de Unsloth es aproximadamente un 8 % mas lento en prosa corta en Strata.
- En el caso del IQ3_S graft de Unsloth, el autor reporta un crash a 262K en llama.cpp incluso con los expertos de 8 capas descargados a CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF | 35B totales, ~3B activos | Hasta 262K | Apache 2.0 | GGUF (13,4-16,6 GB) | Edicion uncensored, 28/911 tensores modificados |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales, ~3B activos | Hasta 262K | Apache 2.0 | GGUF | Version sin editar, 76-93/100 rechazos |
| tanarchy/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales, ~3B activos | No disponible | Apache 2.0 | BF16, Q8_K_XL, Q6_K_XL (31-72 GB) | Misma edicion a plena precision, incluye kit de graft |
| Unsloth UD-IQ3_XXS + edicion (graft) | 35B totales, ~3B activos | 196K en 24 GB | Apache 2.0 | GGUF (17,3 GB) | KL de 0,094, ~8 % mas lento, ~2,4 GiB mas de VRAM |

## Limitaciones y advertencias

- La abliteracion elimina el comportamiento de rechazo, lo que implica que el modelo puede generar contenido que el modelo original rechazaria; debe evaluarse el cumplimiento normativo antes de usarlo en produccion.
- La divergencia KL de 0,056-0,139 indica que la edicion introduce cambios medibles en la distribucion de salida, aunque pequenos; en tareas sensibles a la fidelidad conviene validar contra el modelo original.
- La correccion de idioma se aplica solo a las filas CJK de `output.weight`; no se garantiza la eliminacion completa de caracteres chinos en todos los contextos.
- El modelo base Qwen4-35B-A3B no tiene datos publicados sobre composicion del dataset de entrenamiento ni sobre el uso de RLHF/DPO, lo que limita la evaluacion de sesgos.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" puede entrar en conflicto con politicas de contenido de plataformas o requisitos regulatorios.
- El repositorio ocupa 241,9 GB, lo que requiere espacio de almacenamiento considerable si se descargan todas las cuantizaciones.
- El graft de Unsloth UD-IQ3_XXS presenta un crash reportado a 262K en llama.cpp, lo que limita el uso de contexto maximo con esa variante.
- No se dispone de informacion sobre soporte de tool calling, agentes o modo thinking, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion base ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Repositorio a plena precision del autor: https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GGUF
- Colecciones del autor: https://huggingface.co/tanarchy/collections
- Perfil del autor: https://huggingface.co/tanarchy
- Parches de reconstruccion: https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF/blob/main/ista-patches/README.md
- Discusion #2 (idea de los parches): https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF/discussions/2
- Tag v1.1: https://huggingface.co/tanarchy/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF/tree/v1.1
- LoRA de correccion multilingue referenciada: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Commit de pesos MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Articulo arXiv 2604.18556: https://arxiv.org/abs/2604.18556
- Articulo arXiv 2605.00649: https://arxiv.org/abs/2605.00649
