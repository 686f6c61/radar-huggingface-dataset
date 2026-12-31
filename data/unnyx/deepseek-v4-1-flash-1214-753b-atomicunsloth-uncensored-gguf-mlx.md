# unNyx/DeepSeek-V4.1-Flash-1214-753B-AtomicUnsloth-Uncensored-GGUF.MLX

## Resumen

DeepSeek-V4.1-Flash-1214-753B-AtomicUnsloth-Uncensored-GGUF.MLX es una redistribucion comunitaria, en formato GGUF, del checkpoint DeepSeek-V4.1-Flash-1214 de DeepSeek (753B parametros totales) a la que se ha aplicado la edicion "uncensored" de AtomicChat: un LoRA de rango 1 que elimina la direccion de rechazo en los pesos. El autor de la ficha en Hugging Face es unNyx y el repositorio combina el modelo principal, un borrador DSpark para decodificacion especulativa y un proyector de vision (mmproj) para entrada de imagen.

El modelo base es un transformer MoE de gran escala con 748,49B parametros en el modelo principal (tablas Engram incluidas), 4,25B en el drafter DSpark y 0,49B en el proyector de vision; el checkpoint oficial en FP8 suma 763,2B, diferencia atribuida a las capas draft mtp.1/mtp.2 que ningun runtime GGUF consume. La relevancia de esta publicacion es practica: ofrece pesos cuantizados (familia IQ1/IQ2/Q2_K e imatrix) para ejecutar un modelo de 753B en llama.cpp con requisitos de memoria reducidos, y una variante sin rechazos integrados.

El repositorio esta en estado de construccion: la model card describe los archivos planificados (maestro BF16, cuantizaciones hibridas, drafter, proyector e importance matrix) pero no confirma que todos esten publicados. Registra 0 descargas y 0 likes en el momento de la consulta (31 de diciembre de 2026), por lo que debe tratarse como un artefacto sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con modulos Engram y proyector de vision; decodificacion especulativa mediante drafter DSpark |
| Parametros totales | 753B (748,49B modelo principal + 4,25B drafter DSpark + 0,49B proyector de vision); checkpoint oficial FP8: 763,2B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (maestro), iq1_m, iq2_xxs, iq2_xs, q2_k_fast, con variantes -engram-q3_k y -engram-q2_k; importancia matrix (imatrix) propia |
| Idiomas soportados | en, zh, ja |
| Licencia | unlicense (el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 se distribuye bajo MIT) |
| Formato de pesos | GGUF (llama.cpp; .gguf, incluido GGUF.MLX en el nombre del repositorio) |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek con 40 bloques, modulos de atencion y FFN con expertos enrutados y compartidos (`ffn_down_exps`, `ffn_down_shexp`), y modulos Engram en los bloques 1 y 14 (`engram_kv`). El checkpoint original se publica en FP8/FP4, y el maestro BF16 de este repositorio procede de la deconversion exacta de las lineales FP8 e4m3 a BF16, manteniendo bit-exactos los expertos enrutados y las tablas Engram. El borrador DSpark se entrega como archivo independiente para decodificacion especulativa, y la capacidad de vision se aporta mediante un proyector mmproj.

Sobre los pesos base se aplica el LoRA de rango 1 de AtomicChat para eliminar la direccion de rechazo, con la formula `W' = W + 2.0 · B @ A` en FP32 en los 40 bloques (attn_output_b, ffn_down_shexp, ffn_down_exps y engram_kv). El adaptador se autoro contra un GGUF BF16 del modelo oficial y este maestro reproduce esa linea sin perdidas. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Las builds cuantizadas siguen los mapas de asignacion por tensor de AtomicChat y se generan con la importance matrix incluida en el repositorio.

## Capacidades

- Generacion de texto en ingles, chino y japones.
- Entrada de imagen mediante el proyector mmproj (pipeline image-text-to-text); la vision se aporta sin editar.
- Razonamiento y generacion de codigo heredados del modelo base DeepSeek-V4.1-Flash-1214 (capacidades no documentadas en detalle en la card).
- Decodificacion especulativa con el drafter DSpark de 4,25B parametros.
- Comportamiento "uncensored": el modelo responde a solicitudes que el original rechaza, como consecuencia directa de la edicion aplicada.
- Capacidad de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidad de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar el efecto de eliminar la direccion de rechazo en un MoE de 753B, comparando respuestas frente al checkpoint oficial MIT sin editar.
- Evaluacion de cuantizaciones extremas: las builds IQ1_M, IQ2_XXS, IQ2_XS y Q2_K permiten medir la perdida de calidad de un modelo de 753B a partir de su importance matrix.
- Inferencia local en equipos de alta gama con llama.cpp: el formato GGUF y el drafter DSpark permiten ejecutar el modelo con cuantizacion agresiva y decodificacion especulativa en estaciones con memoria unificada grande.
- Procesamiento de documentos con imagen en ingles, chino y japones: el proyector mmproj habilita tareas image-text-to-text en esos tres idiomas.
- Generacion de codigo e informes tecnicos en un entorno controlado: el modelo conserva los pesos del base DeepSeek-V4.1-Flash; no hay benchmarks que confirmen el nivel de calidad tras la edicion.
- (Caso con advertencia) Asistentes conversacionales sin filtros: solo es recomendable en entornos de investigacion cerrados, con salvaguardas propias, porque el modelo carece de rechazos integrados.
- Auditoria de sesgos de modelos grandes: la combinacion de edicion uncensored y cuantizacion extrema sirve para comparar tasa de aserciones no verificadas frente al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multilingues, y advierte que las builds cuantizadas no garantizan preservar todas las capacidades de los pesos fuente.

## Requisitos de hardware

- No hay cifras oficiales de VRAM en la informacion proporcionada. Como referencia basada en el numero de parametros: el maestro BF16 de 748,49B parametros exigiria del orden de 1,5 TB de memoria; las builds Q2_K e IQ2 quedan en el orden de 200-300 GB; IQ1_M en el orden de 150-200 GB. Son estimaciones calculadas, no datos de la card.
- GPU recomendadas: no disponible. Un modelo de este tamano no cabe en GPUs de consumo individuales (RTX 4090 de 24 GB, etc.); requiere configuraciones multi-GPU (A100/H100 con agregado de varios cientos de GB) o estaciones de memoria unificada grande (el nombre del repositorio sugiere uso en MLX).
- Cabe en consumer GPU: no, a partir de los parametros del modelo; el campo "parametros activos" no esta disponible, por lo que no se puede estimar la memoria por token de inferencia del MoE.
- Opciones de despliegue: llama.cpp (formato GGUF, con soporte del drafter DSpark y del proyector mmproj); vLLM, TGI, Ollama y otras: no confirmadas en la informacion proporcionada.
- Latencia y throughput: no disponible.
- Parametros de muestreo recomendados por el autor: temperature 1.0, top_p 1.0.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| unNyx/DeepSeek-V4.1-Flash-1214-753B-AtomicUnsloth-Uncensored-GGUF.MLX | 753B (748,49B + 4,25B drafter + 0,49B proyector) | no disponible | unlicense | GGUF | Publicado el 31-12-2026; 0 descargas; build en curso; sin benchmarks |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | 763,2B (FP8) | no disponible | MIT | FP8/FP4 original | Checkpoint oficial; sin datos de rendimiento en la informacion disponible |
| AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF | no disponible | no disponible | no disponible | GGUF | Fuente del LoRA (460 MB) y de la metodologia de merge |
| AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | GGUF | Fuente de las recetas de asignacion de tensores y de los accesorios DSpark y mmproj |

No se dispone de comparativas con otros modelos de la misma categoria fuera de la familia DeepSeek-V4.1-Flash-1214.

## Limitaciones y advertencias

- La edicion uncensored elimina rechazos integrados: el modelo responde a solicitudes que el original declina. Es obligatorio anadir salvaguardas propias antes de exponerlo a usuarios finales.
- Las builds cuantizadas (IQ1_M, IQ2_XXS, IQ2_XS, Q2_K) no garantizan preservar todas las capacidades de los pesos fuente.
- La entrada de imagen no formo parte de las mediciones de la edicion uncensored; la vision la aporta el proyector sin editar.
- Riesgo de alucinacion: no documentado en la informacion disponible; aplica el riesgo habitual de los modelos de lenguaje grandes y no hay benchmarks que lo acoten.
- Idiomas: solo se declaran en, zh y ja; el rendimiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto: no disponible, lo que impide evaluar tareas de contexto largo.
- Licencia unlicense en el repositorio derivado, pero el modelo base es MIT: conviene revisar la compatibilidad de condiciones de atribucion antes de uso comercial.
- Repositorio sin validacion comunitaria (0 descargas, 0 likes) y con la model card describiendo archivos "planificados": verificar la existencia y los SHA256 de cada archivo antes de utilizarlo, y consultar `SHA256SUMS` y las cards de asignacion de tensores por cuantizacion.
- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de un checkpoint oficial de DeepSeek entrenado sobre datos en ingles, chino y japones, es previsible que herede sus sesgos, pero no hay mediciones que lo cuantifiquen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/unNyx/DeepSeek-V4.1-Flash-1214-753B-AtomicUnsloth-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- LoRA uncensored de AtomicChat (GGUF): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Metodologia de merge y recetas de cuantizacion de AtomicChat (GSQ-RCO): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Organizacion DeepSeek en Hugging Face: https://huggingface.co/deepseek-ai
- Organizacion AtomicChat en Hugging Face: https://huggingface.co/AtomicChat
