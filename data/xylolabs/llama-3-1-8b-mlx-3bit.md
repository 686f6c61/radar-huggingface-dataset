# Xylolabs/Llama-3.1-8B-MLX-3bit

## Resumen

Llama-3.1-8B-MLX-3bit es una version cuantizada a 3 bits del modelo meta-llama/Llama-3.1-8B, publicada por Xylolabs en formato MLX para su ejecucion en hardware de Apple (chips de la serie M). El modelo original es un transformer autorregresivo de 8.000 millones de parametros desarrollado por Meta, con una ventana de contexto de 128.000 tokens y entrenado sobre mas de 15 billones de tokens de datos multilingues publicos. La cuantizacion a 3 bits reduce el peso en disco del repositorio a 4,2 GB, lo que permite ejecutar el modelo en equipos con memoria unificada limitada.

La relevancia de esta ficha radica en que ofrece una alternativa de muy bajo consumo de memoria para despliegue local en Mac, a costa de una perdida de precision medible frente a la referencia BF16. El autor publica metricas de divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, lo que permite evaluar el compromiso entre tamano y fidelidad de forma cuantitativa. El modelo conserva la licencia Llama 3.1 Community License del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (Llama 3.1) con Grouped-Query Attention (GQA) |
| Parametros totales | 8B (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (segun model card del modelo base) |
| Tipos de cuantizacion | 3 bits (MLX); el autor publica tambien variantes de 4, 6 y 8 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes (segun model card del modelo base) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | MLX safetensors (tamano del repo: 4,2 GB) |

## Arquitectura y entrenamiento

El modelo base Llama 3.1 8B es un transformer autorregresivo con Grouped-Query Attention, entrenado por Meta sobre una mezcla nueva de datos online publicos que supera los 15 billones de tokens, con fecha de corte de conocimiento en diciembre de 2023. Las versiones instruct se ajustaron mediante supervised fine-tuning (SFT) y reinforcement learning with human feedback (RLHF) para alinearse con preferencias humanas de ayuda y seguridad. La model card del modelo base indica que la coleccion Llama 3.1 esta disenada para casos de uso comerciales y de investigacion en multiples idiomas.

Esta variante concreta es una conversion y cuantizacion de los pesos de meta-llama/Llama-3.1-8B (revision `d04e592bb4f6`) realizada por Xylolabs mediante su herramienta tensix-bfp-gptq, orientada a MLX. La cuantizacion a 3 bits se situa por debajo de 4,5 bits por peso, segun la propia model card, y esta pensada para escenarios con memoria muy limitada. No se describe en la informacion disponible ninguna modificacion de la arquitectura ni del proceso de entrenamiento respecto al modelo base; la innovacion se limita al esquema de cuantizacion y a la publicacion de metricas de fidelidad frente a la referencia BF16.

## Capacidades

- Generacion de texto en modo chat y de continuacion de texto, heredadas del modelo base Llama 3.1 8B.
- Razonamiento, codigo y matematicas: capacidades del modelo base, aunque degradadas por la cuantizacion agresiva a 3 bits.
- Soporte multilingue en ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes (segun model card del modelo base).
- Capacidad de aprovechar las salidas del modelo para mejorar otras tareas, segun la model card del modelo base.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o modo de razonamiento extendido para esta variante cuantizada.
- No dispone de capacidades de vision ni audio: el modelo base es solo texto.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el peso de 4,2 GB permite cargar el modelo en equipos Apple Silicon de gama media, usando mlx_lm para generar texto sin depender de GPU dedicada.
- Prototipado rapido de aplicaciones de chat en desarrollo: con 128.000 tokens de contexto heredados, se pueden probar conversaciones multi-turno largas en local antes de pasar a produccion en hardware mayor.
- Clasificacion y extraccion de informacion en documentos largos: el contexto de 128k permite procesar contratos o informes extensos en una sola pasada, aunque con menor fidelidad que las variantes de 4 o 8 bits.
- Generacion de codigo asistida en entornos de desarrollo locales: util para autocompletado y explicacion de fragmentos en equipos sin GPU, aceptando la perdida de precision de la cuantizacion a 3 bits.
- Traduccion y resumen multilingue: el modelo base cubre ocho idiomas, por lo que esta variante sirve para tareas de resumen y traduccion en local con requisitos de memoria minimos.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 frente a BF16, lo que permite usar esta variante como referencia de baja precision en estudios de compromiso tamano-fidelidad.
- Educacion e investigacion sin infraestructura: permite experimentar con un LLM de 8B en portatiles Apple sin acceso a servidores, con la advertencia de que la calidad es inferior a la de variantes de 4, 6 u 8 bits.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a la referencia BF16 para varias cuantizaciones de la misma familia:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,16 GB | 0,129544 | 85,14% | 0,075244 | 88,33% | 0,102968 | 83,92% | 6/7 |
| Xylolabs MLX 4-bit | 4,64 GB | 0,038611 | 90,68% | 0,024559 | 92,86% | 0,027745 | 90,04% | no disponible |
| Xylolabs MLX 6-bit | 6,90 GB | 0,002927 | 97,12% | 0,001657 | 97,94% | 0,002140 | 97,20% | 6/7 |
| Xylolabs MLX 8-bit | 8,54 GB | 0,000621 | 98,10% | 0,000415 | 98,69% | 0,000571 | 98,10% | no disponible |

La divergencia KL de la variante 3-bit es aproximadamente 3,4 veces mayor que la de la variante 4-bit en WikiText-2 y unas 45 veces mayor que la de 6-bit, lo que cuantifica el coste de bajar por debajo de 4,5 bits por peso. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repo ocupa 4,2 GB en disco; en memoria unificada de Apple se requiere espacio adicional para el contexto y las activaciones, por lo que se recomienda al menos 8 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con memoria unificada suficiente; el modelo usa MLX, no CUDA, por lo que no esta pensado para GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon de gama media; no es directamente ejecutable en GPU consumer NVIDIA sin reconversion a otro formato (por ejemplo, GGUF).
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate --model Xylolabs/Llama-3.1-8B-MLX-3bit --prompt "Hello"`), segun la model card; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B MLX 3-bit | 8B | 128k | 3 bits | 4,16 GB | Llama 3.1 Community | Hugging Face (MLX) |
| Xylolabs Llama-3.1-8B MLX 4-bit | 8B | 128k | 4 bits | 4,64 GB | Llama 3.1 Community | Hugging Face (MLX) |
| Xylolabs Llama-3.1-8B MLX 6-bit | 8B | 128k | 6 bits | 6,90 GB | Llama 3.1 Community | Hugging Face (MLX) |
| Xylolabs Llama-3.1-8B MLX 8-bit | 8B | 128k | 8 bits | 8,54 GB | Llama 3.1 Community | Hugging Face (MLX) |

Frente a la variante 4-bit, la 3-bit ahorra solo unos 0,48 GB de disco pero multiplica por mas de tres la divergencia KL en WikiText-2 y pierde unos 5,5 puntos de acuerdo top-1. Frente a 6-bit y 8-bit, la perdida de fidelidad es mucho mayor. No se dispone en la informacion proporcionada de comparativas con cuantizaciones de otros autores ni con modelos de distinta familia.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una degradacion notable de la fidelidad: KL de 0,129544 y acuerdo top-1 de 85,14% en WikiText-2 frente a la referencia BF16, con 6/7 en la comprobacion de respuestas.
- La model card del autor recomienda esta variante solo para uso con memoria limitada, situandola por debajo de 4,5 bits por peso.
- Riesgo de alucinacion incrementado respecto al modelo base por la perdida de precision de los pesos.
- El modelo base tiene fecha de corte de conocimiento en diciembre de 2023 y es un modelo estatico entrenado sobre un dataset offline.
- Restricciones de licencia: Llama 3.1 Community License, con Acceptable Use Policy en `USE_POLICY.md`; es necesario revisar los terminos para uso comercial.
- El formato MLX limita el despliegue a hardware Apple; no es directamente compatible con CUDA, vLLM, llama.cpp u Ollama sin reconversion.
- No se documentan en la informacion disponible capacidades de tool calling, agentes o modo de razonamiento extendido para esta variante.
- El numero de descargas (232) y de likes (0) es bajo, lo que indica poca validacion comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-3bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-6bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-mlx-3bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio Llama 3: https://github.com/meta-llama/llama3
- Recetas Llama: https://github.com/meta-llama/llama-recipes
