# Xylolabs/Phi-4-mini-reasoning-MLX-4bit

## Resumen

Phi-4-mini-reasoning-MLX-4bit es una cuantizacion en 4 bits del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs y optimizada para ejecutarse en Apple Silicon mediante la libreria MLX. El modelo base es un transformer denso de aproximadamente 3.836 millones de parametros (3,84 B) especializado en tareas de razonamiento, y esta version lo comprime a un repositorio de 2,6 GB con pesos en formato safetensors empaquetados para MLX.

La relevancia de esta ficha radica en que permite desplegar un modelo de razonamiento de casi 4 B de parametros en equipos de consumo con memoria unificada desde 16 GB, manteniendo una ventana de contexto de 32K tokens segun la model card. La cuantizacion aplica una calibracion Hessian OBS con precision mixta (4/6/8 bits) y mantiene normas, escalas y sesgos en BF16, lo que busca preservar la calidad del modelo original BF16.

El autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite evaluar el coste de la cuantizacion de forma objetiva. La licencia MIT del modelo base se mantiene en esta redistribucion, lo que facilita su uso comercial y su integracion en herramientas locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3/Phi-4, tag `phi3` en Hugging Face) |
| Parametros totales | 3.836.021.760 (3,84 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits con mezcla 4/6/8 bits (afin mixta, grupo g=64, normas/escalas/sesgos en BF16); existe una variante 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base microsoft/Phi-4-mini-reasoning es un transformer denso de la familia Phi-4 orientado a razonamiento, con aproximadamente 3,84 B de parametros. Esta version no reentrena el modelo: es una cuantizacion post-entrenamiento del checkpoint original (referencia `0e3b1e2d`) realizada con la herramienta Tensix BFP-GPTQ de Xylolabs.

La cuantizacion emplea calibracion Hessian OBS (Optimal Brain Surgeon) con precision mixta: pesos en 4, 6 u 8 bits segun su sensibilidad, agrupacion afin de tamano 64 y parametros de normalizacion, escalas y sesgos conservados en BF16. El autor reporta la divergencia KL y el acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que constituye la principal innovacion tecnica documentada de esta publicacion. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredadas del modelo base Phi-4-mini-reasoning.
- Razonamiento matematico y resolucion de problemas, capacidad principal del modelo base.
- Generacion de codigo, segun las capacidades tipicas de la familia Phi-4-mini.
- Conversacion multi-turno (pipeline `text-generation` con tag `conversational`).
- Ventana de contexto de 32K tokens para entradas largas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: el modelo base esta orientado a razonamiento, pero no se documentan modos de agente especificos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de razonamiento local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Air de 16 GB para resolver problemas matematicos y de logica sin conexion, aprovechando la cuantizacion 4 bits y el contexto de 32K.
- Prototipado de agentes en Apple Silicon: usar el modelo como motor de razonamiento en pipelines locales de varios pasos, con la ventaja de que los pesos caben en memoria unificada de 16 GB.
- Generacion y revision de codigo en el portatil del desarrollador: integrar el modelo en editores o scripts CLI mediante MLX para autocompletado y explicacion de fragmentos, sin depender de la nube.
- Analisis de documentos largos: procesar contratos o informes de hasta 32K tokens en un solo paso gracias a la ventana de contexto, util para resumenes y extraccion de datos en entornos con requisitos de privacidad.
- Educacion y tutoria automatizada: desplegar un tutor de matematicas y ciencias en equipos de aula con Mac mini de 16 GB, con coste cero de API.
- Evaluacion comparativa de cuantizaciones: emplear las metricas de KL y top-1 publicadas para decidir entre la variante 4 bits y la 8 bits del mismo autor en funcion del equilibrio calidad/memoria.
- Investigacion sobre cuantizacion: servir como referencia reproducible para estudiar el impacto de la calibracion Hessian OBS con precision mixta en modelos de razonamiento pequenos.

## Benchmarks y rendimiento

La model card unicamente publica metricas de fidelidad de la cuantizacion frente a la referencia BF16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | WikiText-2 | Prosa reservada |
|---|---:|---:|
| Divergencia KL media | 0,941641 | 0,602771 |
| Acuerdo top-1 | 66,40% | 67,52% |
| Tamano de pesos | 2,55 GB | 2,55 GB |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria: los pesos ocupan 2,55 GB (repositorio de 2,6 GB); con contexto de 32K se recomienda al menos 16 GB de memoria unificada.
- Equipos compatibles segun la model card: MacBook Air y Mac mini desde 16 GB, MacBook Pro y Mac Studio desde 24 GB hasta 256 GB, todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; el formato MLX esta pensado para Apple Silicon, no para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada; no se documenta soporte para GPUs NVIDIA de consumo.
- Despliegue: libreria `mlx` mediante `mlx_lm.generate`; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Phi-4-mini-reasoning-MLX-4bit | 3,84 B | 32K | MLX safetensors, Apple Silicon | MIT | Cuantizacion 4/6/8 bits mixta con calibracion OBS; KL 0,94 en WikiText-2 |
| Xylolabs/Phi-4-mini-reasoning-MLX-8bit | 3,84 B | 32K | MLX safetensors, Apple Silicon | MIT | Variante 8 bits del mismo autor; mayor calidad, mayor tamano (no disponible el dato exacto) |
| microsoft/Phi-4-mini-reasoning | 3,84 B | no disponible en esta ficha | safetensors BF16, multiplataforma | MIT | Modelo base de referencia; sin cuantizar |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: el acuerdo top-1 frente a BF16 es del 66,40% en WikiText-2 y del 67,52% en prosa reservada, con divergencia KL de 0,94 y 0,60 respectivamente; en tareas de razonamiento sensible esta degradacion puede ser mayor.
- Riesgo de alucinacion inherente al modelo base, agravado por la cuantizacion; conviene validar salidas en produccion.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue uniforme.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA ni a servidores x86 convencionales sin reconversion.
- No se documentan capacidades de tool calling ni de agente, por lo que no deben asumirse en produccion.
- Licencia MIT: permite uso comercial, pero se recomienda conservar la atribucion al modelo base de Microsoft y al autor de la cuantizacion.
- Modelo con pocas descargas (65) y sin likes; no hay validacion comunitaria amplia de su comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Variante 8 bits del mismo autor: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-8bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
