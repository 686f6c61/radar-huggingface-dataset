# Xylolabs/Arete-27B-Tensix-BFP4

## Resumen
Arete-27B-Tensix-BFP4 es una cuantizacion del modelo NousResearch/Arete-27B, un ajuste fino supervisado de Qwen/Qwen3.8-27B, realizada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (NPUs) mediante el stack tt-metal/ttnn. El modelo resuelve el problema de desplegar un LLM de 27.000 millones de parametros en hardware Tensix con un formato de coma flotante por bloques (block floating point) que aprovecha los tipos de dato nativos bfloat4_b y bfloat8_b del hardware, reduciendo el peso empaquetado de 53,79 GB en BF16 a 17,596 GB en BFP4.

La relevancia de esta publicacion es doble: por un lado demuestra la viabilidad de cuantizar a 4 bits efectivos un modelo de 27B con una degradacion medida de solo 0,02909 de divergencia KL media respecto a BF16; por otro, ofrece un pipeline reproducible (pack_tensix.py, verify_grid.py) para empaquetar matrices en el formato tile de Tensix y verificar el round-trip numerico. El repositorio incluye tanto la variante BFP4 como la BFP8 en carpetas separadas, ademas de scripts y un demo de generacion de texto sobre tt-metal v0.81.1.

El modelo base es un transformer denso de 27.356.728.560 parametros (dato real de safetensors) con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La cuantizacion no anade capacidades nuevas: hereda las del modelo original (generacion de texto, chat, razonamiento) y su interes esta en el despliegue eficiente en hardware no-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B, ajuste fino de NousResearch) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) por bloques; LM head en bfloat8_b en la variante BFP4; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para Tensix, tile layout) |

## Arquitectura y entrenamiento
El modelo base NousResearch/Arete-27B es un ajuste fino supervisado de Qwen/Qwen3.8-27B, un transformer denso de 27B parametros. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; unicamente indica que se trata de un SFT. La arquitectura incluye componentes de atencion, DeltaNet y MLP, que son precisamente las matrices cuantizadas en esta release.

La innovacion tecnica de esta ficha es el proceso de cuantizacion: Xylolabs aplica block floating point (BFP) sobre las matrices de atencion, DeltaNet y MLP, dejando el LM head en bfloat8_b y el resto de tensores en bf16 en la variante BFP4. El empaquetado se realiza con pack_tensix.py y se valida con verify_grid.py, que comprueba el round-trip numerico contra PyTorch. La calidad se mide mediante divergencia KL sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat: 0,02909 para BFP4 y 0,00071 para BFP8. Como referencia, Q4_K_M de llama.cpp obtiene 0,02036 en la misma metrica, lo que situa a BFP4 ligeramente por detras de esa cuantizacion en fidelidad pero con la ventaja de ejecutarse de forma nativa en Tensix.

## Capacidades
- Generacion de texto y conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Razonamiento y respuesta a preguntas generales, heredado del modelo base.
- Capacidades de codigo y matematicas propias del modelo original (no cuantificadas de forma especifica).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la evaluacion KL cubre ingles y coreano; el resto de idiomas no esta documentado.
- Capacidad especial: ejecucion nativa en NPUs Tenstorrent Tensix con tipos bfloat4_b y bfloat8_b en layout TILE_LAYOUT y memoria DRAM.
- Compatibilidad con transformers (device_map="auto") ademas del stack ttnn.

## Casos de uso
- Despliegue en aceleradores Tenstorrent: el caso principal. Se descarga la carpeta bfp4/, se empaqueta con pack_tensix.py y se ejecuta el demo text_demo.py de tt-metal v0.81.1 sobre la NPU, aprovechando los tipos de dato nativos del hardware para reducir el peso a 17,6 GB.
- Servicio de chat en infraestructura no-GPU: al ser Apache 2.0 y funcionar con transformers, puede montarse como backend de un asistente conversacional en entornos donde no hay GPUs NVIDIA, usando device_map="auto" para repartir el modelo.
- Evaluacion de cuantizacion en produccion: el par BFP4/BFP8 del mismo repositorio permite comparar fidelidad (KL 0,02909 frente a 0,00071) y coste de memoria en el mismo hardware, util para decidir el formato segun el caso.
- Generacion de texto por lotes en ingles y coreano: la validacion KL sobre ambos idiomas respalda su uso en tareas de resumen o redaccion en esas lenguas, con la cautela de que no hay benchmarks de tareas completas.
- Investigacion en formatos block floating point: los scripts pack_tensix.py y verify_grid.py sirven como referencia reproducible para estudiar el impacto de BFP4 en modelos de 27B frente a Q4_K_M.
- Prototipado de pipelines de inferencia en Tensix: el ejemplo de empaquetado de una sola matriz (mlp.down_proj) y el round-trip con ttnn.to_torch facilitan integrar el modelo en pipelines propios de tt-forge/ttnn.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica publicada es la divergencia KL media respecto a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4/ | 17,596 | 0,02909 |
| bfp8/ | 30,963 | 0,00071 |
| BF16 (base) | 53,79 | 0 |
| Q4_K_M (llama.cpp) | 16,547 | 0,02036 |

La KL se calcula sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat.

## Requisitos de hardware
- VRAM/peso en memoria: 17,596 GB para BFP4 empaquetado y 30,963 GB para BFP8; el BF16 de referencia ocupa 53,79 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix con el stack tt-metal (probado con v0.81.1) y las librerias ttnn y tt-forge. No se documentan requisitos de GPU para la ruta Tensix.
- Ruta alternativa con transformers: al cargarse con dtype="bfloat16" y device_map="auto", requiere memoria suficiente para los tensores en bf16 (del orden de 54 GB), por lo que no cabe en GPUs de consumo de 24 GB sin cuantizacion adicional.
- GPU de consumo: no disponible; la model card no indica que el formato BFP4 sea ejecutable en GPUs comerciales, ya que bfloat4_b es un tipo nativo de Tensix.
- Opciones de despliegue: ttnn/tt-metal (ruta principal, con demo text_demo.py), transformers (carga y generacion), y llama.cpp solo como referencia comparativa Q4_K_M (no es un formato de este repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-Tensix-BFP4 (este) | 27,36B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 212 descargas |
| NousResearch/Arete-27B (base) | 27,36B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (origen) | 27B | no disponible | BF16 y otras | no disponible en la informacion | Hugging Face |
| Q4_K_M de llama.cpp (referencia) | 27,36B | no disponible | 4 bits K-quant | Apache 2.0 (heredada) | Generado localmente |

La comparativa de rendimiento entre estos modelos no puede establecerse con benchmarks de tareas porque no se han publicado; solo se dispone de la KL frente a BF16 (0,02909 para BFP4, 0,02036 para Q4_K_M, 0,00071 para BFP8).

## Limitaciones y advertencias
- La cuantizacion BFP4 introduce una degradacion medible (KL 0,02909), superior a la de BFP8 (0,00071) y a la de Q4_K_M (0,02036); para tareas sensibles a la fidelidad conviene evaluar BFP8.
- El formato esta disenado para NPUs Tenstorrent Tensix; no es un GGUF ni un safetensors estandar cargable en cualquier runtime. La ruta transformers requiere materializar los tensores en bf16.
- No se documentan sesgos, riesgos de alucinacion especificos ni limitaciones de contexto o idioma del modelo base en la informacion proporcionada; deben evaluarse sobre NousResearch/Arete-27B.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados por Xylolabs y citar el modelo base.
- La model card ha sufrido correcciones y reestructuraciones (fusion de los repos BFP4 y BFP8 el 2026-11-27); conviene fijar una revision concreta en produccion.
- Los scripts pack_tensix.py y verify_grid.py dependen de una version concreta de tt-metal (v0.81.1) y del demo qwen38_27b_qb2; cambios de version pueden romper la reproducibilidad.
- No hay datos de throughput ni latencia, por lo que no puede garantizarse un SLA sin medicion previa en el hardware objetivo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo origen: https://huggingface.co/Qwen/Qwen3.8-27B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Revision BF16 del modelo base: https://huggingface.co/NousResearch/Arete-27B/tree/108f0afbdcfaa1ceeda4a635004304dfff6d4da2
- Licencia: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix/blob/main/LICENSE
