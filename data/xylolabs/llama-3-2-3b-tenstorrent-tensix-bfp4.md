# Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.2-3B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo meta-llama/Llama-3.2-3B realizada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole, con nucleos Tensix). El modelo conserva la arquitectura original de Llama 3.2 3B (transformer decoder-only con 3.212.749.824 parametros) pero sustituye los pesos de las capas de atencion y MLP por formatos de coma flotante por bloques (block floating point): bfloat4_b en la variante BFP4 y bfloat8_b en la variante BFP8, manteniendo el resto de pesos en bf16.

El interes de esta publicacion es practico: permite desplegar un Llama 3.2 3B en hardware Tenstorrent con un peso empaquetado de 2,374 GB en BFP4 (frente a 3,783 GB en BFP8), lo que reduce de forma notable la huella de memoria frente al modelo en bf16. El repositorio incluye ademas utilidades (`pack_tensix.py` y `verify_grid.py`) para empaquetar los pesos al formato que consume el runtime tt-metal/ttnn y verificar la rejilla de cuantizacion.

Se trata de un modelo base (pretrained), no ajustado para instrucciones: no dispone de plantilla de chat y su funcion es la continuacion de texto. La licencia es la Llama 3.2 Community License, heredada del modelo original de Meta, con las obligaciones de la Acceptable Use Policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B soporta 128K, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | Ingles (en) y coreano (ko) segun la model card; el modelo base es multilingue pero aqui solo se declaran esos dos |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (carpetas `bfp4/` y `bfp8/`), mas scripts Python de empaquetado |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B: transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, entrenado originalmente por Meta sobre un corpus multilingue de gran escala (los detalles exactos de tokens y mezcla de datos no se recogen en la informacion disponible). Esta publicacion no reentrena el modelo: aplica una cuantizacion post-entrenamiento de tipo block floating point, apoyada en la herramienta tensix-bfp-gptq v0.1.0 de Xylolabs.

La innovacion tecnica reside en el formato de cuantizacion: en lugar de escalas por tensor o por canal, se agrupan valores en bloques con un exponente compartido (bfloat4_b y bfloat8_b), lo que encaja con la unidad de computo matricial de los nucleos Tensix. La model card reporta la divergencia respecto a bf16 mediante KL media: 0,0440 para BFP4 y 0,0009 para BFP8, lo que cuantifica la perdida de fidelidad de cada variante. Los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar los pesos al layout del runtime y validar la rejilla de cuantizacion, con opcion `--device` para verificar el round-trip en el propio acelerador.

## Capacidades

- Generacion de texto y continuacion de secuencias (modelo base, sin ajuste de instrucciones).
- Razonamiento y conocimiento general heredados de Llama 3.2 3B, degradados de forma controlada por la cuantizacion (KL 0,0440 en BFP4).
- Generacion de codigo y matematicas basicas, limitada por el tamano de 3B parametros del modelo original.
- Capacidades multilingues: la model card declara ingles y coreano; el modelo base soporta mas idiomas, pero no se garantiza su calidad tras la cuantizacion.
- No soporta tool calling ni function calling de forma nativa (es un modelo base sin plantilla de chat).
- No incluye modo thinking, vision ni audio.
- Ejecucion sobre NPU Tenstorrent (Wormhole, Blackhole) mediante tt-metal/ttnn, ademas de inferencia estandar con transformers.

## Casos de uso

- Prototipado y validacion en hardware Tenstorrent: sirve para medir el rendimiento real de un Llama 3.2 3B cuantizado en BFP4/BFP8 sobre Wormhole o Blackhole antes de invertir en modelos mayores, usando los scripts de empaquetado y verificacion incluidos.
- Continuacion de texto en ingles y coreano: al ser un modelo base, encaja en tareas de autocompletado, generacion de parrafos y reescritura donde no se requiere formato conversacional.
- Generacion de codigo asistida en entornos con presupuesto de memoria ajustado: con 2,374 GB en BFP4, cabe en aceleradores de baja capacidad y permite autocompletar fragmentos en editores o pipelines de documentacion.
- Fine-tuning ligero sobre la variante BFP8: al mantener una KL de 0,0009 respecto a bf16, es una base razonable para ajustes posteriores cuando se prioriza fidelidad sobre ahorro de memoria.
- Investigacion en cuantizacion: el par BFP4/BFP8 con metricas KL publicadas permite estudiar el compromiso entre tamano y calidad en formatos block floating point sobre hardware especifico.
- Despliegue en entornos edge o embebidos con NPU Tenstorrent: la reduccion de huella frente a bf16 facilita servir el modelo en dispositivos con memoria limitada y requisitos de latencia predecibles.
- Evaluacion comparativa de runtimes: util para contrastar el rendimiento de tt-metal/ttnn frente a backends convencionales (transformers, llama.cpp) con el mismo modelo base.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion (KL media respecto a bf16) y tamanos empaquetados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Variante | Formato | Tamano empaquetado (GB) | KL media vs bf16 |
|---|---|---|---|
| BFP4 | bfloat4_b en atencion y MLP, resto bf16 | 2,374 | 0,0440 |
| BFP8 | bfloat8_b en atencion y MLP, resto bf16 | 3,783 | 0,0009 |

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 2,4 GB para BFP4 y 3,8 GB para BFP8 en pesos empaquetados; el modelo completo en el repositorio ocupa 12,1 GB (incluye ambas variantes y artefactos).
- GPU/NPU recomendadas: NPU Tenstorrent Wormhole y Blackhole (objetivo principal); tambien puede ejecutarse con transformers en GPU convencional usando `device_map="auto"` y dtype bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060/4060, RTX 3070/4070, etc.) al cargar una sola variante; el script de ejemplo usa `device_map="auto"`.
- Opciones de despliegue: transformers (ejemplo oficial), runtime tt-metal/ttnn con `pack_tensix.py` y `verify_grid.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Tenstorrent-Tensix-BFP4 | 3,21B | no disponible | BFP4 / BFP8 | Llama 3.2 Community | Hugging Face (123 descargas) |
| meta-llama/Llama-3.2-3B | 3,21B | 128K (segun modelo base) | bf16 | Llama 3.2 Community | Hugging Face, ampliamente usado |
| Llama-3.2-3B-Instruct (Meta) | 3,21B | 128K (segun modelo base) | bf16 | Llama 3.2 Community | Hugging Face, con plantilla de chat |

La diferencia principal frente al original es el formato de pesos y el hardware objetivo (Tensix); frente a la variante Instruct, esta publicacion carece de ajuste conversacional y de tool calling.

## Limitaciones y advertencias

- Modelo base sin plantilla de chat: no debe usarse directamente como asistente conversacional sin un ajuste o prompt engineering adecuado.
- Perdida de calidad por cuantizacion: la variante BFP4 presenta una KL media de 0,0440 frente a bf16, lo que puede traducirse en degradacion perceptible en tareas sensibles; BFP8 es practicamente equivalente (0,0009).
- Riesgo de alucinacion inherente a un modelo de 3B parametros, agravado por la cuantizacion en BFP4.
- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no esta garantizado ni evaluado.
- Dependencia de hardware especifico: el empaquetado Tensix esta pensado para NPU Tenstorrent; en otros backends se ejecuta como un modelo cuantizado convencional, sin las ventajas del formato.
- Licencia Llama 3.2 Community: restricciones de uso comercial, obligacion de aceptar la Acceptable Use Policy y requisitos de atribucion ("Built with Llama"); revisar el archivo NOTICE por los cambios introducidos.
- Sin benchmarks estandar publicados: no hay evidencia de rendimiento en MMLU, HumanEval o GSM8K para esta variante concreta.
- Comunidad muy reducida (0 likes, 123 descargas): menor soporte y validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio de codigo tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix/blob/main/LICENSE
