# Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8

## Resumen

Esta ficha describe una versión cuantizada del modelo ibm-granite/granite-3.0-8b-instruct, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos del modelo original de IBM a formatos de bloque de coma flotante (block floating point, BFP) que el hardware Tensix procesa de forma nativa a través de tt-metal y ttnn. El repositorio agrupa tres variantes: bf16 con escala residual plegada, bfp8 y bfp4.

El modelo base, Granite 3.0 8B Instruct, es un transformer decoder-only de 8.372 millones de parámetros (8,37 mil millones) desarrollado por IBM Research, entrenado con datos multilingües y orientado a instrucciones, con soporte declarado de inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino. La contribución de Xylolabs es permitir desplegar ese modelo en aceleradores Tenstorrent con pérdida de calidad medida y acotada frente a una referencia Q4_K_M de llama.cpp.

La relevancia es doble: por un lado, ofrece una ruta de despliegue en hardware alternativo a GPU (NPU de Tenstorrent), y por otro, documenta de forma cuantitativa la degradación introducida por cada formato (KL divergence media frente a bf16), lo que facilita decisiones de compromiso entre tamaño y fidelidad. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 3.0 8B Instruct), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 8.372.187.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | bf16 con escala residual plegada, bfp8 (bfloat8_b), bfp4 (bfloat4_b) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base declara 12 idiomas, entre ellos ingles, espanol, aleman, frances, japones, coreano y chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, con metadatos JSON de cuantizacion (quant4.json, model.safetensors.index.json) y scripts pack_tensix.py / verify_grid.py |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de tipo denso con aproximadamente 8,37 mil millones de parametros, publicado por IBM como Granite 3.0 8B Instruct. Esta version no reentrena el modelo: aplica cuantizacion post-entrenamiento a los pesos originales en bf16. La innovacion tecnica principal es el uso de formatos de bloque de coma flotante (bfloat8_b y bfloat4_b) que las NPU Tensix manipulan de forma nativa, junto con una tecnica de "residual folding" (plegado de la escala residual) aplicada en la variante bf16 para preservar la fidelidad numerica tras la conversion.

Las capas de atencion y MLP se cuantizan en bfp4 o bfp8, mientras que el resto de los tensores permanece en bf16. El repositorio incluye scripts para empaquetar matrices en el formato Tensix y verificar el round-trip de los valores empaquetados. La evaluacion de calidad se realizo mediante divergencia KL media frente a la referencia bf16, sobre 16.248 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como dentro de la plantilla de chat, con un limite de 1,5 veces la KL de la referencia Q4_K_M de llama.cpp. No se detalla en la informacion disponible el proceso de entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredadas del modelo Granite 3.0 8B Instruct.
- Razonamiento de proposito general y respuesta a preguntas.
- Generacion de codigo y asistencia en tareas de programacion (capacidad del modelo base).
- Soporte multilingue segun el modelo base (12 idiomas declarados, entre ellos espanol, aleman, frances, japones, coreano y chino).
- Compatibilidad con la plantilla de chat del modelo base (apply_chat_template).
- Despliegue en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Verificacion de integridad numerica de los pesos empaquetados mediante scripts incluidos.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling nativo ni modo de razonamiento explicito para esta version cuantizada.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: equipos que ya dispongan de aceleradores Wormhole o Blackhole pueden ejecutar el modelo en bfp8 con una KL media de 0,00120 frente a bf16, lo que permite servir inferencia de chat sin depender de GPU NVIDIA.
- Evaluacion de compromiso calidad/tamano: la variante bfp4 ocupa 4,886 GB empaquetados con KL media de 0,06716, util para entornos con memoria DRAM muy limitada donde se acepta cierta degradacion; la bfp8 ocupa 8,871 GB con KL de 0,00120.
- Prototipado de pipelines de inferencia en hardware alternativo: los scripts pack_tensix.py y verify_grid.py permiten validar el empaquetado de matrices antes de integrar el modelo en un runtime de produccion sobre Tensix.
- Servicio de asistencia conversacional multilingue: al conservar las capacidades del modelo base (incluido espanol y coreano, idiomas usados en la evaluacion KL), puede emplearse en atencion al cliente en esos idiomas con la plantilla de chat.
- Generacion de codigo y tareas de desarrollo en entornos con NPU: util para asistentes de programacion desplegados en infraestructura Tenstorrent, siempre que se valide la calidad en las tareas concretas.
- Investigacion en cuantizacion: el repositorio sirve como referencia reproducible para estudiar el efecto de bfp4 y bfp8 sobre la distribucion de salida, con metricas KL publicadas y scripts de verificacion.
- Despliegue en borde o entornos de bajo consumo: la variante bfp4, con menos de 5 GB empaquetados, encaja en escenarios donde el consumo energetico y la memoria son restrictivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es la divergencia KL media frente a bf16:

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bf16 (residual plegada) | 16,34 | 0,000832725213 |
| bfp8 | 8,871 | 0,00120 |
| bfp4 | 4,886 | 0,06716 |
| Referencia Q4_K_M (llama.cpp) | 4,943 | 0,05921 |

## Requisitos de hardware

- VRAM/DRAM estimada: bfp4 requiere unos 4,886 GB empaquetados; bfp8 unos 8,871 GB; bf16 unos 16,34 GB. Son tamanos de pesos, sin contar activaciones ni cache KV.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, mediante ttnn y tt-metal.
- GPU consumer: no es el objetivo del repositorio; los pesos estan pensados para Tensix. La carga en transformers con dtype bfloat16 y device_map="auto" se documenta como via de inspeccion, no como despliegue optimizado en GPU.
- Opciones de despliegue: ttnn/tt-metal sobre dispositivo Tensix; transformers para carga y pruebas; scripts pack_tensix.py y verify_grid.py para empaquetado y verificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs granite-3.0-8b-instruct-Tenstorrent-Tensix (bfp8) | 8,37 B | no disponible | Apache 2.0 | Hugging Face (180 descargas) | Cuantizado para NPU Tensix; KL 0,00120 |
| ibm-granite/granite-3.0-8b-instruct | 8,37 B | no disponible | Apache 2.0 | Hugging Face | Modelo base en bf16; referencia de calidad |
| Q4_K_M del mismo modelo (llama.cpp) | 8,37 B | no disponible | Apache 2.0 | Ecosistema llama.cpp | Referencia de cuantizacion; KL 0,05921, 4,943 GB |

No se dispone de datos de benchmarks de tareas para comparar rendimiento cualitativo con alternativas como Llama 3.1 8B o Mistral 7B en la informacion proporcionada.

## Limitaciones y advertencias

- La variante bfp4 introduce una degradacion notable (KL media 0,06716, superior a la referencia Q4_K_M); no es recomendable para tareas sensibles a la fidelidad sin validacion previa.
- La evaluacion KL se limita a ingles y coreano sobre WikiText-2 y Wikipedia en coreano; no cubre espanol ni otros idiomas declarados por el modelo base.
- No se publican benchmarks de tareas downstream, por lo que el impacto real en razonamiento, codigo o matematicas no esta cuantificado.
- El modelo hereda los sesgos y el riesgo de alucinacion del modelo base Granite 3.0 8B Instruct, no mitigados por la cuantizacion.
- El despliegue optimizado requiere hardware Tenstorrent Tensix; en GPU el rendimiento no esta garantizado ni documentado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE y la licencia del modelo base para obligaciones de atribucion.
- El repositorio tiene un volumen de descargas bajo (180) y ninguna valoracion, lo que limita la validacion por parte de la comunidad.
- Los scripts pack_tensix.py y verify_grid.py son herramientas auxiliares de Xylolabs; su uso en produccion debe validarse.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix/blob/main/LICENSE
