# OpensourceWTF/Qwen4-35B-A3B-HINT4L

## Resumen

Qwen4-35B-A3B-HINT4L es un pack cuantizado del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen. Lo publica el usuario OpensourceWTF bajo licencia Apache 2.0 y su proposito es ofrecer una version comprimida del modelo base que pueda ejecutarse en hardware Apple silicon de la familia M5, concretamente mediante el servidor mlx-serve y el plugin CommunityServe `qwen4_hint8`. La cuantizacion combina dos formatos propios del autor, HINT4L (4 bits con tabla de busqueda) para los expertos enrutados y HINT8 (8 bits con rotacion de Hadamard) para el tronco.

El modelo base Qwen4-35B-A3B es un MoE con 40.581.572.243 parametros totales segun los tensores safetensors del repositorio y, por el nombre, 3 mil millones de parametros activos por token. El pack ocupa 63,41 GB en disco, de los cuales 40,96 GB corresponden a una tabla n-gram en BF16 integrada en el embedding por capas de la capa 1, que el autor decidio no cuantizar. Sin esa tabla, el pack pesa 22,45 GB.

La relevancia de esta ficha radica en que documenta un formato de cuantizacion poco habitual (tablas de busqueda de 4 bits con selectores por grupo de 16 pesos) y en que ofrece metricas de fidelidad frente al modelo BF16 (KLD medio de 0,0392 y coincidencia del token mas probable del 92,21 %). No obstante, el repositorio se encuentra en estado de subida incompleta en el momento de la publicacion de la model card, lo que exige cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), familia Qwen4 |
| Parametros totales | 40.581.572.243 (segun safetensors del repositorio) |
| Parametros activos | 3B (inferido del nombre A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HINT4L (4 bits con tabla de busqueda y selectores) para expertos enrutados; HINT8 (8 bits con rotacion de Hadamard) para el tronco; tabla n-gram en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 archivos), formato de pack propietario HINT; requiere plugin `qwen4_hint8` en mlx-serve |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con 256 expertos por capa y bancos de proyeccion `gate_up_proj` y `down_proj` apilados sobre los expertos (82 bancos en total, dos de ellos en la cabeza MTP). El pack cuantizado no reentrena el modelo: aplica GPTQ sobre el modelo BF16 usando text de RedPajama para elegir los codigos a partir de las matrices de Hessian. El tronco (capas lineales fuera de los expertos enrutados) se cuantiza a HINT8, que multiplica cada bloque de 256 pesos por una matriz de Hadamard con signo de 256 puntos, almacena un codigo int8 por peso y una escala f32 por bloque (`s = max(a/127, 1e-20)`), y aplica la misma rotacion a las activaciones de entrada para preservar el producto.

Los expertos enrutados usan HINT4L, que reutiliza la rotacion de Hadamard pero ajusta las escalas f32 por bloque de 256 pesos a los pesos reales en lugar de aplicar la regla de HINT8. Cada peso se codifica con 4 bits y cada grupo de 16 pesos lleva un selector de 4 bits que elige una de las 16 filas de una tabla int8 fija; el codigo elige uno de los 16 valores de esa fila. Las tablas viven en los kernels de TurboNAX, no en el pack. El resultado son 4,375 bits por peso en los expertos, 8,125 bits por peso en el tronco y 4,623 bits por peso sobre el conjunto de pesos lineales cuantizados. La tabla n-gram de 20,48 mil millones de valores BF16 (40,96 GB) se almacena en 128 tensores dentro del embedding por capas de la capa 1 y no se cuantiza.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque la model card no detalla tareas concretas.
- Codigo y matematicas: no se documentan explicitamente en la informacion disponible; se asumen por la familia Qwen4.
- Tool calling y function calling: no disponible en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta relleno).
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Ejecucion en Apple silicon: soportada mediante el plugin `qwen4_hint8` de mlx-serve, con productos int8 acelerados en las unidades NAX de los chips M5.

## Casos de uso

- Despliegue local en estaciones de trabajo Apple M5: el pack esta disenado para mlx-serve y los aceleradores NAX de los chips M5; un equipo con M5 Ultra y 512 GB puede servir el modelo completo, incluida la tabla n-gram, sin depender de GPUs NVIDIA.
- Prototipado de aplicaciones con MoE de gran tamano en macOS: permite probar el comportamiento de un modelo de 40.000 millones de parametros totales en un entorno de desarrollo local, con un peso en disco de 63,41 GB que cabe en el almacenamiento de un Mac de gama alta.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye `hint4l_report.json` con las metricas de fidelidad, lo que lo convierte en un banco de pruebas para comparar HINT4L frente a otras cuantizaciones (GPTQ, AWQ, GGUF) sobre el mismo modelo base.
- Investigacion sobre tablas de busqueda en cuantizacion: el esquema de selectores de 4 bits por grupo de 16 pesos y las tablas int8 fijas en los kernels son un caso de estudio util para quienes trabajan en formatos de compresion por debajo de 5 bits por peso.
- Servicio de inferencia experimental en entornos con hardware Apple: mediante el plugin CommunityServe, se puede exponer el modelo como servidor LLM para pruebas internas de latencia y calidad, siempre que se acepte el estado de subida incompleta del repositorio.
- Comparacion de fidelidad frente al BF16: la model card proporciona KLD medio, tasa de coincidencia top-1 y ratio de perplejidad, utiles para decidir si la perdida de calidad es aceptable en una aplicacion concreta antes de migrar de BF16 a este pack.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si incluye metricas de fidelidad frente al modelo BF16 medidas sobre Wikitext-2 (36 ventanas de 8.192 tokens, 294.876 posiciones, vocabulario completo):

| Metrica | HINT4L |
|---|---|
| KLD medio ± error estandar | 0,039183 ± 0,000824 |
| Coincidencia del token top-1 ± error estandar | 92,21 ± 0,12 % |
| Ratio de perplejidad ± error estandar | 1,000051 ± 0,000710 |
| KLD p99 | 0,4358 |
| KLD maximo | 8,693 |

La medicion se realizo en un M5 Ultra con 512 GB el 11 de diciembre de 2026, con el modelo BF16 como referencia en oMLX 0.8.5 y el pack en el plugin `qwen4_hint8` (commit `0ffd0893`, TurboNAX `13e349fc`). La velocidad no se midio en este pack; la model card remite a mediciones de una build anterior del repositorio.

## Requisitos de hardware

- VRAM/almacenamiento: el pack ocupa 63,41 GB en disco; sin la tabla n-gram, 22,45 GB. La tabla n-gram de 40,96 GB se carga en BF16 y debe residir en memoria unificada.
- GPU recomendadas: chips Apple M5 de la familia (M5 Ultra con 512 GB es el entorno de medida documentado). El plugin usa las unidades NAX del GPU de estos chips.
- GPU de consumo: no se documenta soporte para GPUs NVIDIA o AMD; el formato HINT depende de los kernels de TurboNAX y del plugin `qwen4_hint8`, especificos de Apple silicon.
- Opciones de despliegue: mlx-serve con el plugin CommunityServe `qwen4_hint8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos en este pack.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HINT4L (este pack) | 40,58 mil millones | no disponible | Apache 2.0 | Hugging Face, 62 descargas | Cuantizado a 4,623 bits por peso; solo Apple silicon via mlx-serve |
| Qwen4-35B-A3B (BF16) | 40,58 mil millones | no disponible | Apache 2.0 | Hugging Face | Modelo base de referencia; requiere mucho mas almacenamiento y memoria |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 40,58 mil millones | no disponible | Apache 2.0 | Habituales en el ecosistema | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion sobre alternativas directas de otros fabricantes con el mismo tamano y arquitectura MoE en la documentacion consultada.

## Limitaciones y advertencias

- El repositorio estaba en estado de subida incompleta el 11 de diciembre de 2026: los archivos del pack corresponden a una build anterior a la que describe la model card. Verificar el estado antes de usarlo en produccion.
- La tabla n-gram en BF16 representa el 64,6 % del tamano del pack (40,96 de 63,41 GB) y no esta cuantizada, lo que limita el ahorro de memoria y almacenamiento.
- El pack solo funciona con mlx-serve y el plugin `qwen4_hint8` en chips Apple M5; no es portable a otras plataformas de inferencia sin reimplementar los kernels de TurboNAX.
- La fidelidad frente al BF16 no es perfecta: KLD maximo de 8,693 y KLD p99 de 0,4358 indican que en algunas posiciones la distribucion de probabilidad diverge notablemente, con riesgo de degradacion en tareas sensibles a la precision.
- La model card no documenta sesgos, idiomas soportados, capacidades de tool calling ni resultados en benchmarks estandar; no se puede evaluar su idoneidad para tareas de codigo, matematicas o agentes sin pruebas adicionales.
- El numero de descargas (62) y de likes (0) es bajo, y el autor no ofrece garantias de mantenimiento; tratarlo como un experimento de cuantizacion mas que como un artefacto de produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen4-35B-A3B enlazada en la model card para confirmar compatibilidad.

## Enlaces

- Repositorio Hugging Face del pack: https://huggingface.co/OpensourceWTF/Qwen4-35B-A3B-HINT4L
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Servidor mlx-serve: https://github.com/ddalcu/mlx-serve
