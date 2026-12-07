# Xylolabs/granite-3.0-8b-base-MLX-8bit

## Resumen

Xylolabs/granite-3.0-8b-base-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo base ibm-granite/granite-3.0-8b-base de IBM, publicada por Xylolabs. El objetivo es ofrecer una version del modelo de 8.170 millones de parametros que pueda ejecutarse de forma eficiente en Apple Silicon, aprovechando el framework MLX de Apple y reduciendo el peso del repositorio a 8,7 GB frente al original en BF16.

El modelo subyacente es un transformer decoder-only de tipo denso (no MoE) entrenado por IBM con licencia Apache 2.0. Al ser la variante *base* y no la *instruct*, no incorpora ajuste por instrucciones ni plantilla de chat: esta pensado como punto de partida para fine-tuning o para generacion de texto sin formato conversacional.

La relevancia de esta ficha radica en que combina tres elementos: un modelo abierto de IBM con licencia permisiva, una cuantizacion de 8 bits con perdida de calidad muy baja (KL de 0,000809 frente al BF16 en WikiText-2) y un formato nativo para Mac. Es una opcion realista para desarrollo local en portatiles y equipos de sobremesa de Apple sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base, sin instruct) |
| Parametros totales | 8.170.835.968 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card; 8K en equipos de 16 GB) |
| Tipos de cuantizacion | 8-bit affine con grupo de 64, normas/escalas/sesgos en BF16; existe variante 4-bit OBS del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La cuantizacion se aplica sobre el modelo base de IBM, un transformer decoder-only denso de 8.170 millones de parametros. Xylolabs emplea cuantizacion afin de 8 bits con tamano de grupo 64, manteniendo las normas, escalas y sesgos en BF16 para preservar la estabilidad numerica. El resultado ocupa 8,68 GB en disco, frente a los 5,99 GB de la variante 4-bit OBS del mismo autor.

La model card no detalla el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si documenta es la evaluacion de la cuantizacion: divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada. La variante 8-bit alcanza 0,000809 de KL y 98,28 % de acuerdo top-1 en WikiText-2, y 0,000948 de KL con 98,11 % top-1 en el conjunto reservado, valores que indican una perdida practicamente despreciable. La variante 4-bit, en cambio, sube a 0,0249 de KL y baja a 92,05 % top-1 en WikiText-2.

La innovacion tecnica destacable es el uso de calibracion Hessian OBS en la variante 4-bit (no en la 8-bit, que usa cuantizacion afin estandar) y una evaluacion de calidad basada en KL frente a BF16 en lugar de solo en benchmarks de tarea, lo que permite comparar cuantizaciones con una metrica mas fina.

## Capacidades

- Generacion de texto autoregresiva sin instrucciones: al ser un modelo *base*, completa texto, no responde a ordenes.
- Razonamiento y conocimiento general heredados del modelo IBM Granite 3.0 (sin datos de benchmark en la informacion disponible).
- Generacion de codigo y matematicas: capacidad esperable del modelo base, aunque no se aportan evaluaciones especificas.
- Punto de partida para fine-tuning: al no estar alineado, es adecuado para ajuste supervisado o DPO posterior.
- Capacidades multilingues: no disponible en la model card.
- Tool calling / function calling: no documentado para esta variante base.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook con 16 GB de memoria unificada para generar texto y validar prompts antes de pasar a produccion, gracias a que la cuantizacion 8-bit cabe en 8,68 GB y deja margen para el contexto.
- Fine-tuning sobre dominio especifico: usar el modelo base cuantizado como referencia de evaluacion o como punto de partida para un ajuste supervisado en tareas de clasificacion, extraccion o generacion de resumenes, aprovechando la licencia Apache 2.0.
- Generacion de texto en pipelines de datos: completar o aumentar corpus de entrenamiento en local sin enviar datos a la nube, con contexto de hasta 32K tokens en equipos de 24 GB o mas.
- Evaluacion comparativa de cuantizaciones: emplear la variante 8-bit como referencia casi BF16 (KL de 0,0008) para medir el impacto de otras cuantizaciones mas agresivas en tareas propias.
- Desarrollo de asistentes de codigo offline: integrar el modelo en editores o scripts locales para autocompletado de fragmentos, aceptando que al ser base requiere ingenieria de prompt cuidadosa.
- Investigacion en eficiencia: estudiar el comportamiento de la cuantizacion afin 8-bit con grupo 64 en Apple Silicon midiendo throughput y calidad frente al modelo original.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion, no benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.).

| Metrica | 8-bit | 4-bit OBS |
|---|---:|---:|
| Tamano | 8,68 GB | 5,99 GB |
| WikiText-2 KL | 0,000809 | 0,024944 |
| WikiText-2 top-1 | 98,28 % | 92,05 % |
| Held-out KL | 0,000948 | 0,020731 |
| Held-out top-1 | 98,11 % | 91,77 % |

No se han publicado resultados de benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 8,68 GB de pesos mas overhead de contexto; la model card indica 16 GB para contexto de 8K y 24 GB o mas para 32K.
- Equipos validados en la model card: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con memoria unificada de 16, 24, 36, 48, 64, 128 y 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, el formato MLX esta pensado para Apple Silicon; para CUDA habria que usar el modelo original o una cuantizacion GGUF/AWQ equivalente.
- Cabe en GPU consumer: si, en cualquier Mac con 16 GB o mas de memoria unificada.
- Despliegue: `mlx_lm.generate` (CLI) o la libreria `mlx-lm` en Python; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs granite-3.0-8b-base-MLX-8bit | 8,17B | 32K | MLX safetensors 8-bit | Apache 2.0 | KL 0,0008 vs BF16 |
| Xylolabs granite-3.0-8b-base-MLX-4bit | 8,17B | 32K | MLX safetensors 4-bit | Apache 2.0 | 5,99 GB, KL 0,0249 |
| ibm-granite/granite-3.0-8b-base | 8,17B | 32K (segun modelo original) | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar |
| ibm-granite/granite-3.0-8b-instruct | 8,17B | 32K | safetensors | Apache 2.0 | Variante alineada para chat |

No se dispone de datos de benchmarks de tarea para comparar rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo *base*: no sigue instrucciones ni mantiene formato conversacional; usarlo como asistente requiere fine-tuning o prompts de completado muy cuidados.
- No hay datos publicados sobre sesgos, composicion del dataset ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin alineacion, la probabilidad de generar contenido incorrecto con tono seguro es mayor.
- Idiomas soportados no documentados; el rendimiento en castellano no esta verificado.
- El contexto de 32K solo es alcanzable con 24 GB o mas de memoria unificada; en equipos de 16 GB se limita a 8K.
- Formato MLX exclusivo para Apple Silicon; no es portable a CUDA sin reconvertir.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base de IBM por si hubiera terminos adicionales en la version original.
- Repositorio con muy pocas descargas (58) y sin likes: no hay validacion comunitaria amplia de esta cuantizacion concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-8bit
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-8bit/blob/main/BENCHMARKS.md
