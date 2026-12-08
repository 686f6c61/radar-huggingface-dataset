# Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-Base-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo base Qwen3-4B-Base de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en aceleradores NPU Tensix de Tenstorrent. Se trata de un transformer denso de 4.411.424.256 parametros (4,4 mil millones) que conserva la arquitectura y los pesos del modelo original, pero con las capas de atencion y MLP almacenadas en formato de coma flotante por bloques bfloat4_b (BFP4) y el resto de tensores en bf16. El resultado es un artefacto de 2,822 GB empaquetado, frente a los aproximadamente 8,8 GB del modelo en bf16.

El modelo resuelve un problema concreto de despliegue: permitir que Qwen3-4B-Base se ejecute en hardware Tenstorrent (arquitectura Tensix) con el stack tt-metal y ttnn, reduciendo la huella de memoria y aprovechando los formatos nativos de bloque del hardware. No es un modelo nuevo ni afinado: es una version cuantizada del checkpoint base, por lo que hereda el conocimiento del preentrenamiento de Qwen3 (36 billones de tokens, 119 idiomas) pero no incorpora instrucciones ni formato de chat entrenado.

Es relevante ahora porque Qwen3 se ha convertido en una de las familias abiertas mas utilizadas para investigacion y despliegue local, y las alternativas de cuantizacion para aceleradores no GPU (NPU, ASIC) son escasas. Esta ficha documenta una de las pocas opciones BFP4 publicas para Tensix, con metricas de divergencia KL frente a BF16 declaradas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con qk layernorm |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (extension de entrenamiento en fase 3 de Qwen3); ventana nativa del modelo base Qwen3-4B-Base |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | 119 idiomas segun el modelo base Qwen3; la model card de la cuantizacion no declara lista propia |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con carpetas separadas `bfp4/` y `bfp8/`; incluye `quant4.json`, `model.safetensors.index.json`, `pack_tensix.py` y `verify_grid.py` |
| Tamano empaquetado | 2,822 GB (BFP4) / 4,639 GB (BFP8) |
| Divergencia KL media vs BF16 | 0,04765 (BFP4) / 0,00126 (BFP8) |
| Libreria | transformers (con soporte ttnn para ejecucion en Tensix) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Base: un transformer decoder-only denso con qk layernorm en todas las capas, preentrenado por Alibaba Qwen en tres fases sobre 36 billones de tokens en 119 idiomas. La fase 1 cubre modelado de lenguaje general, la fase 2 refuerza razonamiento STEM, codigo y logica, y la fase 3 extiende la longitud de secuencia hasta 32k tokens para mejorar la comprension de contexto largo. No se trata de un modelo MoE, por lo que todos los parametros se activan en cada token.

La cuantizacion aplicada por Xylolabs no reentrena el modelo: transforma los pesos de atencion y MLP a formato de coma flotante por bloques (block floating point) bfloat4_b o bfloat8_b, que es el formato nativo de los tensores Tensix de Tenstorrent. El resto de tensores permanece en bf16. El repositorio incluye scripts (`pack_tensix.py`, `verify_grid.py`) para empaquetar las matrices en el layout TILE_LAYOUT de ttnn y verificar el round-trip de los valores empaquetados. La validacion de calidad se hace mediante divergencia KL sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), no mediante benchmarks de tareas.

## Capacidades

- Generacion de texto autoregresiva: continuacion de texto, completado y modelado de lenguaje, al ser un modelo base sin ajuste de instrucciones.
- Razonamiento y conocimiento general heredados del preentrenamiento de Qwen3 (STEM, logica, cultura general).
- Generacion de codigo y matematicas, reforzadas en la fase 2 del preentrenamiento de Qwen3.
- Capacidades multilingues: 119 idiomas en el modelo base, con validacion de cuantizacion en ingles y coreano.
- Contexto largo: hasta 32.768 tokens segun la extension de entrenamiento de Qwen3.
- No soporta tool calling ni function calling de forma nativa: es un modelo base, no instruction-tuned.
- No soporta agentes ni razonamiento multi-paso guiado por instrucciones sin un ajuste posterior.
- No dispone de modo thinking, vision ni audio.
- El tokenizer conserva la plantilla de chat del modelo base, pero el modelo no esta entrenado para seguirla.

## Casos de uso

- Investigacion en cuantizacion de bajo bit: el par BFP4/BFP8 con metricas KL declaradas permite estudiar el impacto de la coma flotante por bloques en un transformer de 4B sin reentrenar, comparando ambas carpetas sobre el mismo checkpoint.
- Despliegue en hardware Tenstorrent: el formato bfloat4_b/bfloat8_b y los scripts de empaquetado permiten ejecutar el modelo en NPUs Tensix con el stack tt-metal y ttnn, un escenario donde las alternativas de pesos cuantizados son escasas.
- Prototipado de pipelines de generacion de texto en entornos con memoria limitada: los 2,822 GB del BFP4 permiten cargar el modelo completo en dispositivos con menos de 4 GB de DRAM util, algo inviable con el checkpoint bf16.
- Fine-tuning posterior sobre tareas concretas: al ser un modelo base Apache 2.0, sirve como punto de partida para ajuste supervisado o DPO en dominios especificos (legal, medico, codigo) antes de cuantizar de nuevo.
- Evaluacion comparativa de precision numerica: la verificacion con `verify_grid.py` y el round-trip con `--device` permiten auditar la fidelidad de la cuantizacion en un grid de matrices antes de desplegar en produccion.
- Generacion de texto por lotes en ingles y coreano: la validacion KL cubre ambos idiomas, por lo que es adecuado para tareas de completado o resumen en esos idiomas con control de degradacion medido.
- Base para experimentos de decodificacion especulativa o destilacion: al mantener la arquitectura Qwen3 intacta, se puede emparejar con el modelo original como verificador en tecnicas de speculative decoding.

## Benchmarks y rendimiento

La model card solo publica metricas de divergencia KL frente a BF16, no resultados de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | BFP4 | BFP8 |
|---|---|---|
| KL media vs BF16 | 0,04765 | 0,00126 |
| Tamano empaquetado (GB) | 2,822 | 4,639 |
| Cobertura de la evaluacion KL | 8.184 posiciones (WikiText-2 test + Wikipedia en coreano) | 8.184 posiciones (WikiText-2 test + Wikipedia en coreano) |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 2,822 GB para BFP4 y 4,639 GB para BFP8 en el formato empaquetado; en ejecucion con transformers y device_map auto se necesita ademas memoria para activaciones y cache KV, por lo que conviene reservar al menos 4-6 GB en BFP4.
- Hardware objetivo: NPUs Tenstorrent con arquitectura Tensix, usando tt-metal y ttnn; los formatos bfloat4_b y bfloat8_b son nativos de esos tensores.
- GPU consumer: el checkpoint en bf16 (aproximadamente 8,8 GB) cabe en GPUs con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090); las carpetas BFP4/BFP8 estan pensadas para Tensix, no para CUDA, aunque los tensores se pueden cargar con transformers en bf16.
- GPUs de datacenter: A100, H100 y L40S pueden ejecutar la version bf16 del modelo base sin problema; la cuantizacion BFP no aporta ventaja en CUDA.
- Opciones de despliegue: transformers (con `dtype="bfloat16"` y `device_map="auto"`), ttnn/tt-metal para Tensix, y los scripts `pack_tensix.py` y `verify_grid.py` del propio repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4 | 4,41 B | 32k | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face, 162 descargas |
| Qwen/Qwen3-4B-Base | 4,41 B | 32k | bf16 original | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen3-4B (instruct) | 4,41 B | 32k | bf16, GPTQ/AWQ de terceros | Apache 2.0 | Hugging Face |
| Meta Llama 3.2 3B | 3,21 B | 128k | bf16, GGUF de terceros | Llama 3.2 Community License | Hugging Face |

La comparativa directa mas justa es contra el checkpoint original Qwen3-4B-Base: misma arquitectura y mismos parametros, pero este ultimo ocupa aproximadamente 8,8 GB en bf16 frente a los 2,822 GB del BFP4, a costa de una KL media de 0,04765. Frente a Llama 3.2 3B, el modelo de Qwen ofrece contexto menor (32k frente a 128k) pero licencia Apache 2.0 mas permisiva y mayor numero de parametros.

## Limitaciones y advertencias

- No es un modelo instruction-tuned: no sigue instrucciones ni mantiene conversaciones multi-turno de forma fiable; la plantilla de chat del tokenizer no implica capacidad conversacional.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,04765 frente a BF16, notablemente superior a la de BFP8 (0,00126); puede degradar tareas sensibles a precision numerica como matematicas o generacion de codigo.
- La validacion de la cuantizacion solo cubre ingles y coreano (8.184 posiciones); no hay garantia de comportamiento equivalente en los otros 117 idiomas del modelo base.
- Riesgo de alucinacion inherente al modelo base: no dispone de alineacion RLHF ni de mecanismos de rechazo.
- Sesgos heredados del corpus de preentrenamiento de Qwen3, no evaluados en esta cuantizacion.
- El formato esta disenado para Tensix; cargarlo en GPUs CUDA con transformers implica reconstruir los tensores en bf16 y pierde la ventaja de memoria.
- No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en stacks de produccion convencionales.
- La licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE debe conservarse y los scripts `pack_tensix.py` y `verify_grid.py` estan bajo la misma licencia.
- El repositorio tiene 0 likes y 162 descargas, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Paper de Qwen3 referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- README upstream de Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base/blob/906bfd4b4dc7f14ee4320094d8b41684abff8539/README.md
