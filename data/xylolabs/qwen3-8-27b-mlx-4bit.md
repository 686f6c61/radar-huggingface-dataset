# Xylolabs/Qwen3.8-27B-MLX-4bit

## Resumen

Xylolabs/Qwen3.8-27B-MLX-4bit es una cuantizacion 4-bit en formato MLX del modelo Qwen/Qwen3.8-27B, desarrollada por Xylolabs. El repositorio ofrece pesos solo de texto para `mlx-lm` y `oMLX`, con un tamano de 15,633 GB en disco, y se distribuye como alternativa cuantizada en 4 bits de la version de referencia BF16 del modelo base. El repo incluye ademas un drafter MTP (multi-token prediction) de 8 bits en `model-mtp.safetensors` (500 MB, 29 tensores `language_model.mtp.*`), que habilita decodificacion especulativa en `oMLX >= 0.8.6rc1`.

El modelo esta pensado para ejecucion en Apple Silicon mediante MLX, no para entornos CUDA. La ficha del autor incluye evaluaciones cuantitativas de fidelidad frente a BF16 (KL divergence y top-1 agreement) en WikiText-2, chat y un conjunto held-out. La licencia es Apache 2.0 y el modelo tiene 1.339 descargas registradas en los datos de Hugging Face.

La relevancia de esta ficha radica en que permite evaluar el coste y la perdida de calidad de una cuantizacion 4-bit frente a alternativas de 6-bit, 8-bit y GGUF Q4_K_M del mismo modelo base, y decidir si el ahorro de memoria (15,633 GB frente a 22,357 GB en 6-bit y 29,080 GB en 8-bit) justifica la caida de acuerdo top-1 con BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (identificador de arquitectura `qwen3_5` en los tags; base Qwen/Qwen3.8-27B) |
| Parametros totales | 27B (segun denominacion del modelo base); recuento sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX 4-bit), con drafter MTP 8-bit opcional |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen/Qwen3.8-27B en la documentacion proporcionada. Los tags de Hugging Face indican la arquitectura `qwen3_5` y la relacion `base_model:quantized:Qwen/Qwen3.8-27B`. El repositorio es una conversion a MLX y posterior cuantizacion 4-bit de los pesos BF16 originales; el autor declara explicitamente que solo realizo la conversion y la cuantizacion (ver `NOTICE`).

El modelo cuantizado incorpora un componente de decodificacion especulativa basado en MTP: un drafter de 8 bits (`model-mtp.safetensors`, 500 MB, 29 tensores `language_model.mtp.*`, procedente del commit `37561816e6`) que se activa con `mtp_enabled = true` en `oMLX >= 0.8.6rc1`. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento activado por defecto: el modelo "piensa" por defecto y puede desactivarse pasando `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`. La model card menciona las etiquetas think.
- Decodificacion especulativa con drafter MTP (8-bit) en `oMLX >= 0.8.6rc1`, que acelera la generacion.
- Ejecucion nativa en Apple Silicon mediante MLX (`mlx-lm` 0.32.2 o superior, `oMLX`).
- Modo chat interactivo mediante `mlx_lm.chat`.
- Capacidad multilingue: no disponible (idiomas no documentados).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el autor indica explicitamente que son pesos solo de texto.
- Capacidades de agente: la model card incluye una seccion "Quickstart with agents" con un prompt reutilizable para asistentes de programacion, pero no se documentan modos de agente nativos.

## Casos de uso

- Generacion de texto en local en Apple Silicon: ejecucion de inferencia con `mlx_lm.generate` o `mlx_lm.chat` en equipos Mac con memoria unificada abundante, evitando depender de CUDA o de APIs en la nube. El tamano de 15,633 GB encaja en equipos con 24-32 GB de memoria unificada.
- Asistentes conversacionales en el portatil: el modo chat con plantilla de conversacion de `mlx-lm` permite mantener dialogos multi-turno en local; el modo thinking se puede desactivar para respuestas directas en aplicaciones de baja latencia.
- Evaluacion de pipelines con razonamiento explicito: el prompted chain-of-thought activado por defecto (etiquetas think) resulta util para comparar el rendimiento con y sin razonamiento en tareas de analisis.
- Aceleracion con decodificacion especulativa: en `oMLX >= 0.8.6rc1`, activar `mtp_enabled = true` permite usar el drafter MTP de 8 bits para reducir la latencia en generacion larga, manteniendo la cuantizacion 4-bit del modelo principal.
- Prototipado de aplicaciones MLX: el repositorio sirve como referencia para integrar modelos cuantizados en aplicaciones macOS/iOS o en herramientas que usen la libreria MLX.
- Comparativa de fidelidad de cuantizaciones: los datos publicados (KL y top-1 agreement frente a BF16 en WikiText-2, chat y held-out) permiten decidir entre 3-bit, 4-bit, 6-bit y 8-bit segun las restricciones de memoria del despliegue.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a los pesos BF16 del modelo base (media de WikiText-2, chat y held-out). No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 15,633 GB | 0,024419 | 92,245 % | 0,033833 | 93,768 % | 0,044713 | 92,137 % |
| Xylolabs MLX 6-bit | 22,356806 GB | 0,001938 | 97,304 % | 0,005256 | 97,806 % | 0,003460 | 97,755 % |
| Xylolabs MLX 8-bit | 29,080142 GB | 0,000384 | 99,186 % | 0,001776 | 99,294 % | 0,000244 | 99,078 % |
| Xylolabs Q4_K_M (GGUF ref) | 16,564259 GB | 0,007451 | 96,123 % | 0,011824 | 97,096 % | 0,018714 | 95,804 % |
| Xylolabs MLX 3-bit | 13,901351 GB | 0,071032 | 88,755 % | 0,134871 | 88,892 % | 0,124342 | 88,147 % |

Observaciones: el 4-bit MLX ocupa menos que el GGUF Q4_K_M (15,633 GB frente a 16,564 GB) pero presenta mayor divergencia KL y menor acuerdo top-1 que el GGUF en las tres fuentes evaluadas. Frente al 8-bit, la perdida de acuerdo top-1 es de unos 7 puntos porcentuales.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: no disponible como dato oficial; el tamano del repo es de 15,7 GB (pesos 4-bit de 15,633 GB mas drafter MTP de 500 MB), por lo que la memoria necesaria supera ese umbral al cargar el modelo y el contexto. La cuantizacion 3-bit (13,901 GB) se etiqueta como "for memory-limited use".
- GPU recomendadas: el autor no documenta GPU concretas; el formato MLX esta orientado a Apple Silicon (MXFP/MLX). No se indica compatibilidad CUDA.
- Cabe en consumer GPU: no disponible; el modelo esta disenado para memoria unificada de Apple Silicon, no para GPU con VRAM dedicada.
- Opciones de despliegue: `mlx-lm` 0.32.2 o superior (`mlx_lm.generate`, `mlx_lm.chat`) y `oMLX >= 0.8.6rc1` con `mtp_enabled = true`. En el ecosistema MLX tambien se menciona el "Model Zoo run guide". No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (la referencia GGUF del mismo autor es otro repositorio, `Xylolabs/Qwen3.8-27B-GGUF`).
- Latencia y throughput: no disponibles como numeros publicados; la model card solo indica que el drafter MTP habilita decodificacion especulativa para acelerar la generacion.
- Paso de descarga documentado: `hf download Xylolabs/Qwen3.8-27B-MLX-4bit --local-dir ./models/Qwen3.8-27B-MLX-4bit`.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Formato | Licencia | Fidelidad frente a BF16 (top-1, media de WikiText-2, chat y held-out) |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-MLX-4bit (este) | 27B | 15,633 GB | MLX 4-bit | Apache 2.0 | 92,1-93,8 % (segun conjunto) |
| Xylolabs/Qwen3.8-27B-MLX-6bit | 27B | 22,356806 GB | MLX 6-bit | Apache 2.0 | 97,3-97,8 % |
| Xylolabs/Qwen3.8-27B-MLX-8bit | 27B | 29,080142 GB | MLX 8-bit | Apache 2.0 | 99,1-99,3 % |
| Xylolabs Qwen3.8-27B-GGUF (Q4_K_M) | 27B | 16,564259 GB | GGUF | Apache 2.0 | 95,8-97,1 % |
| Xylolabs/Qwen3.8-27B-MLX-3bit | 27B | 13,901351 GB | MLX 3-bit | Apache 2.0 | 88,1-88,9 % |

Nota: no se dispone de comparativas frente a modelos de otros proveedores en la informacion proporcionada. Las diferencias de rendimiento se evalúan unicamente como fidelidad frente a los pesos BF16 del base Qwen/Qwen3.8-27B, no como rendimiento absoluto en tareas.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una divergencia notable frente a BF16: acuerdo top-1 de entre el 92,1 % y el 93,8 %, con KL de 0,024-0,045. En aplicaciones sensibles a la precision (razonamiento matematico, codigo) conviene validar antes de desplegar.
- El acuerdo top-1 es menor que el del GGUF Q4_K_M del mismo autor (95,8-97,1 %) a pesar de ser un archivo algo mas pequeno; si el entorno lo permite, el 6-bit o el GGUF ofrecen una fidelidad superior a cambio de 1-7 GB adicionales.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el autor unicamente mide fidelidad frente a BF16, no frecuencia de alucinaciones.
- Los pesos son solo de texto; no hay soporte de vision ni audio documentado.
- Idiomas soportados no documentados; la cobertura multilingue no se puede garantizar a partir de esta ficha.
- Dependencia del ecosistema MLX: requiere `mlx-lm` 0.32.2 o superior (o `oMLX`); no es directamente utilizable en frameworks CUDA como vLLM o TGI.
- La decodificacion especulativa solo esta disponible en `oMLX >= 0.8.6rc1` y con `mtp_enabled = true`; en `mlx-lm` no se documenta su uso.
- El modelo "piensa" por defecto, lo que incrementa los tokens generados y la latencia; hay que configurar `enable_thinking: false` si se desean respuestas directas.
- El recuento de parametros (27B) proviene del nombre del modelo y los tags lo identifican como sin verificar; no debe usarse para inferir el tamano real de los pesos ni la VRAM.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite a `NOTICE` para las condiciones derivadas de la conversion y cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variantes cuantizadas del mismo autor:
  - https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
  - https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
  - https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
  - https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.8-27b-mlx-4bit/
- Libreria `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa completa de fidelidad: `BENCHMARKS.md` en el repositorio del modelo.
