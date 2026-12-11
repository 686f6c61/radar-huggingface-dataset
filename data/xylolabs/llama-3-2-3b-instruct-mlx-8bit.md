# Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit

## Resumen

Llama-3.2-3B-Instruct-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs. El objetivo es ofrecer una version del modelo instruct de Meta optimizada para ejecucion en Apple Silicon (chips M1, M2, M3, M4 y superiores) mediante el framework MLX, manteniendo una fidelidad numerica muy alta respecto a la referencia en BF16. Con 3.212.749.824 parametros totales y un peso de repositorio de 3,4 GB, es una opcion practica para inferencia local en equipos de sobremesa y portatiles de Apple con memoria unificada a partir de 16 GB.

El modelo base es un transformer decoder-only de la familia Llama 3.2, ajustado con instrucciones por Meta. Esta version concreta no anade capacidades nuevas: es una conversion de pesos a MLX con cuantizacion afin de 8 bits (grupo de 64, normas, escalas y sesgos en BF16). Xylolabs publica tambien una variante de 4 bits calibrada con OBS (Hessian) que sirve como alternativa de menor huella de memoria a costa de una perdida de fidelidad mayor.

La relevancia actual radica en que permite desplegar un modelo instruct de 3B con 32K de contexto en hardware de consumo de Apple sin GPU dedicada, con una divergencia KL media frente a BF16 de 0,000925 en WikiText-2 y un 98,02% de acuerdo top-1, lo que lo hace adecuado para prototipado, asistentes locales y tareas de generacion de texto donde la privacidad o la ausencia de red son requisitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), cuantizado en MLX |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun la model card) |
| Tipos de cuantizacion | 8 bits afin (grupo de 64, normas/escalas/sesgos en BF16); existe variante 4 bits OBS del mismo autor |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del modelo base Llama 3.2) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, entrenado por Meta. Sobre ese modelo, Xylolabs realiza una conversion de pesos al formato MLX y una cuantizacion afin de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar la precision. La model card indica que la variante de 4 bits se calibro con OBS (Optimal Brain Surgeon basado en Hessiano), mientras que la de 8 bits se presenta como cuantizacion afin estandar.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de Meta, no incluida aqui. La innovacion tecnica destacable de esta publicacion es la evaluacion de fidelidad: se reportan divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite cuantificar la perdida introducida por la cuantizacion.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, heredadas del ajuste instruct de Llama 3.2.
- Razonamiento basico y tareas de comprension lectora de complejidad media.
- Generacion de codigo y explicaciones tecnicas, limitada por el tamano de 3B parametros.
- Matematicas simples y resolucion de problemas aritmeticos de varios pasos, con fiabilidad moderada.
- Soporte de conversaciones multi-turno gracias a la ventana de 32K tokens.
- Capacidades multilingues heredadas del modelo base (no se detallan idiomas concretos en la informacion disponible).
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento con etiquetas think en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook con 16 GB de memoria unificada para tareas de redaccion, resumen y respuesta a preguntas sin conexion, aprovechando la fidelidad del 8 bits.
- Prototipado rapido de aplicaciones conversacionales: usar el modelo como backend de un chatbot de desarrollo en Apple Silicon antes de migrar a un modelo mayor en servidor, gracias a su bajo coste de despliegue y su contexto de 32K.
- Procesamiento de documentos largos: resumir o extraer informacion de contratos, articulos o transcripciones de hasta decenas de miles de tokens en local, manteniendo los datos en el dispositivo.
- Generacion de codigo asistida en el editor: autocompletar funciones, explicar fragmentos y redactar tests para proyectos pequenos y medianos, integrado mediante MLX en herramientas de desarrollo para macOS.
- Educacion y tutoria: desplegar un tutor conversacional offline en aulas o entornos con conectividad limitada, con respuestas en varios turnos y contexto suficiente para seguir el hilo de una leccion.
- Clasificacion y etiquetado de texto por lotes: procesar correos, tickets o resenas en local para categorizacion y extraccion de entidades, evitando enviar datos sensibles a la nube.
- Evaluacion comparativa de cuantizaciones: usar esta variante de 8 bits como referencia practica frente a la de 4 bits del mismo autor para medir el impacto de la cuantizacion en tareas propias.

## Benchmarks y rendimiento

La model card reporta unicamente metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,41 GB | 0,000925 | 98,02% | 0,001348 | 97,90% |
| Xylolabs MLX 4-bit (OBS) | 1,85 GB | 0,034749 | 90,04% | 0,042642 | 89,80% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB para ejecutar la variante de 8 bits con contexto de 32K en MacBook Air o Mac mini.
- Equipos recomendados: MacBook Pro o Mac mini con 24 GB o mas; Mac Studio con 64, 128 o 256 GB para mayor margen y concurrencia.
- No esta pensado para GPU NVIDIA ni CUDA: el formato MLX requiere Apple Silicon.
- Despliegue: framework MLX mediante `mlx_lm` (comando `mlx_lm.generate`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-MLX-8bit | 3,21B | 32K | MLX safetensors 8 bits | Llama 3.2 | Fidelidad KL 0,000925 en WikiText-2 |
| Xylolabs Llama-3.2-3B-Instruct-MLX-4bit | 3,21B | 32K | MLX safetensors 4 bits | Llama 3.2 | Menor tamano (1,85 GB), mayor perdida (KL 0,0347) |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3,21B | 128K (segun model card original de Meta) | safetensors BF16 | Llama 3.2 | Referencia sin cuantizar; requiere mas memoria |

## Limitaciones y advertencias

- Modelo de 3B parametros: capacidad de razonamiento y conocimiento factual limitada frente a modelos de 7B o superiores; riesgo elevado de alucinacion en dominios especializados.
- La cuantizacion de 8 bits introduce una divergencia pequena pero no nula (KL 0,000925 en WikiText-2); en tareas sensibles conviene validar contra la referencia BF16.
- Solo ejecutable en Apple Silicon mediante MLX; no es portable a CUDA ni a otros runtimes sin conversion adicional.
- La longitud de contexto de 32K indicada en la model card puede diferir de la del modelo base original; conviene verificar el comportamiento en contextos muy largos.
- Licencia Llama 3.2 Community License: uso comercial permitido con condiciones (atribucion "Built with Llama", politica de uso aceptable y umbral de 700 millones de usuarios mensuales para licencia adicional).
- No se documentan idiomas soportados ni evaluaciones multilingues en la informacion disponible.
- Sin datos publicados de benchmarks de tareas; no se puede comparar su rendimiento real en MMLU, HumanEval o GSM8K con alternativas.
- Repositorio con muy pocas descargas (78) y sin likes: menor validacion comunitaria que las publicaciones oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Variante 4 bits del mismo autor: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face del modelo
