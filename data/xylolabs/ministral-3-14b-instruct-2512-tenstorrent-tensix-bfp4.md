# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Ministral-3-14B-Instruct-2512 de Mistral AI, adaptada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole, nucleos Tensix). El modelo base es un transformer denso de 13.506.073.600 parametros orientado a generacion de texto e instrucciones, y esta version redistribuye sus pesos en formatos de coma flotante por bloques (block floating point, BFP) propios del hardware de Tenstorrent, concretamente bfloat4_b y bfloat8_b.

La relevancia de esta ficha radica en que no se trata de una cuantizacion convencional para GPU, sino de un empaquetado especifico para el stack tt-metal/ttnn/tt-forge de Tenstorrent, con verificacion de fidelidad respecto al BF16 original medida en divergencia KL. Esto permite desplegar un modelo de 14B en NPUs Tensix con requisitos de memoria sensiblemente reducidos (10,576 GB empaquetado en BFP4 frente a 27,01 GB en BF16), manteniendo una calidad controlada.

El repositorio incluye dos variantes (text-bfp4 y text-bfp8) en carpetas separadas, scripts de empaquetado y verificacion, y excluye explicitamente la torre de vision y su proyector del modelo base. La licencia es Apache 2.0, lo que facilita su uso comercial con las condiciones adicionales heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Ministral-3-14B-Instruct-2512) |
| Parametros totales | 13.506.073.600 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion y MLP), bf16 residual; variante BFP8 completa |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json e index.json para empaquetado Tensix) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Mistral AI, del que esta version hereda la arquitectura completa salvo la torre de vision y su proyector, que han sido eliminados. La cuantizacion se realiza mediante el pipeline tensix-bfp-gptq de Xylolabs, que aplica formatos de coma flotante por bloques propios de los nucleos Tensix: en la variante text-bfp4, las capas MLP usan bfloat4_b mientras que la atencion usa bfloat8_b, dejando el resto de tensores en bf16. La variante text-bfp8 aplica bfloat8_b tanto a atencion como a MLP.

La fidelidad de la cuantizacion se evalua mediante divergencia KL respecto al modelo BF16 original, calculada sobre 12.104 posiciones de texto en ingles y coreano (test de WikiText-2 y Wikipedia en coreano), tanto en texto plano como con plantilla de chat. Los valores reportados son 0,01849 de KL media para BFP4 y 0,00046 para BFP8, con un limite de KL media fijado en 1,5 veces la referencia Q4_K_M de llama.cpp (cuyo KL es 0,01473). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto e instrucciones en once idiomas (ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe).
- Razonamiento y respuesta a instrucciones en formato de chat (plantilla de chat soportada por el tokenizador).
- Generacion de codigo y tareas de conocimiento general, heredadas del modelo base Ministral-3-14B-Instruct.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta version cuantizada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion proporcionada.
- Capacidades de vision: excluidas explicitamente (la torre de vision y su proyector no se incluyen).
- Capacidades de audio: no disponibles.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo esta empaquetado para NPUs Wormhole y Blackhole con el stack tt-metal v0.81.1, lo que permite ejecutar un 14B en hardware Tensix sin GPU convencional, usando los scripts pack_tensix.py y verify_grid.py incluidos.
- Inferencia de texto en produccion con memoria reducida: la variante text-bfp4 ocupa 10,576 GB empaquetado frente a 27,01 GB en BF16, lo que la hace adecuada para entornos con DRAM limitada en aceleradores Tensix.
- Atencion al cliente multilingue: el modelo cubre once idiomas, incluyendo espanol, frances, aleman, italiano y portugues, lo que permite gestionar conversaciones multi-turno en mercados europeos con una sola instancia.
- Generacion de codigo y asistencia tecnica: hereda las capacidades del modelo base Instruct, por lo que puede integrarse en asistentes de programacion o pipelines de revision de codigo, siempre que se valide el soporte de tool calling en la version cuantizada.
- Investigacion en cuantizacion de bajo bit: la publicacion de metricas KL por variante (BFP4 frente a BFP8 frente a Q4_K_M) permite usar el modelo como referencia para estudiar el impacto de formatos block floating point en calidad de generacion.
- Evaluacion comparativa de hardware: al incluir scripts de verificacion de empaquetado y round-trip con --device, sirve para validar la fidelidad numerica de las NPUs Tensix frente a la representacion BF16.
- Prototipado de asistentes en entornos con licencia permisiva: la licencia Apache 2.0 permite uso comercial, lo que facilita pruebas de concepto en productos propietarios sin restricciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento publicados son las metricas de fidelidad de cuantizacion:

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| text-bfp4 | MLP bfloat4_b, atencion bfloat8_b, resto bf16 | 10,576 | 0,01849 |
| text-bfp8 | Atencion y MLP bfloat8_b, resto bf16 | 15,609 | 0,00046 |
| BF16 (base) | - | 27,01 | 0 |
| Q4_K_M (llama.cpp) | - | 8,239 | 0,01473 |

La KL se calculo sobre 12.104 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat.

## Requisitos de hardware

- VRAM/memoria estimada: 10,576 GB empaquetado para text-bfp4 y 15,609 GB para text-bfp8; el modelo BF16 de referencia ocupa 27,01 GB.
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole con nucleos Tensix; no esta pensado para GPU convencional, aunque los pesos safetensors pueden cargarse con transformers en bfloat16 (requiere memoria suficiente para la variante completa).
- GPU consumer: no aplica como destino principal; la carga via transformers en bfloat16 exigiria aproximadamente 27 GB de memoria, fuera del alcance de GPUs consumer de 24 GB sin offloading.
- Stack de despliegue: tt-metal v0.81.1, ttnn, tt-forge y tt-transformers, con la opcion --use_hf_rope; los scripts pack_tensix.py y verify_grid.py realizan el empaquetado y la verificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; el README menciona un test de rendimiento batch-1 (simple_text_demo.py) pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4 (este) | 13,5B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 208 descargas |
| Ministral-3-14B-Instruct-2512-BF16 (base) | 13,5B | no disponible | BF16 | Apache 2.0 | Hugging Face (Mistral AI) |
| Q4_K_M de llama.cpp (referencia de calidad) | 13,5B | no disponible | Q4_K_M (8,239 GB) | Apache 2.0 (heredada) | Formato GGUF para llama.cpp |

No se dispone de datos de benchmarks comparativos de tareas entre estas variantes en la informacion proporcionada; la comparacion disponible se limita a tamano empaquetado y divergencia KL.

## Limitaciones y advertencias

- La torre de vision y su proyector han sido eliminados: el modelo no procesa imagenes, a diferencia del modelo base multimodal completo.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,01849 frente a BF16, superior a la de Q4_K_M (0,01473); para aplicaciones sensibles a la fidelidad se recomienda la variante BFP8 (0,00046).
- El modelo esta disenado para NPUs Tensix; su uso en GPU requiere cargar los safetensors en bfloat16 y no aprovecha los formatos block floating point.
- La licencia Apache 2.0 hereda la restriccion del modelo base: no se debe usar el modelo de forma que infrinja derechos de terceros, incluidos derechos de propiedad intelectual.
- Riesgo de alucinacion inherente al modelo base: no se han publicado evaluaciones especificas de esta version cuantizada.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base de Mistral AI.
- Idiomas: aunque se listan once, no se especifica el nivel de calidad por idioma ni el reparto del dataset de entrenamiento.
- Longitud de contexto: no disponible en la informacion proporcionada, lo que impide planificar cargas de contexto largo sin verificacion previa.
- El soporte de tool calling y agentes no esta confirmado para esta variante cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal (rama v0.81.1): https://github.com/tenstorrent/tt-metal
- Licencia del modelo: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix/blob/main/LICENSE
