# Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Thinking-2507-Tenstorrent-Tensix es una cuantizacion del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, adaptada especificamente para su ejecucion en las NPU Tensix de Tenstorrent. El trabajo lo firma Xylolabs, que publica los pesos ya empaquetados en los formatos de bloque de coma flotante nativos del hardware (bfloat4_b y bfloat8_b) junto con las herramientas de empaquetado y verificacion. El modelo base es un transformer denso de 4.000 millones de parametros con modo de razonamiento explicito, publicado por Qwen en julio de 2025 como actualizacion del Qwen3-4B original.

La relevancia de esta ficha no esta en el modelo linguistico en si, sino en la cadena de despliegue: permite correr un modelo de razonamiento de 4B en aceleradores Tensix (por ejemplo, las tarjetas Wormhole o Blackhole de Tenstorrent) sin pasar por CUDA, usando las primitivas ttnn y tt-metal. El repositorio incluye cuatro variantes de pesos (BFP4 y BFP8, en version "grid" y "packed"), con tamanos empaquetados de entre 2,8 GB y 5,4 GB, y publica la divergencia KL frente a BF16 para cada formato.

La licencia Apache 2.0 del modelo base se mantiene, lo que facilita el uso comercial. No obstante, la informacion disponible sobre el modelo base (idiomas, contexto, benchmarks) es limitada en esta ficha, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado para Tensix con block floating point |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Thinking-2507) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | No disponibles (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (variantes grid y packed en tiles Tensix) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3 en su variante "Thinking", es decir, entrenado para producir cadenas de razonamiento antes de la respuesta final. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; solo menciona que Qwen ha escalado la capacidad de razonamiento del Qwen3-4B original mejorando calidad y profundidad del pensamiento. La cuantizacion de Xylolabs aplica block floating point (BFP) con GPTQ sobre las capas de atencion y MLP, dejando el resto de pesos en bf16. Se ofrecen dos precisiones: BFP4 y BFP8, cada una en carpeta "grid" (tensores normales) y "packed" (bytes de tile Tensix listos para cargar con tensix-runner).

La innovacion tecnica principal es el empaquetado nativo para Tensix: los pesos se almacenan como tiles que cargan directamente en la NPU mediante ttnn.as_tensor con dtype bfloat4_b o bfloat8_b y layout TILE_LAYOUT. La model card reporta la divergencia KL frente a BF16 medida sobre 16.256 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat: 0,04599 para BFP4 y 0,00087 para BFP8. Las versiones packed son identicas tensor a tensor a las grid salvo el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo "thinking" (etiquetas think) del modelo base Qwen3-4B-Thinking-2507.
- Razonamiento matematico y resolucion de problemas, heredado del entrenamiento del modelo base.
- Generacion de codigo, aunque no se detallan benchmarks especificos en la informacion disponible.
- Soporte de plantilla de chat (apply_chat_template) para conversaciones multi-turno.
- Capacidades multilingues del modelo base no documentadas en esta ficha; la evaluacion de cuantizacion cubre ingles y coreano.
- Inferencia en hardware Tensix mediante ttnn, con soporte de los formatos bfloat4_b y bfloat8_b.
- Carga directa en Transformers con dtype bfloat16 y device_map auto para las versiones grid.
- No se documenta tool calling, function calling, vision ni audio en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: ejecutar un modelo de razonamiento de 4B en tarjetas Wormhole o Blackhole usando ttnn y tt-metal, sin depender de CUDA ni de GPUs NVIDIA. Es el caso principal del repositorio.
- Prototipado de pipelines de razonamiento en hardware no NVIDIA: usar la variante BFP8 (KL 0,00087) para tareas donde la fidelidad al BF16 es critica y la BFP4 (KL 0,04599) cuando prima el ahorro de memoria (2,8 GB frente a 4,6 GB).
- Investigacion en cuantizacion block floating point: comparar la degradacion de BFP4 y BFP8 sobre un modelo de razonamiento con la metrica KL publicada, usando las herramientas pack_tensix.py y verify_grid.py.
- Evaluacion de modelos Qwen3 en entornos edge con NPU: el tamano empaquetado de 2,8 GB en BFP4 permite alojar el modelo en memoria de acelerador de gama media.
- Generacion de codigo asistida en entornos de desarrollo integrados sobre hardware Tensix, aprovechando el modo thinking para tareas de depuracion y explicacion.
- Educacion e investigacion en arquitecturas Qwen3: servir como referencia cuantizada para estudiar el efecto del block floating point en tareas de razonamiento matematico y logico.
- Benchmarking de tt-metal y tt-forge: usar el modelo como carga de trabajo estandar para medir latencia y throughput de las primitivas ttnn en distintas generaciones de silicio Tensix.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad del modelo base. Solo se reportan metricas de fidelidad de la cuantizacion:

| Formato | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---|
| BFP4 (grid) | 2,822 | 0,04599 |
| BFP4 (packed) | 3,612 | 0,04599 |
| BFP8 (grid) | 4,639 | 0,00087 |
| BFP8 (packed) | 5,428 | 0,00087 |

La KL se mide sobre 16.256 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria del acelerador: 2,8 GB (BFP4 grid), 3,6 GB (BFP4 packed), 4,6 GB (BFP8 grid) y 5,4 GB (BFP8 packed) para los pesos empaquetados; hay que sumar la memoria de activaciones y cache KV.
- Hardware objetivo: NPU Tensix de Tenstorrent (tt-metal, ttnn, tt-forge). No se documenta soporte en GPU NVIDIA ni AMD para las versiones packed.
- Las versiones grid pueden cargarse en Transformers con dtype bfloat16 y device_map auto, lo que permite ejecucion en GPU convencional ademas de en Tensix.
- Despliegue en Tensix: tensix-runner (commit 1cd8d64 o posterior) para las versiones packed; ttnn.open_device y ttnn.as_tensor para cargar tiles.
- Despliegue en GPU: Transformers con AutoModelForCausalLM; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Tenstorrent-Tensix (este) | 4B | No disponible | BFP4/BFP8 safetensors para Tensix | Apache 2.0 | Hugging Face, 162 descargas |
| Qwen3-4B-Thinking-2507 (base) | 4B | No disponible | safetensors BF16 | Apache 2.0 | Hugging Face oficial de Qwen |
| Qwen3-4B (original) | 4B | No disponible | safetensors | Apache 2.0 | Hugging Face oficial de Qwen |

La comparativa se limita a la familia Qwen3-4B porque la informacion proporcionada no incluye otros modelos cuantizados para Tensix ni datos de rendimiento comparables. No se dispone de benchmarks de calidad para establecer diferencias de rendimiento entre las tres variantes.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,04599 frente a BF16, notablemente superior a la de BFP8 (0,00087); en tareas sensibles a la precision conviene usar BFP8.
- Los pesos estan optimizados para Tensix; fuera de ese hardware solo las carpetas grid son utilizables directamente con Transformers, y las packed requieren tensix-runner.
- El modelo base puede alucinar y producir razonamientos plausibles pero incorrectos, especialmente en matematicas y codigo; no se documentan evaluaciones de fiabilidad.
- No se detallan sesgos conocidos del modelo base en la informacion disponible.
- Los idiomas soportados no estan documentados; la evaluacion de cuantizacion solo cubre ingles y coreano, por lo que el rendimiento en castellano no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios introducidos por Xylolabs.
- El repositorio tiene 0 likes y 162 descargas, lo que sugiere una adopcion limitada y poca validacion externa.
- Las fechas de creacion (2026-11-13) y actualizacion (2026-12-10) del repositorio son posteriores a la publicacion del modelo base; conviene verificar la vigencia de los commits de tensix-runner referenciados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Model card upstream: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/blob/768f209d9ea81521153ed38c47d515654e938aea/README.md
- Codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Chat de Qwen: https://chat.qwen.ai/
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix/blob/main/LICENSE
