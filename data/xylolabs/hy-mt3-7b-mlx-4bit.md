# Xylolabs/Hy-MT3-7B-MLX-4bit

## Resumen

Hy-MT3-7B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo de traducción tencent/Hy-MT3-7B, publicada por Xylolabs para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer denso de 7.504.568.320 parámetros (aproximadamente 7,5 mil millones) especializado en traducción automática, con soporte declarado para 102 idiomas, y esta versión cuantizada reduce el peso de los pesos de 15,01 GB en BF16 a 4,35 GB, lo que permite ejecutarlo en equipos con memoria unificada modesta.

La relevancia de esta ficha radica en que ofrece traducción multilingüe de alta cobertura en un formato optimizado para Mac, algo poco habitual en el ecosistema de modelos de traducción abiertos. La model card reporta métricas de degradación por cuantización (KL y top-1 frente a BF16) y resultados de calidad de traducción con chrF++ sobre WMT24++, lo que permite evaluar el coste real del paso a 4 bits.

La licencia es Apache 2.0, lo que facilita su uso comercial. El repositorio ocupa 4,4 GB y la arquitectura declarada en los tags de Hugging Face es `hunyuan_v1_dense`, correspondiente a la familia Hunyuan de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tag `hunyuan_v1_dense`), pesos cuantizados en MLX |
| Parametros totales | 7.504.568.320 (aproximadamente 7,5 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | hasta 256K tokens segun la tabla de hardware de la model card (depende de la memoria disponible) |
| Tipos de cuantizacion | 4 bits (esta version) y 8 bits (version separada `Hy-MT3-7B-MLX-8bit`) |
| Idiomas soportados | 102 idiomas, entre ellos es, en, zh, fr, de, ja, ko, ar, hi, ru, pt, it, nl, pl, tr, vi, th, id, uk, etc. |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Hunyuan (tag `hunyuan_v1_dense`) con aproximadamente 7,5 mil millones de parámetros, especializado en traducción automática multilingüe. Esta publicación concreta no entrena el modelo: aplica una cuantización de 4 bits en el formato nativo de MLX para su ejecución con `mlx-lm` (la model card fija la versión 0.32.2 como referencia). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación técnica destacable de esta ficha es el proceso de cuantización y su evaluación: la model card incluye métricas de divergencia KL y precisión top-1 frente a los pesos BF16 sobre WikiText-2, datos de chat y texto reservado, además de chrF++ sobre 1.200 segmentos de WMT24++ en seis direcciones. Según las actualizaciones, los pesos de 4 bits se reemplazaron el 2026-12-02, mejorando la KL en WikiText-2 de 0,1670 a 0,0753 y el chrF++ de 43,56 a 43,69.

## Capacidades

- Traducción automática multilingüe en 102 idiomas, con calidad medida en seis direcciones (en-zh, zh-en, en-ko, ko-en, en-ja, ja-en).
- Generación de texto orientada a traducción: el prompt recomendado pide únicamente el resultado traducido, sin explicaciones adicionales.
- Cobertura de idiomas de bajos recursos y variedades regionales (por ejemplo, yue, ceb, war, ckb, sd, bo, ug).
- Ejecución local en Apple Silicon mediante `mlx-lm`, sin necesidad de GPU dedicada.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de documentación técnica en local: el modelo puede traducir manuales y guías entre los 102 idiomas soportados ejecutándose íntegramente en un Mac, sin enviar contenido a servicios externos, lo que resulta adecuado para material confidencial.
- Localización de productos de software: con contexto de hasta 256K tokens en configuraciones de memoria alta, permite traducir ficheros de cadenas completos manteniendo coherencia terminológica dentro de un mismo lote.
- Atención al cliente multilingüe: se puede integrar como capa de traducción en un pipeline de soporte para normalizar mensajes entrantes en idiomas minoritarios (km, my, lo, si) antes de pasarlos a un sistema de clasificación.
- Investigación en traducción automática: la disponibilidad de pesos cuantizados con métricas KL y chrF++ publicadas facilita reproducir experimentos de degradación por cuantización en hardware de consumo.
- Traducción de contenidos editoriales: para artículos y blogs entre inglés y chino, coreano o japonés, donde los chrF++ reportados (35,45 a 55,07 según dirección) son comparables a los del modelo BF16.
- Prototipado rápido en estaciones de trabajo Mac: la versión de 4,35 GB cabe en equipos con 16 GB de memoria unificada, lo que permite validar flujos de traducción antes de desplegar la versión de 8 bits o el modelo completo.
- Procesamiento por lotes de corpus: mediante `mlx_lm.generate` se pueden procesar lotes de segmentos en local, útil para pre-traducir datasets antes de una revisión humana.

## Benchmarks y rendimiento

Resultados de la model card (KL frente a BF16 y chrF++ medio de seis direcciones sobre 1.200 segmentos de WMT24++):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 4,35 GB | 0,075343 | 89,343% | 0,039120 | 93,412% | 0,085422 | 90,765% | 43,69 |
| MLX 8-bit | 7,97 GB | 0,001188 | 98,922% | 0,000574 | 99,373% | 0,002071 | 98,725% | 43,75 |
| BF16 | 15,01 GB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 43,75 |

chrF++ por dirección:

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 35,45 | 53,34 | 35,64 | 55,07 | 32,59 | 50,02 |
| MLX 8-bit | 35,57 | 53,63 | 35,58 | 54,98 | 32,48 | 50,24 |
| BF16 | 35,50 | 53,62 | 35,49 | 54,99 | 32,70 | 50,19 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 4,35 GB para los pesos de 4 bits; aproximadamente 8,0 GB para la versión de 8 bits; 15,01 GB en BF16.
- Hardware objetivo: Apple Silicon. La model card detalla configuraciones de Mac Studio M5 Max y M5 Ultra con memoria unificada de 36 GB a 512 GB.
- Contexto según memoria: 126K tokens con 36 GB (M5 Max, GPU de 32 núcleos), 193K con 48 GB (GPU de 40 núcleos) y 256K con 64 GB o más.
- Cabe en GPU de consumo: no se documenta soporte CUDA; el formato MLX está pensado para memoria unificada de Apple. No hay datos sobre ejecución en RTX 4090 u otras GPU NVIDIA.
- Despliegue: `mlx-lm` versión 0.32.2 mediante `mlx_lm.generate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT3-7B-MLX-4bit (esta ficha) | 7,5 B | hasta 256K según memoria | MLX safetensors 4 bits | Apache 2.0 | 102 idiomas, chrF++ medio 43,69 |
| Hy-MT3-7B-MLX-8bit | 7,5 B | hasta 256K según memoria | MLX safetensors 8 bits | Apache 2.0 | chrF++ medio 43,75, 8,0 GB |
| tencent/Hy-MT3-7B (BF16) | 7,5 B | no disponible | safetensors BF16 | Apache 2.0 | Modelo base, 15,01 GB, chrF++ medio 43,75 |

No se dispone en la información proporcionada de comparaciones con modelos de traducción de otros autores (por ejemplo, NLLB o MADLAD); se indica "no disponible".

## Limitaciones y advertencias

- La cuantización de 4 bits introduce degradación medible: KL de 0,075 en WikiText-2 y precisión top-1 del 89,343%, frente al 98,922% de la versión de 8 bits.
- El rendimiento de traducción depende de la dirección del par de idiomas: los chrF++ van de 32,59 (en-ja) a 55,07 (ko-en), por lo que la calidad no es uniforme entre idiomas.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la información disponible; al ser un modelo entrenado mayoritariamente sobre corpus de traducción, puede heredar sesgos de esos datasets.
- Riesgo de alucinación y de omisión o adición de contenido en textos largos; la model card recomienda pedir explícitamente que solo se devuelva la traducción, lo que sugiere sensibilidad al formato del prompt.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE.txt` y `NOTICE` del repositorio por si hay atribuciones adicionales.
- Solo es ejecutable en el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni compatibilidad documentada con CUDA.
- La model card fija `mlx-lm==0.32.2`; otras versiones pueden no cargar los pesos correctamente.
- El repositorio tiene 138 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es todavía muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Version de 8 bits: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-8bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
