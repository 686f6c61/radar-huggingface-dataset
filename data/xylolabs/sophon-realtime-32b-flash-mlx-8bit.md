# Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit

## Resumen
Sophon-Realtime-32B-Flash-MLX-8bit es una cuantizacion en 8 bits afines (g=64) del modelo Sophon-Realtime-32B-Flash-BF16 de adventists-ai, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX y mlx-lm. La ficha corresponde a un artefacto derivado: no introduce entrenamiento nuevo, sino que comprime los pesos del checkpoint base BF16 (commit `9a08b689`) manteniendo las normas, escalas y sesgos en BF16 para minimizar la perdida de fidelidad respecto al original.

El modelo base pertenece a la familia Qwen3 (etiqueta `qwen3` en el repo) con 32B de parametros y una ventana de contexto de 32K segun la tabla de hardware de la model card. Este artefacto ocupa 34,81 GB en disco y esta pensado para Mac con memoria unificada de 64 GB o superior, donde el BF16 completo no cabria con holgura para inferir a 32K de contexto.

Su relevancia actual es practica: permite ejecutar en portatiles y estaciones de trabajo Apple Silicon un modelo de 32B de la familia Qwen3 con una divergencia KL media de 0,001346 frente al BF16 de referencia en WikiText-2 y un 98,54% de acuerdo top-1, lo que lo situa muy cerca del modelo original en calidad de generacion mientras reduce el peso del checkpoint a la mitad del BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3 (segun etiqueta del repo); no se detalla en la info disponible si es MoE |
| Parametros totales | ~32B indicado en el nombre del modelo; el recuento exacto no esta disponible |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 8-bit affine (grupo g=64), con normas, escalas y sesgos en BF16; existe version MLX 4-bit (OBS) del mismo base |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx` |

## Arquitectura y entrenamiento
El artefacto es una cuantizacion post-entrenamiento del checkpoint `adventists-ai/Sophon-Realtime-32B-Flash-BF16`, que sigue la arquitectura de la familia Qwen3 segun las etiquetas del repositorio. La cuantizacion aplicada por Xylolabs usa 8 bits por peso con agrupacion de 64 elementos (8-bit affine g=64) y conserva en BF16 las normas, escalas y sesgos, lo que limita el error acumulado en capas sensibles. El repo ocupa 34,81 GB, aproximadamente la mitad de lo que ocuparia un checkpoint BF16 equivalente.

No se documenta en la informacion disponible el proceso de entrenamiento del modelo base: no hay datos sobre numero de tokens, composicion del dataset, uso de RLHF, DPO ni fases de razonamiento extendido. Tampoco se describe el uso de tecnicas como decodificacion especulativa o atencion lineal. La unica caracterizacion tecnica cuantitativa que acompaña a la publicacion es la tabla de fidelidad frente al BF16 de referencia, medida como divergencia KL media y acuerdo top-1 en WikiText-2 y prosa reservada.

## Capacidades
- Generacion de texto conversacional y base, dado que el pipeline declarado es `text-generation` y el checkpoint se etiqueta como `conversational`.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3; no se detalla en la info disponible que capacidades concretas estan verificadas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el autor no lista idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Integracion con `mlx-lm` para inferencia en Apple Silicon mediante `mlx_lm.generate`.

## Casos de uso
- Generacion de texto en local en MacBook Pro o Mac Studio de 64 GB o mas de memoria unificada: el checkpoint de 34,81 GB cabe en memoria unificada y permite inferir con contexto de 32K sin GPU dedicada, cubriendo escenarios de asistente personal, redaccion y chat local con privacidad total.
- Sustitucion del BF16 en pipelines de investigacion sobre Apple Silicon: la divergencia KL de 0,001346 y el 98,54% de acuerdo top-1 frente al BF16 lo hacen adecuado para evaluaciones reproducibles cuando no se dispone de memoria para el original.
- Servicios de asistente conversacional de larga duracion: con 32K de contexto el modelo puede mantener historiales extensos de conversacion para atencion al cliente o soporte interno desplegado en estaciones de trabajo Apple.
- Prototipado de agentes y herramientas antes de pasar a produccion en GPU: el desarrollador puede probar prompt, herramientas y cadenas multi-paso en su Mac con un checkpoint cercano al modelo de produccion antes de portarlo a un despliegue con vLLM o TGI.
- Analisis y resumen de documentos largos: los 32K de contexto permiten procesar informes, contratos o articulos completos en una sola pasada para resumen, extraccion de campos y preguntas y respuestas sobre el documento.
- Generacion de codigo en flujos locales: al estar basado en la familia Qwen3 y soportar `mlx-lm`, encaja en editores y agentes de programacion que se ejecutan en la maquina del usuario sin enviar codigo a un proveedor externo.
- Evaluacion de esquemas de cuantizacion: sirve como referencia fidelidad-eficiencia al comparar la variante 8-bit (KL 0,001346) con la 4-bit OBS (KL 0,019234) en un mismo conjunto de pruebas.

## Benchmarks y rendimiento
La model card publica unicamente metricas de fidelidad de la cuantizacion frente al BF16 de referencia, no resultados de tareas (MMLU, HumanEval, GSM8K, etc.).

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (affine g=64) | 34,81 GB | 0,001346 | 98,54% | 0,000927 | 98,88% |
| Xylolabs MLX 4-bit (OBS) | 18,98 GB | 0,019234 | 94,64% | 0,013142 | 95,30% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Memoria unificada: 64 GB minimo para el checkpoint 8-bit a 32K de contexto (MacBook Pro / Mac Studio); 128 GB (Mac Studio) y 256 GB (Mac Studio Ultra) son configuraciones indicadas por el autor para el mismo checkpoint.
- Peso en disco: 34,81 GB, lo que corresponde aproximadamente a 32B parametros a 8 bits mas normas y escalas en BF16.
- GPU dedicadas (A100, H100, RTX 4090): el artefacto esta en formato MLX, orientado a Apple Silicon y no a CUDA; para GPU NVIDIA seria preferible el checkpoint BF16 original o una cuantizacion GGUF/AWQ, no disponibles en esta publicacion.
- Cabe en GPU de consumo: no aplica a GPU NVIDIA; en Apple Silicon necesita al menos 64 GB de memoria unificada, por encima de la configuracion tipica de un MacBook Air.
- Despliegue: `mlx-lm` (comando `mlx_lm.generate`); el autor no indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Observaciones |
|---|---|---|---|---|---|
| Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit | ~32B | 32K | MLX safetensors 8-bit, Apple Silicon | Apache 2.0 | KL 0,001346 y 98,54% top-1 frente a BF16 |
| Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit | ~32B | 32K | MLX safetensors 4-bit (OBS), Apple Silicon | Apache 2.0 | 18,98 GB; KL 0,019234 y 94,64% top-1 |
| adventists-ai/Sophon-Realtime-32B-Flash-BF16 | ~32B | no disponible | BF16 | no disponible en la info | Referencia de fidelidad; mayor peso en memoria |
| Otros modelos de 32B de la familia Qwen3 | ~32B | no disponible | multiples | diversas | No disponibles datos concretos en la informacion proporcionada |

No se dispone de comparativas frente a modelos de la misma categoria con resultados de tareas publicados en la informacion proporcionada.

## Limitaciones y advertencias
- Es un artefacto de cuantizacion: aunque la fidelidad medida es alta (KL 0,001346, 98,54% top-1), existe una degradacion no nula frente al BF16 que puede notarse en tareas sensibles al detalle.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el autor no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: no evaluado en la model card; debe asumirse el comportamiento tipico de un modelo de lenguaje de 32B sin datos especificos.
- Idiomas: el autor no declara idiomas soportados, por lo que no hay garantia de cobertura multilingue verificada.
- Contexto: 32K declarados en la tabla de hardware; no se indica si la ventana fue validada en pruebas de agujas en un pajar.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribucion y avisos; conviene verificar las condiciones del modelo base BF16 de adventists-ai, cuya licencia no aparece en la informacion proporcionada.
- Formato y plataforma: al ser MLX, no es portable directamente a CUDA; requiere convertir o usar otro checkpoint para GPU NVIDIA.
- Erratas en la documentacion del autor: la model card indica "8-bit afines" (affine) y la seccion "Slowstart" contiene texto que parece incompleto; conviene contrastar con BENCHMARKS.md del repo.
- Almacenamiento: el repo ocupa 34,81 GB, lo que exige planificar espacio en disco y ancho de banda de descarga.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-8bit
- Modelo base BF16: https://huggingface.co/adventists-ai/Sophon-Realtime-32B-Flash-BF16
- Variante MLX 4-bit (OBS): https://huggingface.co/Xylolabs/Sophon-Realtime-32B-Flash-MLX-4bit
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/sophon-realtime-32b-flash-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio (referenciado en la model card como `./BENCHMARKS.md`): no disponible como URL directa en la informacion proporcionada.
