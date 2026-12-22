# Xylolabs/Hy-MT3-30B-A3B-MLX-8bit

## Resumen

Hy-MT3-30B-A3B-MLX-8bit es una cuantizacion en 8 bits del modelo de traduccion tencent/Hy-MT3-30B-A3B, realizada por Xylolabs y publicada en formato MLX para su uso con la libreria mlx-lm en hardware Apple Silicon. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 30.000 millones de parametros totales y 3.000 millones activos por token, disenado especificamente para tareas de traduccion automatica y con soporte para 102 idiomas segun la model card.

El modelo base lo desarrollo Tencent y esta orientado al pipeline de traduccion. Esta version cuantizada reduce el peso del repositorio a 32 GB (frente a los pesos originales en BF16) manteniendo una fidelidad alta frente al modelo de referencia: la model card reporta una divergencia KL de 0,035655 en WikiText-2 y un chrF++ medio de 43,91 en seis direcciones de WMT24++. Es relevante ahora porque permite ejecutar localmente en Mac un modelo de traduccion multilingue de gran escala con cuantizacion de 8 bits, sin depender de infraestructura GPU dedicada.

La ficha se centra en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia hy_v3 |
| Parametros totales | 30B (segun model card del base) |
| Parametros activos | 3B (segun model card del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (esta version); el autor publica tambien una version 4-bit |
| Idiomas soportados | 102 idiomas (zh, en, es, fr, de, it, pt, ru, ja, ko, ar, hi, etc.) |
| Licencia | Apache 2.0 (codigo `hy_v3.py` bajo MIT) |
| Formato de pesos | MLX safetensors (8-bit), libreria `mlx` |
| Tamano del repositorio | 32,0 GB (31,96 GB segun la tabla de la model card) |
| Pipeline | translation |
| Modelo base | tencent/Hy-MT3-30B-A3B |

## Arquitectura y entrenamiento

La model card indica que el modelo base es un MoE de la familia hy_v3 con 30B parametros totales y 3B activos, optimizado para traduccion y con cobertura de 102 idiomas. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion a 8 bits la realiza Xylolabs con su pipeline tensix-bfp-gptq, y se distribuye en formato MLX para `mlx-lm`, incluyendo el archivo de codigo `hy_v3.py` que requiere `--trust-remote-code`.

La innovacion tecnica destacable de esta version es la cuantizacion de 8 bits con evaluacion de fidelidad frente a BF16: la model card reporta KL y top-1 en WikiText-2, chat y texto reservado, ademas de chrF++ por direccion de traduccion, lo que permite comparar directamente la perdida de calidad por la cuantizacion. No se documentan en la informacion disponible otras innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion automatica multilingue en 102 idiomas, con el pipeline declarado como `translation`.
- Instrucciones de traduccion en lenguaje natural (por ejemplo, "Translate the following text into English...").
- Generacion de texto y razonamiento derivados de la arquitectura base, aunque la model card no detalla capacidades adicionales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues amplias: la lista de idiomas incluye chino, ingles, espanol, frances, aleman, italiano, portugues, ruso, japones, coreano, arabe, hindi, tailandes, vietnamita, entre otros.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede traducir parrafos y articulos entre los 102 idiomas soportados mediante prompts directos, y su evaluacion en WMT24++ (chrF++ medio de 43,91) respalda su uso en contenido editorial y tecnico.
- Localizacion de interfaces y cadenas de producto: al ejecutarse en local con `mlx-lm`, permite traducir cadenas de aplicaciones sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Traduccion en tiempo real en aplicaciones de escritorio para macOS: la cuantizacion de 8 bits (31,96 GB) cabe en memoria unificada de equipos Apple Silicon de gama alta, permitiendo integrar el modelo en apps nativas sin GPU dedicada.
- Procesamiento por lotes de corpus multilingues: el modelo puede usarse en scripts de traduccion masiva de articulos, resenas o tickets, aprovechando la ventana de contexto (no disponible) para procesar documentos completos.
- Traduccion de soporte al cliente: el modelo puede traducir conversaciones entre idiomas para equipos de atencion al cliente, con la ventaja de que la inferencia local evita exponer datos sensibles a terceros.
- Generacion de subtitulos y transcripciones traducidas: combinado con un pipeline de ASR, el modelo puede traducir segmentos de texto a otros idiomas para subtitulacion, usando prompts de traduccion directa.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar esta version 8-bit y la 4-bit del mismo autor para medir el impacto de la cuantizacion en calidad de traduccion (chrF++, KL) en su propio dominio.

## Benchmarks y rendimiento

La model card reporta fidelidad frente a BF16 en WikiText-2, chat y texto reservado, y chrF++ medio en seis direcciones de WMT24++ (1.200 segmentos). No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 31,96 GB | 17,76 GB |
| WikiText-2 KL | 0,035655 | 0,083759 |
| WikiText-2 top-1 | 95,794% | 91,824% |
| Chat KL | 0,022650 | 0,045647 |
| Chat top-1 | 96,863% | 93,941% |
| Held-out KL | 0,066562 | 0,115990 |
| Held-out top-1 | 95,235% | 91,588% |
| chrF++ medio (6 direcciones) | 43,91 | 43,77 |

chrF++ por direccion:

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 36,33 | 52,40 | 36,91 | 53,97 | 34,37 | 49,50 |
| MLX 4-bit | 36,42 | 52,27 | 36,40 | 53,60 | 34,28 | 49,62 |

## Requisitos de hardware

- VRAM/memoria estimada: 31,96 GB de pesos en formato MLX 8-bit; se necesita memoria unificada suficiente para pesos mas overhead de inferencia (el total exacto no esta disponible).
- GPU recomendadas: hardware Apple Silicon con memoria unificada de al menos 32 GB (por ejemplo, familias M2/M3/M4 Max o Ultra); no esta pensado para GPU NVIDIA, ya que usa el backend MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con 32 GB o mas de memoria unificada; no se indica compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 segun la model card) con `--trust-remote-code`; tambien existe la version 4-bit (17,76 GB) para equipos con menos memoria.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-30B-A3B-MLX-8bit | 30B totales / 3B activos | no disponible | chrF++ 43,91 (WMT24++, 6 dir.) | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Hy-MT3-30B-A3B-MLX-4bit | 30B totales / 3B activos | no disponible | chrF++ 43,77; 17,76 GB | Apache 2.0 | Hugging Face, formato MLX |
| tencent/Hy-MT3-30B-A3B (base) | 30B totales / 3B activos | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de otros modelos de traduccion comparables (por ejemplo, NLLB o M2M-100) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un modelo de traduccion multilingue, es esperable que herede sesgos de los datos de entrenamiento del modelo base.
- Riesgo de alucinacion: no se documenta en la model card; en tareas de traduccion puede producir omisiones o reformulaciones en segmentos ambiguos.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; aunque se listan 102 idiomas, la calidad puede variar entre pares y direcciones (los chrF++ reportados oscilan entre 34,37 y 53,97 en las seis direcciones evaluadas).
- Restricciones de licencia: Apache 2.0 para los pesos; el codigo `hy_v3.py` se distribuye bajo MIT. Se debe revisar `LICENSE.txt` y `NOTICE` del repositorio.
- Caveats para produccion: esta version esta pensada para MLX y hardware Apple Silicon; requiere `--trust-remote-code` al cargar el modelo, lo que implica ejecutar codigo del repositorio. La cuantizacion de 8 bits introduce una perdida medible frente a BF16 (KL de 0,035655 en WikiText-2). El recuento de parametros de Hugging Face aparece como no verificado y no debe usarse para inferir el tamano de pesos o la VRAM.
- El repositorio ocupa 32,0 GB, por lo que la descarga y el almacenamiento requieren espacio considerable.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Version 4-bit: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/hy-mt3-30b-a3b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (en el repositorio de Hugging Face): https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-MLX-8bit/blob/main/BENCHMARKS.md
