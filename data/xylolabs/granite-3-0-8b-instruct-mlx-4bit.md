# Xylolabs/granite-3.0-8b-instruct-MLX-4bit

## Resumen

Xylolabs/granite-3.0-8b-instruct-MLX-4bit es una cuantizacion de 4 bits del modelo IBM granite-3.0-8b-instruct, empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base es un transformer denso de 8.170.848.256 parametros desarrollado por IBM, orientado a generacion de texto, conversacion e instrucciones, con licencia Apache 2.0. Esta version concreta la publica Xylolabs, un tercero que aplica calibracion Hessian OBS (Optimal Brain Surgeon) con precision mixta de 4/6/8 bits y evalua la divergencia KL frente a la referencia BF16.

La relevancia de esta ficha esta en el empaquetado: permite ejecutar un modelo de 8B en Macs con memoria unificada de 16 GB manteniendo una ventana de contexto de 32K, algo que la version BF16 no permite en ese hardware. El repositorio ocupa 6,0 GB y la cuantizacion 4-bit mide 5,99 GB, frente a los 8,68 GB de la variante 8-bit del mismo autor.

No se dispone de informacion sobre la composicion del dataset de entrenamiento original, los idiomas soportados ni los resultados de benchmarks del modelo base en la informacion proporcionada; esta ficha se limita a lo documentado en la model card de la cuantizacion y a los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base IBM granite-3.0-8b-instruct) |
| Parametros totales | 8.170.848.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit OBS con precision mixta 4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La cuantizacion parte del checkpoint `5af56291` de ibm-granite/granite-3.0-8b-instruct, un transformer denso de 8,17 mil millones de parametros. Sobre ese checkpoint, Xylolabs aplica una cuantizacion de 4 bits con calibracion Hessian OBS, que asigna precision mixta de 4, 6 y 8 bits segun la sensibilidad de cada capa, manteniendo las normas, escalas y sesgos en BF16. El grupo de cuantizacion es de 64 (g=64) y el resultado se empaqueta para la libreria MLX de Apple.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por RLHF, DPO u otras etapas de alineamiento. Tampoco se detallan innovaciones de arquitectura mas alla de lo implicito en el modelo IBM. La unica innovacion documentada de esta publicacion es el propio esquema de cuantizacion y su evaluacion: divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruct.
- Razonamiento y respuesta a instrucciones (modelo etiquetado como instruct).
- Generacion de codigo y matematicas: capacidad esperada del modelo base, aunque no se documentan benchmarks en la informacion disponible.
- Tool calling y function calling: no confirmado en la model card de esta cuantizacion.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; la model card no lista idiomas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto en equipos con 16 GB de memoria unificada, sin depender de la nube ni de GPU dedicadas.
- Prototipado rapido en portatiles Apple Silicon: con `mlx_lm.generate` se puede levantar un endpoint de generacion en un MacBook Air o Mac mini de 16 GB, lo que facilita iterar sobre prompts e integraciones antes de pasar a produccion en servidor.
- Generacion de codigo en editores y CLI: al ser un modelo instruct de 8B, encaja en asistentes de autocompletado y explicacion de codigo que corren en local, con la ventaja de no enviar codigo propietario a terceros.
- Procesamiento de documentos largos: la ventana de 32K permite resumir, extraer entidades o responder preguntas sobre contratos, informes o articulos que no caben en modelos de contexto corto.
- Educacion y tutoria offline: despliegue en aulas o entornos sin conectividad donde se necesita un modelo de instrucciones con licencia permisiva y sin coste por token.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de la cuantizacion 4-bit frente a la 8-bit del mismo autor en tareas reales, dado que la model card publica metricas KL y top-1.
- Investigacion sobre cuantizacion: el esquema OBS con precision mixta y su evaluacion KL sirven como caso de estudio para quienes investigan tecnicas de compresion de modelos.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Se reproducen a continuacion los datos disponibles.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine 8-bit g=64, BF16) | 8,68 GB | 0,001185 | 98,24% | 0,001221 | 97,99% |
| MLX 4-bit OBS (4/6/8-bit mixto, g=64, BF16) | 5,99 GB | 0,032784 | 92,45% | 0,026210 | 91,43% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: la cuantizacion 4-bit ocupa 5,99 GB de pesos; con overhead de contexto y runtime, la model card indica que cabe en 16 GB de memoria unificada con 32K de contexto.
- Hardware validado segun la model card: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 o 256 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta pensado para Apple Silicon y no se documenta soporte en CUDA.
- Cabe en consumer GPU: no disponible para GPU NVIDIA/AMD; en Apple Silicon consumer (16 GB) si cabe.
- Opciones de despliegue: `mlx_lm.generate` (documentado en la model card); otras herramientas MLX como `mlx_lm.server` no se mencionan explicitamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-MLX-4bit | 8,17B | 32K | 4-bit OBS MLX (5,99 GB) | apache-2.0 | Hugging Face, 0 descargas |
| Xylolabs/granite-3.0-8b-instruct-MLX-8bit | 8,17B | 32K | 8-bit affine MLX (8,68 GB) | apache-2.0 | Hugging Face |
| ibm-granite/granite-3.0-8b-instruct (BF16) | 8,17B | 32K | BF16 | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo frente a otras familias de modelos de 8B en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: el acuerdo top-1 frente a BF16 cae al 92,45% en WikiText-2 y al 91,43% en prosa reservada, con KL media de 0,032784 y 0,026210 respectivamente; en tareas sensibles a tokens exactos (codigo, matematicas) el impacto puede ser mayor.
- Solo Apple Silicon: el formato MLX no es portable a CUDA ni a CPU generica; quien no tenga hardware Apple no puede usar esta version.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- Sesgos y alucinaciones del modelo base: no documentados en la informacion disponible; deben asumirse los riesgos habituales de un modelo instruct de 8B.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento fuera del ingles es incierto.
- Tool calling y modo agente: no confirmados para esta cuantizacion; conviene validarlos antes de usarlos en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base IBM y citar adecuadamente.
- Fecha de publicacion atipica (2026-12-03) en los metadatos; conviene contrastar la vigencia del repositorio antes de integrarlo en un pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-8bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
