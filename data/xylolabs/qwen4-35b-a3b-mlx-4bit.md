# Xylolabs/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por Xylolabs para su uso con `mlx-lm` y `oMLX` en hardware de Apple Silicon. El modelo base es un MoE de Qwen (35B de parametros totales, 3B activos segun su denominacion) construido sobre la arquitectura Qwen4, que combina atencion lineal y atencion dispersa junto con n-gram embeddings, disenada para inferencia eficiente en secuencias largas con una ventana de contexto nativa de 1.000.000 de tokens. Esta ficha describe la variante cuantizada de 4 bits (35,73 GB), que Xylolabs acompania con un drafter MTP de 8 bits para decodificacion especulativa.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de clase frontera con arquitectura MoE sobre equipos Mac con memoria unificada, algo impracticable con los pesos BF16. La model card incluye medidas de degradacion por cuantizacion (divergencia KL frente a la referencia BF16) y una tabla de recomendaciones de memoria por hardware, lo que facilita la evaluacion rapida antes de desplegarlo.

El modelo se distribuye bajo licencia Apache 2.0, con el repositorio actualizado el 28 de diciembre de 2026 y unas 2.344 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4: hibrido de atencion lineal y atencion dispersa, con n-gram embeddings; MoE (segun el nombre del modelo) |
| Parametros totales | 35B (segun la denominacion del modelo base; no disponible como dato verificado) |
| Parametros activos | 3B (segun la denominacion del modelo base; no disponible como dato verificado) |
| Longitud de contexto | 1.000.000 de tokens nativos en el modelo base; en esta cuantizacion, la tabla del autor indica 32K con 64 GB de memoria unificada, 128K con 128 GB y 256K con 256 GB |
| Tipos de cuantizacion | 4 bits (MLX); variantes hermanas del mismo autor en 8, 6 y 3 bits; drafter MTP en 8 bits |
| Idiomas soportados | No disponibles en el repositorio (la evaluacion del autor incluye un conjunto held-out con coreano, codigo y prosa) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`model-mtp.safetensors` de 913 MB para el drafter MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea la arquitectura Qwen4, descrita por el autor original como una hibrida de atencion lineal y atencion dispersa orientada a eficiencia en secuencias largas: reduce la huella de cache y acelera la inferencia, lo que habilita la ventana nativa de 1.000.000 de tokens. Ademas incorpora n-gram embeddings para mejorar la calidad sin anadir computo ni memoria de acelerador. La serie Qwen4 esta disenada para aplicaciones agenticas de horizonte largo, y la model card cita Qwen4-Max como el modelo insignia de la familia, con un diseno ultra-disperso para este tipo de tareas.

Xylolabs ha realizado la conversion de los pesos de texto a MLX y su cuantizacion a 4 bits, anadiendo un drafter MTP de 8 bits (76 tensores `mtp.*`, 913 MB) para decodificacion especulativa en `oMLX >= 0.8.6rc1`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineamiento (RLHF, DPO) en la informacion proporcionada.

La calidad de la cuantizacion se midio en `mlx-lm` frente a la referencia BF16: WikiText-2 (80 chunks), Chat (40 chunks) y un conjunto held-out de coreano, codigo y prosa (40 chunks). Los resultados se resumen aqui como degradacion:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 60,26 GB | 0,026875 | 93,37% | 0,012320 | 0,027814 | 94,05% |
| MLX 6-bit | 47,09 GB | 0,029675 | 93,21% | 0,015203 | 0,033112 | 93,65% |
| MLX 4-bit (esta) | 35,73 GB | 0,053613 | 90,36% | 0,031849 | 0,063852 | 91,72% |
| MLX 3-bit | 28,67 GB | 0,116015 | 86,54% | 0,066542 | 0,156930 | 86,83% |

## Capacidades

- Generacion de texto conversacional y razonamiento de dominio general.
- Capacidades agenticas de horizonte largo: la model card del modelo base destaca su uso en flujos de trabajo de trabajo del conocimiento.
- Soporte de tool calling y function calling: el modelo base puede servirse con herramientas integradas mediante la API oficial de Qwen Cloud (nombre `qwen4-35b-a3b`).
- Contexto largo: hasta 1.000.000 de tokens en el modelo base; en la practica, 32K-256K segun la memoria del equipo, segun la tabla del autor.
- Decodificacion especulativa mediante el drafter MTP de 8 bits en `oMLX`.
- Compatibilidad con ecosistema MLX: `mlx-lm` (requiere `mlx >= 0.32.5` y el soporte de Qwen4 del PR #2140) y `oMLX >= 0.8.6rc1`.
- El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed; esta variante concreta es solo MLX.
- El repositorio es de texto unicamente (no se mencionan capacidades de vision o audio).

## Casos de uso

- Codificacion asistida en local sobre Mac: integracion con agentes de programacion que ejecutan `mlx_lm.generate` o `omlx serve` sobre el modelo cuantizado, aprovechando el contexto de 32K-128K para repositorios medianos.
- Servidor de inferencia self-hosted en Mac Studio: despliegue con `omlx serve --model-dir ./models` para dar servicio a equipos internos sin GPU dedicada, con el drafter MTP activado para reducir latencia.
- Analisis de documentos extensos: con 128K-256K de contexto efectivo en equipos de 128-256 GB, resumenes y extraccion de informacion sobre contratos, informes o bases de codigo sin troceado agresivo.
- Asistentes agenticos multi-paso: el modelo base esta disenado para flujos agenticos de horizonte largo y soporta function calling, por lo que encaja en automatizaciones que encadenan herramientas.
- Evaluacion y desarrollo de modelos en investigacion: el repositorio publica metricas de KL y top-1 por cuantizacion y un `accuracy-by-size.csv`, utiles para estudiar el compromiso calidad/memoria en MoE cuantizados.
- Prototipado de aplicaciones conversacionales: pipeline `text-generation` y naturaleza conversacional del modelo base para bots de soporte o asistentes de documentacion sin infraestructura cloud.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente a la referencia BF16 (tabla de la seccion de arquitectura). No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparativas con modelos similares en el material disponible.

## Requisitos de hardware

- Tamano de los pesos: 35,73 GB en 4 bits (mas 913 MB del drafter MTP de 8 bits).
- MacBook Pro (M4/M5 Max) con 48 GB de memoria unificada: cabe, pero exige elevar el limite de memoria de la GPU de macOS.
- MacBook Pro / Mac Studio (M4/M5 Max) con 64 GB: cabe con 32K de contexto.
- Mac Studio M5 Max con 128 GB: 128K de contexto.
- Mac Studio M5 Ultra con 256 GB: 256K de contexto.
- GPU CUDA (A100, H100, RTX 4090): esta cuantizacion es especifica de MLX y no esta pensada para esas plataformas; para uso con GPU no Apple debe usarse el modelo base Qwen/Qwen4-35B-A3B (no se dispone de estimaciones de VRAM en la informacion proporcionada).
- Despliegue: `mlx-lm` (linea de comandos `mlx_lm.generate`) y `oMLX >= 0.8.6rc1` con `mtp_enabled = true`. El modelo base admite vLLM, SGLang, TokenSpeed y Hugging Face Transformers.
- Latencia y throughput: no disponibles; la decodificacion especulativa con el drafter MTP puede activarse para mejorarlos.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Calidad frente a BF16 | Licencia | Plataforma |
|---|---:|---|---|---|---|
| Xylolabs MLX 4-bit (esta) | 35,73 GB | 32K-256K segun RAM | WikiText-2 KL 0,053613; top-1 90,36% | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs MLX 6-bit | 47,09 GB | No disponible | WikiText-2 KL 0,029675; top-1 93,21% | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs MLX 8-bit | 60,26 GB | No disponible | WikiText-2 KL 0,026875; top-1 93,37% | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs MLX 3-bit | 28,67 GB | No disponible | WikiText-2 KL 0,116015; top-1 86,54% | Apache 2.0 | MLX (Apple Silicon) |
| Qwen/Qwen4-35B-A3B (BF16) | No disponible | 1.000.000 tokens | Referencia | Apache 2.0 | Transformers, vLLM, SGLang, TokenSpeed |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una degradacion medible: frente a BF16, el top-1 baja a 90,36% en WikiText-2 y 91,72% en held-out, con incremento de KL en chat (0,031849). Para tareas sensibles a la precision conviene usar 6 u 8 bits si la memoria lo permite.
- La ventana de contexto efectiva depende de la memoria unificada del equipo: con 64 GB solo se admiten 32K tokens, lejos del 1.000.000 nativo del modelo base.
- Con 48 GB de memoria unificada es necesario ajustar el limite de memoria de la GPU de macOS, lo que puede afectar al resto del sistema.
- Requiere versiones muy concretas de software (`mlx >= 0.32.5` y el soporte de Qwen4 del PR #2140, aun no fusionado segun la model card); `oMLX >= 0.8.6rc1` es una version candidata.
- Los idiomas soportados no estan documentados en el repositorio; la evaluacion held-out sugiere cobertura multilingue (coreano, codigo, prosa), pero no hay lista oficial.
- Como en cualquier modelo generativo, existe riesgo de alucinacion; no se publica informacion sobre sesgos ni procesos de alineamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y no se ofrece garantia alguna.
- Los parametros totales y activos (35B/3B) provienen de la denominacion del modelo, no de un recuento verificado; el tamano real de pesos (35,73 GB) es el dato fiable.
- El repositorio es solo para MLX; no debe esperarse funcionalidad en CUDA sin recurrir a los pesos originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-3bit
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-mlx-4bit/
- `ml-explore/mlx-lm`: https://github.com/ml-explore/mlx-lm
- PR de soporte de Qwen4 en `mlx-lm`: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Ficheros de evaluacion citados en la model card: `BENCHMARKS.md` y `accuracy-by-size.csv` (en el repositorio de Hugging Face)
