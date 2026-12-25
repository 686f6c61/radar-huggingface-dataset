# Xylolabs/Hy4-MLX-4bit

## Resumen
Hy4-MLX-4bit es una version cuantizada a 4 bits del modelo Hy4 de Tencent, preparada por Xylolabs para ejecutarse con `mlx-lm` en Apple Silicon. Hy4 es un modelo MoE multimodal de 770.000 millones de parametros totales con 49.000 millones de parametros activos por token, orientado a generacion de texto a partir de texto e imagenes. El modelo original esta disenado para generacion de texto conversacional y procesamiento de imagenes; esta version cuantizada conserva la torre de vision y el drafter DFly2 en archivos BF16 separados.

La relevancia de esta release radica en que acerca un modelo MoE de escala frontera a hardware de consumo Apple mediante cuantizacion 4-bit en formato MLX. Xylolabs reporta metricas de degradacion cuantizada frente a BF16, con una perdida media moderada en WikiText-2 y datos de chat. El repo ocupa 456,6 GB, de los cuales 447,6 GB corresponden a los pesos de texto en 4 bits.

El modelo soporta conversacion multi-turno y entrada de imagenes junto a texto, con capacidades de decodificacion especulativa mediante un drafter DFly2 separado. La licencia es la Tencent Hy License v1.0, que impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (texto + vision); detalles internos no disponibles |
| Parametros totales | 770.000 millones (770B) |
| Parametros activos | 49.000 millones (49B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (disponible tambien 8-bit en repo separado); torre de vision y drafter DFly2 en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (license_name: tencent-hy-license) |
| Formato de pesos | MLX safetensors (repo: 456,6 GB; pesos de texto 4-bit: 447,6 GB) |
| Modelo base | tencent/Hy4 |
| Libreria | mlx-lm (version recomendada 0.32.2) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
Hy4 es un modelo de mezcla de expertos (MoE) de 770B parametros totales con 49B activos, orientado a tareas multimodales image-text-to-text. La informacion disponible confirma que la arquitectura combina una torre de vision con un backbone de lenguaje MoE; los detalles concretos de numero de capas, atencion, funcion de activacion, datos de entrenamiento (tokens, composicion del dataset) y proceso de alineacion (RLHF, DPO) no estan disponibles en la informacion proporcionada.

La release de Xylolabs cuantiza los pesos de texto a 4 bits en formato MLX y mantiene la torre de vision y un drafter DFly2 en BF16 como archivos separados, lo que permite ejecutar decodificacion especulativa para reducir la latencia de generacion. La conversion incluye codigo de Transformers y de mlx-lm (archivos `LICENSE.transformers` y `NOTICE`).

## Capacidades
- Generacion de texto conversacional multi-turno.
- Entrada multimodal image-text-to-text: procesamiento de imagenes junto a texto mediante torre de vision separada.
- Decodificacion especulativa con el drafter DFly2 (reduce latencia de generacion).
- Capacidades de razonamiento, generacion de codigo y matematicas son posibles en un modelo de esta escala, pero no se detallan ni certifican en la model card.
- Soporte de tool calling / function calling: no disponible explicitamente.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; la model card incluye un flujo de arranque dirigido a agentes de codigo.
- Multilingue limitado a ingles y chino segun los metadatos de idioma.
- Compatibilidad con `mlx_lm.generate`, `mlx_lm.chat` y `mlx_lm.server`.

## Casos de uso
- Asistente conversacional en local sobre Mac con Apple Silicon: el modelo puede ejecutarse con `mlx-lm` y ofrecer chat interactivo y servidor HTTP sin depender de la nube, usando cuantizacion 4-bit para reducir la huella de memoria.
- Descripcion y analisis de imagenes: la torre de vision permite tareas de captioning, pregunta-respuesta visual y extraccion de informacion de documentos escaneados en ingles y chino.
- Analisis de documentos en chino: dado que el modelo soporta zh e en, resulta adecuado para resumen y extraccion de informacion en corpus chinos donde otros modelos tienen peor cobertura.
- Generacion de codigo asistida con baja latencia en equipos locales: la decodificacion especulativa con DFly2 permite generar codigo de forma mas rapida que la decodificacion estandar en hardware Apple.
- Servicio interno de IA generativa con `mlx_lm.server`: el modelo puede exponerse via API para aplicaciones internas con restricciones de privacidad, manteniendo los datos en hardware local.
- Investigacion sobre cuantizacion y evaluacion de modelos MoE: el repositorio incluye metricas de degradacion KL frente a BF16, util como referencia metodologica para comparar 4-bit frente a 8-bit.
- Prototipado de agentes de codigo en entorno local: la model card propone un flujo de arranque para agentes de codigo que ejecutan el modelo en `mlx-lm`; puede usarse para pruebas de razonamiento multi-paso con herramientas de desarrollo.

## Benchmarks y rendimiento
Mediciones reportadas por el autor con MLX 0.32.4 en CUDA frente a BF16 (WikiText-2, chat y texto reservado). No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

| Cuantizacion | Tamano (pesos texto) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 447,6 GB | 0,1425 | 88,55% | 0,1930 | 90,13% | 0,0662 | 92,36% |
| Xylolabs MLX 8-bit | 819,6 GB | 0,0386 | 94,12% | 0,1198 | 93,56% | 0,0165 | 96,09% |

Incluyendo torre de vision y DFly2, los archivos de pesos totalizan 456,6 GB en 4-bit y 828,7 GB en 8-bit.

## Requisitos de hardware
- Los pesos de texto en 4-bit ocupan 447,6 GB y el repo completo 456,6 GB; la inferencia requiere memoria unificada o VRAM del orden de los cientos de GB, por lo que no cabe en ninguna GPU de consumo individual ni en una sola GPU profesional estandar.
- Apto para equipos Apple Silicon con memoria unificada de alta capacidad (Mac Studio o Mac Pro con memoria unificada de 512 GB o superior como referencia aproximada; la model card no especifica el minimo exacto).
- GPU recomendadas: no disponibles en la informacion; el runtime es `mlx-lm`, orientado a Apple Silicon, aunque la medicion del autor se realizo en CUDA con MLX 0.32.4.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en consumer GPU convencionales.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`, `mlx_lm.server`) con `--trust-remote-code`; requiere `mlx-lm==0.32.2`.
- Latencia y throughput estimados: no disponibles; la decodificacion especulativa con DFly2 esta pensada para reducir latencia.

## Comparativa con modelos similares
No disponible: no se dispone de datos de modelos comparables de la misma escala y categoria en la informacion proporcionada. Como referencia interna, la unica variante comparable documentada es la misma cuantizacion en 8-bit:

| Modelo | Parametros | Contexto | Rendimiento (WikiText-2 Top-1) | Licencia | Tamano |
|---|---|---|---|---|---|
| Xylolabs Hy4-MLX-4bit | 770B totales / 49B activos | no disponible | 88,55% | Tencent Hy License 1.0 | 456,6 GB |
| Xylolabs Hy4-MLX-8bit | 770B totales / 49B activos | no disponible | 94,12% | Tencent Hy License 1.0 | 828,7 GB |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado probablemente con datos web, caben sesgos propios de ese origen.
- Riesgo de alucinacion: propio de los modelos de lenguaje de gran escala; la cuantizacion 4-bit incrementa la divergencia respecto a BF16 (KL 0,1425 en WikiText-2 frente a 0,0386 en 8-bit), lo que puede traducirse en mayores errores factuales.
- Limitaciones de contexto o idioma: solo se documentan ingles y chino; la longitud de contexto no esta disponible, por lo que no se garantiza manejo de documentos extensos.
- Restricciones de licencia: Tencent Hy License v1.0, con condiciones de uso comercial que deben revisarse en el archivo `LICENSE`; no es una licencia permisiva tipo Apache 2.0.
- Caveat de produccion: requiere `--trust-remote-code`, lo que implica ejecutar codigo remoto; conviene auditar `hy_v4.py` antes de desplegar.
- El tamano de pesos de cientos de GB limita el despliegue a hardware de gama muy alta con memoria unificada; no es viable en GPUs de consumo ni en instancias estandar.
- El modelo es una cuantizacion de terceros (Xylolabs) sobre tencent/Hy4; posibles cambios o retirada de la licencia base afectarian a su uso.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Hy4-MLX-4bit
- Modelo base tencent/Hy4: https://huggingface.co/tencent/Hy4
- Version 8-bit: https://huggingface.co/Xylolabs/Hy4-MLX-8bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/hy4-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: ./BENCHMARKS.md (en el repositorio de Hugging Face)
