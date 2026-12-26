# zouyee/gemma-4-26B-A4B-it-DSpine

## Resumen

`zouyee/gemma-4-26B-A4B-it-DSpine` es un modelo borrador (draft model) de decodificacion especulativa disenado para acelerar la inferencia de `google/gemma-4-26B-A4B-it`. Lo publica el usuario zouyee dentro del proyecto `dmlx`, un runtime de inferencia nativo para Metal en Apple Silicon. No es un modelo de proposito general: su unica funcion es proponer bloques de tokens que el modelo objetivo valida en paralelo, reduciendo el numero de pasos autorregresivos necesarios.

La arquitectura sigue el esquema DSpine (block-parallel speculative decoding con mascara causal adyacente), descrito en el articulo arXiv:2609.36173. El borrador consta de 5 capas causales GQA (H=2816, I=8448, 16 cabezas de atencion, 4 de clave/valor, dimension de cabeza 128) y un puente de codigos de 512 entradas con rango 256, top-k de 16 y tamano de bloque 8. Los pesos completos del Hub suman aproximadamente 614 millones de parametros y el repositorio ocupa 1,2 GB en formato safetensors para la libreria MLX.

Su relevancia es practica: permite aplicar decodificacion especulativa con el contrato de checkpoints de Tencent DSpine (`dspine_mlx` / `sglang_dspine`) sobre hardware Apple Silicon, algo que normalmente requiere infraestructura CUDA. Se distribuye bajo licencia Apache 2.0 y es compatible con el modo nativo `is_dspine=1` del runtime dmlx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador DSpine de decodificacion especulativa: 5 capas causales GQA (H=2816, I=8448, nh=16, nkv=4, hd=128) mas puente de codigos |
| Parametros totales | 614.173.184 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors/MLX; el repositorio no declara variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |
| Modelo objetivo | google/gemma-4-26B-A4B-it (capas objetivo: [1, 8, 15, 22, 28]) |
| Tamano de bloque especulativo | 8 |
| Puente de codigos | code_size=512, rank=256, head_topk=16 |
| Tamano del repositorio | 1,2 GB |
| Libreria / runtime | MLX (dmlx, Metal nativo, `is_dspine=1`) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa block-parallel con mascara causal adyacente, segun la arquitectura DSpine. En lugar de predecir un token por paso, el borrador genera un bloque de 8 tokens candidatos que el modelo objetivo `gemma-4-26B-A4B-it` verifica simultaneamente. El borrador lee representaciones de las capas 1, 8, 15, 22 y 28 del modelo objetivo y las proyecta mediante un puente de codigos (code_size=512, rank=256, head_topk=16) hacia el espacio de tokens del objetivo.

El entrenamiento emplea destilacion en dos pasadas: una primera pasada con entropia cruzada causal paralela y una segunda pasada de refinamiento con teacher forcing del ultimo escritor exacto (last-write refinement). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. No se infiere un esquema MoE en el borrador: los 614 millones de parametros son densos, con independencia de que el modelo objetivo Gemma 4 26B-A4B sea MoE.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre `google/gemma-4-26B-A4B-it`.
- Produccion de bloques paralelos de hasta 8 tokens con mascara causal adyacente.
- Consumo de representaciones intermedias de 5 capas del modelo objetivo.
- Compatibilidad con el contrato de checkpoints DSpine (`dspine_mlx` / `sglang_dspine`) y con el modo nativo `is_dspine=1` de dmlx.
- Ejecucion en Metal nativo sobre Apple Silicon mediante MLX.
- No es un modelo de chat ni de instrucciones: no tiene capacidades propias de razonamiento, codigo, matematicas, vision ni tool calling; hereda las del modelo objetivo al que acelera.
- No se documenta soporte multilingue propio.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- **Aceleracion de inferencia local en Mac**: cargar el borrador junto a `gemma-4-26B-A4B-it` en dmlx con `is_dspine=1` para reducir el numero de pasos autorregresivos en Apple Silicon.
- **Servidores de desarrollo con Metal**: desplegar el par objetivo+borrador en estaciones de trabajo Mac para prototipar aplicaciones basadas en Gemma 4 sin GPU NVIDIA.
- **Integracion en `sglang_dspine`**: reutilizar el checkpoint bajo el contrato de DSpine para pipelines que ya usan esa interfaz de decodificacion especulativa.
- **Benchmarking de decodificacion especulativa**: usar el borrador como referencia reproducible para medir la tasa de aceptacion de bloques de 8 tokens frente al modelo objetivo.
- **Experimentacion en destilacion de borradores**: el codigo de dmlx sirve como base para reproducir el pipeline de dos pasadas y adaptarlo a otros modelos objetivo.
- **Reduccion de latencia en asistentes de codigo locales**: en tareas de generacion larga y repetitiva (por ejemplo, autocompletado), el borrador amortiza el coste de verificacion del modelo objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion, speedup medido ni comparativas con otros borradores.

## Requisitos de hardware

- Orientado a Apple Silicon con Metal mediante MLX; no se documenta soporte CUDA.
- Repositorio de 1,2 GB en safetensors; el peso del borrador (614 millones de parametros) es el dominante en el consumo de memoria del borrador, pero el modelo objetivo `gemma-4-26B-A4B-it` es el que determina el grueso de la VRAM/unified memory necesaria.
- No se especifica VRAM minima ni recomendada en la informacion disponible.
- GPU recomendadas: no disponibles para el borrador; el runtime dmlx apunta a SoC de Apple (M-series) con Metal.
- Opciones de despliegue: dmlx (Metal nativo, `is_dspine=1`), contrato DSpine (`dspine_mlx` / `sglang_dspine`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros borradores DSpine ni checkpoints de decodificacion especulativa con los que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Es un borrador de decodificacion especulativa: no debe usarse como modelo generativo autonomo ni de chat.
- Hereda los sesgos, el riesgo de alucinacion y las limitaciones de idioma del modelo objetivo `gemma-4-26B-A4B-it`; no se documentan sesgos propios.
- No se documentan longitudes de contexto, idiomas soportados ni cuantizaciones disponibles.
- La licencia apache-2.0 del borrador no exime de cumplir los terminos del modelo base Gemma 4 de Google; conviene revisar su licencia y politica de uso antes de produccion.
- Fijado a 5 capas y a la topologia del objetivo Gemma 4 26B-A4B: no es portable a otros modelos sin reentrenar.
- Compatibilidad restringida al runtime dmlx (Metal/Apple Silicon) y al contrato DSpine; no se documenta funcionamiento en entornos CUDA.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zouyee/gemma-4-26B-A4B-it-DSpine
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Runtime y pipeline de destilacion (dmlx): https://github.com/zouyee/dmlx
- Articulo DSpine: https://arxiv.org/abs/2609.36173
