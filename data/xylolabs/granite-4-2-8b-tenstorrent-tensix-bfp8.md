# Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8

## Resumen

Granite-4.2-8b-Tenstorrent-Tensix-BFP8 es una version cuantizada del modelo Granite 4.2 de 8.000 millones de parametros desarrollado por IBM, adaptada especificamente para su ejecucion sobre aceleradores Tensix de Tenstorrent. La cuantizacion la firma Xylolabs mediante su herramienta tensix-bfp-gptq, que aplica formatos de coma flotante por bloques (block floating point, BFP) propios de la arquitectura Tensix: bfloat8_b y bfloat4_b. El repositorio empaqueta ambos formatos en carpetas separadas junto con los pesos en bf16 sin cuantizar en las capas no seleccionadas.

El modelo base es un transformer decoder-only de tipo denso con 8.791.592.960 parametros, orientado a generacion de texto y disponible en doce idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino). Su relevancia actual radica en que permite desplegar un modelo de 8B sobre hardware NPU de Tenstorrent con una perdida de calidad medida y acotada: la divergencia KL media frente a bf16 es de 0,00487 para el formato bfp8 y de 0,13995 para bfp4, cifras calculadas sobre 16.216 posiciones de texto en ingles y coreano.

La ficha tecnica resulta especialmente util para equipos que evaluan alternativas de inferencia fuera de las GPU tradicionales, ya que documenta explicitamente el tamano empaquetado de cada variante (6,127 GB para bfp4 y 10,112 GB para bfp8) y ofrece scripts de empaquetado y verificacion para el runtime ttnn. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Granite 4.2 de IBM) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (BFP8) y bfloat4_b (BFP4) en atencion y MLP; resto en bf16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para ttnn/Tensix); carpetas bfp4/ y bfp8/ |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Granite 4.2 de IBM, un transformer decoder-only denso de 8B parametros. Xylolabs no reentrena el modelo: aplica un proceso de cuantizacion post-entrenamiento basado en GPTQ adaptado a los formatos de coma flotante por bloques que soporta el hardware Tensix. Concretamente, las capas de atencion y de MLP se almacenan en bfloat8_b o bfloat4_b, mientras que el resto de tensores permanece en bf16. Cada matriz cuantizada incluye metadatos en quant4.json que indican el formato aplicado por capa, y el repositorio proporciona pack_tensix.py y verify_grid.py para empaquetar las matrices en ttnn y verificar la ida y vuelta de los valores.

La innovacion tecnica principal es el uso de block floating point, un formato en el que un bloque de valores comparte un exponente comun, lo que encaja con la unidad de computo Tensix y reduce el ancho de banda de memoria sin recurrir a enteros de 4 u 8 bits. La calidad de la cuantizacion se documenta mediante divergencia KL media frente a bf16 sobre 16.216 posiciones de WikiText-2 y Wikipedia en coreano, tanto en texto plano como con la plantilla de chat. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto en doce idiomas, incluyendo espanol, aleman, frances, japones, coreano y chino.
- Razonamiento y respuesta conversacional multi-turno mediante plantilla de chat.
- Generacion de codigo y tareas de instruccion general, heredadas del modelo base Granite 4.2.
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado de forma independiente en esta cuantizacion).
- Ejecucion sobre aceleradores Tenstorrent Tensix mediante el runtime ttnn y el ecosistema tt-metal y tt-forge.
- Compatibilidad con transformers para inferencia en GPU/CPU usando los pesos bfp8 o bfp4 cargados como bfloat16.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta empaquetado para cargarse directamente en NPUs Tensix mediante ttnn, lo que permite servir generacion de texto en infraestructura no basada en GPU con un consumo energetico potencialmente menor.
- Inferencia en entornos con memoria limitada: la variante bfp4 ocupa 6,127 GB empaquetada, lo que facilita su carga en dispositivos con DRAM reducida o en nodos de borde con aceleradores Tensix.
- Servicio de chat multilingue: al cubrir doce idiomas, puede emplearse como backend de atencion al cliente en espanol, aleman, frances o japones usando la plantilla de chat incluida.
- Generacion de codigo en pipelines internos: el modelo base Granite esta orientado a tareas de programacion; la version cuantizada permite integrarlo en herramientas de autocompletado o revision siempre que la perdida de calidad de bfp8 (KL 0,00487) sea aceptable.
- Evaluacion comparativa de cuantizaciones: los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y medir la fidelidad de la cuantizacion, util para equipos que investigan formatos BFP.
- Prototipado con transformers: la carpeta bfp8 puede cargarse con AutoModelForCausalLM en bfloat16 para validar respuestas antes de migrar al runtime Tensix.
- Investigacion sobre eficiencia energetica: al ejecutarse sobre Tensix, sirve como banco de pruebas para comparar latencia y consumo frente a despliegues en GPU con cuantizaciones Q4_K_M.

## Benchmarks y rendimiento

| Metrica | bfp4 | bfp8 | BF16 (referencia) | Q4_K_M (llama.cpp) |
|---|---|---|---|---|
| Tamano empaquetado (GB) | 6,127 | 10,112 | 17,58 | 5,348 |
| KL media vs BF16 | 0,13995 | 0,00487 | 0 | 0,14751 |

La KL se calcula sobre 16.216 posiciones de WikiText-2 (test) y Wikipedia en coreano, en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 6,127 GB para la variante bfp4 y 10,112 GB para bfp8, segun el tamano empaquetado declarado.
- Hardware objetivo: aceleradores Tenstorrent Tensix con soporte de tt-metal y ttnn; el empaquetado se realiza con ttnn.as_tensor en TILE_LAYOUT y DRAM_MEMORY_CONFIG.
- GPU consumer: la variante bfp8 puede cargarse en GPUs con al menos 12-16 GB de VRAM usando transformers en bfloat16; bfp4 requiere menos memoria, aunque el rendimiento optimo se obtiene en Tensix.
- GPUs de datacenter: A100, H100 o similares pueden ejecutar los pesos con transformers, pero sin las ventajas del formato BFP nativo.
- Opciones de despliegue: transformers (carga directa), runtime ttnn/tt-metal para Tensix y scripts pack_tensix.py y verify_grid.py incluidos en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8 | 8,79B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.2-8b (base) | 8,79B | no disponible | bf16 | Apache 2.0 | Hugging Face |
| Q4_K_M de granite-4.2-8b (llama.cpp) | 8,79B | no disponible | enteros 4 bits | Apache 2.0 | Hugging Face / llama.cpp |
| Otros 8B densos (p. ej. Llama 3.1 8B) | ~8B | 128K (segun model card del original) | multiples | licencia propia | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas en el repositorio; no se dispone de datos de rendimiento en tareas que permitan comparar con otros modelos de 8B.

## Limitaciones y advertencias

- La cuantizacion bfp4 introduce una divergencia KL de 0,13995 frente a bf16, superior a la de Q4_K_M (0,14751 en la misma metrica pero con distinto esquema), por lo que puede degradar respuestas en tareas sensibles.
- La evaluacion de calidad se limita a ingles y coreano; no hay mediciones publicadas para espanol ni para el resto de idiomas soportados.
- El modelo esta optimizado para Tensix; fuera de ese hardware se pierde la ventaja del formato BFP y los pesos se cargan como bfloat16, con el coste de memoria asociado.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible; se heredan los del modelo base Granite 4.2.
- Riesgo de alucinacion propio de un modelo de 8B en tareas de conocimiento factual; no se han publicado evaluaciones de veracidad.
- La longitud de contexto no se especifica en la model card; conviene consultar la del modelo base antes de desplegar conversaciones largas.
- El repositorio tiene 181 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE por los cambios introducidos por Xylolabs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/granite-4.2-8b-Tenstorrent-Tensix/blob/main/LICENSE
