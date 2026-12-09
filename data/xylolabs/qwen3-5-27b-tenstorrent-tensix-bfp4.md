# Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-27B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo multimodal Qwen/Qwen3.5-27B, desarrollada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo original, creado por el equipo Qwen, es un transformer multimodal de 27.781 millones de parametros orientado a tareas de agente nativo multimodal, con soporte de entrada de imagen y texto. Esta version aplica cuantizacion en bloque de coma flotante (block floating point, BFP4) sobre las capas DeltaNet, atencion y MLP, manteniendo el resto en bf16/float32.

La relevancia de esta ficha radica en que es una de las pocas distribuciones publicas de pesos de un modelo de ~28B cuantizados para hardware no-GPU (NPU Tensix), lo que permite desplegar inferencia de un modelo de gran tamano en aceleradores de Tenstorrent con un peso empaquetado de 18,788 GB, frente a los 55,6 GB del repositorio completo. La licencia Apache 2.0 del modelo base se preserva, lo que facilita su uso comercial.

El modelo conserva las capacidades multimodales (image-text-to-text) del Qwen3.5-27B original y anade un pipeline de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) para ejecutar los pesos en Tensix. La informacion disponible no detalla el contexto maximo, los datos de entrenamiento ni los benchmarks del modelo base, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas DeltaNet; cuantizacion block floating point BFP4 para Tensix |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en DeltaNet, atencion y MLP; resto en bf16/float32 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), empaquetado para Tensix |
| Tamano empaquetado | 18,788 GB (repo completo: 55,6 GB) |
| KL media a BF16 | 0,0254 |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B es un transformer multimodal de ~27,8B parametros con atencion estandar combinada con capas DeltaNet (mecanismo de atencion lineal recurrente), segun se deduce de la descripcion de la cuantizacion, que menciona explicitamente "DeltaNet, attention and MLP". Esta combinacion hibrida busca reducir el coste computacional en contextos largos manteniendo la calidad de un transformer denso. El modelo acepta entradas de imagen y texto y genera texto.

La cuantizacion de Xylolabs aplica block floating point de 4 bits (bfloat4_b) a las capas DeltaNet, atencion y MLP, dejando el resto de tensores en bf16/float32. El resultado empaquetado ocupa 18,788 GB y presenta una divergencia media de KL respecto a BF16 de 0,0254, una metrica que cuantifica la perdida de distribucion de salida tras la cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base, por lo que estos datos se consideran no disponibles.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline image-text-to-text permite procesar imagenes junto con instrucciones de texto.
- Modo thinking: la plantilla de chat incluye el parametro `enable_thinking`, lo que sugiere soporte de etiquetas think para razonamiento extendido.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible; el modelo base Qwen3.5 esta orientado a "Native Multimodal Agents", lo que sugiere capacidades de agente.
- Razonamiento multi-paso y agentes: el modelo base se presenta como orientado a agentes multimodales nativos.
- Capacidades multilingues limitadas a en y ko segun los metadatos de la model card.
- Ejecucion en NPU Tensix mediante scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`).

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo esta disenado para ejecutarse en NPU Wormhole y Blackhole, lo que permite inferencia de un modelo de ~28B en hardware no-GPU con 18,788 GB de pesos empaquetados.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, formularios o diagramas y responder preguntas sobre ellos.
- Asistentes multimodales en produccion: integrable via transformers con `AutoModelForImageTextToText`, adecuado para pipelines que combinan vision y lenguaje.
- Investigacion en cuantizacion: la metrica KL a BF16 (0,0254) y los scripts de verificacion permiten estudiar el impacto de BFP4 en modelos multimodales.
- Evaluacion de hardware alternativo: util para equipos que quieran comparar throughput y latencia de NPU Tensix frente a GPU en cargas multimodales.
- Desarrollo de agentes multimodales: el modelo base esta orientado a agentes nativos, por lo que puede integrarse en flujos que requieran interpretar imagenes y ejecutar acciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media a BF16 | 0,0254 |
| Tamano empaquetado (GB) | 18,788 |
| Parametros | 27.781.427.952 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento es la divergencia KL respecto a BF16.

## Requisitos de hardware

- VRAM/RAM: los pesos empaquetados ocupan 18,788 GB; el repositorio completo ocupa 55,6 GB. Para ejecucion en Tensix se requiere el empaquetado en la NPU.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole). No se indica soporte nativo para GPU consumer en esta distribucion.
- GPU consumer: no confirmado; la cuantizacion esta pensada para Tensix, no para CUDA. La ejecucion via transformers con `device_map="auto"` en bf16 requeriria aproximadamente 55 GB, fuera del alcance de GPUs consumer de 24 GB.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), scripts `pack_tensix.py` y `verify_grid.py` para Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4 | ~27,8B | no disponible | Apache 2.0 | Tensix (Wormhole, Blackhole) | Cuantizacion BFP4, 18,788 GB, KL 0,0254 |
| Qwen/Qwen3.5-27B (base) | ~27,8B | no disponible | Apache 2.0 | GPU/CPU | Pesos originales en bf16, repo de 55,6 GB |
| Otras cuantizaciones del mismo base | no disponible | no disponible | Apache 2.0 | GPU | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de otros fabricantes en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia respecto a BF16 (KL media 0,0254); puede degradar la calidad en tareas sensibles a precision.
- Idiomas soportados limitados a en y ko segun los metadatos; el rendimiento en castellano no esta garantizado.
- La distribucion esta optimizada para NPU Tensix; no se confirma soporte eficiente en GPU consumer ni en CUDA.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- No se detallan sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar el NOTICE y las condiciones de los scripts (`CODE_LICENSE`) incluidos.
- No se dispone de datos sobre contexto maximo, lo que impide garantizar conversaciones de contexto largo.
- El repositorio tiene pocas descargas (104) y 0 likes, lo que sugiere adopcion limitada y menor validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
