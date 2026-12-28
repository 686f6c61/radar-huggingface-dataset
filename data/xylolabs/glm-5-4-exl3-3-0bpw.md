# Xylolabs/GLM-5.4-EXL3-3.0bpw

## Resumen

GLM-5.4-EXL3-3.0bpw es una version cuantizada a 3,0 bits por peso (EXL3) de GLM-5.4, el modelo de lenguajes de Z.ai construido sobre la arquitectura Loop Transformer. La cuantizacion la publica Xylolabs y esta preparada para ejecutarse con ExLlamaV3 y TabbyAPI, que exponen un servidor compatible con la API de OpenAI en el puerto 5000. El modelo es solo de texto: no incluye vision ni MTP (multi-token prediction).

La version completa de GLM-5.4 declara alcanzar niveles de inteligencia comparables a modelos de 2T-3T de parametros, y este archivo reduce su huella a 288,4 GB. Con 3,0 bpw consigue una divergencia KL frente al BF16 de 0,0327 (respuestas tipo A) y un 95,6 % de coincidencia top-1, mejora que Xylolabs cuantifica en un 38-59 % menos de KL frente a un archivo alternativo de 3,05 bpw de 0xSero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (glm_loop), por capas | MoE | Mixture of Experts (segun el tag `moe`) |
| Parametros totales | 144.173.038.594 segun los metadatos del Hub (el repo base se describe como comparable a 2T-3T en inteligencia) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada; la guia de arranque usa `--max-seq-len 32768` y `--cache-size 32768` |
| Tipos de cuantizacion | EXL3 a 3,0 bits por peso (con cuantizaciones GGUF IQ3_S/IQ2_S alternativas publicadas por el mismo autor en otro repo) |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | GLM-5.4 License (licencia "other"), con NOTICE separado |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

GLM-5.4 es el primer modelo insignia de Z.ai basado en la arquitectura Loop Transformer, que ejecuta de forma iterativa un mismo bloque de capas (un modelo "looped"). Los tags del modelo indican tambien una configuracion MoE. No hay datos publicados en la informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, fases de RLHF/DPO ni sobre el detalle interno de la arquitectura Loop.

La cuantizacion de Xylolabs aplica el cuantizador EXL3 (exllamav3) sobre GLM-5.4-BF16 a 3,0 bpw, con un tamano final de 288,4 GB. El autor documenta una comparativa de divergencia KL frente a BF16 medida en H200: 0,0327 y 0,0313 en dos conjuntos de respuestas, 0,0654 en WikiText-2 y 0,0560 en held-out, con un 95,6 % de coincidencia top-1. El 2026-12-26 se reemplazaron todos los pesos del repo (mismo tamano) con una mejora de KL de entre el 23 % y el 51 % en respuestas, WikiText-2 y held-out.

## Capacidades

- Generacion de texto conversacional y razonamiento, tal como indica el tag `reasoning`.
- Modo de razonamiento ajustable: la peticion admite `"chat_template_kwargs": {"reasoning_effort": "low"}` para reducir el pensamiento de forma controlada.
- Soporte de codigo y "Generalized Coding", que la model card de GLM-5.4 define como el fundamento para resolver tareas mas amplias.
- Capacidades de agentes y razonamiento multi-paso, segun la descripcion de la model card del modelo base.
- Bilinguismo ingles y chino (en, zh).
- No incluye vision ni MTP (multi-token prediction): es una variante solo de texto.
- La card menciona etiquetas think, aunque no detalla su formato de uso.

## Casos de uso

- Servidor LLM local compatible con OpenAI: la combinacion TabbyAPI + ExLlamaV3 expone una API OpenAI-compatible en el puerto 5000, lo que permite sustituir la API de un proveedor por este modelo en pipelines existentes.
- Asistentes de programacion para agentes: la model card incluye un prompt de "quickstart with agents" para lanzar el codigo de ejemplo, orientado a tareas de codigo reproducibles.
- Razonamiento extendido con coste controlable: el parametro `reasoning_effort` reduce el pensamiento en tareas simples, lo que sirve para equilibrar calidad y latencia.
- Evaluacion de cuantizaciones en produccion: la tabla de KP de divergencia frente a BF16 permite medir el impacto real de 3,0 bpw en token predict accuracy antes de adoptar el modelo en un servicio.
- Investigacion sobre arquitecturas loop y MoE: el repo base y el informe tecnico de GLM-5 (`arXiv:2602.15763`) ofrecen material para estudiar modelos iterativos frente a transformers estaticos.
- Despliegue en clúster de H200: con 306 GB de VRAM en GPUs y 18 tokens por segundo medidos sobre tres H200, puede usarse como servidor con contexto de 32768 tokens.

## Benchmarks y rendimiento

Los benchmarks publicados por el autor son de fidelidad de cuantizacion (divergencia KL frente a BF16 y coincidencia top-1), no de tareas estandar. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

| Cuantizacion | Tamano | KL, replies A | KL, replies B | KL, WikiText-2 | KL, held-out | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs IQ3_S (GGUF) | 331,1 GB | 0,0298 | 0,0274 | 0,0575 | 0,0508 | 95,4 % |
| Xylolabs EXL3 3,0 bpw | 288,4 GB | 0,0327 | 0,0313 | 0,0654 | 0,0560 | 95,6 % |
| Xylolabs IQ2_S (GGUF) | 232,9 GB | 0,1049 | 0,0893 | 0,2284 | 0,1398 | 91,8 % |
| Xylolabs EXL3 2,25 bpw | 212,7 GB | 0,0846 | 0,0666 | 0,1943 | 0,1295 | 92,5 % |

Las medidas se hicieron en GPUs NVIDIA H200; segun el autor, la divergencia KL es un 38-59 % menor que la del archivo de 3,05 bpw de 0xSero (294,8 GB) en los cuatro textos de prueba.

## Requisitos de hardware

- VRAM estimada: el autor indica 306 GB en GPUs para esta cuantizacion y un contexto de 32768 tokens (`--max-seq-len 32768 --cache-size 32768`).
- GPU recomendadas: NVIDIA H200 en los benchmarks y pruebas de rendimiento; la guia exige GPUs NVIDIA en general, sin lista de modelos concretos.
- Cabe en consumer GPU: no, dado el tamano de 288,4 GB del archivo y los 306 GB de VRAM medidos; requiere GPUs de centro de datos (H200, o equivalente con VRAM suficiente).
- Rendimiento: 18 tokens por segundo sobre tres H200 con contexto de 32768 tokens.
- Opciones de despliegue: ExLlamaV3 (rama `glm-5.4` de Xylolabs, commit `497da54f...`) con TabbyAPI (commit `e0a192d8`); el modelo base GLM-5.4 tambien lista SGLang, vLLM, TokenSpeed y Transformers.
- Advertencia de compatibilidad: la version publicada de ExLlamaV3 todavia no carga GLM-5.4, hay que usar la rama del autor.

## Comparativa con modelos similares

| Modelo / archivo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Xylolabs GLM-5.4 EXL3 3,0 bpw (este) | 288,4 GB | 32768 en la guia de arranque | GLM-5.4 (other) | exllamav3 / TabbyAPI |
| 0xSero GLM-5.4 3,05 bpw | 294,8 GB | no disponible | GLM-5.4 (other) | incluye vision y MTP; hecho desde FP8 |
| Xylolabs GLM-5.4 IQ3_S (GGUF) | 331,1 GB | no disponible | GLM-5.4 (other) | GGUF |
| Xylolabs GLM-5.4 EXL3 2,25 bpw | 212,7 GB | no disponible | GLM-5.4 (other) | exllamav3 |
| cfkydev GLM-5.4 | no disponible | no disponible | GLM-5.4 (other) | incluye vision |

## Limitaciones y advertencias

- Riesgo de alucinacion: como cualquier LLM, y especialmente con razonamiento libre ("etiquetas think"), puede fabricar hechos; el modo `reasoning_effort: low` reduce el coste de pensamiento, pero no elimina el riesgo.
- La cuantizacion introduce deriva respecto a BF16 (KL de hasta 0,0654 en WikiText-2 y 95,6 % de coincidencia top-1), lo que afecta a tareas que dependan de la distribucion exacta.
- Limitacion de idioma: solo ingles y chino; no se declara soporte de castellano.
- Licencia: "other" (GLM-5.4 License), con un NOTICE adicional; hay que revisar restricciones de uso comercial antes de desplegar.
- No incluye vision ni MTP, por lo que se pierde la capacidad multimodal y la aceleracion por multi-token prediction si se compara con otros archivos del mismo modelo.
- Requiere un stack no oficial (rama personal de ExLlamaV3 y un commit concreto de TabbyAPI); la version publicada de ExLlamaV3 no carga GLM-5.4.
- Funcionamiento de alto coste: 306 GB de VRAM y tres H200 para 18 tokens por segundo, lejos de un despliegue en una GPU convencional.
- Pesos cambiados el 2026-12-26: si se descargo una copia anterior, hay que volver a bajar el modelo para obtener la mejora de KL.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-3.0bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Informe tecnico GLM-5: https://arxiv.org/abs/2602.15763
- Blog GLM-5.4: https://z.ai/blog/glm-5.4
- Documentacion de la API de Z.ai: https://docs.z.ai/guides/llm/GLM-5.4
- ExLlamaV3 (rama glm-5.4): https://github.com/XylolabsInc/exllamav3/tree/glm-5.4
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- GGUF de Xylolabs: https://huggingface.co/Xylolabs/GLM-5.4-GGUF
- EXL3 2,25 bpw: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-2.25bpw
- SGLang: https://github.com/sgl-project/sglang
- vLLM: https://github.com/vllm-project/vllm
- TokenSpeed: https://github.com/lightseekorg/tokenspeed
- Transformers: https://github.com/huggingface/transformers
