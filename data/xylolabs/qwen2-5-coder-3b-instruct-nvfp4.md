# Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4

## Resumen

Qwen2.5-Coder-3B-Instruct-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen2.5-Coder-3B-Instruct de Alibaba Qwen, publicada por Xylolabs. Se trata de una cuantizacion de solo pesos (W4A16) realizada con NVIDIA ModelOpt que reduce el checkpoint a 2,18 GB en un unico shard de safetensors, manteniendo las capas de normalizacion y los embeddings atados en BF16.

El modelo base es un transformer de 3.000 millones de parametros orientado a generacion de codigo y conversacion, con una ventana de contexto que la configuracion de despliegue de la model card fija en 32.768 tokens. La relevancia de esta variante es que permite ejecutar un coder de 3B en 4 bits NVFP4 con perdidas de calidad medidas y acotadas: KL media de 0,01989 frente a BF16 y un 92,86 % de coincidencia top-1 sobre ventanas de 512 tokens.

Es una ficha util para quienes despliegan modelos de codigo en GPUs Blackwell con soporte NVFP4 (por ejemplo, NVIDIA DGX Spark) mediante vLLM, buscando reducir huella de memoria antes que maximizar la precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (decoder-only), cuantizado NVFP4 W4A16 |
| Parametros totales | 3B en el modelo base (recuento sin verificar en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el comando de lanzamiento de la model card) |
| Tipos de cuantizacion | NVFP4 de solo pesos (ModelOpt `W4A16_NVFP4`), 8-bit segun tags |
| Idiomas soportados | No disponible |
| Licencia | other (ver LICENSE y NOTICE del repo) |
| Formato de pesos | safetensors (1 shard, 2,18 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-Coder-3B-Instruct original: un transformer decoder-only de Qwen2 con atencion causal estandar y embeddings atados (`embed_tokens`/`lm_head`). Sobre esa base, Xylolabs aplica una cuantizacion NVFP4 de solo pesos mediante NVIDIA ModelOpt, dejando las activaciones en 16 bits (`W4A16`) y conservando las layer norms y los embeddings en BF16. El checkpoint procede de la revision `488639f1ff808d1d3d0ba301aef8c11461451ec5` del modelo upstream.

Los datos de entrenamiento, el numero de tokens y si el modelo upstream recibio RLHF o DPO no se detallan en la informacion disponible; la model card remite a la ficha del modelo base de Qwen. Como innovacion tecnica destacable, el autor reporta que las capas que vLLM fusiona comparten una unica escala, lo que evita degradaciones al servirse con ese motor; el 23 de diciembre de 2026 se reemplazo `model.safetensors` por esta razon y se recomienda volver a descargar el archivo si se tenia una copia anterior.

## Capacidades

- Generacion de texto y codigo conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento asistido por instrucciones (variante `-Instruct`).
- Generacion de codigo en multiples lenguajes (capacidad heredada del modelo base; la model card no enumera lenguajes concretos).
- Sin datos en la ficha sobre soporte de tool calling o function calling.
- Sin datos en la ficha sobre capacidades de agentes o razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se indica modo thinking, vision ni audio.
- Compatible con text-generation-inference y endpoints compatibles segun tags.

## Casos de uso

- Autocompletado y generacion de codigo en IDE: un coder de 3B cuantizado a 2,18 GB cabe en GPUs de gama consumer y ofrece respuestas de baja latencia para sugerencias inline sin salir del equipo del desarrollador.
- Asistente de codigo conversacional de contexto medio: el despliegue en vLLM con `--max-model-len 32768` permite conversaciones multi-turno con ficheros largos o varios modulos a la vez.
- Integracion en pipelines de CI/CD para revision y generacion de tests: el formato safetensors y la compatibilidad con vLLM y TGI facilitan exponerlo como endpoint interno sin cargar un modelo de mayor tamano.
- Despliegue en estacion de trabajo con GPU Blackwell o DGX Spark: la cuantizacion NVFP4 esta pensada para el hardware NVFP4 de NVIDIA y reduce la huella frente a BF16 (2,18 GB frente al checkpoint completo).
- Prototipado de agentes de codigo y evaluacion de prompts: al ser una variante cuantizada de un modelo conocido, permite iterar rapidamente con la misma API (`transformers`/vLLM) antes de dar el paso a modelos mayores.
- Servidores de documentacion tecnica y traduccion de codigo a explicaciones: el modelo base esta orientado a codigo y su ventana de 32k admite introducir documentacion extensa como contexto para generar explicaciones o resumenes.
- Nodos perifericos o entornos con VRAM limitada: la cuantizacion de 4 bits reduce el requisito de memoria de forma sustancial, permitiendo ejecutar el modelo en tarjetas con 8-12 GB de VRAM cuando la implementacion soporta NVFP4.

## Benchmarks y rendimiento

Datos de la model card (comparacion con BF16 sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens):

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 |
|---|---:|---:|
| Tamano | 2,18 GB | No disponible |
| WikiText-2 KL | 0,02020 | - |
| Chat KL | 0,01972 | - |
| Held-out KL | 0,01975 | - |
| Mean KL | 0,01989 | - |
| Top-1 agreement | 92,86 % | - |
| Perplejidad WikiText-2 (vLLM, DGX Spark) | 16,3 | 15,9 |
| Perplejidad held-out (vLLM, DGX Spark) | 16,7 | 16,5 |
| Aciertos (answers) | 6/7 | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion; la model card solo reporta metricas de discrepancia respecto a BF16 y remite a `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio.

## Requisitos de hardware

- VRAM estimada: 2,18 GB de pesos en NVFP4 (W4A16) mas cache KV y overhead de vLLM; con `--gpu-memory-utilization 0.8` el consumo real depende del contexto configurado y del motor.
- GPU probada: NVIDIA DGX Spark (arquitectura Blackwell, con memoria compartida GPU/CPU); la model card advierte que en esa plataforma la opcion `--gpu-memory-utilization 0.8` deja memoria libre para la CPU y que en GPU con memoria dedicada se puede omitir.
- Cabe en GPUs consumer con soporte NVFP4; no se documentan modelos concretos de consumer GPU probados.
- Despliegue recomendado: vLLM (`--quantization modelopt_fp4 --max-model-len 32768`), probado en `vllm 0.35.0rc1.dev499`; tambien etiquetado como compatible con TGI y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento vs BF16 | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen2.5-Coder-3B-Instruct-NVFP4 (Xylolabs) | 2,18 GB (4 bits) | 32.768 | KL media 0,01989, top-1 92,86 % | other (LICENSE/NOTICE) | vLLM, TGI, transformers |
| Qwen/Qwen2.5-Coder-3B-Instruct (BF16) | No disponible en la info | No disponible en la info | Referencia | Licencia de Qwen (no detallada aqui) | transformers, vLLM, TGI |
| Otras cuantizaciones del mismo modelo | Comparadas en `accuracy-by-size.csv` | 32.768 | Valores no detallados | other | vLLM, TGI, transformers |

La model card indica que existen otras cuantizaciones comparadas en `BENCHMARKS.md` y `accuracy-by-size.csv`, pero los numeros concretos no se han incluido en la informacion disponible. No se aportan modelos comparables externos distintos del propio modelo base.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: la perplejidad en vLLM pasa de 15,9 (BF16) a 16,3 (NVFP4) en WikiText-2 y de 16,5 a 16,7 en held-out; la coincidencia top-1 frente a BF16 es del 92,86 %, lo que implica que aproximadamente un 7 % de tokens se desvian de la prediccion de referencia.
- NVFP4 exige hardware compatible con NVFP4 (Blackwell); no es utilizable en GPUs Ampere/Hopper sin fallback, por lo que no es una opcion universal frente a GGUF o AWQ.
- Licencia `other`: es necesario revisar LICENSE y NOTICE antes de cualquier uso comercial; la informacion publicada no detalla los terminos.
- Idiomas soportados no declarados en la ficha; no se puede asumir un perfil multilingue concreto.
- Riesgo de alucinacion inherente a un modelo de 3B, mayor en tareas de razonamiento complejo o codigo con dependencias no presentes en el contexto.
- Los datos de entrenamiento, sesgos y numero de tokens no estan documentados en esta ficha; deben consultarse en la ficha del modelo base.
- El archivo `model.safetensors` fue reemplazado el 23 de diciembre de 2026; las copias anteriores pueden presentar diferencias de escala al servirse en vLLM.
- El recuento de parametros del repositorio no ha sido verificado, por lo que no se debe inferir tamano de pesos ni VRAM a partir de el (aunque la model card si reporta el checkpoint de 2,184 GB).

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4)
- [Modelo base Qwen2.5-Coder-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct)
- [Guia de despliegue del Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/qwen2.5-coder-3b-instruct-nvfp4/)
- [Repositorio vLLM](https://github.com/vllm-project/vllm)
- [BENCHMARKS.md del repo del modelo](https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/blob/main/BENCHMARKS.md)
- [accuracy-by-size.csv](https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv)
- [LICENSE del modelo](https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/blob/main/LICENSE)
- [NOTICE del modelo](https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/blob/main/NOTICE)
