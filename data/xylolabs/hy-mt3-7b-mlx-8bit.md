# Xylolabs/Hy-MT3-7B-MLX-8bit

## Resumen

Hy-MT3-7B-MLX-8bit es una cuantización en 8 bits del modelo de traducción Hy-MT3-7B de Tencent, convertida al formato MLX por Xylolabs para su ejecución con `mlx-lm` en hardware Apple Silicon. El modelo base es un transformer denso de 7.000 millones de parámetros especializado en traducción automática, con soporte declarado para 102 idiomas, y esta variante cuantizada ocupa 7,97 GB en disco.

La relevancia de esta ficha radica en que permite ejecutar un modelo de traducción multilingüe de 7B en equipos Mac con memoria unificada, sin necesidad de GPU dedicada, manteniendo una fidelidad muy alta respecto al modelo en BF16: la divergencia KL en WikiText-2 es de 0,001188 y la coincidencia top-1 del 98,922 %. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso) |
| Parámetros totales | 7B (según model card; recuento no verificado) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (MLX); existe variante 4 bits del mismo autor |
| Idiomas soportados | 102 idiomas, entre ellos es, en, zh, fr, de, it, pt, ru, ja, ko, ar, hi, tr, vi, id, nl, pl, uk, ca, gl, eu |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base, `tencent/Hy-MT3-7B`, emplea la arquitectura `hunyuan_v1_dense`, un transformer denso de 7.000 millones de parámetros orientado a traducción automática multilingüe. Esta variante de Xylolabs no modifica la arquitectura: aplica cuantización de 8 bits y convierte los pesos al formato MLX para que `mlx-lm` (versión 0.32.2) pueda cargarlos en Apple Silicon.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí documenta la evaluación de la cuantización: frente al modelo original en BF16, la variante 8-bit presenta una KL de 0,001188 en WikiText-2, 0,000574 en datos de chat y 0,002071 en texto reservado, con coincidencias top-1 superiores al 98,7 % en los tres conjuntos.

## Capacidades

- Traducción automática entre 102 idiomas, con especial atención a pares que incluyen chino, inglés, coreano y japonés.
- Instrucciones de traducción en lenguaje natural mediante prompt (por ejemplo, "Translate the following text into English...").
- Salida restringida a la traducción sin explicaciones adicionales cuando así se solicita en el prompt.
- Cobertura de idiomas de bajos recursos y variedades lingüísticas: yue (cantonés), ckb (kurdo sorani), war (waray), ceb (cebuano), entre otros.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción de documentación técnica en local: ejecutar el modelo en un Mac con `mlx-lm` para traducir manuales y guías entre inglés, español, chino y otros idiomas sin enviar contenido a servicios en la nube.
- Localización de productos multilingües: traducir cadenas de interfaz y textos de marketing a los 102 idiomas soportados, con la ventaja de que la cuantización 8-bit mantiene un chrF++ de 43,75 en la media de seis direcciones de WMT24++.
- Procesamiento por lotes en estaciones de trabajo Apple: integrar `mlx_lm.generate` en scripts para traducir grandes volúmenes de texto aprovechando la memoria unificada de los chips M-series.
- Atención al cliente multilingüe en entornos con requisitos de privacidad: traducir conversaciones entrantes en tiempo real en local, sin depender de API externas.
- Investigación en traducción automática: usar la variante 8-bit como referencia reproducible de bajo coste para comparar con el modelo BF16, dado que la divergencia KL documentada es inferior a 0,003.
- Traducción de contenido para comunidades lingüísticas poco representadas: el soporte de idiomas como ceb, war, yue o ckb permite cubrir casos que muchos modelos comerciales no atienden.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de la variante 4-bit (4,35 GB) junto a la 8-bit, lo que facilita elegir el equilibrio entre tamaño y fidelidad en despliegues con memoria limitada.

## Benchmarks y rendimiento

Métricas publicadas por el autor de la cuantización (KL frente a BF16 y chrF++ medio en seis direcciones sobre 1.200 segmentos de WMT24++):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | chrF++ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,97 GB | 0,001188 | 98,922 % | 0,000574 | 99,373 % | 0,002071 | 98,725 % | 43,75 |
| Xylolabs MLX 4-bit | 4,35 GB | 0,075343 | 89,343 % | 0,039120 | 93,412 % | 0,085422 | 90,765 % | 43,69 |

chrF++ por dirección:

| Cuantización | en-zh | zh-en | en-ko | ko-en | en-ja | ja-en |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 35,57 | 53,63 | 35,58 | 54,98 | 32,48 | 50,24 |
| Xylolabs MLX 4-bit | 35,45 | 53,34 | 35,64 | 55,07 | 32,59 | 50,02 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 8,0 GB y la cuantización 8-bit pesa 7,97 GB; se recomienda al menos 10-12 GB de memoria unificada libre para inferencia con margen para el contexto.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para GPU NVIDIA ni CUDA.
- Equipos consumer: cabe en Mac con 16 GB de memoria unificada o superior; en configuraciones de 8 GB la variante 4-bit (4,35 GB) es la opción viable.
- Despliegue: `mlx-lm` 0.32.2 (comando `mlx_lm.generate`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-7B-MLX-8bit | 7B | no disponible | Apache 2.0 | MLX safetensors | 102 idiomas; chrF++ 43,75 en WMT24++ |
| Xylolabs/Hy-MT3-7B-MLX-4bit | 7B | no disponible | Apache 2.0 | MLX safetensors | 4,35 GB; chrF++ 43,69; top-1 89-93 % |
| tencent/Hy-MT3-7B (BF16) | 7B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar; referencia de fidelidad |
| Otros modelos de traducción de 7B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información suministrada |

## Limitaciones y advertencias

- Solo ejecutable en Apple Silicon mediante MLX; no es portable a CUDA sin reconversión de pesos.
- La cuantización introduce una pérdida mínima pero no nula frente a BF16 (KL de hasta 0,002071 en texto reservado).
- El recuento de parámetros de 7B procede de la model card y no está verificado por la plataforma.
- No se documenta la longitud de contexto máxima, lo que impide planificar documentos largos con garantías.
- No hay datos sobre sesgos, tasas de alucinación ni comportamiento en dominios especializados (legal, médico, técnico).
- La evaluación chrF++ solo cubre seis direcciones (en/zh, en/ko, en/ja y sus inversas); el rendimiento en el resto de los 102 idiomas no está cuantificado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar `LICENSE.txt` y `NOTICE` del repositorio por si hay atribuciones adicionales.
- El modelo está especializado en traducción; no debe emplearse como modelo generalista de chat o razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Variante 4-bit: https://huggingface.co/Xylolabs/Hy-MT3-7B-MLX-4bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/hy-mt3-7b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
