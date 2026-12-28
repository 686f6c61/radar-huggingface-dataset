# Xylolabs/Hy-MT3-1.8B-MLX-4bit

## Resumen

Hy-MT3-1.8B-MLX-4bit es una version cuantizada a 4 bits del modelo de traduccion tencent/Hy-MT3-1.8B, convertida al formato MLX para su ejecucion con `mlx-lm` en hardware Apple Silicon. La publica el usuario Xylolabs y esta pensada para traduccion automatica multilingue en local, sin depender de APIs externas ni de GPUs dedicadas. El modelo cubre 102 idiomas, incluido el castellano, y resuelve el problema de desplegar traduccion neuronal de calidad razonable en equipos con memoria unificada limitada.

Con 1,8B parametros y un peso de solo 1,04 GB en disco, el modelo es adecuado para entornos de desarrollo, prototipado y despliegue en portatiles Mac. La cuantizacion a 4 bits reduce el tamano respecto a los pesos BF16 originales y mantiene una fidelidad medida de 85,275% top-1 en WikiText-2 frente a BF16, con un chrF++ medio de 40,91 en seis direcciones de WMT24++. Es relevante ahora porque permite incorporar traduccion multilingue de 102 idiomas directamente en aplicaciones locales en macOS con poca memoria.

La licencia Apache 2.0 facilita su uso comercial, aunque la cuantizacion introduce perdida de precision frente a la version 8 bits disponible del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso) |
| Parametros totales | 1,8B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit (pesos y activaciones cuantizados) |
| Idiomas soportados | 102 (af, am, ar, as, az, ba, be, bg, bn, bo, ca, ceb, ckb, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fr, ga, gd, gl, gu, he, hi, hr, ht, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, lb, lo, lt, lv, mg, mk, ml, mn, mr, ms, mt, my, nb, ne, nl, nn, or, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, tg, th, tl, tk, tr, tt, ug, uk, ur, uz, vi, war, yi, yue, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-1.8B emplea la arquitectura `hunyuan_v1_dense`, un transformer denso de 1,8B parametros especializado en traduccion automatica. Esta variante no cambia la arquitectura: aplica una cuantizacion a 4 bits de los pesos en formato MLX para su uso con la libreria `mlx-lm` (version 0.32.2 o superior). La cuantizacion se reconstruyo el 2 de diciembre de 2026 con un procedimiento de dos pasadas basado en Hessian OBS, y se reajustaron las escalas y los sesgos para reducir el error de cuantizacion.

No se dispone de informacion detallada sobre el regimen de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La model card de esta variante se centra en la evaluacion de fidelidad tras la cuantizacion: mide la divergencia KL frente a BF16 en WikiText-2, texto de chat y texto reservado, y reporta chrF++ en seis direcciones de WMT24++ (en-zh, zh-en, en-ko, ko-en, en-ja, ja-en).

## Capacidades

- Traduccion automatica en 102 idiomas, incluida la traduccion entre el castellano y el chino, ingles, coreano y japones, entre otros.
- Traduccion guiada por instrucciones en texto natural (por ejemplo, "Translate the following text into English...").
- Generacion de texto condicionada a la tarea de traduccion.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidad multilingue amplia: la lista de idiomas incluye lenguas de bajos recursos como cebuano, waray, yiddish, tibetano, yue (cantonés) o tamil.
- No se describe ningun modo especial de pensamiento ni etiquetas think en la model card de esta variante.

## Casos de uso

- Traduccion local en macOS: con 1,04 GB de peso, el modelo se ejecuta en portatiles Apple Silicon mediante `mlx-lm generate`, sin conexion a internet, para traducir textos entre cualquiera de los 102 idiomas soportados.
- Localizacion de aplicaciones y contenido: traducir cadenas de interfaz, documentacion y textos de marketing desde y hacia castellano, chino, ingles, coreano y japones, con la ventaja de operar en local y sin coste por token.
- Traduccion de soporte al cliente: integrar el modelo en un pipeline que reciba mensajes de usuarios en castellano u otros idiomas y devuelva traducciones al idioma del agente, con una perdida de fidelidad medida de 85,275% top-1 en WikiText-2.
- Procesamiento de corpus multilingues en investigacion: traducir muestras de datasets o articulos academicos a un idioma de trabajo comun para analisis posterior, usando un modelo pequeno que cabe en 1 GB de disco.
- Subtitulacion y transcripciones: traducir transcripciones de audio en varios idiomas a castellano o a otro idioma destino como paso previo a la generacion de subtitulos.
- Integracion en pipelines de datos en servidor: desplegar el modelo en un entorno con `mlx-lm` sobre un Mac mini o Mac Studio para tareas de traduccion por lotes de documentos, sin necesidad de GPUs NVIDIA.
- Prototipado de aplicaciones de traduccion: usar el modelo como baseline rapido en fase de desarrollo, comparando sus salidas con el modelo base BF16 o con la variante 8-bit antes de pasar a produccion.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad frente a BF16 y calidad de traduccion. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para esta variante.

Fidelidad frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | chrF++ (media 6 direcciones) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 1,04 GB | 0,070610 | 85,275% | 0,070797 | 87,020% | 0,080821 | 85,294% | 40,91 |
| Xylolabs MLX 8-bit | 1,90 GB | 0,000859 | 98,225% | 0,000559 | 98,961% | 0,000940 | 98,529% | 41,64 |

chrF++ por direccion:

| Cuantizacion | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 33,55 | 50,25 | 33,05 | 51,01 | 30,10 | 47,00 |
| Xylolabs MLX 8-bit | 34,25 | 50,27 | 34,14 | 51,73 | 31,86 | 47,58 |

Los datos de las graficas y el detalle completo estan en el fichero `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 1,0 GB y el peso cuantizado 4-bit es de 1,04 GB; en la practica se necesita algo mas de memoria para el cache KV y buffers de ejecucion durante la inferencia.
- Hardware objetivo: equipos Apple Silicon (macOS) con soporte MLX. No es un modelo pensado para GPUs NVIDIA CUDA.
- GPU recomendadas: cualquier Mac con Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max o Ultra). Con 8 GB de memoria unificada deberia poder ejecutarse, aunque no se especifica un minimo oficial en la informacion disponible.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 o superior) mediante `mlx_lm.generate`; tambien puede usarse a traves de `ml-explore/mlx-lm` como libreria Python.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX y no GGUF ni safetensors CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | chrF++ medio | Licencia | Plataforma |
|---|---|---:|---:|---:|---|---|
| Xylolabs/Hy-MT3-1.8B-MLX-4bit | 1,8B | 4-bit | 1,04 GB | 40,91 | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/Hy-MT3-1.8B-MLX-8bit | 1,8B | 8-bit | 1,90 GB | 41,64 | Apache 2.0 | Apple Silicon (MLX) |
| tencent/Hy-MT3-1.8B (BF16 original) | 1,8B | BF16 | no disponible | no disponible | Apache 2.0 (base) | generico |

La variante 4-bit reduce el tamano un 45% frente a la 8-bit (1,04 GB frente a 1,90 GB) a cambio de una caida de 0,73 puntos en chrF++ medio y una fidelidad top-1 de 85-87% frente a 98-99%. No se dispone de datos comparativos frente a otros modelos de traduccion de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision notable: la fidelidad top-1 frente a BF16 cae al 85-87%, muy por debajo del 98-99% de la variante 8-bit. Para aplicaciones sensibles a calidad de traduccion, la variante 8-bit es la opcion recomendada.
- Los chrF++ reportados son especialmente bajos en en-ja (30,10) y en-zh (33,55), por lo que la traduccion desde ingles hacia japones y chino tiene margen de mejora.
- Riesgo de alucinacion y de introduccion de texto adicional no presente en la entrada: la model card pide explicitamente en el prompt que solo se devuelva la traduccion, lo que indica que el modelo puede anadir explicaciones si no se instruye.
- No se documentan evaluaciones de sesgos ni de contenido sensible en la informacion proporcionada.
- La longitud de contexto no esta disponible, por lo que no se puede garantizar el comportamiento con textos muy largos.
- Exclusivo para Apple Silicon (MLX); no se puede ejecutar en GPUs CUDA ni en CPU x86 sin conversion previa.
- Requiere `mlx-lm==0.32.2` o superior; versiones anteriores pueden no cargar los pesos correctamente.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` incluido en el repositorio.
- El modelo base tencent/Hy-MT3-1.8B y esta variante son de autores distintos; la responsabilidad sobre el proceso de cuantizacion recae en Xylolabs.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-1.8b-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-MLX-4bit/blob/main/BENCHMARKS.md
