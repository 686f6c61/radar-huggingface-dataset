# Xylolabs/Qwen3.5-2B-MLX-4bit

## Resumen

Xylolabs/Qwen3.5-2B-MLX-4bit es una cuantizacion a 4 bits de los pesos de Qwen/Qwen3.5-2B, distribuida en el formato MLX safetensors y pensada para su ejecucion en Apple Silicon mediante las librerias `mlx-lm` (version 0.32.2 o superior) y `oMLX` (0.8.6rc1 en adelante). El modelo original pertenece a la familia Qwen3.5 de 2.000 millones de parametros y esta orientado a generacion de texto conversacional; esta variante conserva esa tarea, reduciendo el peso del repositorio a 1,2 GB (1,15 GB en el fichero de pesos) frente a los 2,07 GB de la cuantizacion de 8 bits del mismo autor.

La relevancia de esta version radica en que permite ejecutar un modelo de 2B en portatiles y equipos de escritorio con GPU integrada de Apple sin salir del bucle local: se distribuye bajo licencia Apache 2.0, incluye un drafter MTP (multi-token prediction) de 8 bits de 73 MB para decodificacion especulativa y publica datos de degradacion frente a la referencia BF16 (KL de WikiText-2 de 0,044418, top-1 de 87,91 %; KL de chat de 0,044917, top-1 de 88,22 %). En el momento de la consulta acumula 566 descargas y ningun "like".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B, transformer; detalles no publicados en la model card) |
| Parametros totales | 2B (2.000 millones, segun el identificador del modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (weights MLX) y drafter MTP de 8 bits (73 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`safetensors`, libreria `mlx`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base (tipo de atencion, composicion de capas, atencion lineal o hibrida, ni mecanismo de razonamiento). Lo unico explicitado es que se trata de los pesos en formato MLX de Qwen/Qwen3.5-2B, cuantizados a 4 bits por Xylolabs, y que se distribuyen junto a un drafter MTP de 8 bits en `model-mtp.safetensors` (73 MB, 29 tensores `language_model.mtp.*` procedentes del commit `15852e8c16`), anadido el 2026-12-20. No se informa del numero de tokens de entrenamiento, de la composicion del dataset ni de procesos de RLHF o DPO.

La innovacion destacable es la decodificacion especulativa mediante el drafter MTP: activandola en `oMLX >= 0.8.6rc1` con el ajuste `mtp_enabled = true`, el modelo puede generar varios tokens por paso de verificacion. El autor publica ademas un analisis de fidelidad frente a la referencia BF16 con divergencia KL y acuerdo top-1 sobre WikiText-2, chat y un conjunto reservado, lo que permite cuantificar el coste de compresion de cada nivel (3, 4, 6 y 8 bits).

## Capacidades

- Generacion de texto en modo conversacional (pipeline `text-generation`).
- Cuantizacion a 4 bits con pesos MLX safetensors, cargable directamente con `mlx-lm`.
- Decodificacion especulativa mediante el drafter MTP de 8 bits incluido en el repositorio.
- Compatibilidad con `mlx-lm` 0.32.2 (comando `mlx_lm.generate`) y con `oMLX` como servidor local.
- Uso como modelo base para tareas de chat multi-turno (la model card no documenta capacidades de codigo, matematicas, vision ni tool calling).
- No se documentan capacidades de agentes, function calling, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo se sirve con `omlx serve --model-dir ./models` y atiende peticiones de chat en el propio equipo, con un peso de 1,15 GB que cabe en memoria unificada de una maquina de 8 GB.
- Prototipado rapido de chatbots: cargando el modelo con `mlx_lm.generate` se sesgan iteraciones sobre prompts y plantillas sin depender de servicios externos ni de cuotas de API.
- Aplicaciones de escritorio para macOS: integracion como backend de texto en apps nativas mediante MLX, aprovechando la GPU integrada y la licencia Apache 2.0 para distribucion comercial.
- Evaluacion de la degradacion por cuantizacion: la tabla de KL y top-1 del propio repositorio permite comparar 3, 4, 6 y 8 bits frente a BF16 y decidir el compromiso memoria-fidelidad antes de desplegar.
- Generacion de texto en entornos sin conexion: aplicaciones de escritorio o portatiles en los que se procesa informacion sensible localmente con un modelo de 2B, sin enviar datos a la nube.
- Investigacion sobre decodificacion especulativa: el drafter MTP de 73 MB hace del repositorio un banco de pruebas barato para medir el impacto de la decodificacion especulativa en latencia sobre hardware Apple.
- Servidor local para equipos de desarrollo: el despliegue con `oMLX` permite exponer una API compatible con clientes HTTP en una red interna, con arranque instantaneo y huella de memoria reducida.

## Benchmarks y rendimiento

El author publica una tabla de fidelidad frente a la referencia BF16 para las cuantizaciones de 3, 4, 6 y 8 bits. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (este modelo) | 1,15 GB | 0,044418 | 87,91 % | 0,044917 | 88,22 % | 0,056776 | 86,12 % |
| Xylolabs MLX 6-bit | 1,602 GB | 0,003406 | 95,65 % | 0,003778 | 96,65 % | 0,004244 | 95,57 % |
| Xylolabs MLX 8-bit | 2,072551 GB | 0,000400 | 98,765 % | 0,000457 | 98,882 % | 0,000563 | 98,216 % |
| Xylolabs MLX 3-bit | 0,897 GB | 0,202989 | 75,69 % | 0,234034 | 75,14 % | 0,286883 | 69,39 % |

## Requisitos de hardware

- VRAM/memoria estimada: el fichero de pesos de 4 bits ocupa 1,15 GB; el repositorio completo pesa 1,2 GB. A eso hay que sumar la memoria del KV cache, que depende de la longitud de contexto (no documentada). El drafter MTP anade 73 MB.
- Hardware objetivo: GPU integrada de Apple Silicon con memoria unificada. No se publican requisitos minimos especificos en la model card.
- Encaje en GPU de consumo: orientado a Mac con Apple Silicon (MLX no se ejecuta en GPU NVIDIA/AMD). No hay indicacion de compatibilidad con tarjetas tipo RTX 4090, A100 o H100.
- Opciones de despliegue: `mlx-lm` 0.32.2+ (CLI y libreria), `oMLX >= 0.8.6rc1` (servidor local con soporte de decodificacion especulativa MTP), y el repositorio `ml-explore/mlx-lm`.
- Latencia y throughput: no disponibles. La model card no aporta cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Formato | Contexto | Fidelidad frente a BF16 | Licencia |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-4bit | 2B | 1,15 GB | MLX safetensors 4-bit | no disponible | KL WikiText-2 0,0444; top-1 87,91 % | Apache 2.0 |
| Xylolabs/Qwen3.5-2B-MLX-8bit | 2B | 2,07 GB | MLX safetensors 8-bit | no disponible | KL WikiText-2 0,0004; top-1 98,77 % | Apache 2.0 |
| Xylolabs/Qwen3.5-2B-MLX-6bit | 2B | 1,602 GB | MLX safetensors 6-bit | no disponible | KL WikiText-2 0,0034; top-1 95,65 % | Apache 2.0 |
| Xylolabs/Qwen3.5-2B-MLX-3bit | 2B | 0,897 GB | MLX safetensors 3-bit | no disponible | KL WikiText-2 0,2030; top-1 75,69 % | Apache 2.0 |
| Qwen/Qwen3.5-2B | 2B | no disponible | pesos originales | no disponible | referencia BF16 | Apache 2.0 (segun la model card) |

El autor referencia ademas "rivals" en `BENCHMARKS.md`, pero los datos de esos competidores no aparecen en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce una degradacion medible frente a BF16: acuerdo top-1 de 86,12 % en el conjunto reservado y KL de 0,056776, notablemente peor que la variante de 6 bits (95,57 % top-1) o de 8 bits (98,216 %).
- Los pesos estan en formato MLX, exclusivo de Apple Silicon: no se pueden cargar en llama.cpp, vLLM ni TGI sin conversion.
- La model card no documenta la longitud de contexto, los idiomas soportados ni la arquitectura detallada del modelo base, por lo que no se pueden garantizar requisitos de contexto largo ni multilingues.
- No hay informacion sobre sesgos, tendencia a la alucinacion ni evaluaciones de seguridad del modelo base.
- No se documentan capacidades de tool calling, razonamiento o agentes; quienes las necesiten deben consultar la model card de Qwen/Qwen3.5-2B.
- El alcance del recuento de parametros esta sin verificar y no debe usarse para inferir el tamano en disco ni la VRAM.
- La licencia Apache 2.0 del derivado se indica en el repositorio (ficheros `LICENSE` y `NOTICE`), pero conviene verificar los terminos del modelo base Qwen3.5-2B antes de un despliegue comercial.
- El repositorio tiene 0 "likes" y 566 descargas, lo que limita el contraste con un historial de uso mayoritario; el analisis cuantitativo publicado es del propio autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuantizacion de 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Cuantizacion de 6 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Cuantizacion de 3 bits: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-2b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor con utilidades de cuantizacion: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/
- Fichero de resultados completo: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit/blob/main/accuracy-by-size.csv
