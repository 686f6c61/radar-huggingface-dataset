# Xylolabs/Qwen3-4B-Base-Tensix-BFP4

## Resumen

Qwen3-4B-Base-Tensix-BFP4 es una cuantizacion del modelo Qwen3-4B-Base de Alibaba Qwen, publicada por Xylolabs y optimizada para su ejecucion en aceleradores Tenstorrent Tensix (NPUs). El modelo emplea block floating point (BFP) en formatos bfloat4_b y bfloat8_b sobre las capas de atencion y MLP, manteniendo el resto de pesos en bf16, y esta empaquetado para su uso con la pila tt-metal/ttnn/tt-forge de Tenstorrent.

El modelo base Qwen3-4B-Base es un transformer decoder-only denso de 4.411 millones de parametros (4,4 mil millones), preentrenado por el equipo Qwen y publicado bajo licencia Apache 2.0. Esta version es exclusivamente de continuacion de texto: no esta ajustada por instrucciones (no es instruction-tuned), aunque conserva la plantilla de chat del tokenizer original.

La relevancia de esta ficha radica en que ofrece una ruta de despliegue de un LLM de 4B en hardware no-GPU (Tenstorrent), con dos niveles de cuantizacion que reducen el peso empaquetado de 8,04 GB (BF16) a 2,822 GB (BFP4) o 4,639 GB (BFP8), con una degradacion medida en KL de 0,04765 y 0,00126 respectivamente frente a BF16. Es una pieza pensada para desarrolladores que trabajan con aceleradores Tenstorrent y necesitan modelos compactos con pesos ya empaquetados en el formato nativo del hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B-Base; consultar model card del modelo base) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atencion y MLP; resto en bf16 |
| Idiomas soportados | No disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para Tensix; carpetas bfp4/ y bfp8/) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Base es un transformer decoder-only denso de aproximadamente 4,4 mil millones de parametros, preentrenado por el equipo Qwen (Alibaba). La model card de esta cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos deben consultarse en la model card y el informe tecnico de Qwen3 (arXiv:2505.09388).

La innovacion de esta publicacion no esta en el entrenamiento sino en el empaquetado: Xylolabs aplica block floating point (BFP) a las matrices de atencion y MLP, dejando el resto de tensores en bf16. Cada formato vive en su propia carpeta (`bfp4/` y `bfp8/`) e incluye metadatos (`quant4.json`, `model.safetensors.index.json`) que indican el formato por capa y el shard correspondiente. El repo incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar matrices en `ttnn` (layouts TILE_LAYOUT, DRAM_MEMORY_CONFIG) y verificar el round-trip de los valores empaquetados. La evaluacion de calidad se mide como divergencia KL media frente a BF16 sobre 8.184 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano).

## Capacidades

- Generacion de texto y continuacion de secuencias (modelo base, no instruction-tuned).
- Razonamiento y conocimiento general heredados de Qwen3-4B-Base.
- Capacidades multilingues heredadas del modelo base (la evaluacion de cuantizacion cubre ingles y coreano; el conjunto completo de idiomas no esta detallado en esta model card).
- No se documenta soporte de tool calling o function calling en esta publicacion.
- No se documenta soporte de agentes ni razonamiento multi-paso en esta publicacion.
- No se documenta vision, audio ni modo thinking; al ser un modelo base, no incorpora las etiquetas think del Qwen3 instruct.
- Ejecucion en hardware Tenstorrent Tensix mediante ttnn/tt-metal, con empaquetado nativo BFP4/BFP8.

## Casos de uso

- Prototipado en aceleradores Tenstorrent: cargar la carpeta `bfp4/` o `bfp8/` en un dispositivo Tensix para validar pipelines de inferencia sobre tt-metal/ttnn antes de escalar a modelos mayores.
- Generacion de texto en entornos de borde con NPU: usar el formato BFP4 (2,822 GB empaquetados) en despliegues donde la memoria del acelerador es limitada y la fidelidad KL de 0,04765 es aceptable.
- Continuacion de texto y autocompletado en dominios tecnicos: al ser un modelo base, encaja en tareas de completado de documentos, codigo o prosa donde no se requiere seguir instrucciones.
- Fine-tuning posterior sobre Tensix: partir de los pesos cuantizados como inicializacion para ajustes especificos de dominio, aprovechando que la licencia Apache 2.0 permite uso comercial y modificacion.
- Evaluacion comparativa de cuantizacion: usar los dos formatos (BFP4 y BFP8) para medir el impacto de la precision en tareas downstream concretas, con la referencia KL ya publicada.
- Investigacion en block floating point: emplear el repo y los scripts `pack_tensix.py`/`verify_grid.py` como base reproducible para estudiar el efecto de BFP4/BFP8 en modelos de 4B.
- Servicio de generacion de bajo coste energetico: desplegar en hardware Tenstorrent cuando el objetivo es reducir consumo frente a GPU, aceptando la perdida de calidad de BFP4 medida en KL.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL media frente a BF16 sobre 8.184 posiciones (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4/ (BFP4 en atencion y MLP) | 2,822 | 0,04765 |
| bfp8/ (BFP8 en atencion y MLP) | 4,639 | 0,00126 |
| BF16 (Qwen/Qwen3-4B-Base) | 8,04 | 0 |
| Q4_K_M (llama.cpp) | 2,497 | 0,04793 |

## Requisitos de hardware

- VRAM/memoria del acelerador: el formato BFP4 ocupa 2,822 GB empaquetados y el BFP8 4,639 GB; el BF16 de referencia ocupa 8,04 GB. La memoria efectiva en el dispositivo Tensix depende del empaquetado en DRAM y del grafo desplegado.
- GPU: no es el objetivo de esta publicacion; esta pensada para NPUs Tenstorrent Tensix (tt-metal/ttnn/tt-forge). Para GPU se recomienda usar el modelo base Qwen/Qwen3-4B-Base en BF16 o su version GGUF.
- Consumer GPU: no aplica directamente; en GPU, un modelo de 4B en BF16 requiere aproximadamente 9 GB de VRAM, por lo que cabe en tarjetas de 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) usando el modelo base.
- Opciones de despliegue: en Tensix, mediante ttnn/tt-metal con los scripts incluidos; en GPU/CPU, mediante transformers, llama.cpp (formato Q4_K_M de referencia) o vLLM usando el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-Tensix-BFP4 | 4,4 B | No disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | 4,4 B | No disponible en esta ficha | BF16 safetensors | Apache 2.0 | Hugging Face |
| Qwen3-4B (instruct) | 4,4 B | No disponible en esta ficha | BF16/GGUF | Apache 2.0 | Hugging Face |
| Q4_K_M de Qwen3-4B-Base (llama.cpp) | 4,4 B | No disponible | GGUF Q4_K_M (2,497 GB, KL 0,04793) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones de forma fiable; el tokenizer conserva la plantilla de chat, pero el modelo no esta ajustado para ello.
- La cuantizacion BFP4 introduce una divergencia KL de 0,04765 frente a BF16, mayor que BFP8 (0,00126); puede degradar tareas sensibles a la precision.
- La evaluacion de KL solo cubre ingles y coreano; el comportamiento en otros idiomas no esta medido en esta publicacion.
- No se documentan sesgos especificos de esta cuantizacion; los sesgos del modelo base deben consultarse en su model card.
- Riesgo de alucinacion inherente a un modelo de 4B preentrenado; no se han publicado evaluaciones de factualidad en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos del modelo base y el NOTICE de los cambios de Xylolabs.
- El formato esta acoplado al hardware Tenstorrent Tensix; no es portable directamente a GPU sin reconvertir los pesos.
- La longitud de contexto no se especifica en la informacion proporcionada; debe verificarse en la model card de Qwen3-4B-Base antes de usarla en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico de Qwen3: https://arxiv.org/abs/2505.09388
