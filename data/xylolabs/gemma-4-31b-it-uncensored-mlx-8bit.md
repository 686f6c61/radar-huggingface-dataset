# Xylolabs/gemma-4-31B-it-Uncensored-MLX-8bit

## Resumen

Xylolabs/gemma-4-31B-it-Uncensored-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo google/gemma-4-31B-it, el modelo instructivo de 31 mil millones de parametros de la familia Gemma 4 de Google. La ficha corresponde a un derivado comunitario modificado para eliminar (abliterar) las capas de rechazo del modelo base, de modo que acepta el 100% de los prompts sin emitir denegaciones preprogramadas. Este derivado lo publica el usuario Xylolabs el 19 de diciembre de 2026 y se distribuye bajo licencia Apache 2.0, con acceso restringido en Hugging Face.

El modelo resuelve un caso de uso muy concreto: la ejecucion local, en hardware Apple Silicon, de un LLM generalista de 31B fuertemente alineado de origen pero sin barreras de contenido, empaquetado en un formato (MLX 8-bit) que reduce la huella de memoria frente a los pesos en bf16 y permite ejecutarlo con la libreria mlx-lm en Macs con memoria unificada. A fecha de esta ficha acumula 347 descargas y 0 me gusta, por lo que su adopcion es todavia marginal.

Es relevante ahora porque acompana la llegada de la familia Gemma 4 (referenciada en el arXiv 2607.02770) y porque demuestra el flujo habitual de cuantizacion comunitaria sobre modelos instructivos de Google, aunque obliga a asumir las advertencias eticas y legales de una modificacion de abliteracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles y configuracion exactos no disponibles en la informacion proporcionada |
| Parametros totales | 31B (segun denominacion del modelo base y del repositorio) |
| Parametros activos | No disponible (no se indica si el modelo base es Mixture of Experts) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (pesos MLX cuantizados a 8 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors; libreria mlx; tamano del repo 32,6 GB) |

## Arquitectura y entrenamiento

El modelo deriva directo de google/gemma-4-31B-it, un modelo de la familia Gemma 4 de Google, de 31B de parametros y variante instructiva (it), es decir, alineada para chat. La informacion disponible no desglosa la arquitectura interna (numero de capas, dimension de atencion, uso de atencion local/global o de MoE) ni el volumen de tokens de entrenamiento del base.

Sobre esa base se aplicaron dos procesos: primero, una abliteration o edicion de capas para eliminar las direcciones de rechazo del modelo alineado, etiqueta presente en los tags (`abliterated`, `uncensored`); segundo, cuantizacion de pesos a 8 bits en formato MLX. El autor no describe el metodo exacto de abliteration ni si hubo reentrenamiento posterior; la ficha de Hugging Face no contiene model card detallada.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Acepta todos los prompts sin denegaciones preprogramadas, al haber sido abliterado (etiqueta uncensored).
- Idiomas concretos: no disponibles (la ficha no especifica cobertura).
- Soporte de tool calling, agentes, vision, audio o razonamiento estructurado: no disponible en la informacion proporcionada; no se certifica ninguna capacidad mas alla de la generacion de texto.
- Inferencia local en Apple Silicon via mlx-lm (libreria MLX).

## Casos de uso

- Investigacion en alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del base Gemma 4-31B-it; es util para medir residualizacion de politicas de rechazo y sesgos tras editar capas.
- Generacion creativa sin filtros (ficcion, guiones, redaccion adulta): pensado para entornos controlados donde el filtro del modelo instructivo base supone un impedimento; la cuantizacion 8-bit MLX permite ejecutarlo en un Mac con memoria unificada.
- Prototipado local en Apple Silicon: con mlx-lm y pesos safetensors en formato MLX se carga sobre Macs con suficiente memoria (ver seccion de hardware) sin depender de GPU CUDA.
- Evaluacion de jailbreaks y red-teaming: sirve como modelo de referencia "sin censura" para comparar ataques y resistencias en estudios de seguridad de LLM.
- Generacion de codigo sin denegaciones (si el base hereda esas capacidades): se usaria en pipelines locales de asistencia de programacion; no hay datos que certifiquen este uso.
- Procesos internos sensibles a políticas de filtrado: contenido de dominio legal, medico o educativo donde el modelo base rechaza temas; requiere revision humana por riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 32,6 GB, lo que da un orden de magnitud de la huella de los pesos en 8 bits; con la sobrecarga de KV cache y activaciones se recomendaria al menos 40-48 GB de memoria unificada (estimacion derivada del tamano del repo, no de datos oficiales).
- GPU/Mac recomendados: Mac con Apple Silicon de 48 GB o 64 GB (M2/M3/M4 Max o Ultra); en hardware CUDA no se indica soporte nativo MLX.
- Cabe en consumer GPU: no en GPUs CUDA de 24 GB con este formato; requiere Macs de gama alta o servidores con memoria unificada amplia.
- Opciones de despliegue: mlx-lm (unico indicado en la ficha); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan nativamente MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-Uncensored-MLX-8bit | 31B | No disponible | Apache-2.0 | Gated en HF, formato MLX | Derivado abliterado 8-bit |
| google/gemma-4-31B-it (base) | 31B | No disponible | No disponible en la ficha | HF (base model) | Instructivo alineado, sin abliterar |
| Otras cuantizaciones oficiales de Gemma 4 (GGUF/bitsandbytes) | 31B | No disponible | No disponible | No verificado | No disponibles detalles en la informacion proporcionada |

Comparativa adicional con modelos de otra familia: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina el mecanismo de rechazo, pero no hace al modelo mas preciso ni mas seguro: aumenta el riesgo de contenido problematico y de alucinaciones sin verificacion.
- Riesgo de alucinacion propio de un LLM de 31B cuantizado a 8 bits; la cuantizacion puede degradar ligeramente la calidad respecto del base bf16.
- Licencia Apache-2.0 declarada por el publicador, pero el modelo base google/gemma-4-31B-it tiene sus propios terminos de uso que pueden imponer restricciones adicionales; conviene verificar la licencia del base antes de uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face.
- Formato MLX exclusivo: no se puede cargar en vLLM, llama.cpp ni Ollama sin conversion previa; el despliegue queda atado a Apple Silicon.
- Contexto e idiomas no documentados; no asumir ventanas largas ni multilingue sin prueba empirica.
- Sin model card detallada: no consta el procedimiento de abliteration ni la configuracion de cuantizacion, lo que dificulta reproducir el resultado.
- Uso en produccion no recomendado sin evaluaciones propias de seguridad y calidad, dado el estado incipiente del repositorio (0 me gusta, 347 descargas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Articulo referenciado en tags: arXiv:2607.02770 (https://arxiv.org/abs/2607.02770)
- Libreria de ejecucion: https://github.com/ml-explore/mlx-lm
