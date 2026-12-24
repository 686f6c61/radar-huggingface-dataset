# Xylolabs/granite-3.0-8b-instruct-MLX-4bit

## Resumen

Xylolabs/granite-3.0-8b-instruct-MLX-4bit es una cuantizacion en 4 bits del modelo instructivo Granite 3.0 de 8.000 millones de parametros de IBM, empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. El modelo resuelve el problema de desplegar localmente un LLM conversacional de 8B con calidad suficiente para tareas de generacion de texto, razonamiento y codigo en equipos Mac, sin depender de GPU dedicadas ni de la nube, reduciendo el peso de los pesos desde el rango de 16 GB en BF16 hasta unos 6 GB.

La cuantizacion emplea un esquema mixto de precisiones (4, 6 y 8 bits con cuantizacion affine de grupo 64, normas, escalas y sesgos en BF16) que segun la model card mantiene una divergencia KL media de 0,0328 y una coincidencia del token top-1 del 92,45 % frente a la referencia BF16 en WikiText-2. Se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones, y se acompaña de una version en 8 bits del mismo autor para entornos con mas memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de IBM Granite 3.0; detalles internos solo en el modelo base) |
| Parametros totales | 8B en el modelo base (parametros efectivos tras cuantizacion no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | MLX 4-bit con esquema mixto 4-bit/6-bit/8-bit, cuantizacion affine de grupo g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx / mlx_lm |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del checkpoint `ibm-granite/granite-3.0-8b-instruct` (revision `5af56291`) realizada por Xylolabs dentro de su linea Tensix-BFP-GPTQ. La cuantizacion afecta a los pesos lineales de la red transformer con precisiones mixtas 4/6/8 bits y grupo de cuantizacion de 64 elementos, preservando en BF16 las normas, escalas y sesgos para limitar la degradacion numerica. El resultado pesa 5,99 GB, frente a los 8,68 GB de la variante MLX 8-bit del mismo autor.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, si se aplico RLHF o DPO). La model card unicamente documenta la metodologia de cuantizacion y las metricas de fidelidad frente a BF16 (divergencia KL y coincidencia top-1 en WikiText-2 y texto de validacion), que sirven para medir la perdida introducida por la cuantizacion pero no el rendimiento del modelo en tareas de usuario final.

## Capacidades

- Generacion de texto conversacional en ingles y tareas de instrucciones (herencia del modelo instructivo base).
- Razonamiento y generacion de codigo (capacidades documentadas de Granite 3.0 8B Instruct segun su model card original).
- Ejecucion local en Apple Silicon via mlx_lm con contexto de hasta 32K segun la tabla de hardware.
- Carga ligera (5,99 GB) que permite mantener varias instancias o el modelo junto a otras aplicaciones en Macs desde 16 GB de memoria unificada.
- Compatibilidad con el ecosistema ml-explore/mlx-lm, incluyendo `mlx_lm.generate` para generacion por lineas de comandos.
- Available companion 8-bit model del mismo autor para reduccion de perdida de cuantizacion (menor KL, mayor Top-1).
- No se documentan en la informacion disponible capacidades de tool calling, vision, audio, agentes o modo "thinking" (etiquetas think).

## Casos de uso

- Asistente local en Mac: generar respuestas conversacionales de baja latencia en un MacBook Air de 16 GB usando `mlx_lm.generate` sin conexion a internet, aprovechando el contexto de 32K para hilos de conversacion prolongados.
- Autocompletado y redaccion en herramientas de escritorio: integrar el modelo en un editor o app nativa de macOS a traves de mlx_lm para sugerencias de texto y reescritura, con costo marginal cero tras la carga.
- Generacion y explicacion de codigo en entornos de desarrollo locales: sustituir llamadas a APIs externas para tareas de autocompletado y generacion de scripts, manteniendo el codigo fuente en la maquina.
- Prototipado rapido de aplicaciones conversacionales: validar prompts y flujos de chat en desarrollo antes de escalar a infraestructura GPU en produccion, gracias al mismo modelo base y prompts compatibles con la version BF16.
- Educacion y experimentacion academica: estudiantes e investigadores pueden reproducir experimentos con un 8B cuantizado en ordenadores personales Apple, sin requerir cuotas de GPU en la nube.
- Comparacion de cuidado de cuantizacion: usar esta variante 4-bit junto a la 8-bit de Xylolabs para medir el impacto de la precision en tareas propias (resumen, QA, codigo) mediante la eval de KL y top-1 provista.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion publicados en la model card (referencia BF16):

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit (este modelo) | 5,99 GB | 0,032784 | 92,45 % | 0,026210 | 91,43 % |
| MLX 8-bit (companion) | 8,68 GB | 0,001185 | 98,24 % | 0,001221 | 97,99 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Para esos datos deben consultarse las metricas del modelo base `ibm-granite/granite-3.0-8b-instruct`.

## Requisitos de hardware

- Memoria unificada (Apple Silicon) segun la model card: 16 GB (MacBook Air / Mac mini), 24 GB, 36 GB, 48 GB, 64 GB, 128 GB (Mac Studio) y 256 GB (Mac Studio Ultra) confirman soporte con contexto de 32K.
- Tamanos: pesos 4-bit de 5,99 GB; variante 8-bit companion de 8,68 GB.
- No se indica soporte para GPU NVIDIA/AMD; el modelo emplea MLX y esta pensado para Apple Silicon.
- Opciones de despliegue: mlx / mlx_lm (`mlx_lm.generate`), con soporte indirecto a traves de herramientas que consuman MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-MLX-4bit (este) | 8B base | 32K | MLX 4-bit (mixto 4/6/8-bit) | Apache 2.0 | Hugging Face (257 descargas, 0 likes) |
| Xylolabs/granite-3.0-8b-instruct-MLX-8bit | 8B base | 32K | MLX 8-bit | Apache 2.0 | Hugging Face, companion del mismo autor |
| ibm-granite/granite-3.0-8b-instruct | 8B | no verificado aqui | BF16 safetensors | Apache 2.0 | Hugging Face, modelo base oficial |
| Otras cuantizaciones de Granite 3.0 8B (no listadas) | - | - | GGUF, AWQ, GPTQ | - | no disponibles |

La unica comparativa relevante aportada por la model card es frente a la variante 8-bit del mismo proyecto, donde la 4-bit reduce el peso un 31 % (5,99 vs. 8,68 GB) a costa de una coincidencia top-1 en WikiText-2 inferior en 5,79 puntos porcentuales (92,45 % vs. 98,24 %).

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos; al ser una cuantizacion del modelo base, hereda los del checkpoint `granite-3.0-8b-instruct` de IBM, que deben consultarse en su model card.
- Alucinacion: comportamiento habitual de los modelos de lenguaje; la cuantizacion 4-bit introduce ruido adicional (KL 0,0328) que puede aumentar errores en tareas sensibles.
- Contexto: 32K segun la tabla de hardware; la degradacion de rendimiento a contexto completo no se ha publicado.
- Idiomas: no disponibles en la informacion proporcionada; la cobertura multilingue del modelo base debe verificarse por separado.
- Licencia: Apache 2.0 sin restricciones de uso comercial, pero el cumplimiento de terminos del modelo original recae en el usuario.
- Plataforma: MLX solo funciona en Apple Silicon; no se puede desplegar en GPUs NVIDIA sin reconvertir o usar el modelo base.
- Reputacion y soporte: autor con 0 likes y 257 descargas; no hay validacion externa publica del checkpoint cuantizado, por lo que se recomienda evaluar con datos propios antes de usarlo en produccion.
- Tamanos verificados: la model card indica 5,99 GB para los ficheros 4-bit, pero el tamano del repo en Hugging Face es de 6,0 GB; puede existir contenido auxiliar (tokenizer, imagenes, ficheros de benchmark).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-4bit
- Modelo base oficial: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-8bit
- Guia de ejecucion en ModelZoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-mlx-4bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Proyecto de cuantizacion Tensix-BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
