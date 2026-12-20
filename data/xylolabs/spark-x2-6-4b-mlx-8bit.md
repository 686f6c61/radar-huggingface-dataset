# Xylolabs/Spark-X2.6-4B-MLX-8bit

## Resumen

Spark-X2.6-4B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria ml-explore/mlx-lm. El modelo esta orientado a generacion de texto y conversacion, con una ventana de contexto de 32K tokens segun la tabla de hardware de la model card.

La ficha se centra en la version cuantizada: cuantizacion afin de 8 bits con grupo de 64, manteniendo normas, escalas y sesgos en BF16. El repositorio ocupa 4,4 GB y la model card reporta una divergencia KL media de 0,008919 y un acuerdo top-1 del 96,30 % frente a la referencia BF16 en WikiText-2, lo que indica una degradacion muy baja respecto al modelo original.

Es relevante para desarrolladores que necesitan ejecutar un modelo de 4B en local en Macs con memoria unificada de 16 GB o superior, con una alternativa de 4 bits (2,4 GB) para entornos mas restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag de la model card indica `spark2_5`, sin detalle de arquitectura) |
| Parametros totales | no disponible (el identificador del modelo indica 4B; el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits afin con grupo de 64 (normas, escalas y sesgos en BF16); existe variante de 4 bits OBS publicada por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`, `custom_code`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base XHToken/Spark-X2.6-4B en la informacion proporcionada: no se detalla si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o cabezas de atencion. El tag `spark2_5` sugiere una familia o version de arquitectura propia del autor, pero no se aporta descripcion tecnica.

Tampoco hay datos sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica informacion tecnica disponible corresponde al proceso de cuantizacion: cuantizacion afin de 8 bits con tamano de grupo 64, con normas, escalas y sesgos mantenidos en BF16, evaluada mediante divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y prosa reservada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Ventana de contexto de 32K tokens, adecuada para conversaciones largas y documentos extensos.
- Ejecucion nativa en Apple Silicon mediante MLX (`mlx_lm.generate`).
- Soporte de cuantizacion en 8 bits y 4 bits para distintos presupuestos de memoria.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto ejecutandose integramente en un MacBook Air o Mac mini de 16 GB de memoria unificada, sin conexion a servicios externos.
- Generacion de texto en aplicaciones de escritorio para macOS: mediante `mlx_lm` se integra en apps nativas que requieren inferencia local con baja latencia y sin dependencias de red.
- Prototipado de pipelines de generacion de texto: la version de 8 bits con 96,30 % de acuerdo top-1 frente a BF16 permite validar flujos de trabajo con una fidelidad cercana al modelo original antes de desplegar en produccion.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir, extraer informacion o responder preguntas sobre documentos extensos en un solo paso.
- Entornos con memoria limitada: la variante de 4 bits (2,4 GB) del mismo autor permite ejecutar el modelo en equipos con menos memoria unificada, a costa de una mayor divergencia (KL de 0,125647 en WikiText-2).
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de fidelidad (KL y top-1) frente a BF16, util para decidir entre 8 y 4 bits segun requisitos de calidad y memoria.
- Inferencia offline y privacidad: al ejecutarse localmente en Apple Silicon, es adecuado para casos donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16 (divergencia KL media y acuerdo top-1 en WikiText-2 y prosa reservada):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afin g=64, BF16 en normas/escalas/sesgos) | 4,37 GB | 0,008919 | 96,30 % | 0,002754 | 97,61 % |
| Xylolabs MLX 4-bit (OBS) | 2,4 GB | 0,125648 | 84,17 % | 0,061266 | 87,44 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a un archivo `BENCHMARKS.md` del repositorio para la comparativa completa.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,37 GB de pesos en 8 bits; la model card indica que cabe en Macs con 16 GB de memoria unificada o superior.
- Hardware soportado segun la model card: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra, con configuraciones de 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada, todas con contexto de 32K.
- GPU consumer: orientado a Apple Silicon (MLX); no se indica soporte para GPUs NVIDIA/AMD en esta version.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Spark-X2.6-4B-MLX-8bit --prompt "Hello"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Spark-X2.6-4B-MLX-8bit | 4B (segun identificador, no verificado) | 32K | MLX 8-bit | Apache 2.0 | KL 0,008919 en WikiText-2; 4,37 GB |
| Xylolabs/Spark-X2.6-4B-MLX-4bit | 4B (segun identificador, no verificado) | 32K (no confirmado) | MLX 4-bit (OBS) | Apache 2.0 | KL 0,125648 en WikiText-2; 2,4 GB |
| XHToken/Spark-X2.6-4B (base) | no disponible | no disponible | BF16 (referencia) | no disponible | Modelo base del que derivan las cuantizaciones |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; como modelo de generacion de texto, cabe esperar riesgo de alucinacion no cuantificado.
- Limitaciones de contexto o idioma: el contexto maximo documentado es de 32K tokens; no se especifican idiomas soportados, por lo que el rendimiento fuera del idioma principal del modelo base es desconocido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base XHToken/Spark-X2.6-4B, que no se detalla en la informacion disponible.
- La cuantizacion de 8 bits introduce una degradacion medible (KL 0,008919 en WikiText-2, 96,30 % de acuerdo top-1); para tareas sensibles a la precision conviene validar contra el modelo BF16.
- El modelo requiere `custom_code` y la libreria MLX; no es directamente portable a otros runtimes sin conversion.
- El recuento de parametros no esta verificado; el tamano de 4B proviene del identificador del modelo y no debe usarse para inferir VRAM ni rendimiento.
- Solo se documenta ejecucion en Apple Silicon; el soporte en otras plataformas no esta disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-8bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Variante 4 bits: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/spark-x2.6-4b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
