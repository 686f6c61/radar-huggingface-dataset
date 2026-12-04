# Xylolabs/Spark-X2.6-4B-MLX-8bit

## Resumen

Spark-X2.6-4B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs. El modelo esta pensado para ejecutarse en Apple Silicon mediante la libreria MLX, y resuelve el problema de desplegar un modelo de 4.112 millones de parametros en equipos con memoria unificada limitada sin renunciar a una fidelidad numerica alta respecto al original en BF16.

La cuantizacion emplea un esquema affine de 8 bits con grupos de 64 elementos, manteniendo normas, escalas y sesgos en BF16. Segun la model card, la divergencia KL media frente a la referencia BF16 en WikiText-2 es de 0,008919 con un 96,30 % de acuerdo en el token top-1, y en prosa reservada de 0,002754 con un 97,61 % de acuerdo, lo que indica una degradacion muy contenida.

El modelo base pertenece a la familia Spark2.5 segun las etiquetas de Hugging Face, con licencia Apache 2.0 y un tamano de repositorio de 4,4 GB. La ventana de contexto indicada en la model card es de 32K tokens para todas las configuraciones de hardware listadas. Es relevante para desarrolladores que quieran inferencia local en Mac con un compromiso favorable entre calidad y huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Spark2.5, transformer segun etiquetas del modelo base) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | MLX 8-bit affine (g=64, normas/escalas/sesgos en BF16); existe version MLX 4-bit OBS mixta 4/6/8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base XHToken/Spark-X2.6-4B en la informacion proporcionada. Las etiquetas de Hugging Face lo asocian a la familia spark2_5 y a la pipeline text-generation con capacidades conversacionales. El modelo base tiene 4.112 millones de parametros y una ventana de contexto de 32K tokens segun la model card de la cuantizacion. No consta si emplea atencion lineal, decodificacion especulativa ni otras innovaciones, ni se detalla la composicion del dataset de entrenamiento, el numero de tokens o si hubo fases de RLHF o DPO.

La contribucion tecnica de esta publicacion es la cuantizacion. El esquema de 8 bits usa cuantizacion affine con tamano de grupo 64 y mantiene las normas, escalas y sesgos en BF16 para preservar la estabilidad numerica. La calibracion se realizo con un metodo Hessian OBS para la variante de 4 bits, segun se indica en las actualizaciones de la model card (entrada del 2026-12-03). La evaluacion de fidelidad se hizo midiendo divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y sobre prosa reservada.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la pipeline text-generation y la etiqueta conversational.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Matematicas: no confirmado en la informacion disponible.
- Vision o audio: no disponible; no consta soporte multimodal.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se listan idiomas.
- Modo thinking: no disponible.
- Inferencia local en Apple Silicon mediante MLX y el comando `mlx_lm.generate`.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en equipos con 16 GB de memoria unificada, lo que permite mantener historiales largos sin salir del dispositivo.
- Generacion de texto en aplicaciones de escritorio para macOS: al ejecutarse con MLX sobre Apple Silicon, se integra en apps nativas sin depender de servicios en la nube, reduciendo latencia de red y costes por token.
- Prototipado e investigacion en entornos con recursos limitados: la version de 8 bits ocupa 4,37 GB, lo que permite experimentar con un modelo de 4.112 millones de parametros en un MacBook Air o Mac mini de 16 GB.
- Procesamiento de documentos largos: la ventana de 32K tokens admite resumen, extraccion y clasificacion de documentos extensos en local.
- Evaluacion de cuantizaciones: sirve como referencia practica para comparar la fidelidad de 8 bits frente a la variante de 4 bits OBS (2,40 GB) midiendo divergencia KL y acuerdo top-1.
- Despliegue de bajo coste en flotas de Mac: al tener licencia Apache 2.0, puede integrarse en productos comerciales y en estaciones de trabajo Apple sin restricciones de licencia adicionales.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K u otros).

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16) | 4,37 GB | 0,008919 | 96,30 % | 0,002754 | 97,61 % |
| MLX 4-bit OBS (mixta 4/6/8-bit, g=64, BF16) | 2,40 GB | 0,125648 | 84,17 % | 0,061266 | 87,44 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4,37 GB de pesos en 8 bits; el consumo real de memoria unificada sera mayor por el contexto KV y el runtime de MLX.
- Memoria unificada recomendada: 16 GB o superior segun la tabla de la model card; todas las configuraciones listadas (16, 24, 36, 48, 64, 128 y 256 GB) soportan 32K de contexto con la version de 8 bits.
- GPU: exclusivamente Apple Silicon (MLX). No se mencionan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 16 GB o mas (MacBook Air, Mac mini, MacBook Pro, Mac Studio).
- Opciones de despliegue: `mlx_lm.generate` de la libreria MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Spark-X2.6-4B-MLX-8bit | 4.112 M | 32K | MLX safetensors 8-bit | Apache 2.0 | Esta ficha; fidelidad alta frente a BF16 |
| Spark-X2.6-4B-MLX-4bit (Xylolabs) | 4.112 M | 32K | MLX safetensors 4-bit OBS | Apache 2.0 | 2,40 GB; mayor degradacion (KL 0,1256 en WikiText-2) |
| XHToken/Spark-X2.6-4B (base) | 4.112 M | 32K | BF16 | Apache 2.0 | Referencia de calidad; mayor huella de memoria |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con modelos de otros autores; no disponible.

## Limitaciones y advertencias

- Solo es compatible con Apple Silicon y la libreria MLX; no puede ejecutarse en GPU NVIDIA ni en CPU convencional sin conversion.
- La cuantizacion de 8 bits introduce una degradacion medible aunque pequena: 0,008919 de KL media y 96,30 % de acuerdo top-1 en WikiText-2 frente a BF16.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- No consta soporte de tool calling ni de agentes, por lo que no debe asumirse en produccion sin validacion previa.
- La model card no documenta el dataset de entrenamiento ni los datos de alineacion, lo que limita la evaluacion de sesgos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base XHToken/Spark-X2.6-4B antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-8bit
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Variante de 4 bits: https://huggingface.co/Xylolabs/Spark-X2.6-4B-MLX-4bit
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
