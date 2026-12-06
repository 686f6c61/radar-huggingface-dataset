# Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix

## Resumen

Qwen3.5-2B-Tenstorrent-Tensix es una cuantizacion del modelo multimodal Qwen/Qwen3.5-2B, desarrollada por Xylolabs y optimizada para su ejecucion sobre aceleradores NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la funcionalidad image-text-to-text del original, es decir, acepta entradas de imagen y texto y genera texto, y se distribuye en formato block floating point de 4 bits (bfloat4_b) para las capas DeltaNet, atencion y MLP, manteniendo el resto de tensores en bf16 o float32.

El problema que resuelve es la brecha entre los modelos de lenguaje modernos y el hardware NPU de Tenstorrent: al reducir los pesos a BFP4, el checkpoint empaquetado ocupa 1,790 GB frente al tamano del repo de 4,6 GB (que incluye otros ficheros), lo que permite desplegar un modelo de 2B parametros en dispositivos Tensix con memoria limitada. La cuantizacion reporta una divergencia media de KL respecto a BF16 de 0,0577, una metrica que el autor publica como referencia de fidelidad numerica.

Es relevante ahora porque el ecosistema Tenstorrent (tt-metal, ttnn) esta creciendo como alternativa abierta a GPUs en inferencia de borde y servidores, y este checkpoint proporciona una via practica para correr modelos Qwen de ultima generacion en ese hardware con licencia Apache 2.0. El modelo base pertenece a la familia Qwen3.5, orientada a agentes multimodales nativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas DeltaNet y atencion; cuantizacion block floating point |
| Parametros totales | 2B (heredados del modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en DeltaNet, atencion y MLP; bf16/float32 en el resto |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), empaquetado para Tensix |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un modelo multimodal de 2B parametros que combina capas de atencion con capas DeltaNet (una variante de atencion lineal/state space orientada a eficiencia en secuencias largas). Xylolabs aplica una cuantizacion post-entrenamiento de tipo block floating point a 4 bits (bfloat4_b) sobre las capas DeltaNet, atencion y MLP, dejando el resto de tensores en bf16 o float32. La herramienta utilizada es tensix-bfp-gptq v0.1.0, publicada en GitHub, que incluye scripts de empaquetado (`pack_tensix.py`) y verificacion (`verify_grid.py`) para el round-trip de valores en dispositivo Tensix.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO). La model card cita el paper/blog "Qwen3.5: Towards Native Multimodal Agents" del equipo Qwen (febrero de 2026) como referencia del modelo original. La innovacion tecnica destacable de esta ficha es la propia cuantizacion BFP4 para NPU Tensix, con una metrica de fidelidad (KL medio 0,0577 frente a BF16) que permite evaluar el coste de la compresion.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y tareas multimodales.
- Modo thinking: la plantilla de chat admite el parametro `enable_thinking` para activar o desactivar el razonamiento extendido (etiquetas think).
- Soporte multilingue limitado a ingles y coreano segun los metadatos del modelo.
- Ejecucion sobre aceleradores Tensix de Tenstorrent (Wormhole, Blackhole) mediante tt-metal/ttnn.
- Compatibilidad con `transformers` (AutoModelForImageTextToText) para inferencia en GPU/CPU con los pesos cuantizados.
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni agentes multi-paso para este checkpoint concreto.

## Casos de uso

- Inferencia en dispositivos Tensix: desplegar un modelo multimodal de 2B en NPU Wormhole o Blackhole para tareas de vision-lenguaje en el borde, aprovechando el empaquetado BFP4 y los scripts `pack_tensix.py`/`verify_grid.py`.
- Asistente visual embebido: responder preguntas sobre imagenes capturadas por camaras en entornos con hardware Tenstorrent, con un checkpoint de 1,790 GB empaquetado que cabe en memoria de dispositivo limitada.
- Prototipado de pipelines multimodales: usar la compatibilidad con `transformers` para validar el comportamiento del modelo en GPU antes de portarlo a Tensix.
- Investigacion en cuantizacion: emplear la metrica de KL (0,0577) y los scripts de verificacion como referencia para estudiar el impacto de BFP4 en modelos multimodales.
- Documentacion y accesibilidad de imagenes: generar descripciones textuales de imagenes en ingles o coreano para pipelines de indexacion.
- Evaluacion de hardware Tenstorrent: benchmark de fidelidad numerica y rendimiento de tt-metal/ttnn usando este checkpoint como carga de trabajo representativa.
- Educacion y demos: ejecutar un modelo Qwen3.5 de 2B en laboratorios con NPU Tenstorrent sin requerir GPUs de gran VRAM.

## Benchmarks y rendimiento

La model card solo publica la metrica de fidelidad de cuantizacion frente a BF16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Tamano empaquetado (BFP4) | 1,790 GB |
| KL medio frente a BF16 | 0,0577 |

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible de forma explicita; el checkpoint empaquetado ocupa 1,790 GB en BFP4 y el repo completo 4,6 GB.
- GPU recomendadas: no especificadas; al ser un modelo de 2B, es plausible su ejecucion en GPUs consumer, pero no se confirma en la informacion disponible.
- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole, Blackhole) mediante tt-metal y ttnn.
- Cabe en consumer GPU: no confirmado; el tamano de pesos (1,790 GB empaquetado) sugiere que si, pero no hay datos oficiales.
- Opciones de despliegue: `transformers` (AutoModelForImageTextToText), scripts `pack_tensix.py` y `verify_grid.py` para Tensix; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix | 2B | no disponible | Apache 2.0 | Hugging Face | Cuantizado BFP4 para Tensix |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Apache 2.0 | Hugging Face | Pesos originales sin cuantizar |
| Otros checkpoints Qwen3.5 de 2B | 2B | no disponible | Apache 2.0 | Hugging Face | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce divergencia respecto a BF16 (KL medio 0,0577); puede degradar la calidad en tareas sensibles a precision numerica.
- Idiomas soportados limitados a ingles y coreano; el rendimiento en castellano no esta garantizado.
- No se documentan sesgos conocidos del modelo base ni del checkpoint cuantizado.
- Riesgo de alucinacion inherente a modelos generativos; no se han publicado evaluaciones especificas.
- Longitud de contexto no disponible; no se puede garantizar el manejo de conversaciones o documentos largos.
- El checkpoint esta orientado a hardware Tensix; su uso en GPU/CPU via `transformers` es posible pero no es el objetivo principal y no se han publicado metricas de rendimiento en ese entorno.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios realizados y respetar la licencia del codigo (`CODE_LICENSE`).
- No se documentan capacidades de tool calling ni agentes para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
