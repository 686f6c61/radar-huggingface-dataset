# VoidBee/NemoChonk-Nano-56B-EXL3-3.22bpw

## Resumen

NemoChonk-Nano-56B-EXL3-3.22bpw es una cuantizacion en formato ExLlamaV3 (EXL3) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, concretamente de una variante de 56 000 millones de parametros destilada o recortada por el autor VoidBee. Se publica con un peso medio de 3,22 bits por peso (bpw) y una cabeza de salida a 6,01 bpw, lo que reduce el modelo a 25,61 GB en disco en cuatro shards de safetensors.

El objetivo es permitir la ejecucion en GPU de consumo de un modelo de gran tamano con una perdida de calidad medida y acotada. El autor reporta una NLL de validacion en ingles de 1,8254 (perplejidad 6,20) frente a la referencia BF16 con NLL 1,7903 (perplejidad 5,99), es decir, un incremento de perplejidad inferior al 4 %. Se trata de una publicacion recien creada (1 de enero de 2027) con cero descargas y cero likes, orientada a usuarios avanzados de ExLlamaV3.

La relevancia practica es que un modelo de la familia de 95B-A7B (arquitectura MoE con 7B activos, segun la nomenclatura del base_model) puede servirse en un unico equipo de 48 GB con margen para cache KV, manteniendo un esquema de cuantizacion «stock» generado directamente con las herramientas oficiales de ExLlamaV3, sin retoques propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma explicita; el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview sugiere una arquitectura transformer con mezcla de expertos (MoE) segun la nomenclatura del nombre |
| Parametros totales | 12 795 455 711 segun los metadatos de pesos completos del Hub para esta cuantizacion; el nombre del repositorio indica 56B en la variante cuantizada y el base_model indica 95B en el modelo de origen (no disponible una cifra coherente que los reconcilie) |
| Parametros activos | No disponible; el sufijo A7B del base_model sugiere aproximadamente 7 000 millones activos, sin confirmacion en la informacion proporcionada |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso configura max_num_tokens=4096 en la cache |
| Tipos de cuantizacion | ExLlamaV3 (EXL3) a 3,22 bpw de media, con cabeza de salida a 6,01 bpw |
| Idiomas soportados | No disponibles; la NLL de validacion reportada es en ingles |
| Licencia | other (heredada del modelo base; sin detalles de terminos en la informacion proporcionada) |
| Formato de pesos | safetensors (4 shards, 25,61 GB en disco), compatible con ExLlamaV3 |

## Arquitectura y entrenamiento

No se dispone de la model card del modelo base, por lo que no se pueden detallar los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO. La informacion del repositorio corresponde unicamente al proceso de cuantizacion posterior.

El modelo es una cuantizacion ExLlamaV3 «stock» ejecutada por VoidBee sobre una variante de 56B de NemoChonk-Nano. El esquema asigna 3,22 bits por peso de media y reserva 6,01 bpw para la cabeza de salida, un patron habitual para preservar la fidelidad de la proyeccion final, especialmente sensible en modelos MoE con vocabulario grande. La validacion reportada por el autor es una NLL de 1,8254 (ppl 6,20) en ingles frente a 1,7903 (ppl 5,99) de la referencia BF16, lo que indica una degradacion de aproximadamente 0,035 en NLL y 0,21 en perplejidad. No se reportan metricas de precision en tareas generativas (codigo, matematicas, instrucciones).

## Capacidades

- Generacion de texto autoregresiva en ingles (unico idioma con evidencia de validacion en la informacion proporcionada).
- Ejecucion en inferencia con ExLlamaV3, incluyendo carga por shards y cache de tokens configurable (el ejemplo usa 4096 tokens de cache).
- Compatibilidad con el ecosistema ExLlamaV3 (Config, Model, Cache, Generator, Job, Tokenizer).
- Soporte de razonamiento, codigo, matematicas, tool calling, function calling, agentes o capacidades multimodales: no disponible; no se documenta ninguno en la informacion proporcionada.
- Capacidades multilingues: no disponible; solo hay evidencia de validacion en ingles.
- Capacidad especial de thinking mode, vision o audio: no disponible.

## Casos de uso

- Despliegue local en GPU de consumo: con 25,61 GB en disco, el modelo cabe en GPUs de 32 GB (por ejemplo, una RTX 5090) para ventanas de pocos miles de tokens, o en GPUs de 48 GB (RTX 6000 Ada, A5000/A6000, L40S) con margen amplio para el cache KV de inferencia.
- Evaluacion comparativa de cuantizaciones: el autor publica la NLL exacta frente a BF16 (1,8254 frente a 1,7903), lo que convierte este repositorio en un punto de referencia controlado para comparar el impacto de EXL3 3,22 bpw con otras tecnicas (GGUF Q4, AWQ, GPTQ) sobre el mismo modelo base.
- Servicio de chat con contexto moderado en produccion interna: usando ExLlamaV3 con max_num_tokens=4096, el modelo puede atender conversaciones multi-turno en aplicaciones internas donde la latencia de arranque y el uso de VRAM son criticos.
- Investigacion sobre modelos MoE de gran tamano: permite reproducir experimentos sobre arquitecturas MoE «NemoChonk» sin hardware de centro de datos, cuantizando y sirviendo con las herramientas estandar de ExLlamaV3.
- Base para destilaciones o ajustes finos posteriores: los pesos safetensors en EXL3 pueden usarse como referencia para evaluar tecnicas de recuperacion de calidad (QAT, calibracion especifica) o para construir versiones de menor bpw.
- Integracion en pipelines de generacion de texto por lotes en entornos con GPU unica: el modelo cargado en un solo dispositivo y una cache de 4096 tokens permite procesar documentos largos con un coste de memoria predecible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es la NLL de validacion en ingles:

| Metrica | EXL3 3,22 bpw | Referencia BF16 |
|---|---|---|
| NLL de validacion (ingles) | 1,8254 | 1,7903 |
| Perplejidad (ppl) | 6,20 | 5,99 |

La degradacion es de 0,035 en NLL y 0,21 en perplejidad, aproximadamente un 3,5 % de aumento relativo de la perplejidad.

## Requisitos de hardware

- VRAM estimada para inferencia: 25,61 GB solo para los pesos. Con cache de 4096 tokens y overhead de CUDA y activaciones, se recomienda un minimo de 28-30 GB para caber con holgura.
- GPU recomendadas: RTX 5090 (32 GB) para ventanas cortas; RTX 6000 Ada, L40S, A6000 o A5000 (48 GB) para ventanas mayores; A100/H100 no aportan ventaja de memoria pero pueden ofrecer mayor ancho de banda para lotes grandes.
- Cabe en GPU de consumo: si, en GPUs de 32 GB o superiores; las de 24 GB (RTX 4090, 3090) no son suficientes para los pesos sin tecnicas adicionales.
- Opciones de despliegue: ExLlamaV3 (formato nativo del repositorio, unico soportado de forma explicita en la informacion proporcionada). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni de sus benchmarks, ni de sus cuantizaciones equivalentes). La unica referencia disponible es el propio modelo base:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoidBee/NemoChonk-Nano-56B-EXL3-3.22bpw | 12,8 mM en metadatos; 56B en nombre | No disponible | NLL 1,8254 en ingles | other | Hugging Face (safetensors EXL3) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (BF16) | 95B en nombre, 7B activos segun nomenclatura | No disponible | NLL 1,7903 en ingles | other | Hugging Face (referencia del base_model) |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Cero descargas y cero likes en el momento de la consulta: no existe evidencia de adopcion ni de validacion independiente.
- Incoherencia entre el nombre del repositorio (56B), el base_model (95B) y los metadatos de pesos completos (12,8 mM para la cuantizacion): conviene verificar la configuracion real antes de planificar el despliegue.
- Licencia «other» heredada del modelo base sin terminos documentados en la model card: es imprescindible revisar la licencia de mistralai/NemoChonk-Nano-95B-A7B-Preview antes de cualquier uso comercial.
- Riesgo de alucinacion no caracterizado: no se reportan evaluaciones de factualidad ni tasas de alucinacion.
- Solo hay evidencia de validacion en ingles; el rendimiento multilingue no esta documentado.
- La cuantizacion de 3,22 bpw supone una perdida medible de calidad (NLL 1,8254 frente a 1,7903 en BF16); en tareas sensibles a precision como codigo o matematicas el degradado puede ser mayor que el sugerido por la perplejidad.
- Compatibilidad restringida a ExLlamaV3: el formato EXL3 no se carga en vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible, lo que limita las opciones de despliegue a entornos compatibles con exllamav3.
- El ejemplo de uso fija max_num_tokens=4096; aumentarlo exige mas VRAM y puede acercar el consumo al limite de GPUs de 32 GB.
- Modelo con fecha de creacion muy reciente y sin mantenimiento documentado; no se indica si habra actualizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VoidBee/NemoChonk-Nano-56B-EXL3-3.22bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
