# Xylolabs/granite-3.0-8b-base-MLX-8bit

## Resumen

Xylolabs/granite-3.0-8b-base-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo base ibm-granite/granite-3.0-8b-base de IBM, publicada por Xylolabs. Se trata de un modelo de generacion de texto de tipo base (no afinado para instrucciones ni chat), orientado a ejecucion en Apple Silicon mediante la libreria MLX y su herramienta mlx-lm. El repositorio ocupa 8,7 GB y los pesos se distribuyen en safetensors cuantizados, con una divergencia KL media de 0,000809 frente a la referencia BF16 en WikiText-2 y un 98,28 % de acuerdo en el token top-1.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local en Mac con una perdida de calidad minima respecto al modelo original en BF16, manteniendo la licencia Apache 2.0. El modelo base subyacente es un transformer denso de aproximadamente 8.000 millones de parametros, con una ventana de contexto que la model card de esta cuantizacion documenta hasta 32K tokens en configuraciones de memoria unificada de 24 GB o superiores.

Al ser una cuantizacion derivada, sus capacidades efectivas son las del modelo base de IBM: generacion de texto autoregresiva y punto de partida para fine-tuning, sin plantilla de chat ni modo de razonamiento explicitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de ibm-granite/granite-3.0-8b-base) |
| Parametros totales | Aproximadamente 8.000 millones (modelo base); recuento del repo sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens segun la model card (8K en equipos de 16 GB de memoria unificada) |
| Tipos de cuantizacion | 8 bits afina (grupo g=64, normas/escalas/sesgos en BF16); existe variante 4 bits OBS del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base de IBM Granite 3.0 de 8B: un transformer denso de decodificador con atencion causal, sin mezcla de expertos. Esta publicacion no reentrena el modelo, sino que aplica una cuantizacion de 8 bits con esquema afina y tamano de grupo de 64, manteniendo las normas, escalas y sesgos en BF16 para reducir el error de cuantizacion. El resultado son 8,68 GB de pesos, frente a los 5,99 GB de la variante de 4 bits OBS del mismo autor.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La model card de esta cuantizacion unicamente documenta la evaluacion de fidelidad frente a la referencia BF16 mediante divergencia KL media y acuerdo top-1 sobre WikiText-2 y prosa reservada.

## Capacidades

- Generacion de texto autoregresiva en modo base, sin plantilla de chat ni instrucciones.
- Punto de partida para fine-tuning supervisado y ajuste de tareas especificas.
- Generacion de codigo y texto tecnico como capacidad heredada del modelo base.
- Razonamiento y matematicas en grado variable, sin modo de pensamiento explicito.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Generacion de texto local en Mac: ejecutar el modelo con mlx_lm.generate sobre Apple Silicon permite prototipar generacion de texto sin GPU dedicada, aprovechando la memoria unificada y la ventana de hasta 32K tokens en equipos de 24 GB o mas.
- Fine-tuning de dominio: al ser un modelo base con licencia Apache 2.0, se puede adaptar con LoRA o ajuste completo a tareas de clasificacion, resumen o extraccion sobre corpus propios antes de cuantizar o desplegar.
- Completado de codigo y documentacion tecnica: el modelo base de 8B puede emplearse en pipelines de autocompletado o generacion de documentacion, siempre que se valide la calidad en el dominio concreto.
- Evaluacion de cuantizacion: este repositorio sirve como referencia de 8 bits para comparar fidelidad frente a la variante de 4 bits OBS del mismo autor, con metricas KL y top-1 ya publicadas.
- Procesamiento por lotes en local: para tareas de generacion masiva sin requisitos de baja latencia, el modelo cabe en 8,68 GB y puede ejecutarse en Mac mini o MacBook Air de 16 GB con contexto reducido a 8K.
- Base para asistentes especializados: combinado con un ajuste posterior y una plantilla de chat propia, puede convertirse en la base de un asistente de dominio ejecutado integramente en el portatil del desarrollador.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas como MMLU o HumanEval.

| Modelo | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,68 GB | 0,000809 | 98,28 % | 0,000948 | 98,11 % |
| Xylolabs MLX 4-bit (OBS) | 5,99 GB | 0,024944 | 92,05 % | 0,020731 | 91,77 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 8,68 GB de pesos en 8 bits; con overhead de ejecucion, la model card recomienda 16 GB para contexto de 8K y 24 GB o mas para contexto de 32K.
- GPU recomendadas: Apple Silicon con memoria unificada de 16 GB o superior (MacBook Air, Mac mini, MacBook Pro, Mac Studio, Mac Studio Ultra).
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no se documenta soporte para GPU NVIDIA en esta publicacion, que depende de MLX.
- Opciones de despliegue: mlx-lm (mlx_lm.generate), con guia de ejecucion en el Model Zoo de Xylolabs.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-base-MLX-8bit | ~8B | Hasta 32K | MLX safetensors 8 bits | Apache 2.0 | Cuantizacion 8 bits, KL 0,000809 en WikiText-2 |
| Xylolabs/granite-3.0-8b-base-MLX-4bit | ~8B | Hasta 32K | MLX safetensors 4 bits OBS | Apache 2.0 | 5,99 GB, KL 0,024944 en WikiText-2 |
| ibm-granite/granite-3.0-8b-base | ~8B | No disponible en esta ficha | Safetensors BF16 | Apache 2.0 | Modelo base original de IBM, referencia de calidad |

## Limitaciones y advertencias

- Es un modelo base, no afinado para instrucciones: no responde de forma fiable a formatos de chat ni a peticiones directas sin ajuste previo o plantilla adecuada.
- La cuantizacion introduce una perdida medible de fidelidad frente a BF16, aunque pequena en 8 bits (KL 0,000809 en WikiText-2).
- El repositorio depende de MLX y esta orientado a Apple Silicon; no es directamente desplegable en vLLM, TGI o llama.cpp sin conversion.
- No se documentan idiomas soportados ni sesgos conocidos en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 8B sin ajuste; requiere validacion en produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de IBM.
- El recuento de parametros del repositorio no esta verificado; el tamano de pesos (8,68 GB) es el dato fiable para planificar memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Variante 4 bits: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-base-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
