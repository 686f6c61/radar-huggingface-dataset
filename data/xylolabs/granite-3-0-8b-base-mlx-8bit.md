# Xylolabs/granite-3.0-8b-base-MLX-8bit

## Resumen

`Xylolabs/granite-3.0-8b-base-MLX-8bit` es una cuantizacion en 8 bits, en formato MLX y orientada a Apple Silicon, del modelo base `ibm-granite/granite-3.0-8b-base` de IBM. La publica el usuario Xylolabs y esta pensada para ejecutarse en Mac con memoria unificada mediante la libreria `mlx-lm`, manteniendo una fidelidad muy alta respecto al modelo original en BF16.

El modelo resuelve un problema practico: desplegar un LLM de aproximadamente 8.000 millones de parametros en equipos Apple sin conexion a GPU dedicada, conservando el comportamiento del original. Frente a su variante de 4 bits (5,99 GB), esta de 8 bits ocupa 8,68 GB pero reduce la divergencia KL media en WikiText-2 de 0,02494 a 0,00081, lo que la hace adecuada cuando prima la calidad sobre el ahorro de memoria.

Se trata de un modelo base, no de un modelo instruct o de chat, por lo que su uso principal es la continuacion de texto, el ajuste fino y tareas de generacion que requieran un punto de partida sin alineacion conversacional. La licencia Apache 2.0 facilita su uso comercial y su redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Granite 3.0, modelo base) |
| Parametros totales | No verificado por el autor; el nombre indica aproximadamente 8.000 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.000 tokens segun la tabla de hardware del autor (8.000 tokens en configuraciones de 16 GB de memoria unificada) |
| Tipos de cuantizacion | 8-bit affine con grupo g=64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx-lm` |
| Tamano del repositorio | 8,7 GB (pesos cuantizados: 8,68 GB) |
| Modelo base | `ibm-granite/granite-3.0-8b-base` (revision `4fad7f8a`) |

## Arquitectura y entrenamiento

La ficha no documenta los datos de entrenamiento originales del modelo base; esta cuantizacion hereda la arquitectura de Granite 3.0 8B base de IBM, un transformer denso decodificador con aproximadamente 8.000 millones de parametros y ventana de contexto de hasta 32K tokens segun la tabla de hardware del autor.

La aportacion tecnica de Xylolabs es el proceso de cuantizacion: cuantizacion affine de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16. El autor informa de una divergencia KL media frente a la referencia BF16 de 7,3e-4 sobre el calculo indicado (0,00081 en WikiText-2 y 0,00095 en prosa reservada) y de un acuerdo top-1 del 98,28 % y 98,11 % respectivamente. Existe tambien una variante de 4 bits con una divergencia KL mayor (0,02494 en WikiText-2) y 5,99 GB de tamano, lo que permite elegir el equilibrio memoria/calidad.

## Capacidades

- Generacion de texto autoregresiva en modelo base (continuacion, completado de prompt, generacion condicionada).
- Punto de partida para ajuste fino supervisado y tareas de dominio especifico.
- Codigo y matematicas: el autor no detalla evaluaciones en estas areas, aunque la familia Granite 3.0 esta orientada a tareas de lenguaje y codigo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No incorpora por diseno tool calling, function calling ni modo de razonamiento (etiquetas think) al tratarse de un checkpoint base sin alineacion instruct.
- Ejecucion nativa en Apple Silicon mediante MLX, con aceleracion unificada de CPU y GPU (Metal).

## Casos de uso

- Desarrollo y prueba local de pipelines de generacion en Mac: cargar el modelo con `mlx_lm.generate` para validar prototipos sin depender de servicios en la nube.
- Ajuste fino de dominio sobre Apple Silicon: usar el modelo como punto de partida antes de tareas de clasificacion, extraccion o resumen.
- Prototipado de asistentes de escritorio en aplicaciones macOS: integrar `mlx-lm` en apps que necesiten generacion de texto offline con privacidad local, aprovechando la ventana de hasta 32K tokens.
- Evaluacion comparativa de cuantizaciones: contrastar esta version de 8 bits (KL media 0,00081 en WikiText-2) frente a la de 4 bits para decidir el compromiso entre fidelidad y memoria.
- Generacion de texto en entornos con restricciones de conectividad: hospitales, laboratorios o auditorias que requieran ejecucion Samsung/local sin salida a internet.
- Educacion e investigacion en Apple Silicon: estudiar comportamiento de modelos base o realizar pruebas de instrucciones y prompts con una fidelidad de ~98 % respecto a BF16.

## Benchmarks y rendimiento

El autor publica unicamente metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Los valores disponibles:

| Metrica | MLX 8-bit (esta) | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 8,68 GB | 5,99 GB |
| KL media WikiText-2 | 0,00081 | 0,02494 |
| Top-1 WikiText-2 | 98,28 % | 92,05 % |
| KL media prosa reservada | 0,00095 | 0,02073 |
| Top-1 prosa reservada | 98,11 % | 91,77 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB en MacBook Air / Mac mini, con contexto de 8K tokens.
- 24 GB o mas (MacBook Pro, Mac mini): contexto completo de 32K tokens.
- 36 GB, 48 GB, 64 GB, 128 GB y 256 GB: todas las configuraciones documentadas soportan 32K tokens.
- Tamanos de memoria recomendados para inferencia: al menos 8,68 GB libres para los pesos; con el contexto de 32K, se recomienda 24 GB o mas.
- Solo Apple Silicon: no esta pensado para GPU NVIDIA/AMD; la ejecucion en otras plataformas requeriria convertir los pesos.
- Opciones de despliegue: `mlx-lm` (libreria oficial), `mlx_lm.generate` para CLI; otros motores como vLLM, llama.cpp, Ollama o TGI no estan soportados por este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor remite a su guia de "Model Zoo" y a `ml-explore/mlx-lm`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Calidad de cuantizacion documentada |
|---|---|---|---|---|---|
| `Xylolabs/granite-3.0-8b-base-MLX-8bit` | ~8B | hasta 32K | MLX, Apple Silicon | Apache 2.0 | KL 0,00081 (WikiText-2), top-1 98,28 % |
| `Xylolabs/granite-3.0-8b-base-MLX-4bit` | ~8B | hasta 32K | MLX, Apple Silicon | Apache 2.0 | KL 0,02494, top-1 92,05 % (5,99 GB) |
| `ibm-granite/granite-3.0-8b-base` | ~8B | no disponible en la ficha | Transformers, safetensors | Apache 2.0 | Referencia BF16 |
| Otros modelos 8B base comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base: sin alineacion conversacional, puede producir completados incoherentes o inseguros si se usa como asistente sin ajuste previo.
- Riesgo de alucinacion: como cualquier LLM generativo, puede inventar informacion; no dispone de mecanismos de verificacion.
- Contexto efectivo limitado en equipos de 16 GB a 8.000 tokens; el maximo de 32K exige al menos 24 GB de memoria unificada.
- Idiomas soportados no documentados en esta ficha; verificar el modelo base para aplicaciones multilingues.
- Ligado a Apple Silicon y `mlx-lm`: no es compatible directamente con vLLM, llama.cpp, TGI u Ollama; su uso en entornos Linux con GPU requiere conversion.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, con obligacion de conservar avisos de copyright.
- El recuento de parametros no esta verificado por el autor de la ficha; el tamano de 8,68 GB corresponde a los pesos cuantizados, no a los parametros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-8bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/granite-3.0-8b-base-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion Xylolabs (activos enlazados en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
