# Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit

## Resumen
Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Qwen/Qwen2.5-14B-Instruct, desarrollado por Xylolabs. Su objetivo es permitir la ejecucion de un modelo de 14.000 millones de parametros en equipos Mac con memoria unificada desde 16 GB, reduciendo el peso de los pesos a 8,54 GB frente a los 15,69 GB de la variante 8-bit de la misma familia.

La cuantizacion emplea precision mixta a nivel de grupo (4, 6 y 8 bits con escala de grupo g=64) y mantiene en BF16 las normas, escalas y sesgos. Segun los datos de la model card, el error KL medio frente a la referencia BF16 es de 0,070 en WikiText-2 y 0,021 en texto reservado, con una coincidencia top-1 del 90,07% y del 94,17% respectivamente.

Es relevante para quienes despliegan el modelo Qwen2.5-14B-Instruct en local sobre macOS sin GPU dedicada, ya que MLX aprovecha directamente la memoria unificada y la libreria mlx-lm ofrece una via directa de ejecucion. El modelo conserva la licencia Apache 2.0 del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: Qwen2.5-14B-Instruct) |
| Parametros totales | 14B (modelo base; recuento no verificado en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32K segun la model card (8K en 16 GB de memoria unificada) |
| Tipos de cuantizacion | 4-bit MLX con precision mixta (4/6/8-bit, grupo affine g=64), normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), biblioteca mlx |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento del transformer denso Qwen2.5-14B-Instruct, no un modelo entrenado desde cero. La cuantizacion se realizo con la libreria MLX y tecnica de cuantizacion por observacion (OBS) con precision mixta: la mayor parte de los pesos usa 4 bits, con algunas capas o grupos en 6 y 8 bits para preservar la fidelidad, y los parametros de normalizacion, escalas y sesgos permanecen en BF16.

La model card no detalla los datos de entrenamiento ni el proceso de alineacion del modelo base; dicha informacion corresponde a la ficha del modelo original Qwen/Qwen2.5-14B-Instruct. No se mencionan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto coherente y conversacional en formato instruct (pipeline text-generation, conversational).
- Razonamiento de multiples pasos, matemáticas y generacion de codigo heredadas del modelo base Qwen2.5-14B-Instruct.
- Capacidad de seguimiento de instrucciones y conversacion multi-turno.
- Soporte de contexto largo (hasta 32K con al menos 24 GB de memoria unificada).
- Capacidades multilingues: la model card no las enumera; dependen del modelo base.
- No se declaran capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso
- Ejecucion local en un MacBook Air o Mac mini de 16 GB: la cuantizacion 4-bit de 8,54 GB permite cargar el modelo con hasta 8K de contexto, adecuado para asistentes personales y pruebas de integracion.
- Asistente de codigo offline: el modelo hereda la capacidad de generar y explicar codigo de Qwen2.5-14B-Instruct, y puede ejecutarse en un MacBook Pro con 24 GB o mas sin conexion a servicios en la nube.
- Procesamiento de documentos largos: con 32K de contexto en equipos de 24 GB o superiores, permite resumir y analizar documentos extensos en local.
- Chat multi-turno para prototipado: la ejecucion con mlx_lm.generate ofrece una via rapida para validar prompts en macOS antes de mover el modelo a produccion.
- Validacion de reemplazo de modelos mayores: al comparar la salida frente a la variante 8-bit (KL y top-1 documentados), permite decidir en una estacion Mac si la perdida de fidelidad es aceptable para una tarea dada.
- Documentacion y generacion de textos tecnicos: el modelo instruct puede redactar documentacion o informe internamente en un entorno sin GPU dedicada y sin exposicion de datos.

## Benchmarks y rendimiento
Los unicos datos publicados en la model card son metricas de fidelidad frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Texto reservado KL | Texto reservado top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS attn | 8,54 GB | 0,070046 | 90,07% | 0,020581 | 94,17% |
| Xylolabs MLX 8-bit | 15,69 GB | 0,001753 | 97,45% | 0,000887 | 98,16% |

## Requisitos de hardware
- Memoria unificada minima: 16 GB para el modelo 4-bit con 8K de contexto.
- Recomendado: 24 GB o mas para aprovechar los 32K de contexto.
- Compatible con MacBook Air (16 GB), Mac mini (16/24/48 GB), MacBook Pro (24/36/48/64 GB), Mac Studio (64/128 GB) y Mac Studio Ultra (256 GB).
- No es un formato para GPU dedicada (NVIDIA/AMD): esta pensado para Apple Silicon con MLX.
- Despliegue: mlx_lm (`mlx_lm.generate --model Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit --prompt "Hello"`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato/tamano | Contexto | Resultado de fidelidad | Licencia |
|---|---|---|---|---|---|
| Este modelo (Xylolabs MLX 4-bit) | 14B | MLX safetensors 4-bit, 8,54 GB | Hasta 32K (8K en 16 GB) | KL WikiText-2 0,070; top-1 90,07% | Apache 2.0 |
| Xylolabs MLX 8-bit | 14B | MLX 8-bit, 15,69 GB | Hasta 32K | KL 0,00175; top-1 97,45% | Apache 2.0 |
| Qwen/Qwen2.5-14B-Instruct (BF16) | 14B | BF16 | Hasta 32K segun modelo base | Referencia | Apache 2.0 |

No se dispone en la informacion proporcionada de comparativas con otras cuantizaciones externas (GGUF de terceros, etc.).

## Limitaciones y advertencias
- La cuantizacion 4-bit introduce perdida de fidelidad medible: KL 0,070 y top-1 90,07% en WikiText-2 frente a BF16. Para tareas sensibles o de codigo puede preferirse la variante 8-bit.
- Riesgo de alucinacion: inherente al modelo base; no se documenta ningun mitigante adicional en la cuantizacion.
- En equipos de 16 GB de memoria unificada el contexto queda limitado a 8K, por debajo de los 32K del modelo base.
- La model card no especifica idiomas soportados ni cobertura de capacidades como tool calling o agentes; deben verificarse contra el modelo base.
- El formato es exclusivo de Apple Silicon (MLX); no es directamente desplegable en vLLM, llama.cpp o TGI.
- El recuento de parametros del repositorio no esta verificado; el dato de 14B proviene del nombre y del modelo base.
- Licencia Apache 2.0, sin restricciones adicionales declaradas para uso comercial, aunque conviene verificar los terminos del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit/blob/main/BENCHMARKS.md
