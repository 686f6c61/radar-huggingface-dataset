# Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.2-3B-Instruct-Tenstorrent-Tensix es una cuantizacion del modelo meta-llama/Llama-3.2-3B-Instruct realizada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer denso con 3.210 millones de parametros) pero sustituye los pesos de las capas de atencion y MLP por formatos de bloque en coma flotante (bfloat4_b y bfloat8_b), que son los formatos nativos que consumen los nucleos Tensix mediante la pila tt-metal/ttnn.

El problema que resuelve es la brecha entre los formatos de cuantizacion convencionales (INT8, INT4, GGUF) y el hardware de Tenstorrent, que trabaja con block floating point en lugar de enteros. Xylolabs publica dos variantes en un mismo repositorio: BFP4 (2,374 GB empaquetado, con divergencia media KL de 0,0442 frente a BF16) y BFP8 (3,783 GB, con divergencia media KL de 0,0008). La variante BFP8 es practicamente indistinguible del modelo original en distribucion de salida, mientras que BFP4 prioriza el ahorro de memoria asumiendo una perdida medible pero contenida.

El modelo es relevante para quienes despliegan inferencia en hardware Tenstorrent, ya que permite ejecutar un modelo de 3B con pesos en el formato nativo del acelerador sin pasar por una conversion manual. Es una cuantizacion, no un modelo nuevo: hereda todas las capacidades y limitaciones del Llama 3.2 3B Instruct original, incluida su ventana de contexto de 128.000 tokens y su licencia Llama 3.2 Community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), pesos cuantizados a block floating point (BFloat4_b / BFloat8_b) en atencion y MLP |
| Parametros totales | 3.210 millones (modelo base Llama-3.2-3B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado del modelo base) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | Ingles y coreano (segun la model card; el modelo base soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy); herramientas pack_tensix.py y verify_grid.py bajo Apache 2.0 |
| Formato de pesos | safetensors, organizados en carpetas bfp4/ y bfp8/; scripts de empaquetado pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con normalizacion RMSNorm, activacion SwiGLU, embeddings rotatorios (RoPE) y atencion por grupos (GQA). El modelo base fue entrenado por Meta con aproximadamente 9 billones de tokens y posteriormente alineado mediante RLHF y DPO para seguir instrucciones. Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento basada en GPTQ adaptada a block floating point, empaquetando los pesos de atencion y MLP en bloques bfloat4_b o bfloat8_b mientras el resto de tensores permanece en bf16.

La innovacion tecnica reside en el formato de destino. Tenstorrent Tensix no opera con enteros de 4 u 8 bits, sino con block floating point, donde un exponente compartido por bloque escala un conjunto de mantisas. La herramienta tensix-bfp-gptq v0.1.0 (Apache 2.0) realiza esta conversion y proporciona scripts de verificacion (verify_grid.py) para validar el empaquetado y el round-trip contra el dispositivo. La model card reporta divergencia media KL frente a BF16 de 0,0442 para BFP4 y 0,0008 para BFP8, lo que cuantifica la perdida de fidelidad de cada variante. No se documentan datos de entrenamiento adicionales ni procesos de alineacion propios.

## Capacidades

- Generacion de texto e instrucciones en ingles y coreano, heredadas del modelo base.
- Razonamiento de un solo turno y multi-turno con contexto de hasta 128.000 tokens.
- Generacion de codigo y matematicas a nivel de un modelo de 3B (capacidad moderada, no comparable a modelos de 70B).
- Soporte de tool calling y function calling segun el formato de chat template de Llama 3.2.
- Capacidades de agente y razonamiento multi-paso, limitadas por el tamano del modelo.
- Capacidades multilingues oficiales del modelo base (ingles, aleman, frances, italiano, portugues, hindi, espanol, tailandes), aunque la model card de esta cuantizacion solo declara ingles y coreano.
- Ejecucion en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn, ademas de inferencia estandar con transformers en bf16.
- No incluye vision, audio ni modo thinking explicito.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar Llama 3.2 3B Instruct directamente en NPU Wormhole o Blackhole usando los pesos BFP4/BFP8, evitando la conversion manual de formatos y aprovechando el block floating point nativo del acelerador.
- Prototipado de pipelines de cuantizacion: usar el repositorio como referencia para validar la herramienta tensix-bfp-gptq v0.1.0 y comparar la divergencia KL entre BFP4 y BFP8 antes de cuantizar modelos mayores.
- Asistentes conversacionales de bajo coste: el modelo de 3B con contexto de 128.000 tokens permite gestionar conversaciones multi-turno con historial largo en entornos con recursos limitados.
- Generacion de codigo asistida en entornos integrados: con tool calling y un tamano de 3B, es adecuado para autocompletado y generacion de fragmentos dentro de IDE o pipelines de CI/CD, no para tareas de razonamiento complejo.
- Procesamiento de documentos largos en ingles o coreano: la ventana de 128.000 tokens permite resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Evaluacion comparativa de cuantizaciones: servir como banco de pruebas para medir el impacto de BFP4 frente a BFP8 en tareas de generacion, usando la divergencia KL publicada como referencia.
- Investigacion en eficiencia energetica: medir consumo y throughput en Tensix frente a GPU para un modelo de 3B, con dos variantes de precision disponibles.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo reporta la divergencia media KL frente a BF16 para cada variante de cuantizacion:

| Variante | Formato | Tamano empaquetado (GB) | Divergencia media KL vs BF16 |
|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b en atencion y MLP, resto bf16 | 2,374 | 0,0442 |
| Xylolabs BFP8 | bfloat8_b en atencion y MLP, resto bf16 | 3,783 | 0,0008 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Inferencia en GPU o CPU con transformers: la variante BFP4 ocupa 2,374 GB empaquetada y la BFP8 3,783 GB; en bf16 el modelo base requiere aproximadamente 6,4 GB de VRAM.
- GPU consumer: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 sin problema; la variante BFP4 permite incluso GPUs de 8 GB.
- GPU de datacenter: A100, H100, L40S y similares sobran para este tamano; el interes esta en throughput agregado, no en capacidad.
- NPU Tenstorrent: Wormhole y Blackhole son el destino nativo; se ejecuta con pack_tensix.py y verify_grid.py sobre tt-metal/ttnn.
- Opciones de despliegue: transformers (dtype bf16, device_map auto), tt-metal/ttnn para Tensix; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Tenstorrent-Tensix (este) | 3,21B | 128k | safetensors BFP4/BFP8 para Tensix | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k | safetensors bf16 | Llama 3.2 Community | Hugging Face |
| Llama-3.2-3B-Instruct en GGUF (comunidad) | 3,21B | 128k | GGUF (Q4_K_M, Q8_0, etc.) | Llama 3.2 Community | Hugging Face |
| Llama-3.2-3B-Instruct en AWQ/GPTQ (comunidad) | 3,21B | 128k | safetensors INT4 | Llama 3.2 Community | Hugging Face |

La diferencia clave frente a las alternativas es el formato de destino: este repositorio es el unico de la comparativa orientado a block floating point para Tensix. Para GPU convencional, las variantes GGUF o AWQ del mismo modelo base son mas adecuadas. No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos y limitaciones del Llama 3.2 3B Instruct original, incluida la tendencia a alucinar en tareas de conocimiento factual y razonamiento complejo.
- La variante BFP4 introduce una divergencia media KL de 0,0442 frente a BF16, lo que puede degradar la calidad en tareas sensibles; BFP8 (0,0008) es la opcion recomendada para produccion.
- La model card declara solo ingles y coreano, aunque el modelo base soporta mas idiomas; el rendimiento en espanol no esta validado para esta cuantizacion.
- Licencia Llama 3.2 Community: permite uso comercial con restricciones (limite de 700 millones de usuarios mensuales, obligacion de atribucion "Built with Llama" y cumplimiento de la Acceptable Use Policy).
- El despliegue nativo requiere hardware Tenstorrent y la pila tt-metal/ttnn; fuera de ese hardware se ejecuta como un modelo bf16 convencional con transformers, perdiendo la ventaja de la cuantizacion.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita las opciones de servido en produccion.
- El repositorio pesa 12,1 GB porque incluye ambas variantes y scripts; conviene descargar solo la carpeta necesaria con --include.
- Modelo de 3B: no es adecuado para tareas que requieran razonamiento profundo, generacion de codigo complejo o agentes autonomos de varios pasos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de codigo tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix/blob/main/LICENSE
