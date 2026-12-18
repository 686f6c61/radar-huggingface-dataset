# sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ6e

## Resumen

Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ6e es una cuantizacion en formato MLX (6,86 bits por peso de media, etiquetada como oQ6e) del modelo Qwen4-35B-A3B-OBLITERATED, una variante "abliterated" (sin las capas de rechazo del alineamiento) del Qwen4-35B-A3B de Qwen. La publica el usuario sunkencity en Hugging Face y esta empaquetada como checkpoint nativo para Apple Silicon, con el modelo de lenguaje, el encoder de vision, el embedding n-gram y la cabeza oficial de prediccion multi-token (MTP) para decodificacion especulativa en un unico directorio de 48,7 GB.

El modelo es un MoE multimodal (image-text-to-text) de la familia Qwen4 con 35B de parametros totales y 3B activos, segun la nomenclatura del nombre. La relevancia de esta ficha concreta es de despliegue: el autor reporta, medido en un MacBook Pro con M4 Max y 128 GB de memoria, una velocidad de generacion de aproximadamente 1,5x frente al GGUF Q8_0 ejecutado con llama.cpp, un 20% menos de tamano de descarga y una perplejidad indistinguible del build de 8 bits en las comprobaciones realizadas.

No obstante, conviene senalar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, que la model card esta truncada en la informacion disponible y que el rendimiento declarado depende del runtime oMLX: con el motor MLX por defecto de LM Studio el mismo checkpoint fue mas lento que el GGUF (62 tokens/s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4, tag `qwen4_moe`), con cabeza MTP para decodificacion especulativa |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible (la model card menciona pruebas con contexto de 16k y prompts de 9.200 tokens) |
| Tipos de cuantizacion | oQ6e: 6,86 bits por peso de media (6-bit); familia disponible: oQ4e (4,96 bpw), oQ6e (6,86 bpw), oQ8e (8,74 bpw) y GGUF Q8_0/Q4_K_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`); existe variante GGUF en repositorio hermano |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) multimodal de la familia Qwen4, con 35B de parametros totales y 3B activos por token segun la denominacion del checkpoint. Incluye encoder de vision (pipeline `image-text-to-text`), embedding n-gram y una cabeza de prediccion multi-token (MTP) oficial, actualizada con los pesos MTP de Qwen del 7 al 8 de diciembre de 2026. El checkpoint integra todas estas piezas en un unico directorio.

La variante "OBLITERATED" procede de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un modelo base al que se le ha aplicado una tecnica de "abliteration" para eliminar o reducir el comportamiento de rechazo del alineamiento. Esta ficha es una cuantizacion post-entrenamiento de ese modelo base: no se especifican en la informacion disponible los datos de entrenamiento originales, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica destacable es el empaquetado MLX con soporte de decodificacion especulativa MTP y cuantizacion oQ6e (6,86 bpw) orientada a Apple Silicon.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Generacion de codigo: la model card incluye pruebas de escritura de modulos Python con tests.
- Procesamiento de imagenes (vision multimodal, pipeline image-text-to-text): la model card reporta 4 de 4 comprobaciones de lectura de imagenes superadas.
- Resumen de documentos largos: se reportan pruebas con documentos de 9.200 tokens.
- Decodificacion especulativa mediante cabeza MTP propia, que acelera la generacion sin cambiar el contenido generado.
- Modo "thinking" (la model card menciona filas de resultados en modo thinking por defecto; no se detalla el mecanismo).
- Modelo "abliterated"/uncensored: se ha reducido el comportamiento de rechazo del alineamiento.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso

- Generacion de texto largo en local sobre Apple Silicon: el checkpoint esta disenado para ejecutarse con el runtime oMLX en Macs con memoria unificada; en un M4 Max con 128 GB se midieron 106 tokens/s escribiendo un ensayo, frente a 68,8 tokens/s del GGUF Q8_0.
- Generacion de codigo asistida en el portatil: con la cabeza MTP activada se midieron 153,2 tokens/s escribiendo un modulo Python con tests, lo que lo hace viable para autocompletado y generacion de codigo interactiva en local sin GPU dedicada.
- Resumen de documentos largos: con prompts de 9.200 tokens el modelo genera a 96,4 tokens/s (118,3 con MTP) y lee el prompt a 1.508 tokens/s, con 6,11 s hasta el primer token; adecuado para resumir informes o articulos en local.
- Analisis de imagenes en local: el encoder de vision viene incluido en el mismo directorio y supera las 4 comprobaciones de lectura de imagenes reportadas, por lo que sirve para tareas de image-text-to-text sin depender de la nube.
- Prototipado de aplicaciones multimodales en LM Studio: el checkpoint se carga seleccionando el motor oMLX; util para desarrolladores que quieran probar un MoE multimodal de 35B en un Mac sin configurar infraestructura de servidor.
- Experimentacion con decodificacion especulativa: al incluir la cabeza MTP oficial, es un banco de pruebas para medir el efecto de la decodificacion especulativa sobre throughput en distintos prompts (ensayo, codigo, documento largo).
- Investigacion sobre modelos sin alineamiento de rechazo: la variante abliterated permite estudiar el comportamiento del modelo sin las capas de rechazo, siempre que se asuma el riesgo asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible. La model card si reporta metricas de calidad y velocidad medidas el 2026-12-17 en un MacBook Pro M4 Max con 128 GB:

| Metrica | GGUF Q8_0 (llama.cpp) | oQ6e (este build, oMLX) |
|---|---|---|
| Perplejidad WikiText-2 | 6,559 | 6,552 |
| Perplejidad codigo Python | 1,557 | 1,562 |
| Mismo token top, WikiText-2 | - | 92,4% |
| Mismo token top, codigo Python | - | 97,4% |
| Bateria de tareas evaluadas | 24 de 24 | 24 de 24 |
| Comprobaciones de lectura de imagen | 4 de 4 | 4 de 4 |

| Escenario (tokens/s, mediana de 3 ejecuciones) | GGUF Q8_0 | oQ6e | Aceleracion |
|---|---|---|---|
| Ensayo, thinking off | 68,8 | 106,0 | 1,54x |
| Ensayo con MTP en ambos lados | 65,6 | 109,4 | 1,67x |
| Modulo Python con tests | 68,8 | 106,1 | 1,54x |
| Modulo Python con tests, MTP | 105,7 | 153,2 | 1,45x |
| Resumen de documento de 9.200 tokens | 67,2 | 96,4 | 1,44x |
| Lectura de prompt de 9.200 tokens | 1.121 | 1.508 | 1,34x |
| Tiempo hasta primer token (9.200 tokens) | 8,22 s | 6,11 s | 1,34x antes |

## Requisitos de hardware

- Memoria en ejecucion: 46-47 GB con contexto de 16k, o 29 GB si la tabla n-gram se deja en el SSD (medido en M4 Max con 128 GB).
- Descarga: 48,7 GB (frente a 60,6 GB del GGUF Q8_0 y 62,1 GB del oQ8e; el oQ4e ocupa 35,2 GB).
- GPU recomendadas: Apple Silicon con memoria unificada; el autor midio en un MacBook Pro M4 Max con 128 GB. No se proporcionan mediciones para GPU NVIDIA (A100, H100, RTX 4090) porque el checkpoint es MLX nativo.
- Cabe en GPU consumer: si, en Macs Apple Silicon con suficiente memoria unificada (el autor indica 46-47 GB en ejecucion a 16k de contexto, o 29 GB con la tabla n-gram en SSD). No hay datos para GPU consumer NVIDIA.
- Opciones de despliegue: runtime oMLX (recomendado, necesario para la aceleracion reportada), LM Studio seleccionando el motor oMLX (con el motor MLX por defecto el rendimiento cae a 62 tokens/s, por debajo del GGUF). Para llama.cpp y derivados existe el repositorio hermano GGUF. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 106 tokens/s en generacion de texto, 153,2 tokens/s con MTP en codigo, 1.508 tokens/s de lectura de prompt y 6,11 s hasta el primer token con un prompt de 9.200 tokens (M4 Max, 128 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido (M4 Max) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oQ6e (este build) | 35B totales / 3B activos (sin verificar) | No disponible | 106 tokens/s ensayo; 153,2 con MTP en codigo; 48,7 GB | Apache 2.0 | MLX, 48,7 GB |
| oQ4e (mismo autor) | 35B / 3B (sin verificar) | No disponible | 117,1 tokens/s ensayo; 175,5 con MTP en codigo; 35,2 GB | Apache 2.0 | MLX, 35,2 GB |
| oQ8e (mismo autor) | 35B / 3B (sin verificar) | No disponible | 100,8 tokens/s ensayo; 146,1 con MTP en codigo; 62,1 GB | Apache 2.0 | MLX, 62,1 GB |
| GGUF Q8_0 (mismo autor) | 35B / 3B (sin verificar) | No disponible | 68,8 tokens/s ensayo; 105,7 con MTP en codigo; 60,0 GB | Apache 2.0 | GGUF (llama.cpp) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated"/uncensored: se ha eliminado o reducido el comportamiento de rechazo del alineamiento, lo que implica un riesgo elevado de generar contenido inapropiado o danoso sin filtros; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Solo ingles: el campo `language` declara unicamente `en`; no hay soporte multilingue documentado.
- Requiere Trust Remote Code: el tokenizer y el renderizado de chat ejecutan codigo Python incluido en el repositorio (el autor indica que son identicos a los del repositorio oficial de Qwen). Hay que activar esa opcion antes de cargar el modelo.
- Dependencia del runtime oMLX: la aceleracion reportada solo se obtiene con oMLX; con el motor MLX por defecto de LM Studio el checkpoint fue mas lento que el GGUF (62 tokens/s).
- Riesgo de alucinacion: no se ha publicado ninguna evaluacion de tasas de alucinacion en la informacion disponible.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; la model card esta truncada en la informacion disponible, por lo que faltan detalles de arquitectura y entrenamiento.
- Recuento de parametros sin verificar: el propio Hugging Face advierte que el recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de atribucion y las obligaciones derivadas del modelo base.
- Memoria: 46-47 GB en ejecucion a 16k de contexto lo hace inviable en Macs con menos de 64 GB de memoria unificada sin recurrir al modo con tabla n-gram en SSD (29 GB).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ6e
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Build oQ4e: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ4e
- Build oQ8e: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ8e
- Build GGUF: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF
- Resultados brutos: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ6e/tree/main/results
- Scripts de reproduccion: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ6e/tree/main/reproduce
