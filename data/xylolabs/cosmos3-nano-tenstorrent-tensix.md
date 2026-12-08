# Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix

## Resumen

Cosmos3-Nano-Tenstorrent-Tensix es una cuantizacion del modelo de lenguaje nvidia/Cosmos3-Nano, publicada por Xylolabs, orientada especificamente a la ejecucion sobre aceleradores Tenstorrent Tensix. El repositorio contiene unicamente la torre de texto del modelo base: se excluyen el codificador de vision, el VAE de video y el tokenizador de audio, por lo que el artefacto resultante es un modelo de generacion de texto puro. La cuantizacion emplea formatos de bloque de punto flotante (block floating point) propios del hardware Tensix, concretamente bfloat4_b y bfloat8_b, aplicados a las capas de atencion y MLP mientras el resto de pesos permanece en bf16.

La relevancia de esta publicacion es de infraestructura mas que de modelado: demuestra un flujo completo de cuantizacion post-entrenamiento con GPTQ adaptado a un formato de pesos que no es el habitual en GPUs (bloques BFP compartiendo exponente), con utilidades de empaquetado y verificacion, y compatibilidad con tt-metal, ttnn y tt-forge. El repositorio ofrece dos variantes con compromisos distintos de tamano y fidelidad: BFP4 (6,397 GB empaquetados, KL media de 0,03028 frente a BF16) y BFP8 (9,870 GB, KL de 0,00078).

El modelo base Cosmos3-Nano es un modelo multimodal de NVIDIA de la familia Cosmos; esta ficha se centra en la parte de texto efectivamente distribuida en este repositorio. La licencia es OpenMDW-1.1, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (torre de texto de Cosmos3-Nano); no se detalla en la model card el numero de capas ni la configuracion exacta |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion y MLP; resto de pesos en bf16 |
| Idiomas soportados | no disponible en la model card; la evaluacion KL cubre texto en ingles y coreano |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors, con metadatos JSON de cuantizacion (quant4.json) e indice de pesos; disenado para empaquetado en ttnn |
| Tamano del repositorio | 30,3 GB (incluye ambas variantes y utilidades); BFP4 empaquetado 6,397 GB, BFP8 empaquetado 9,870 GB |
| Hardware objetivo | Tenstorrent Tensix (tt-metal v0.81.1, ttnn, tt-forge) |
| Fidelidad | KL media frente a BF16: 0,03028 (BFP4), 0,00078 (BFP8) sobre 16.272 posiciones |

## Arquitectura y entrenamiento

El artefacto no introduce entrenamiento nuevo: es una cuantizacion post-entrenamiento del modelo base nvidia/Cosmos3-Nano. La model card no detalla la arquitectura interna del transformer base (numero de capas, dimension oculta, cabezas de atencion ni longitud de contexto), por lo que esos datos deben consultarse en la card del modelo original. Lo que si se especifica es el alcance de la cuantizacion: las matrices de atencion y de las capas MLP se convierten a formatos de bloque bfloat4_b o bfloat8_b, mientras que el resto de tensores se mantiene en bf16.

La innovacion tecnica reside en el esquema de cuantizacion: se usa GPTQ (el repositorio de codigo se denomina tensix-bfp-gptq) para producir pesos en block floating point, un formato en el que un bloque de valores comparte un unico exponente, lo que encaja con la unidad de computo Tensix. El repositorio incluye scripts de empaquetado (pack_tensix.py) y verificacion (verify_grid.py) que permiten comprobar el round-trip de los valores empaquetados contra los originales. La evaluacion de fidelidad se realiza mediante divergencia KL sobre 16.272 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat.

## Capacidades

- Generacion de texto autoregresiva con soporte de plantilla de chat (apply_chat_template en el tokenizador).
- Razonamiento y respuesta a preguntas generales, condicionado por las capacidades heredadas del modelo base.
- Ejecucion en dos backends: transformers estandar sobre GPU/CPU (cargando los safetensors en bf16) y el stack nativo de Tenstorrent (ttnn, tt-metal, tt-forge con torch_xla).
- Cuantizacion seleccionable por carpeta: BFP4 para maxima compresion y BFP8 para mayor fidelidad.
- No incluye vision, video ni audio: el codificador de vision, el VAE de video y el tokenizador de sonido del modelo base fueron excluidos deliberadamente.
- Soporte de tool calling, agentes o modo thinking: no documentado en la model card.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Permite servir un modelo de la familia Cosmos3-Nano en aceleradores Tensix usando tt-metal y tt-forge, con pesos ya adaptados al formato nativo del chip y sin necesidad de conversion en tiempo de ejecucion.
- Inferencia de texto en entornos con restricciones de memoria: la variante BFP4 ocupa 6,397 GB empaquetados, lo que facilita alojar el modelo en nodos con DRAM limitada manteniendo una KL de 0,03028 frente a BF16.
- Servicio de chat multi-turno: el tokenizador soporta plantillas de chat y la evaluacion KL incluye texto formateado con dicha plantilla, lo que respalda su uso en asistentes conversacionales sobre el backend de transformers.
- Evaluacion comparativa de tecnicas de cuantizacion: los scripts pack_tensix.py y verify_grid.py, junto con las metricas KL publicadas, sirven como banco de pruebas para investigar el impacto de BFP4 y BFP8 en la calidad del modelo.
- Prototipado con PyTorch/XLA: mediante el plugin pjrt-plugin-tt y torch.compile con backend "tt", se puede integrar el modelo en flujos de PyTorch existentes sin reescribir el codigo de inferencia.
- Investigacion en modelos fundacionales multimodales: al conservar la torre de texto del modelo Cosmos3-Nano, permite estudiar el comportamiento linguistico del modelo sin cargar los componentes de vision y video, que son los que dominan el consumo de memoria.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El unico dato de calidad disponible es la divergencia KL frente a la version BF16 del mismo modelo:

| Variante | Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|---|
| text-BFP4 | Atencion y MLP en bfloat4_b, resto bf16 | 6,397 | 0,03028 |
| text-BFP8 | Atencion y MLP en bfloat8_b, resto bf16 | 9,870 | 0,00078 |

La KL se calcula sobre 16.272 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: la variante BFP4 empaquetada ocupa 6,397 GB y la BFP8 9,870 GB; a ello hay que sumar cache KV y activaciones, no cuantificadas en los datos publicados.
- Hardware objetivo: NPUs Tenstorrent Tensix, con tt-metal v0.81.1 como version de referencia y la opcion --use_hf_rope en tt-transformers.
- GPU de consumo: no se documenta soporte especifico; los safetensors pueden cargarse con transformers en bf16 en cualquier GPU con memoria suficiente, pero el formato BFP solo tiene sentido en Tensix.
- Despliegue: transformers (AutoModelForCausalLM), ttnn para empaquetado manual de matrices en DRAM del dispositivo, tt-transformers con el demo simple_text_demo.py, y tt-forge via pjrt-plugin-tt 1.4.0 y torch_xla.
- Configuracion de precision sugerida en el demo: bfp4 para ff1_3, ff2, wqkv y wo; bfp8 para kv_cache; activacion mixta; distintos niveles de fidelidad (hifi2, lofi, hifi2fp16, hifi4) segun la fase de prefill o decode.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix | no disponible | no disponible | BFP4/BFP8 sobre safetensors | openmdw-1.1 | Hugging Face, 210 descargas |
| nvidia/Cosmos3-Nano (base) | no disponible | no disponible | safetensors bf16 | openmdw-1.1 | Hugging Face (modelo original, multimodal completo) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- El repositorio no contiene el modelo completo: faltan el codificador de vision, el VAE de video y el tokenizador de sonido, por lo que no puede usarse para tareas multimodales.
- La cuantizacion BFP4 introduce una divergencia medible (KL de 0,03028), superior en casi dos ordenes de magnitud a la de BFP8 (0,00078); para tareas sensibles a la fidelidad conviene evaluar BFP8 o bf16.
- El formato de pesos esta pensado para Tensix; fuera de ese hardware los pesos deben cargarse como bf16, lo que anula la ventaja de compresion.
- Dependencia de versiones concretas del stack de Tenstorrent (tt-metal v0.81.1, pjrt-plugin-tt 1.4.0), lo que puede complicar la reproducibilidad.
- No se documentan sesgos, riesgos de alucinacion ni idiomas soportados mas alla de la evaluacion en ingles y coreano; deben asumirse los del modelo base.
- Licencia OpenMDW-1.1: es necesario revisar sus terminos para uso comercial, ya que la model card solo indica que se hereda del modelo base.
- El repositorio tiene un numero muy bajo de descargas (210) y cero likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks del repositorio: BENCHMARKS.md (en el propio repositorio de Hugging Face)
- Licencia: LICENSE (en el propio repositorio de Hugging Face)
