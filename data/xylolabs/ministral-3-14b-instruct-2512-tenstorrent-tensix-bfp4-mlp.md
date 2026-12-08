# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion del modelo Mistral Ministral-3-14B-Instruct-2512-BF16, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la torre de texto del original (la torre de vision y su proyector se eliminan), con 13.506.073.600 parametros y una licencia Apache 2.0 que permite uso comercial.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue: aplica cuantizacion de punto flotante por bloques (block floating point, BFP) sobre las matrices MLP en formato bfloat4_b y sobre la atencion en bfloat8_b, dejando el resto en bf16. Esto reduce el peso empaquetado a 10,576 GB frente a los 15,609 GB de la variante BFP8, manteniendo una divergencia KL media de 0,01849 respecto a BF16 medida sobre 12.104 posiciones de texto en ingles y coreano.

El modelo esta pensado para desarrolladores que despliegan inferencia sobre hardware Tenstorrent mediante tt-metal y tt-transformers, no para ejecucion convencional en GPU. Soporta once idiomas (ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe) y hereda las capacidades de instruccion del modelo base de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Ministral-3-14B-Instruct), cuantizado para NPU Tensix |
| Parametros totales | 13.506.073.600 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); variante BFP8 con atencion y MLP en bfloat8_b |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado Tensix), con metadatos quant4.json y model.safetensors.index.json |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Ministral-3 de Mistral AI, ajustado para instrucciones (Instruct) y con fecha de corte de diciembre de 2025 segun el nombre del checkpoint. Xylolabs no reentrena el modelo: toma los pesos BF16 y aplica un esquema de cuantizacion post-entrenamiento de punto flotante por bloques (block floating point), con un formato propio denominado tensix-bfp-gptq. En la variante BFP4, las proyecciones MLP se almacenan como bfloat4_b y las proyecciones de atencion como bfloat8_b, mientras que el resto de tensores permanece en bf16.

La innovacion tecnica principal es la compatibilidad nativa con las NPU Tensix: los pesos se organizan en layout TILE y se mapean a los tipos ttnn.bfloat4_b y ttnn.bfloat8_b, con scripts pack_tensix.py y verify_grid.py que permiten empaquetar y verificar el round-trip numerico contra los tensores originales. La evaluacion de calidad se realizo mediante divergencia KL sobre 12.104 posiciones de WikiText-2 y Wikipedia en coreano, con un limite de 1,5 veces la KL de referencia de una cuantizacion Q4_K_M. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto e instrucciones en once idiomas, incluyendo espanol, arabe y coreano.
- Razonamiento de multiples pasos y conversacion multi-turno, heredado del ajuste Instruct del modelo base.
- Generacion de codigo y matematicas, segun las capacidades declaradas del modelo Mistral original (no verificadas en esta ficha).
- Soporte de plantilla de chat mediante apply_chat_template de Hugging Face.
- Ejecucion sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) a traves de tt-metal v0.81.1 y tt-transformers.
- Compatibilidad con transformers para inferencia en bf16 con device_map="auto".
- No incluye torre de vision ni proyector multimodal: la variante publicada es exclusivamente de texto.
- No se documenta soporte explicito de tool calling ni de modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado para ejecutarse en NPU Wormhole y Blackhole mediante tt-metal, lo que permite inferencia de un modelo de 13,5B en aceleradores no GPU con un consumo y un coste por token potencialmente menores.
- Servicio de generacion de texto en produccion sobre Tensix: con 10,576 GB empaquetados en BFP4, cabe en la memoria DRAM de una NPU Tensix y permite servir peticiones de chat en lote 1 con la configuracion de precision documentada.
- Atencion al cliente multilingue: al cubrir once idiomas, incluido espanol, puede gestionar conversaciones en distintos mercados con un unico checkpoint, siempre que la ventana de contexto del modelo base sea suficiente (no confirmada aqui).
- Asistencia a desarrolladores en entornos edge o de bajo consumo: la cuantizacion BFP4 reduce el ancho de banda de memoria, lo que resulta adecuado para estaciones de trabajo con aceleradores Tenstorrent en lugar de GPU.
- Investigacion en cuantizacion: el par BFP4/BFP8 con metricas KL publicadas sirve como referencia para estudiar el impacto de la cuantizacion por bloques en modelos de 13B.
- Prototipado de pipelines de texto en Python: la ruta estandar con transformers y safetensors permite validar el modelo en CPU o GPU antes de portarlo a Tensix.
- Evaluacion comparativa de precision: los scripts verify_grid.py y pack_tensix.py permiten auditar la fidelidad numerica de los pesos empaquetados antes de desplegar.

## Benchmarks y rendimiento

| Variante | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| Xylolabs text-BFP4 | MLP bfloat4_b, atencion bfloat8_b, resto bf16 | 10,576 | 0,01849 |
| Xylolabs text-BFP8 | Atencion y MLP bfloat8_b, resto bf16 | 15,609 | 0,00046 |

La KL se midio sobre 12.104 posiciones de WikiText-2 (test) y Wikipedia en coreano, con y sin plantilla de chat, con un limite de 1,5 veces la KL de referencia de Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria de acelerador: 10,576 GB para la variante BFP4 y 15,609 GB para BFP8, en formato empaquetado.
- GPU: no es el destino principal; puede ejecutarse en GPU con transformers en bf16, lo que requiere aproximadamente 27 GB de VRAM para los 13,5B parametros mas overhead.
- Consumer GPU: la variante BFP4 empaquetada no esta pensada para GPU de consumo; en GPU, una RTX 4090 (24 GB) puede alojar el modelo en bf16 o cuantizaciones estandar, pero no los formatos Tensix.
- NPU: Tenstorrent Wormhole y Blackhole, con tt-metal v0.81.1 y tt-transformers.
- Despliegue: tt-transformers con simple_text_demo.py, o transformers con AutoModelForCausalLM para validacion en CPU/GPU.
- Latencia y throughput: no disponibles; la model card solo documenta una prueba de rendimiento batch-1 sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP (este) | 13,5B | no disponible | Apache 2.0 | Hugging Face, pesos Tensix | Cuantizado para NPU Tensix, sin vision |
| Ministral-3-14B-Instruct-2512-BF16 (base) | 13,5B | no disponible | Apache 2.0 | Hugging Face | Pesos completos en bf16, incluye vision |
| Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP8 | 13,5B | no disponible | Apache 2.0 | Hugging Face | Mayor fidelidad (KL 0,00046), 15,609 GB |
| Mistral NeMo 12B | 12B | 128k (segun Mistral) | Apache 2.0 | Hugging Face | Alternativa de tamano similar en GPU estandar |

## Limitaciones y advertencias

- No es un modelo nuevo: es una cuantizacion del checkpoint de Mistral; cualquier sesgo o limitacion del modelo base se hereda.
- La variante publicada elimina la torre de vision y el proyector, por lo que no admite entradas de imagen.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,01849 frente a BF16, mayor que la de BFP8 (0,00046); puede degradar tareas sensibles a la precision numerica.
- Los formatos de pesos son especificos de Tensix y no se cargan directamente en GPU estandar sin conversion.
- Requiere tt-metal v0.81.1 y la opcion --use_hf_rope; otras versiones pueden no ser compatibles.
- No se documenta la longitud de contexto del modelo base en esta ficha, lo que impide garantizar conversaciones de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero la model card del modelo base anade la restriccion de no infringir derechos de terceros, incluida propiedad intelectual.
- Riesgo de alucinacion y sesgos no cuantificados en la informacion disponible.
- El modelo tiene 210 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks completos: BENCHMARKS.md dentro del repositorio del modelo
- Licencia: LICENSE dentro del repositorio del modelo
