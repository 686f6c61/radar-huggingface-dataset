# Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-Base-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo base Qwen3-4B-Base de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent (arquitectura Tensix). El modelo conserva la arquitectura transformer densa de Qwen3-4B-Base con 4.411.424.256 parametros y ofrece los pesos en formatos de coma flotante por bloques (block floating point) BFP4 y BFP8, ademas de las variantes BF16 original y Q4_K_M de llama.cpp.

El problema que resuelve es la falta de pesos optimizados para el hardware Tensix de Tenstorrent, que emplea formatos numericos propios (bfloat4_b y bfloat8_b) no soportados por las herramientas de cuantizacion convencionales. Xylolabs publica un pipeline de empaquetado (tensix-bfp-gptq) que permite cargar directamente las matrices en ttnn y verificar la equivalencia numerica tras el empaquetado.

Es relevante para desarrolladores que despliegan modelos en aceleradores Tenstorrent (tarjetas Grayskull, Wormhole o Blackhole) y necesitan reducir el uso de DRAM manteniendo una fidelidad razonable respecto a BF16. La variante BFP4 ocupa 2,822 GB empaquetada con una divergencia media de KL de 0,04765 frente a BF16, mientras que BFP8 ocupa 4,639 GB con una KL de 0,00126, lo que la situa en un regimen de error comparable a Q4_K_M (0,04793). Al ser un modelo base, no esta ajustado para instrucciones: solo continua texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP), BFP8 (bfloat8_b en atencion y MLP), BF16 original, Q4_K_M (llama.cpp) |
| Idiomas soportados | no disponible (el calculo de KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con empaquetado Tensix (ttnn), carpetas bfp4/ y bfp8/ |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B-Base: un transformer denso con atencion multi-cabeza y capas MLP, sin mezcla de expertos. Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) corresponden al modelo base Qwen3-4B-Base y no se detallan en la informacion proporcionada; la model card solo remite al informe tecnico de Qwen3 (arXiv:2505.09388).

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la cuantizacion para Tensix. Xylolabs aplica un esquema de coma flotante por bloques (block floating point) sobre las matrices de atencion y MLP, dejando el resto de pesos en BF16. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` que empaquetan las matrices en el formato ttnn (TILE_LAYOUT, DRAM_MEMORY_CONFIG) y comprueban la ida y vuelta numerica contra los valores originales. La fidelidad se mide como divergencia KL media sobre 8.184 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano).

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto (modelo base, no ajustado a instrucciones).
- Razonamiento y conocimiento general heredados de Qwen3-4B-Base.
- Generacion de codigo y matematicas como capacidades del modelo base, sin garantia de formato de respuesta.
- Soporte multilingue heredado del modelo base (no documentado explicitamente en esta ficha).
- No dispone de tool calling ni function calling ajustado: al no estar instruido, no sigue plantillas de herramientas de forma fiable.
- No dispone de modo de razonamiento explicito (thinking mode) en esta variante base.
- No soporta vision ni audio.
- Ejecucion en hardware Tenstorrent Tensix mediante ttnn, con empaquetado de matrices en BFP4 o BFP8.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar las matrices empaquetadas en ttnn para ejecutar inferencia en NPU Tensix reduciendo el consumo de DRAM a 2,822 GB en BFP4, adecuado para entornos con memoria limitada.
- Prototipado de pipelines de cuantizacion: usar `pack_tensix.py` y `verify_grid.py` para validar la equivalencia numerica de nuevas matrices antes de integrarlas en produccion.
- Generacion de texto en lote sobre hardware Tensix: continuar prompts de forma masiva en tareas de clasificacion o etiquetado donde no se requiere instruccion explicita.
- Investigacion en formatos de coma flotante por bloques: comparar la divergencia KL de BFP4 (0,04765) frente a BFP8 (0,00126) y Q4_K_M (0,04793) para estudiar el impacto del error de cuantizacion.
- Fine-tuning posterior sobre el modelo cuantizado: partir de los pesos BFP4 o BFP8 como inicializacion en flujos de investigacion que operen en hardware Tensix.
- Evaluacion comparativa de hardware: medir throughput y latencia de un transformer de 4B parametros en NPU Tensix frente a GPU, usando el mismo modelo base en ambos entornos.
- Servicio de continuacion de texto en ingles y coreano: aprovechar que la validacion de KL cubre ambos idiomas para tareas de generacion en esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente proporciona metricas de fidelidad de cuantizacion:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4/ | 2,822 | 0,04765 |
| bfp8/ | 4,639 | 0,00126 |
| BF16 (Qwen3-4B-Base) | 8,04 | 0 |
| Q4_K_M (llama.cpp) | 2,497 | 0,04793 |

La KL se calcula sobre 8.184 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano).

## Requisitos de hardware

- VRAM/DRAM estimada: 2,822 GB empaquetados en BFP4, 4,639 GB en BFP8, 8,04 GB en BF16 y 2,497 GB en Q4_K_M.
- Hardware objetivo: NPU Tenstorrent Tensix (Grayskull, Wormhole o Blackhole segun disponibilidad de ttnn); no esta pensado para GPU convencional.
- En GPU consumer: los pesos BFP4 y BFP8 no son directamente ejecutables en CUDA; para GPU habria que usar la variante BF16 o Q4_K_M, que caben en tarjetas con 8 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090).
- Despliegue en Tensix: ttnn con `ttnn.open_device`, `ttnn.as_tensor` y `ttnn.to_torch` para verificacion.
- Despliegue en GPU/CPU: transformers con `dtype="bfloat16"` y `device_map="auto"`, o llama.cpp para Q4_K_M.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4 | 4,41B | no disponible | BFP4, BFP8, BF16, Q4_K_M | Apache 2.0 | Hugging Face (162 descargas) |
| Qwen/Qwen3-4B-Base | 4,41B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen3-4B (instruct) | 4,41B | no disponible | BF16, GGUF, AWQ | Apache 2.0 | Hugging Face |
| Q4_K_M de Qwen3-4B-Base (llama.cpp) | 4,41B | no disponible | Q4_K_M | Apache 2.0 | Hugging Face |

La diferencia principal frente a las alternativas es el formato nativo para Tensix; en terminos de calidad, BFP4 se situa en un error de KL similar a Q4_K_M, mientras que BFP8 es dos ordenes de magnitud mas fiel.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no responde a plantillas de chat de forma fiable y no soporta tool calling.
- Los pesos BFP4 y BFP8 solo son utilizables en hardware Tenstorrent Tensix; en GPU o CPU requieren la variante BF16 o Q4_K_M.
- La divergencia KL de BFP4 (0,04765) implica una perdida de fidelidad notable frente a BF16, con posible degradacion en tareas sensibles a la precision.
- Los sesgos conocidos del modelo base Qwen3-4B-Base no se documentan en esta ficha y se heredan sin cambios.
- Riesgo de alucinacion inherente a un modelo base de 4B parametros, agravado por la cuantizacion BFP4.
- La cobertura de validacion de KL se limita a ingles y coreano; el rendimiento en castellano no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE debe conservarse y los scripts incluidos mantienen la misma licencia.
- No hay datos publicados de latencia ni throughput en Tensix, por lo que el rendimiento en produccion debe medirse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico de Qwen3: https://arxiv.org/abs/2505.09388
