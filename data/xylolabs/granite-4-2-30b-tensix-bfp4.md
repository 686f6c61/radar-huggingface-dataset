# Xylolabs/granite-4.2-30b-Tensix-BFP4

## Resumen

Xylolabs/granite-4.2-30b-Tensix-BFP4 es una cuantizacion del modelo ibm-granite/granite-4.2-30b, desarrollada por Xylolabs y orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una distribucion de pesos cuantizados en formato block floating point de 4 bits (bfloat4_b) para las capas de atencion y MLP, manteniendo el resto de tensores en bf16. El objetivo es permitir la ejecucion del modelo de 29.276 millones de parametros en hardware de inferencia de Tenstorrent con un coste de memoria reducido y una degradacion controlada de la calidad.

El modelo base, granite-4.2-30b de IBM, es un transformer denso de proposito general con capacidades de generacion de texto, razonamiento, codigo y soporte multilingue en doce idiomas. Esta cuantizacion conserva la licencia Apache 2.0 y la interfaz de transformers, de modo que puede cargarse con AutoModelForCausalLM, aunque su rendimiento optimo se obtiene al empaquetar los pesos con las herramientas ttnn y tt-metal incluidas en el repositorio.

La relevancia actual de esta ficha radica en que ejemplifica el ecosistema emergente de cuantizacion especifica para aceleradores no GPU, en este caso las NPU Tensix. El repositorio incluye scripts de empaquetado (pack_tensix.py) y verificacion (verify_grid.py), asi como un fichero quant4.json que describe el formato por capa, lo que facilita la reproducibilidad del proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base granite-4.2-30b); pesos cuantizados en block floating point bfloat4_b para atencion y MLP |
| Parametros totales | 29.276.770.304 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; resto de tensores en bf16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta bfp4/, con quant4.json e index.json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo granite-4.2-30b de IBM, un transformer denso de aproximadamente 29.280 millones de parametros. Esta distribucion no reentrena el modelo: aplica un esquema de cuantizacion post-entrenamiento (PTQ) basado en block floating point de 4 bits sobre las matrices de atencion y MLP, dejando el resto de tensores en bfloat16. El formato bfloat4_b agrupa bloques de valores con un exponente compartido, lo que reduce el error de cuantizacion respecto a una cuantizacion escalar uniforme de 4 bits.

El proceso de cuantizacion se documenta con una metrica de divergencia KL media de 0,09391 frente a la referencia en BF16, calculada sobre 16.216 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. El limite aceptado es 1,5 veces la KL de la referencia Q4_K_M. El repositorio incluye las herramientas tensix-bfp-gptq para empaquetar y verificar los pesos en las NPU Tensix, con soporte para Wormhole y Blackhole (TT-QuietBox 2), aunque el autor indica que aun no hay resultados destacados publicados en Blackhole.

## Capacidades

- Generacion de texto autoregresiva en doce idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Razonamiento y respuesta a instrucciones mediante plantilla de chat (apply_chat_template).
- Generacion de codigo y matematicas, heredadas del modelo base granite-4.2-30b.
- Soporte de tool calling y function calling, segun las capacidades del modelo base.
- Capacidades de agente y razonamiento multi-paso, heredadas del modelo base.
- Ejecucion en NPU Tenstorrent Tensix mediante ttnn (bfloat4_b, TILE_LAYOUT, DRAM_MEMORY_CONFIG).
- Compatibilidad con transformers para inferencia en GPU/CPU usando los pesos cuantizados cargados como bfloat16.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia en NPU Tenstorrent: el modelo esta disenado para ejecutarse en Wormhole y Blackhole mediante ttnn, empaquetando las matrices con pack_tensix.py y verificando con verify_grid.py; es adecuado cuando se dispone de hardware Tenstorrent y se quiere evitar el coste de una GPU.
- Despliegue con memoria reducida: la cuantizacion BFP4 reduce el tamano empaquetado a 17,651 GB frente a los 58,6 GB del repositorio completo, lo que permite alojar el modelo en nodos con VRAM o DRAM limitada.
- Atencion al cliente multilingue: el soporte de doce idiomas y la plantilla de chat permiten gestionar conversaciones multi-turno en entornos con requisitos de idioma variados.
- Generacion de codigo en pipelines internos: la herencia del modelo base granite-4.2-30b y su soporte de tool calling lo hacen utilizable en asistentes de codigo y automatizacion de tareas de desarrollo.
- Evaluacion de cuantizacion: el repositorio incluye metricas KL y scripts de verificacion, por lo que sirve como referencia para comparar esquemas BFP4 frente a Q4_K_M en tareas de investigacion.
- Prototipado en hardware no GPU: permite validar flujos de inferencia en Tensix antes de comprometer despliegues mayores, gracias a la compatibilidad con transformers y ttnn.
- Razonamiento y respuesta a instrucciones en produccion: el modelo base esta orientado a instrucciones, lo que facilita su integracion en asistentes y sistemas de extraccion de informacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,09391 |
| Cobertura de la metrica KL | 16.216 posiciones (WikiText-2 test y Wikipedia en coreano, texto plano y plantilla de chat) |
| Limite de KL aceptado | 1,5 veces la referencia Q4_K_M |
| Tamano empaquetado (bfp4) | 17,651 GB |
| Resultados en Blackhole (TT-QuietBox 2) | no disponibles en la informacion proporcionada |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: los pesos empaquetados en bfp4 ocupan 17,651 GB; el repositorio completo ocupa 58,6 GB, por lo que se recomienda al menos 20 GB de memoria dedicada para la variante cuantizada.
- GPU recomendadas: no se especifican en la informacion; al ser una cuantizacion para Tensix, el hardware objetivo son las NPU Wormhole y Blackhole de Tenstorrent.
- Cabe en GPU de consumo: no confirmado; el tamano empaquetado de 17,651 GB sugiere que podria ajustarse en GPUs con 24 GB o mas, pero no hay datos oficiales.
- Opciones de despliegue: transformers (AutoModelForCausalLM con dtype bfloat16 y device_map auto), ttnn/tt-metal para Tensix, y las herramientas pack_tensix.py y verify_grid.py del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-Tensix-BFP4 | 29.276.770.304 | no disponible | BFP4 (bfloat4_b) | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.2-30b | 29.276.770.304 | no disponible | BF16 (original) | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M citada en la model card | no disponible | no disponible | Q4_K_M | no disponible | no disponible |

La comparativa se limita al modelo base y a la referencia Q4_K_M mencionada por el autor; no se dispone de datos de benchmarks de tareas para establecer comparaciones de rendimiento con alternativas.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0,09391 frente a BF16, lo que puede degradar la calidad en tareas sensibles.
- El autor no ha publicado resultados destacados en Blackhole (TT-QuietBox 2), por lo que el rendimiento en esa plataforma no esta validado.
- El modelo esta optimizado para Tensix; su uso en GPU requiere cargar los pesos como bfloat16, lo que anula parte de la ventaja de memoria.
- No se dispone de datos sobre sesgos, alucinacion o limitaciones de contexto especificos de esta cuantizacion; deben consultarse en la model card del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base y los avisos del fichero NOTICE.
- El repositorio tiene un numero bajo de descargas (145) y cero likes, lo que indica una validacion comunitaria limitada.
- Los scripts pack_tensix.py y verify_grid.py son responsabilidad de Xylolabs y no del autor del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tensix-BFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: https://huggingface.co/Xylolabs/granite-4.2-30b-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix/blob/main/LICENSE
