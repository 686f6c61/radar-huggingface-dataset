# Xylolabs/granite-3.0-8b-base-MLX-4bit

## Resumen

Granite-3.0-8b-base-MLX-4bit es una cuantizacion de 4 bits del modelo base ibm-granite/granite-3.0-8b-base de IBM, publicada por Xylolabs y empaquetada especificamente para Apple Silicon mediante la libreria MLX. El modelo original es un transformer decoder-only de 8.170.835.968 parametros (8,17 mil millones) entrenado por IBM Research como modelo base de la familia Granite 3.0, pensado para ser afinado posteriormente en tareas de generacion de texto, razonamiento, codigo y uso como backbone de asistentes.

Esta variante resuelve un problema de despliegue concreto: permitir ejecutar un modelo de 8B en equipos Mac con memoria unificada de 16 GB o superior, algo imposible con los pesos en BF16 (que ocuparian unos 16 GB solo en pesos). La cuantizacion aplica una calibracion Hessian OBS con precision mixta (4, 6 y 8 bits en capas afines de grupo 64), manteniendo normas, escalas y sesgos en BF16, y reduce el tamano del repositorio a 6,0 GB.

Es relevante ahora porque el ecosistema MLX permite inferencia local en Apple Silicon con buen rendimiento, y esta ficha documenta el compromiso entre compresion y fidelidad respecto al modelo original. No obstante, se trata de un modelo base sin ajuste por instrucciones ni RLHF, y su utilidad practica depende del afinado posterior que haga el usuario. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 3.0) |
| Parametros totales | 8.170.835.968 (8,17 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4 bits con precision mixta 4/6/8 bits, affine group size 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es granite-3.0-8b-base de IBM, un transformer decoder-only de 8,17 mil millones de parametros. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento original, el numero de tokens ni si hubo etapas de RLHF o DPO; esa informacion corresponde al modelo base de IBM y no se incluye aqui. Al ser un modelo base, no incorpora ajuste por instrucciones.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion. El autor aplica una calibracion Hessian OBS (Optimal Brain Surgeon) con asignacion de precision mixta: algunas capas se mantienen en 8 bits, otras en 6 bits y el grueso en 4 bits, con cuantizacion afín de grupo 64 y normas, escalas y sesgos en BF16. El autor reporta la fidelidad frente a la referencia BF16: divergencia KL media de 0,024944 en WikiText-2 con 92,05 % de acuerdo top-1, y 0,020731 de KL en prosa reservada con 91,77 % de top-1. La variante de 8 bits del mismo autor alcanza 0,000809 de KL y 98,28 % de top-1, lo que sirve de referencia del coste de bajar a 4 bits.

## Capacidades

- Generacion de texto autoregresiva como modelo base (no afinado por instrucciones).
- Punto de partida para afinado supervisado (SFT) y ajuste con preferencias en tareas de dominio.
- Razonamiento y conocimiento general heredados del modelo base Granite 3.0.
- Generacion de codigo y matematicas como capacidad del modelo base, sin garantia de calidad conversacional.
- Capacidades multilingues: no especificadas en la informacion disponible.
- No soporta de forma nativa tool calling ni function calling (requiere afinado).
- No incluye modo thinking ni etiquetas think.
- No dispone de vision ni audio.
- Inferencia local optimizada para Apple Silicon via MLX.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Air o Mac mini de 16 GB permite experimentar con un 8B sin GPU dedicada, gracias a los 6 GB de pesos cuantizados y la ventana de 32K.
- Base para afinado de dominio: al ser un modelo base Apache 2.0, se puede afinar con LoRA o QLoRA sobre datos propios (legal, sanitario, atencion al cliente) y desplegar despues en local.
- Generacion de texto y completado en herramientas de escritorio: integrar el modelo en editores o asistentes nativos de macOS mediante MLX para autocompletado y redaccion offline.
- Investigacion en cuantizacion: usar esta publicacion y su pareja de 8 bits como referencia para estudiar el impacto de precision mixta OBS en la fidelidad de modelos de 8B.
- Evaluacion comparativa de fidelidad: medir KL y acuerdo top-1 frente a BF16 para validar pipelines de cuantizacion propios.
- Procesamiento por lotes en equipos de sobremesa: con un Mac Studio de 64 GB o mas se pueden mantener varias instancias o contextos largos de 32K para tareas de extraccion y resumen.
- Educacion y demos: mostrar el ciclo completo de un modelo open source (base, cuantizacion, inferencia local) en cursos y talleres sin coste de nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16) | 8,68 GB | 0,000809 | 98,28 % | 0,000948 | 98,11 % |
| MLX 4-bit OBS (mixta 4/6/8, g=64) | 5,99 GB | 0,024944 | 92,05 % | 0,020731 | 91,77 % |

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 6 GB para los pesos en 4 bits; con cache KV para 32K de contexto se recomienda al menos 16 GB de memoria unificada.
- Equipos recomendados por el autor: MacBook Air o Mac mini con 16 GB (contexto 32K), MacBook Pro o Mac mini con 24, 36 o 48 GB, MacBook Pro o Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB.
- Cabe en GPU de consumo: si, en Apple Silicon de 16 GB o superior; no esta pensado para GPU NVIDIA ni ROCm por el formato MLX.
- Opciones de despliegue: MLX (`mlx_lm.generate`), y por extension del ecosistema MLX, mlx-lm como libreria Python. No se distribuye en GGUF, por lo que no es directamente compatible con llama.cpp u Ollama sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-base-MLX-4bit | 8,17 B | 32K | 4 bits mixta MLX | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/granite-3.0-8b-base-MLX-8bit | 8,17 B | 32K | 8 bits MLX | Apache 2.0 | Hugging Face (MLX) |
| ibm-granite/granite-3.0-8b-base (BF16) | 8,17 B | 32K (segun modelo base) | sin cuantizar | Apache 2.0 | Hugging Face |
| Otros modelos de 8B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo porque la informacion proporcionada no incluye datos de rendimiento de tareas que permitan contrastar con otras familias de 8B.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde de forma conversacional fiable sin afinado previo.
- Perdida de fidelidad por cuantizacion: el acuerdo top-1 cae al 92,05 % frente al 98,28 % de la variante de 8 bits; tareas sensibles a tokens exactos pueden degradarse.
- Riesgo de alucinacion inherente a un modelo base de 8B; no se han publicado evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Idiomas soportados no especificados: no se puede garantizar calidad en castellano sin evaluacion propia.
- Dependencia de Apple Silicon y MLX: no es portable directamente a CUDA, ROCm ni llama.cpp sin conversion de formato.
- Sin soporte nativo de tool calling ni agentes; requiere afinado e integracion externa.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar las condiciones del modelo base de IBM.
- Publicacion con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Variante de 8 bits del mismo autor: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-8bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
