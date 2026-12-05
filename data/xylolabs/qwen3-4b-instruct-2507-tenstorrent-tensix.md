# Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Instruct-2507-Tenstorrent-Tensix es una version cuantizada del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, adaptada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (NPUs). El problema que resuelve es la falta de pesos compatibles con el formato nativo de bloque flotante de Tenstorrent (bfloat4_b y bfloat8_b), que permite ejecutar el modelo en hardware Tensix sin necesidad de conversion en tiempo de ejecucion.

La cuantizacion se aplica unicamente a las capas de atencion y MLP, manteniendo el resto de pesos en bf16. Se ofrecen dos variantes: BFP4 (2,822 GB empaquetados, KL media de 0,04267 frente a BF16) y BFP8 (4,639 GB, KL media de 0,00092). La KL se mide sobre 16.272 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia coreana), tanto en texto plano como con la plantilla de chat.

El modelo base es un transformer denso de 4.000 millones de parametros con licencia Apache 2.0, lo que facilita su uso comercial. Es relevante para equipos que despliegan inferencia en hardware Tenstorrent y necesitan un modelo pequeno, con contexto amplio y capacidades de razonamiento, sin reentrenar ni reconvertir pesos manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | No disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para Tensix), con archivos auxiliares quant4.json, model.safetensors.index.json, pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. Xylolabs aplica un esquema de cuantizacion de bloque flotante (block-floating-point) sobre las matrices de atencion y MLP, dejando el resto de pesos en bf16. El proceso se implementa con la herramienta tensix-bfp-gptq v0.1.0, que empaqueta los pesos en el formato nativo de Tenstorrent (bfloat4_b y bfloat8_b) y proporciona scripts de empaquetado y verificacion (pack_tensix.py y verify_grid.py).

No se proporcionan detalles sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en esta ficha; esa informacion corresponde al modelo original Qwen3-4B-Instruct-2507. La innovacion tecnica destacable es la conversion a formatos de bloque flotante compatibles con las NPUs Tensix, con una verificacion de ida y vuelta (round-trip) mediante `ttnn.to_torch` que comprueba la igualdad exacta de los valores empaquetados. La ficha incluye una metrica de divergencia KL frente a BF16 sobre 16.272 posiciones, lo que permite evaluar el coste de la cuantizacion de forma objetiva.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat.
- Razonamiento y respuesta a preguntas (heredadas del modelo base Qwen3-4B-Instruct-2507).
- Generacion de codigo y matematicas (capacidades del modelo base, no verificadas en esta ficha).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la evaluacion KL cubre ingles y coreano.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion en hardware Tenstorrent Tensix mediante ttnn (bfloat4_b y bfloat8_b).

## Casos de uso

- Inferencia en NPUs Tenstorrent: el modelo esta empaquetado para ejecutarse directamente en aceleradores Tensix con ttnn, lo que permite desplegar generacion de texto en hardware no-GPU sin conversion adicional.
- Despliegue en entornos con memoria limitada: la variante BFP4 ocupa 2,822 GB empaquetados, adecuada para dispositivos con DRAM reducida en placas Tensix.
- Prototipado de asistentes conversacionales: el modelo conserva la plantilla de chat del Qwen3-4B-Instruct-2507 y puede gestionar dialogos multi-turno con el tokenizador original.
- Evaluacion de calidad de cuantizacion: los scripts pack_tensix.py y verify_grid.py permiten verificar la fidelidad de los pesos empaquetados y medir la divergencia KL antes de desplegar.
- Investigacion en cuantizacion de bloque flotante: sirve como referencia para estudiar el impacto de BFP4 y BFP8 en un modelo de 4.000 millones de parametros con licencia Apache 2.0.
- Generacion de codigo y texto tecnico en pipelines internos: al heredar las capacidades del modelo base, puede integrarse en herramientas de autocompletado o generacion de documentacion, siempre que el hardware objetivo sea Tensix o se use la variante en transformers.
- Fine-tuning o adaptacion posterior: al mantener parte de los pesos en bf16 y publicar los scripts de empaquetado, es posible reempaquetar tras ajustes, aunque no se documenta el procedimiento completo.

## Benchmarks y rendimiento

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b en atencion y MLP, resto bf16 | 2,822 | 0,04267 |
| Xylolabs BFP8 | bfloat8_b en atencion y MLP, resto bf16 | 4,639 | 0,00092 |

La KL se calcula sobre 16.272 posiciones de ingles y coreano (WikiText-2 test y Wikipedia coreana), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: la variante BFP4 requiere 2,822 GB empaquetados; la BFP8, 4,639 GB. El repo completo ocupa 16,1 GB, por lo que conviene descargar solo la carpeta necesaria con `--include`.
- Hardware objetivo: NPUs Tenstorrent Tensix con soporte ttnn (tt-metal). No se especifican modelos de placa concretos.
- GPU consumer: no es el objetivo del modelo; la carga en transformers con `dtype="bfloat16"` y `device_map="auto"` permite ejecutarlo en GPU, pero no se documenta el rendimiento.
- Opciones de despliegue: ttnn sobre Tensix (formato nativo), transformers con AutoModelForCausalLM y AutoTokenizer para la variante descargada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Instruct-2507-Tenstorrent-Tensix | 4.000 M | No disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face (149 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.000 M | No disponible | bf16 original | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | 4.000 M | No disponible | 4/8 bits estandar | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se dispone de datos de rendimiento de alternativas en la informacion proporcionada. La diferencia clave frente a otras cuantizaciones es el formato de bloque flotante nativo de Tenstorrent, no compatible con GPUs convencionales sin conversion.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,04267 frente a BF16, lo que puede degradar la calidad en tareas sensibles; BFP8 reduce la divergencia a 0,00092.
- Solo se cuantizan atencion y MLP; el resto de pesos permanece en bf16, por lo que el ahorro de memoria es parcial.
- El modelo esta disenado para hardware Tensix; en GPU o CPU requiere cargar los pesos con transformers y no se garantiza el rendimiento ni la compatibilidad con otros runtimes.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma especificas de esta version.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados por Xylolabs.
- Los scripts pack_tensix.py y verify_grid.py se distribuyen bajo la misma licencia y provienen de tensix-bfp-gptq v0.1.0.
- El modelo base Qwen3-4B-Instruct-2507 puede tener sus propias limitaciones y sesgos no recogidos en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
