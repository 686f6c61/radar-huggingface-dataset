# Xylolabs/Hy-MT3-1.8B-MLX-8bit

## Resumen

Hy-MT3-1.8B-MLX-8bit es una version cuantizada a 8 bits del modelo de traduccion automatica Hy-MT3-1.8B de Tencent, convertida al formato MLX por Xylolabs para su ejecucion con la libreria mlx-lm en hardware de Apple Silicon. El modelo resuelve el problema de la traduccion multilingue de alta cobertura: cubre 102 idiomas, incluidos pares poco representados como chino-coreano, chino-japones o combinaciones con lenguas minoritarias. La cuantizacion a 8 bits reduce el peso del repositorio a 1,9 GB, lo que permite ejecutarlo en equipos con memoria unificada modesta sin perdida apreciable de calidad respecto al modelo original en BF16.

La relevancia actual radica en que ofrece una alternativa local y ligera para pipelines de traduccion, con un chrF++ medio de 41,64 en seis direcciones de WMT24++ y una fidelidad cercana al BF16 (KL de 0,000859 en WikiText-2). La arquitectura es `hunyuan_v1_dense`, un transformer denso de 1,8B parametros, y la licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso) |
| Parametros totales | 1,8B (segun model card del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); existe variante 4-bit del mismo autor |
| Idiomas soportados | 102 idiomas (zh, en, es, fr, de, ja, ko, ru, ar, hi, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy-MT3-1.8B` emplea la arquitectura `hunyuan_v1_dense`, un transformer denso de 1,8B parametros disenado especificamente para traduccion automatica. Esta version es una conversion a MLX con cuantizacion de 8 bits realizada por Xylolabs, orientada a la inferencia en Apple Silicon mediante `mlx-lm`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta ficha es el proceso de cuantizacion: los datos publicados muestran una divergencia minima frente al modelo en BF16 (KL de 0,000859 en WikiText-2, 0,000559 en chat y 0,000940 en texto reservado), con una tasa de coincidencia top-1 superior al 98% en las tres metricas. La cuantizacion 4-bit del mismo autor, en cambio, degrada notablemente la fidelidad (KL de 0,070610 en WikiText-2 y top-1 de 85,275%), lo que situa a la variante 8-bit como el punto de equilibrio recomendado.

## Capacidades

- Traduccion automatica multilingue entre 102 idiomas, con enfasis en pares que incluyen chino, ingles, coreano y japones.
- Generacion de texto condicionada a instrucciones de traduccion (prompt de tipo "Translate the following text into English...").
- Cobertura de lenguas minoritarias y de bajos recursos (cebuano, waray, yiddish, tibetano, uigur, entre otras).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta soporte de function calling ni multi-step reasoning.

## Casos de uso

- Traduccion local en macOS: ejecutar el modelo con `mlx-lm` en un Mac con Apple Silicon para traducir documentos sin enviar datos a servidores externos, gracias a su tamano de 1,9 GB.
- Pipelines de localizacion de software: integrar el modelo en flujos de traduccion de cadenas de interfaz y documentacion tecnica para los 102 idiomas soportados, con chrF++ medio de 41,64 en WMT24++.
- Atencion al cliente multilingue: traducir conversaciones en tiempo real entre clientes y agentes en idiomas como chino, coreano, japones o espanol, aprovechando la baja latencia de la inferencia cuantizada en 8 bits.
- Traduccion de contenido editorial y noticias: procesar articulos y textos largos en pares en-zh, zh-en, en-ko, ko-en, en-ja y ja-en, direcciones con chrF++ entre 31,86 y 51,73.
- Investigacion en traduccion automatica: usar el modelo como baseline ligero y reproducible en estudios comparativos, dado que la ficha publica metricas KL, top-1 y chrF++ frente a BF16 y a la variante 4-bit.
- Prototipado en entornos con recursos limitados: desplegar en equipos de desarrollo con memoria unificada reducida para validar ideas de productos multilingues antes de escalar a modelos mayores.
- Traduccion de lenguas de bajos recursos: cubrir pares con idiomas como cebuano, waray, tibetano o uigur en aplicaciones de acceso a la informacion.

## Benchmarks y rendimiento

Metricas publicadas por el autor de la cuantizacion (KL frente a BF16 en WikiText-2, chat y texto reservado; chrF++ como media de seis direcciones sobre 1.200 segmentos de WMT24++):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,90 GB | 0,000859 | 98,225% | 0,000559 | 98,961% | 0,000940 | 98,529% | 41,64 |
| Xylolabs MLX 4-bit | 1,04 GB | 0,070610 | 85,275% | 0,070797 | 87,020% | 0,080821 | 85,294% | 40,91 |

chrF++ por direccion:

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 34,25 | 50,27 | 34,14 | 51,73 | 31,86 | 47,58 |
| Xylolabs MLX 4-bit | 33,54 | 50,47 | 33,09 | 51,20 | 30,36 | 46,83 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo esta orientado exclusivamente a traduccion.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,9 GB para los pesos en 8 bits, mas el overhead de inferencia; se recomienda al menos 4 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no esta pensado para GPU NVIDIA.
- Cabe en equipos consumer de Apple con memoria unificada de 8 GB o superior; la variante 4-bit (1,04 GB) reduce aun mas el requisito.
- Opciones de despliegue: `mlx-lm` version 0.32.2 o superior con `mlx_lm.generate`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al ser un formato MLX especifico.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-1.8B-MLX-8bit | 1,8B (8-bit) | no disponible | chrF++ 41,64 (WMT24++, 6 dir.) | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Hy-MT3-1.8B-MLX-4bit | 1,8B (4-bit) | no disponible | chrF++ 40,91; KL 0,070610 | Apache 2.0 | Hugging Face, formato MLX |
| tencent/Hy-MT3-1.8B (BF16) | 1,8B | no disponible | Referencia de fidelidad (KL 0 frente a si mismo) | Apache 2.0 | Hugging Face, safetensors |

No se dispone de datos de otros modelos de traduccion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 8-bit introduce una divergencia minima pero no nula frente al BF16 (KL de 0,000859 en WikiText-2), lo que puede afectar a traducciones muy sensibles.
- El modelo esta especializado en traduccion; no se documentan capacidades de razonamiento general, codigo o matematicas.
- La longitud de contexto no esta disponible, lo que limita la planificacion de documentos largos sin validacion previa.
- El formato MLX restringe el despliegue a hardware Apple Silicon; no es directamente portable a GPU NVIDIA sin reconversion.
- Riesgo de alucinacion en traducciones de idiomas de bajos recursos o textos ambiguos; se recomienda validacion humana en dominios criticos.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar los avisos de `LICENSE.txt` y `NOTICE` del repositorio.
- Las metricas publicadas provienen del autor de la cuantizacion y no de una evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Variante 4-bit: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-4bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/hy-mt3-1.8b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
