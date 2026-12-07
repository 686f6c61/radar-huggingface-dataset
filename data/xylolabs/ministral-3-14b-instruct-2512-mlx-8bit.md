# Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit

## Resumen

Ministral-3-14B-Instruct-2512-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Mistral-3-14B-Instruct-2512 de Mistral AI, publicada por Xylolabs. El modelo base es un transformer denso de 13.506.073.600 parametros (aproximadamente 13,5 mil millones) orientado a generacion de texto y conversacion, distribuido bajo licencia Apache 2.0. Esta version concreta esta pensada para ejecutarse sobre Apple Silicon mediante la libreria MLX, lo que permite desplegar el modelo en MacBook Pro, Mac mini y Mac Studio sin necesidad de GPUs dedicadas.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de clase 14B en hardware de consumo Apple con una perdida de calidad medida y documentada frente a la referencia BF16. El autor publica metricas de divergencia KL y de acuerdo top-1 tanto en WikiText-2 como en prosa reservada, lo que permite evaluar el coste real de la cuantizacion antes de adoptarla en produccion.

El repositorio ocupa 14,4 GB y se distribuye en safetensors con cuantizacion afin de 8 bits (grupo de 64, normas, escalas y sesgos en BF16). Se ofrece tambien una variante de 4 bits (OBS) del mismo autor, lo que facilita elegir el compromiso entre tamano y fidelidad segun la memoria unificada disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (mistral3) |
| Parametros totales | 13.506.073.600 (aproximadamente 13,5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K segun la tabla de hardware del autor (8K en configuraciones de 24 GB) |
| Tipos de cuantizacion | 8 bits afin (grupo de 64, normas/escalas/sesgos en BF16); existe variante 4 bits OBS del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia mistral3, con aproximadamente 13,5 mil millones de parametros. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base de Mistral AI, que no se incluye en la informacion proporcionada. La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: se aplica cuantizacion afin de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar la fidelidad numerica.

El autor documenta el proceso de calibracion y evaluacion: la variante de 4 bits emplea calibracion Hessian OBS, y ambas variantes se evaluan midiendo divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y sobre prosa reservada. Esta metodologia permite cuantificar de forma objetiva la degradacion introducida por la cuantizacion, en lugar de limitarse a indicar que el modelo "funciona".

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y respuesta a instrucciones, dado que el modelo base es una variante Instruct.
- Generacion de codigo y matematicas: capacidad esperable en un modelo Instruct de clase 14B, aunque no se documentan resultados especificos en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en los metadatos).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio local en macOS: el modelo puede ejecutarse con `mlx_lm.generate` en un MacBook Pro o Mac mini con 24 GB de memoria unificada, gestionando conversaciones con hasta 8K de contexto; con 36 GB o mas se alcanzan 32K, lo que permite asistentes personales sin conexion.
- Generacion de codigo en entornos de desarrollo sobre Apple Silicon: integrado en editores o scripts locales mediante MLX, ofrece autocompletado y explicacion de codigo sin enviar datos a la nube, con la ventaja de privacidad que ello implica.
- Procesamiento de documentos largos: con 32K de contexto en equipos de 36 GB o mas, el modelo puede resumir contratos, articulos o informes extensos en una sola pasada, manteniendo la coherencia del hilo argumental.
- Prototipado rapido de aplicaciones conversacionales: al ser una cuantizacion ligera (14,35 GB) y con licencia Apache 2.0, permite iterar sobre prompts y flujos conversacionales en local antes de desplegar en infraestructura mayor.
- Analisis y redaccion de textos en estaciones de trabajo Mac Studio: con 64 GB o 128 GB de memoria unificada, el modelo puede atender tareas de redaccion tecnica, reescritura y traduccion asistida con contexto amplio, aprovechando el throughput de MLX en chips de la serie M.
- Evaluacion comparativa de cuantizaciones: gracias a las metricas KL y top-1 publicadas frente a BF16, sirve como referencia para decidir entre la variante de 8 bits (mayor fidelidad) y la de 4 bits (menor huella, 7,82 GB) en funcion de la memoria disponible y la tolerancia a la degradacion.
- Educacion e investigacion: al ser ejecutable en hardware de consumo, facilita experimentos docentes sobre inferencia de LLM, cuantizacion y evaluacion de fidelidad sin requerir clústeres de GPU.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 14,35 GB | 0,013054 | 95,48% | 0,007901 | 96,58% |
| Xylolabs MLX 4-bit (OBS) | 7,82 GB | 0,0289648 | 91,38% | 0,0231389 | 92,43% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14,35 GB de pesos en 8 bits; el autor indica que encaja en equipos con 24 GB de memoria unificada (contexto 8K) y en equipos de 36 GB o mas (contexto 32K).
- GPU recomendadas: no aplica en el sentido tradicional; esta optimizado para Apple Silicon (chips de la serie M) mediante MLX. No se documenta soporte para A100, H100 ni RTX 4090 en esta publicacion.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 24 GB o superior (MacBook Pro, Mac mini, Mac Studio).
- Opciones de despliegue: `mlx_lm` (libreria MLX). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta publicacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Ministral-3-14B-Instruct-2512-MLX-8bit | 13,5B | 32K (segun hardware) | 8 bits MLX | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs Ministral-3-14B-Instruct-2512-MLX-4bit | 13,5B | 32K (segun hardware) | 4 bits OBS MLX | Apache 2.0 | Hugging Face (MLX) |
| mistralai Ministral-3-14B-Instruct-2512-BF16 (modelo base) | 13,5B | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 8 bits introduce una degradacion medible: divergencia KL de 0,013054 en WikiText-2 y acuerdo top-1 del 95,48%, inferior al 100% de la referencia BF16.
- La cuantizacion de 4 bits del mismo autor degrada mas la fidelidad (KL 0,0289648, top-1 91,38% en WikiText-2), por lo que no es intercambiable con la de 8 bits en tareas sensibles.
- No se documentan los idiomas soportados; no debe asumirse un rendimiento multilingue sin validacion previa.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones especificas del modelo base en la informacion disponible; deben evaluarse con pruebas propias antes de produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Mistral AI y de las dependencias de MLX.
- El modelo esta orientado a Apple Silicon; no se documenta su ejecucion en CUDA ni en otras plataformas, lo que limita su portabilidad.
- El contexto maximo depende de la memoria unificada del equipo: 8K en configuraciones de 24 GB y 32K en configuraciones de 36 GB o superiores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Variante de 4 bits del mismo autor: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-MLX-4bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card del repositorio)
