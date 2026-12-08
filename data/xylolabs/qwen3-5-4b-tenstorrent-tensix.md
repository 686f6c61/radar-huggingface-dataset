# Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix

## Resumen

Qwen3.5-4B-Tenstorrent-Tensix es una cuantizacion del modelo multimodal Qwen3.5-4B de Qwen Team, adaptada por Xylolabs para su ejecucion sobre aceleradores NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un transformer multimodal de 4.000 millones de parametros con capacidad image-text-to-text, disenado para tareas de agentes nativos multimodales. Esta version concreta no es un modelo nuevo, sino un empaquetado de pesos cuantizados en formatos de coma flotante por bloques (BFP4 y BFP8) que aprovechan las unidades de calculo de las NPU Tensix.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 4B en hardware no-GPU, concretamente en las tarjetas Tensix de Tenstorrent, con dos niveles de compresion: BFP4 (3,281 GB empaquetados) y BFP8 (5,065 GB empaquetados). El repo ocupa 17,7 GB porque incluye ambos formatos junto con los pesos en bf16/float32 que no se cuantizan. La licencia es Apache 2.0, heredada del modelo base.

La cuantizacion se valida mediante divergencia KL frente a BF16 sobre 16.312 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL medio de 1,5 veces la referencia Q4_K_M. BFP4 alcanza una KL media de 0,04447 y BFP8 de 0,00084, lo que indica que BFP8 es practicamente indistinguible del original y BFP4 introduce una degradacion medible pero acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); incluye capas DeltaNet segun la model card |
| Parametros totales | 4.000 millones (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la demo menciona variantes de 128 y 128k tokens, sin confirmar el maximo oficial) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atencion, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | no disponible (la validacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para tt-metal/ttnn), con ficheros quant4.json, model.safetensors.index.json y scripts pack_tensix.py / verify_grid.py |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer multimodal de la familia Qwen3.5, orientado a agentes multimodales nativos. La model card de esta cuantizacion menciona explicitamente capas de atencion, capas DeltaNet y bloques MLP como las secciones que se cuantizan en BFP4 o BFP8, lo que sugiere una arquitectura hibrida que combina atencion clasica con mecanismos DeltaNet (una variante de attention lineal recurrente). No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion disponible.

La innovacion tecnica de este repo no esta en el entrenamiento sino en el empaquetado: Xylolabs aplica cuantizacion de coma flotante por bloques (block floating point) compatible con las unidades Tensix, con un proceso de empaquetado (pack_tensix.py) y verificacion (verify_grid.py) que permite comprobar el round-trip de los valores empaquetados contra los originales en bf16. La validacion se hace por divergencia KL sobre texto plano y con plantilla de chat, lo que da una medida objetiva de la perdida de calidad respecto al modelo en BF16.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Procesamiento image-text-to-text: el pipeline declarado es multimodal, por lo que acepta imagenes junto con texto.
- Razonamiento y respuesta a preguntas (la demo de ejemplo responde a "cual es la capital de Francia").
- Capacidades de agente multimodal nativo, segun la cita del paper del modelo base ("Towards Native Multimodal Agents").
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no confirmadas oficialmente; la validacion KL cubre ingles y coreano.
- Modo thinking: no confirmado en la informacion disponible.
- Ejecucion en NPU Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn, ademas de inferencia estandar con transformers en bf16.

## Casos de uso

- Inferencia multimodal en hardware Tensix: desplegar el modelo en tarjetas Tenstorrent Wormhole o Blackhole para tareas de image-text-to-text sin depender de GPU, usando el formato BFP8 cuando la calidad sea prioritaria y BFP4 cuando el espacio en DRAM sea limitado.
- Prototipado de agentes multimodales en entornos de bajo consumo: el modelo base esta disenado para agentes nativos multimodales, por lo que se puede usar para construir asistentes que combinen imagen y texto en dispositivos con NPU Tensix.
- Validacion de pipelines de cuantizacion: el repo incluye pack_tensix.py y verify_grid.py, utiles para equipos que quieran reproducir el empaquetado BFP y verificar el round-trip de pesos antes de desplegar.
- Investigacion en cuantizacion de coma flotante por bloques: los datos de KL medio (0,04447 en BFP4 y 0,00084 en BFP8) sirven como referencia para estudiar el impacto de BFP en modelos multimodales de 4B.
- Despliegue en entornos con restricciones de memoria: BFP4 empaquetado ocupa 3,281 GB, lo que permite cargar el modelo en DRAM de NPU con margen para cache y activaciones.
- Educacion y demos de hardware alternativo: ejecutar la demo text_demo.py de tt-metal sobre Blackhole para mostrar inferencia de un modelo Qwen3.5 en NPU Tensix.
- Evaluacion comparativa de formatos: comparar BFP4 frente a BFP8 en la misma tarea para decidir el compromiso entre tamano y fidelidad respecto a BF16.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media a BF16 | Conjunto de validacion |
|---|---|---|---|
| Xylolabs BFP4 | 3,281 | 0,04447 | 16.312 posiciones, ingles y coreano (WikiText-2 test, Wikipedia coreano), plano y con plantilla de chat |
| Xylolabs BFP8 | 5,065 | 0,00084 | 16.312 posiciones, ingles y coreano (WikiText-2 test, Wikipedia coreano), plano y con plantilla de chat |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparacion completa con otros formatos.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP4 empaquetado ocupa 3,281 GB y BFP8 5,065 GB; el repo completo son 17,7 GB porque incluye ambos formatos y los pesos no cuantizados en bf16/float32.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, con tt-metal v0.81.1 y ttnn.
- GPU: no se especifican requisitos de GPU para la ruta Tensix; la ruta estandar con transformers carga el modelo en bf16 con device_map="auto", por lo que requiere memoria suficiente para los pesos en bf16 (aproximadamente 8 GB para 4B parametros, mas overhead).
- Cabe en consumer GPU: si, en GPUs con al menos 8-10 GB de VRAM para la ruta bf16; la ruta Tensix no usa GPU.
- Opciones de despliegue: tt-metal/ttnn sobre Tensix (demo text_demo.py), transformers con AutoModelForCausalLM en bf16, y los scripts pack_tensix.py y verify_grid.py para empaquetado y verificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-4B-Tenstorrent-Tensix (BFP4/BFP8) | 4B | no disponible | BFP4, BFP8 | Apache 2.0 | NPU Tensix (Wormhole, Blackhole) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | bf16 | Apache 2.0 | GPU/CPU |
| Qwen3.5-4B-Tenstorrent-Tensix-BFP4 (repo anterior) | 4B | no disponible | BFP4 | Apache 2.0 | NPU Tensix |
| Qwen3.5-4B-Tenstorrent-Tensix-BFP8 (repo anterior) | 4B | no disponible | BFP8 | Apache 2.0 | NPU Tensix |

Los dos repos anteriores (BFP4 y BFP8 por separado) fueron consolidados en este unico repo el 2026-11-27. No se dispone de datos de rendimiento de tareas para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,04447 frente a BF16, medible aunque acotada; para tareas sensibles a la fidelidad se recomienda BFP8 (KL 0,00084).
- La validacion KL solo cubre ingles y coreano; no hay garantia sobre el comportamiento en otros idiomas.
- El modelo esta empaquetado especificamente para Tensix; fuera de ese hardware hay que usar la ruta estandar con transformers en bf16, no los pesos BFP.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8G, etc.) en la informacion disponible, por lo que no se puede evaluar el rendimiento en tareas concretas.
- Riesgo de alucinacion inherente a modelos generativos de 4B; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el fichero NOTICE con los cambios realizados por Xylolabs.
- El repo ocupa 17,7 GB, pero solo es necesario descargar la carpeta del formato elegido (bfp4/ o bfp8/) mediante el patron --include.
- Requiere tt-metal v0.81.1 y configurar MESH_DEVICE antes de ejecutar la demo en Tensix.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix/blob/main/LICENSE
