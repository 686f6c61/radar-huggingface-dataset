# Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8

## Resumen

Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8 es una cuantizacion del modelo Qwen/Qwen2.5-14B-Instruct-1M, desarrollada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores Tensix de Tenstorrent mediante el stack tt-metal, ttnn y tt-forge. El modelo base es un transformer denso de 14.770.033.664 parametros (14,77 mil millones) entrenado por el equipo Qwen de Alibaba, con una ventana de contexto extendida hasta 1M de tokens, y esta publicado bajo licencia Apache 2.0.

El problema que resuelve esta variante es el despliegue eficiente del modelo en hardware NPU de Tenstorrent, que no ejecuta de forma nativa los formatos de cuantizacion habituales de llama.cpp o GPTQ estandar. Xylolabs aplica block floating point (BFP) con formatos bfloat8_b y bfloat4_b, que son los tipos de dato que el silicio Tensix procesa directamente, reduciendo el peso empaquetado de 29,54 GB en BF16 a 17,154 GB en BFP8 y 13,756 GB en BFP4.

La relevancia actual radica en que permite ejecutar un modelo de 14B con contexto de un millon de tokens en aceleradores de bajo consumo de Tenstorrent, manteniendo una divergencia KL respecto a BF16 muy baja en el caso BFP8 (0,00197) y moderada en BFP4 (0,07850), lo que lo hace apto para cargas de trabajo de contexto largo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-14B-Instruct-1M) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1M tokens (heredada del modelo base) |
| Tipos de cuantizacion | BFP8 (bfloat8_b) y BFP4 (bfloat4_b), block floating point |
| Idiomas soportados | en (segun la model card; el modelo base soporta mas idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantizacion (quant4.json, model.safetensors.index.json); carpetas bfp4/ y bfp8/ |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-14B-Instruct-1M: un transformer denso decoder-only de 14,77 mil millones de parametros, con atencion estandar (no MoE, no SSM) y extension de contexto hasta 1M de tokens documentada en el informe tecnico Qwen2.5-1M (arXiv:2501.15383). El entrenamiento original, la composicion del dataset y las fases de alineacion (SFT, RLHF/DPO) corresponden al equipo Qwen y no se detallan en esta ficha; la model card de esta variante solo documenta el proceso de cuantizacion.

La innovacion tecnica de esta version es la cuantizacion a block floating point para Tensix. Se aplican formatos bfloat8_b y bfloat4_b de forma selectiva por capa: en la carpeta bfp4/, las matrices MLP gate y up usan bfloat4_b, mientras que atencion y MLP down usan bfloat8_b y el resto queda en bf16; en bfp8/, atencion y MLP usan bfloat8_b y el resto bf16. El repositorio incluye los scripts pack_tensix.py y verify_grid.py, que empaquetan las matrices al layout TILE de ttnn y permiten verificar el round-trip contra los valores originales en dispositivo. La divergencia se mide con KL sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredados del modelo base Qwen2.5-14B-Instruct-1M.
- Manejo de contextos extremadamente largos (hasta 1M de tokens), adecuado para documentos completos, codebases o historiales extensos.
- Generacion de codigo y matematicas, capacidades propias de la familia Qwen2.5-Instruct.
- Soporte de plantilla de chat mediante apply_chat_template del tokenizer.
- Inferencia en hardware Tensix mediante ttnn (bfloat8_b y bfloat4_b) y en GPU/CPU mediante transformers con dtype bfloat16.
- Capacidades multilingues del modelo base; la model card solo declara ingles como idioma de esta variante.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo thinking para esta variante.

## Casos de uso

- Analisis de documentacion extensa: procesar contratos, informes o expedientes de cientos de miles de tokens en una sola pasada gracias a la ventana de 1M, sin necesidad de chunking ni recuperacion.
- Revision de codebases completos: cargar un repositorio entero en contexto para tareas de refactorizacion, deteccion de bugs o generacion de tests, aprovechando la ventana extendida del modelo base.
- Asistentes de investigacion: resumir y relacionar articulos cientificos o corpus de notas largas manteniendo coherencia entre secciones distantes del texto.
- Despliegue en infraestructura Tenstorrent: servir el modelo en NPUs Tensix con BFP8 para entornos donde el consumo energetico y la densidad por rack son criticos, usando ttnn como runtime.
- Prototipado en transformers: usar la carpeta bfp8/ con AutoModelForCausalLM en bfloat16 sobre GPU para validar prompts y flujos antes de migrar a la NPU, gracias a la compatibilidad del formato safetensors.
- Generacion de contenido tecnico en ingles: redaccion de documentacion, articulos y respuestas largas donde el contexto acumulado supera los limites de modelos de 32K-128K.
- Evaluacion comparativa de cuantizacion: usar las metricas KL publicadas (BFP8 0,00197; BFP4 0,07850) como referencia para decidir el nivel de compresion aceptable en produccion.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo se documentan metricas de fidelidad de cuantizacion:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4/ | 13,756 | 0,07850 |
| bfp8/ | 17,154 | 0,00197 |
| BF16 (base) | 29,54 | 0 |
| Q4_K_M (llama.cpp) | 8,988 | 0,07403 |

La KL se calcula sobre 16.184 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano). Destaca que BFP4 (0,07850) queda ligeramente por encima de Q4_K_M de llama.cpp (0,07403) con mayor tamano, mientras que BFP8 reduce la divergencia en casi dos ordenes de magnitud.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: aproximadamente 28-30 GB en bfloat16 (pesos BF16 de 29,54 GB), unos 17 GB para la carpeta bfp8 y unos 14 GB para bfp4 si se ejecutan descomprimidos en memoria.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU con device_map="auto"; en consumer, RTX 4090 (24 GB) queda justa para BF16 y viable para bfp8/bfp4 con offload.
- Hardware objetivo: NPUs Tensix de Tenstorrent mediante tt-metal y ttnn, con memoria DRAM del dispositivo configurada como TTNN_DRAM_MEMORY_CONFIG.
- Opciones de despliegue: transformers (GPU/CPU), ttnn/tt-forge (Tensix), y scripts pack_tensix.py y verify_grid.py incluidos en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BFP8/BFP4 Tensix) | 14,77B | 1M | BFP8, BFP4 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct-1M (BF16) | 14,77B | 1M | BF16 | Apache 2.0 | Hugging Face |
| Qwen2.5-14B-Instruct (contexto estandar) | 14,77B | 32K (ampliable) | GPTQ, AWQ, GGUF | Apache 2.0 | Hugging Face |
| Q4_K_M del mismo base (llama.cpp) | 14,77B | 1M | Q4_K_M | Apache 2.0 | Hugging Face |

La comparativa de rendimiento en tareas no esta disponible; la unica metrica comparable es la KL frente a BF16 recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- La model card declara unicamente ingles como idioma soportado, aunque el modelo base es multilingue; conviene validar el comportamiento en otros idiomas antes de produccion.
- La cuantizacion BFP4 introduce una divergencia KL de 0,07850, superior a la de Q4_K_M de llama.cpp (0,07403); para tareas sensibles a la fidelidad se recomienda BFP8 (0,00197).
- El modelo base puede alucinar y hereda los sesgos de su dataset de entrenamiento original; no se documentan evaluaciones de sesgo especificas para esta variante.
- El uso esta pensado para hardware Tensix; ejecutarlo en GPU requiere cargar la carpeta bfp8/ o bfp4/ como bfloat16 en transformers, lo que anula parte del ahorro de memoria.
- No se documentan capacidades de tool calling, agentes o vision en esta variante; no deben asumirse sin validacion.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el fichero NOTICE segun indica la model card.
- El repositorio ocupa 56 GB por incluir ambas carpetas (bfp4 y bfp8); descargar solo la necesaria con --include para ahorrar espacio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Paper Qwen2.5-1M: https://arxiv.org/abs/2501.15383
