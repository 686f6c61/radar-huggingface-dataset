# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit es un checkpoint cuantizado a 4 bits en formato MLX de un modelo especializado en autocompletado de codigo Go mediante fill-in-the-middle (FIM). Lo desarrolla OpenInline, un proyecto centrado en completado inline local para editores como VS Code, y deriva de Qwen2.5-Coder-1.5B, un transformer decoder-only de la familia Qwen2.5 de Alibaba, afinado con LoRA sobre el modelo base BF16 (OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16) y posteriormente cuantizado a 4 bits para Apple silicon.

El modelo resuelve un problema concreto: predecir una insercion corta de codigo Go a partir del texto que rodea el cursor, usando las etiquetas especiales de FIM (prefijo, sufijo y medio). Al estar ya fusionado el adaptador LoRA y cuantizado a 4 bits, reduce el uso de memoria en equipos Apple y permite completado inline local sin servicios en la nube ni suscripciones. Su relevancia actual radica en que ofrece una alternativa ligera y de licencia Apache 2.0 para asistentes de codigo en el editor, con un tamano de pesos de 868,6 MB.

La ficha se basa en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5-Coder), con adaptador LoRA fusionado y cuantizacion 4-bit MLX |
| Parametros totales | No disponible (el recuento de parametros de la model card no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX); el proyecto publica tambien BF16, MLX-8bit y GGUF |
| Idiomas soportados | No disponible (el modelo esta especializado en codigo Go) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), un unico archivo `model.safetensors` de 868,6 MB |
| Libreria | mlx / mlx-lm |
| Version | v0.4.0 |
| Tamano del repo | 3,5 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B, un transformer decoder-only de la familia Qwen2.5. Sobre esa base se aplico un ajuste LoRA orientado a fill-in-the-middle para Go, que en este checkpoint aparece ya fusionado en los pesos. La cuantizacion a 4 bits en formato MLX reduce el peso a 868,6 MB para ejecucion en Apple silicon.

Los datasets citados en los metadatos son OpenInline/OpenInline-FIM y sumpterc/go-fix-sft. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica principal es el uso del formato FIM con etiquetas especiales (prefijo, sufijo y medio) para predecir inserciones cortas en el punto del cursor, junto con la publicacion de variantes en varios niveles de cuantizacion (BF16, MLX-8bit, MLX-4bit, GGUF) y un adaptador LoRA separado.

## Capacidades

- Generacion de codigo Go en modalidad fill-in-the-middle: predice una insercion corta a partir del prefijo y el sufijo que rodean el cursor.
- Autocompletado inline en editores: disenado para integrarse en VS Code mediante la extension OpenInline y un servidor local compatible con `/v1`.
- Generacion de texto conversacional segun el pipeline declarado (text-generation, conversational).
- Decodificacion greedy reproducible: la model card documenta evaluaciones con decodificacion greedy y limite de 128 tokens.
- Ejecucion local en Apple silicon mediante `mlx-lm`, sin dependencia de servicios en la nube.
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado de codigo Go en VS Code: el modelo recibe el prefijo y el sufijo del archivo en el punto del cursor y devuelve una insercion corta; con 868,6 MB de pesos cabe en memoria en equipos Apple y mantiene las peticiones en local.
- Asistente de edicion en entornos sin nube: al ejecutarse con `mlx-lm` y un servidor local, permite completado inline en maquinas Apple silicon sin enviar codigo a servicios externos ni requerir suscripcion.
- Relleno de expresiones y literales sencillos: en tareas de identificadores y hechos soportados, la model card reporta 68/96 aciertos en identificadores y 14/144 en hechos soportados para esta build 4-bit, lo que lo hace util para sugerencias de nombres y expresiones cortas con verificacion humana.
- Prototipado de extensiones de editor: el ejemplo autonomo de la model card (carga con `mlx_lm.load` y `stream_generate`) sirve como base para integrar el modelo en flujos de completado propios.
- Evaluacion comparativa de cuantizaciones: al existir variantes BF16, MLX-8bit, MLX-4bit y GGUF del mismo modelo, permite medir el impacto de la cuantizacion en calidad y memoria en un caso real de FIM.
- Generacion de codigo Go en pipelines de revision: puede usarse para proponer inserciones en funciones incompletas y validarlas despues con el compilador de Go, dado que la model card advierte de errores de parseo en una parte de las sugerencias.

## Benchmarks y rendimiento

La model card publica comprobaciones propias (600 prompts por build, decodificacion greedy, limite de 128 tokens) para esta build 4-bit frente a v0.3.0:

| Comprobacion | v0.3.0 | v0.4.0 | Cambio |
|---|---:|---:|---:|
| Inserciones exactas | 199 / 507 | 206 / 507 | +7 |
| Identificadores | 65 / 96 | 68 / 96 | +3 |
| Hechos soportados | 13 / 144 | 14 / 144 | +1 |
| Errores de parseo (menor es mejor) | 6 / 244 | 7 / 245 | — |

Datos adicionales de la model card:

- En tareas de hechos soportados, la build 4-bit acerto 14 de 144 frente a 26 de la build 8-bit.
- El modelo base MLX-4bit sin adaptar acerto 167 de 507 huecos soportados y produjo 45 errores de parseo en 245 comprobaciones.
- La comparativa de desarrollo (1.5B MLX 8-bit, 2.096 casos Go) usa la metrica OQS (OpenInline Quality Score v0.1, de 0 a 100) y OQS-250 (decision correcta en menos de 250 ms): Qwen2.5-Coder Base obtiene 42,9 / 42,7 y Go v0.3.0 obtiene 45,3 / 45,3. El resto de la tabla queda truncado en la informacion disponible.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 868,6 MB de pesos en 4-bit MLX; el consumo total en inferencia depende del runtime y de la longitud de contexto, dato no disponible.
- Plataforma objetivo: Apple silicon (MLX); la model card indica explicitamente que esta pensado para reducir memoria en Apple silicon.
- GPU recomendadas: no disponible para CUDA; en Apple silicon se ejecuta con `mlx-lm`.
- Cabe en GPU consumer: si, en equipos Apple silicon con memoria unificada; no se documentan requisitos para GPU NVIDIA.
- Opciones de despliegue: `mlx-lm` (libreria declarada) y servidor local con endpoint `/v1` compatible con la extension OpenInline; existe variante GGUF para otros runtimes, aunque esta ficha cubre la build MLX-4bit.
- Latencia y throughput: la model card define OQS-250 como decision correcta en menos de 250 ms; no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 1.5B MLX-4bit (este) | No disponible | No disponible | FIM para Go, 4-bit MLX | Apache 2.0 | Hugging Face, v0.4.0 |
| OpenInline Go FIM 1.5B MLX-8bit | No disponible | No disponible | FIM para Go, 8-bit MLX | Apache 2.0 | Hugging Face, v0.4.0 |
| OpenInline Go FIM 1.5B BF16 | No disponible | No disponible | FIM para Go, BF16 | Apache 2.0 | Hugging Face, v0.4.0 |
| OpenInline Go FIM 7B | No disponible | No disponible | FIM para Go, linea 7B | Apache 2.0 | Hugging Face, v0.3.0 |
| Qwen2.5-Coder Base | No disponible | No disponible | Base general de codigo | Apache 2.0 | Hugging Face |

En la comparativa de desarrollo de la model card, Qwen2.5-Coder Base obtiene OQS 42,9 frente a 45,3 de Go v0.3.0 (8-bit); no se dispone de OQS de la build 4-bit. El modelo base MLX-4bit sin adaptar acerto 167/507 huecos frente a 206/507 de esta build.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte de que la build 8-bit ofrecio texto en los 432 casos en que faltaba informacion requerida; el modelo puede repetir una expresion o insertar codigo en una sentencia ya correcta.
- Precision reducida a 4 bits: la model card recomienda revisar con cuidado nombres cortos, condiciones y literales; en hechos soportados la build 4-bit acerto 14/144 frente a 26/144 de la 8-bit.
- Errores de parseo: la build 4-bit registro 7 errores de parseo en 245 comprobaciones (frente a 6/244 en v0.3.0); un parseo correcto no garantiza correccion semantica.
- Alcance limitado: el modelo esta especializado en inserciones cortas de Go en modo FIM; no se documentan capacidades generales de chat, tool calling, agentes ni multilingues.
- Contexto e idiomas: no disponibles en la informacion proporcionada; no se debe asumir una ventana de contexto concreta.
- Licencia: Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales ni condiciones de atribucion especificas.
- Produccion: la model card recomienda verificar nombres y condiciones contra el codigo circundante antes de aceptar sugerencias; para tareas sensibles a hechos, sugiere preferir MLX 8-bit si la memoria lo permite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit/blob/main/SHA256SUMS
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16/tree/v0.4.0
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA/tree/v0.4.0
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit/tree/v0.4.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF/tree/v0.4.0
- Coleccion 7B: https://huggingface.co/collections/OpenInline/openinline-go-fim-7b-6b1dde33d5c4f52b0228a924
- Documentacion: https://docs.openinline.dev/
- Proveedor oMLX: https://docs.openinline.dev/providers/omlx/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Metrica OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
