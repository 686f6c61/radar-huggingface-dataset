# Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (NPUs). El modelo base es un transformer denso de 4.411.424.256 parametros, especializado en razonamiento con modo thinking, publicado bajo licencia Apache 2.0. Esta variante aplica cuantizacion de bloque en coma flotante (block floating point, BFP) sobre las capas de atencion y MLP, manteniendo el resto de pesos en bf16.

La relevancia de esta ficha reside en que no se trata de una cuantizacion generica para GPU, sino de un formato empaquetado especificamente para el stack de software de Tenstorrent (tt-metal, ttnn, tt-forge). El repositorio incluye dos variantes de cuantizacion, bfp4 y bfp8, con tamanos empaquetados de 2,822 GB y 4,639 GB respectivamente, ademas de scripts de empaquetado y verificacion. El autor reporta la divergencia KL respecto a BF16 para cada formato, lo que permite evaluar el coste de calidad de la cuantizacion.

El modelo hereda las capacidades del Qwen3-4B-Thinking-2507 original: generacion de texto, razonamiento multi-paso con etiquetas think, soporte de tool calling y capacidades multilingues. Su tamano compacto y su licencia permisiva lo hacen adecuado para despliegues en hardware de inferencia de bajo consumo, aunque su uso queda condicionado al ecosistema Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado en formato block floating point (BFP) para Tensix |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (bfp4), bfloat8_b (bfp8); resto de pesos en bf16 |
| Idiomas soportados | No disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con carpetas separadas bfp4/ y bfp8/ |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer denso de la familia Qwen3, con 4.411.424.256 parametros. Esta variante no reentrena el modelo: parte de los pesos originales y aplica cuantizacion de bloque en coma flotante (block floating point) sobre las capas de atencion y MLP, dejando el resto de tensores en bf16. El empaquetado se realiza con las herramientas `pack_tensix.py` y `verify_grid.py` del repositorio `tensix-bfp-gptq` v0.1.0, y los pesos resultantes se cargan mediante ttnn en dispositivos Tensix con layouts TILE_LAYOUT y memoria DRAM.

La model card reporta la divergencia KL respecto a BF16 sobre 16.256 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. Los valores son 0,04599 para bfp4 y 0,00087 para bfp8. A modo de referencia, el autor incluye Q4_K_M de llama.cpp con KL 0,04862, lo que situa a bfp4 ligeramente por debajo en divergencia que esa cuantizacion de 4 bits. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO), que corresponden al informe tecnico de Qwen3.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking del modelo base Qwen3-4B-Thinking-2507 (etiquetas think).
- Razonamiento matematico y resolucion de problemas, heredado del modelo base.
- Generacion de codigo, segun las capacidades del Qwen3-4B-Thinking-2507 original.
- Soporte de tool calling / function calling, propio de la familia Qwen3.
- Capacidades multilingues heredadas del modelo base; la evaluacion de cuantizacion cubre ingles y coreano.
- Ejecucion sobre NPUs Tenstorrent Tensix mediante ttnn y tt-metal.
- Carga en transformers con `dtype="bfloat16"` y `device_map="auto"` para las carpetas cuantizadas.

## Casos de uso

- Inferencia en hardware Tenstorrent: el modelo esta empaquetado para ejecutarse en NPUs Tensix con ttnn, lo que permite desplegar razonamiento de 4B parametros en aceleradores de bajo consumo energetico sin GPU convencional.
- Razonamiento con presupuesto de memoria reducido: la variante bfp4 ocupa 2,822 GB empaquetados, adecuada para entornos con DRAM limitada en dispositivos Tensix o para prototipado en equipos de gama media.
- Evaluacion de calidad de cuantizacion: los valores de KL reportados (0,04599 en bfp4 y 0,00087 en bfp8) permiten comparar el coste de calidad frente a Q4_K_M (0,04862) y decidir el formato segun la tolerancia del caso de uso.
- Asistentes conversacionales multi-turno: el modelo conserva la plantilla de chat de Qwen3 y el modo thinking, adecuado para dialogos con razonamiento intermedio en ingles y coreano.
- Pipelines de generacion de codigo asistida: al heredar el soporte de tool calling de Qwen3, puede integrarse en flujos de autocompletado o generacion de parches sobre el stack Tenstorrent.
- Investigacion en cuantizacion BFP: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y verificar la equivalencia numerica, util para estudiar formatos de bloque en flotante.
- Despliegue en entornos edge con licencia permisiva: la licencia Apache 2.0 facilita su incorporacion en productos comerciales sobre hardware Tensix.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El unico dato de rendimiento reportado es la divergencia KL respecto a BF16:

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| bfp4 | 2,822 | 0,04599 |
| bfp8 | 4,639 | 0,00087 |
| BF16 (base) | 8,04 | 0 |
| Q4_K_M (llama.cpp) | 2,497 | 0,04862 |

La KL se calcula sobre 16.256 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat.

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 2,822 GB para la carpeta bfp4 y 4,639 GB para bfp8 (pesos empaquetados); el modelo base en BF16 ocupa 8,04 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix, con el stack tt-metal, ttnn y tt-forge.
- Carga en GPU: la model card muestra carga con transformers en bf16 y `device_map="auto"`, por lo que puede ejecutarse en GPU convencionales, aunque el formato esta pensado para Tensix.
- GPU consumer: con 4.411.424.256 parametros, en bf16 requiere aproximadamente 8,8 GB de VRAM, por lo que cabe en GPUs de 12 GB o mas (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090). En bfp4 empaquetado el peso baja a 2,822 GB, pero la carga en transformers se realiza en bf16.
- Opciones de despliegue: ttnn/tt-metal sobre Tensix; transformers para carga en GPU; llama.cpp no soporta directamente el formato BFP Tensix (la referencia Q4_K_M es solo comparativa).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4 | 4.411.424.256 | No disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4.411.424.256 | No disponible | BF16 safetensors | Apache 2.0 | Hugging Face |
| Q4_K_M de llama.cpp (referencia del autor) | 4.411.424.256 (mismo base) | No disponible | 4 bits K-quant | Apache 2.0 (heredada) | llama.cpp |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion disponible no incluye modelos alternativos de otros autores con los que contrastar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,04599 frente a BF16, superior a la de BFP8 (0,00087); para tareas sensibles a la precision conviene usar bfp8 o el modelo base.
- El formato esta disenado para hardware Tenstorrent Tensix; fuera de ese ecosistema el uso de las carpetas cuantizadas no aporta ventajas y requiere conversion o carga en bf16.
- No se publican resultados de benchmarks de tareas, por lo que el rendimiento real en MMLU, HumanEval o GSM8K no esta verificado en la informacion disponible.
- La longitud de contexto del modelo base no se detalla en la informacion proporcionada; debe consultarse la model card de Qwen3-4B-Thinking-2507.
- Los sesgos conocidos del modelo base no se documentan en esta ficha; al heredar los pesos de Qwen3, arrastra los sesgos de su dataset de entrenamiento.
- Riesgo de alucinacion propio de los modelos generativos de 4B parametros, especialmente en modo thinking con cadenas de razonamiento largas.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE con los cambios indicados por el autor.
- El repositorio tiene 156 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico de Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
