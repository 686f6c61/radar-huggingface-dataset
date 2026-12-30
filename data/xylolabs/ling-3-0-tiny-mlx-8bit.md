# Xylolabs/Ling-3.0-tiny-MLX-8bit

## Resumen

Ling-3.0-tiny-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo Ling-3.0-tiny, desarrollado por inclusionAI y redistribuido por Xylolabs para su ejecucion en Apple Silicon mediante `mlx-lm`. Se trata de una variante orientada a generacion de texto y conversacion, con un tamano de pesos de 8,868 GB en el repositorio, lo que permite ejecutarla en equipos Mac con memoria unificada moderada.

La relevancia de esta publicacion radica en la cuantizacion: segun la model card, los pesos de 8 bits mantienen un 96,1 % de acuerdo Top-1 con el modelo BF16 original, con una divergencia KL media de 0,0083 frente a valores superiores en las variantes de 3, 4 y 6 bits del mismo autor. Esto la convierte en la opcion de mayor fidelidad de la familia de cuantizaciones MLX publicadas por Xylolabs para este modelo base.

El modelo esta pensado para inferencia local en macOS, sin necesidad de GPUs NVIDIA ni de servidores remotos, y se distribuye bajo licencia MIT con pesos en formato safetensors. La arquitectura base se etiqueta como `bailing_hybrid`, aunque la model card no detalla su configuracion interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_hybrid` (segun tag del modelo; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | No especificada por el autor; la model card recomienda 8K en Mac de 16 GB y 32K en Mac de 24 GB |
| Tipos de cuantizacion | 8 bits (MLX); existen variantes del mismo autor en 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con `custom_code` para la arquitectura |

Datos adicionales del repositorio: tamano del repo de 8,9 GB, 429 descargas, 0 likes, biblioteca `mlx`, pipeline `text-generation`, fecha de creacion 2026-12-03 y ultima actualizacion 2026-12-28.

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.0-tiny, y esta publicacion es una cuantizacion derivada (`base_model_relation: quantized`) realizada por Xylolabs. El tag de arquitectura indica `bailing_hybrid`, lo que sugiere una arquitectura hibrida, pero la informacion disponible no especifica si combina atencion completa con mecanismos lineales, SSM u otra variante, ni detalla el numero de capas, cabezas o dimensiones del modelo.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF, DPO o instruction tuning. Tampoco se documentan innovaciones tecnicas especificas del modelo base en la informacion proporcionada.

En cuanto a la cuantizacion, la model card reporta metricas de fidelidad frente al modelo BF16 original: KL media de 0,0083 y acuerdo Top-1 del 96,1 % para la variante de 8 bits, evaluadas sobre WikiText-2, conversacion y texto reservado. Las variantes de 3 y 4 bits se situan por debajo de 4,5 bits por peso (bpw).

## Capacidades

- Generacion de texto en modo conversacional, segun el tag `conversational` y el pipeline `text-generation`.
- Inferencia local en Apple Silicon mediante `mlx-lm`, con soporte de `custom_code` para cargar la arquitectura.
- Ejecucion con ventanas de contexto de 8K en equipos de 16 GB de memoria unificada y de 32K en equipos de 24 GB, segun las recomendaciones del autor.
- Fidelidad alta respecto al modelo BF16: 96,1 % de acuerdo Top-1 y KL media de 0,0083.
- No se documentan capacidades de vision, audio, tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento en la informacion disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistentes conversacionales locales en macOS: el modelo puede integrarse en aplicaciones de escritorio que requieran generacion de texto sin conexion, aprovechando la biblioteca MLX y la licencia MIT para distribucion comercial.
- Prototipado rapido en portatiles Apple Silicon: con 8,868 GB de pesos y contexto de 8K en un Mac de 16 GB, permite iterar sobre prompts y flujos conversacionales sin infraestructura GPU dedicada.
- Generacion de texto en herramientas de productividad offline: editores, resumenes o borradores que deben funcionar sin enviar datos a servicios en la nube, dado que todo el procesamiento ocurre en el equipo local.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar esta variante de 8 bits como referencia de alta fidelidad frente a las versiones de 3, 4 y 6 bits del mismo autor, con metricas KL y Top-1 ya publicadas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente y bajo licencia MIT, encaja en escenarios donde no se permite el envio de datos a APIs externas.
- Integracion en pipelines de generacion de texto con `mlx-lm`: el comando `mlx_lm.generate` permite incorporar el modelo en scripts de automatizacion y pruebas de generacion por lotes.
- Base para ajuste fino o experimentacion: al ser una cuantizacion de un modelo base abierto, sirve como punto de partida para estudiar el impacto de la cuantizacion en tareas concretas antes de decidir la precision de despliegue.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente al modelo BF16, no benchmarks de tareas como MMLU o HumanEval.

| Variante | Tamano (GB) | KL media | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,062 | 0,1368 | 84,5 % |
| Xylolabs MLX 4-bit | 5,521 | 0,0425 | 91,2 % |
| Xylolabs MLX 6-bit | 6,607 | 0,0127 | 95,1 % |
| Xylolabs MLX 8-bit | 8,868 | 0,0083 | 96,1 % |

Las metricas KL y Top-1 se calculan sobre WikiText-2, conversacion y texto reservado; KL mide la divergencia respecto a BF16 (menor es mejor) y Top-1 la frecuencia con la que ambos modelos eligen el mismo token. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 8,868 GB, por lo que se necesita al menos un Mac con 16 GB de memoria unificada para contexto de 8K, o 24 GB para contexto de 32K, segun la model card.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y superiores con memoria unificada suficiente); no se documenta soporte para GPUs NVIDIA ni AMD.
- GPU de consumo: cabe en Mac de 16 GB o mas; no aplica a RTX 4090 u otras GPUs de consumo convencionales porque la libreria objetivo es MLX.
- Opciones de despliegue: `mlx-lm` (`pip install -U mlx-lm` y `mlx_lm.generate --model Xylolabs/Ling-3.0-tiny-MLX-8bit --prompt "Hello"`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.0-tiny-MLX-8bit | no disponible | 8K-32K segun memoria | MIT | safetensors MLX | 8,868 GB, Top-1 96,1 % vs BF16 |
| Ling-3.0-tiny-MLX-6bit | no disponible | no disponible | MIT | safetensors MLX | 6,607 GB, Top-1 95,1 % |
| Ling-3.0-tiny-MLX-4bit | no disponible | no disponible | MIT | safetensors MLX | 5,521 GB, Top-1 91,2 % |
| Ling-3.0-tiny-MLX-3bit | no disponible | no disponible | MIT | safetensors MLX | 4,062 GB, Top-1 84,5 % |

Las alternativas directas son las variantes de menor precision del mismo autor, que reducen el tamano de pesos a costa de menor fidelidad. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de generacion de texto, debe asumirse el riesgo habitual.
- Idiomas soportados no especificados, por lo que no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos de los usados en el entrenamiento original.
- La cuantizacion a 8 bits introduce una divergencia respecto al modelo BF16 (KL media de 0,0083), lo que puede afectar a tareas sensibles a la precision.
- La ejecucion esta limitada a Apple Silicon mediante `mlx-lm`; no hay soporte documentado para GPUs NVIDIA, CUDA ni para formatos GGUF o servidores de inferencia estandar.
- La arquitectura `bailing_hybrid` requiere `custom_code`, lo que implica dependencia de la implementacion incluida en el repositorio y posibles problemas de compatibilidad con versiones futuras de `mlx-lm`.
- Las recomendaciones de contexto (8K en 16 GB, 32K en 24 GB) son orientativas y dependen del consumo real de memoria del resto del sistema.
- El modelo se publica sin likes ni evaluaciones de terceros, con 429 descargas, por lo que la validacion comunitaria es limitada.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantias.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Variante 3 bits: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-3bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-6bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-mlx-8bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit/blob/main/BENCHMARKS.md
