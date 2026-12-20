# Xylolabs/Ornith-1.5-9B-MLX-8bit

## Resumen

Ornith-1.5-9B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Ornith-1.5-9B, desarrollado por ornith-ai y redistribuido por Xylolabs para su ejecucion en Apple Silicon. El modelo base emplea la arquitectura qwen3_5 (familia Qwen 3.5) y esta orientado a generacion de texto y conversacion, con una ventana de contexto operativa de hasta 32K tokens segun la documentacion de hardware del cuantizador.

El problema que resuelve esta variante concreta es el despliegue local eficiente en equipos Mac con memoria unificada: el checkpoint en 8 bits ocupa 9,515 GB y mantiene una fidelidad muy alta respecto a la referencia BF16, con una divergencia KL media de 0,002737 en WikiText-2 y un 97,41% de acuerdo top-1. Es relevante ahora porque permite ejecutar un modelo de 9B parametros en portatiles con 16 GB de memoria unificada (a 8K de contexto) usando `mlx-lm`, sin depender de GPU dedicadas.

La ficha se centra en la informacion disponible del repositorio de cuantizacion; los datos del modelo base (entrenamiento, licencias heredadas, benchmarks de tareas) no se detallan en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (familia Qwen 3.5, transformer) |
| Parametros totales | 9B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K tokens en configuraciones de 24 GB o mas; 8K en 16 GB |
| Tipos de cuantizacion | 8-bit MLX (variantes hermanas en 6-bit, 4-bit y 3-bit) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 9,5 GB (9,515 GB segun tabla de precision) |
| Libreria | mlx (mlx-lm) |
| Modelo base | ornith-ai/Ornith-1.5-9B (commit 489cb979) |

## Arquitectura y entrenamiento

El modelo base pertenece a la arquitectura qwen3_5, una familia de transformers densos orientada a generacion de texto y conversacion. Esta ficha corresponde a una cuantizacion post-entrenamiento en 8 bits realizada con el flujo de MLX para Apple Silicon, no a un modelo entrenado desde cero: los pesos proceden del checkpoint BF16 de ornith-ai/Ornith-1.5-9B y se comprimen a 8 bits por parametro, lo que reduce el tamano a 9,515 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card del cuantizador documenta la metodologia de evaluacion de la cuantizacion: divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2, datos de chat y prosa reservada, con resultados de 0,002737 / 97,41%, 0,001107 / 98,42% y 0,001484 / 98,12% respectivamente. Tambien se publican variantes en 6, 4 y 3 bits con sus metricas comparativas, lo que permite elegir el compromiso entre memoria y fidelidad.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables de la familia Qwen 3.5, aunque no se documentan explicitamente en la model card proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion local en Apple Silicon mediante `mlx-lm`, con cuantizacion de 8 bits que preserva el 97,41% de acuerdo top-1 con el modelo BF16.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno en un MacBook Air o Mac mini de 16 GB con hasta 8K tokens de contexto, y hasta 32K en equipos de 24 GB o mas, sin enviar datos a la nube.
- Generacion de texto y redaccion asistida en portatil: con 9,515 GB de pesos en 8 bits, cabe en memoria unificada de 16 GB junto con el sistema operativo y deja margen para el contexto, lo que permite usar el modelo como asistente de escritura offline.
- Prototipado de aplicaciones de IA en desarrollo: `mlx_lm.generate` permite integrar el modelo en scripts y notebooks en minutos, con una API sencilla para pruebas de prompts y evaluacion de calidad.
- Evaluacion de cuantizaciones y seleccion de variante: la tabla de precision (8/6/4/3 bits con KL y top-1) permite elegir 8 bits cuando prima la fidelidad (9,515 GB) o 4 bits (5,141 GB) en equipos con menos memoria, con una perdida controlada (KL 0,046 en WikiText-2).
- Investigacion sobre cuantizacion post-entrenamiento: el repositorio aporta metricas reproducibles de divergencia KL y acuerdo top-1 frente a BF16, utiles como referencia metodologica para estudios de compresion de modelos.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en hardware local con licencia MIT, es adecuado para procesar documentos sensibles sin salida a servicios externos.
- Chatbot de soporte interno en Mac Studio: con 64-128 GB de memoria unificada se puede servir el modelo con contexto completo de 32K para atencion a usuarios internos con documentos largos.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Variante | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 9,515 | 0,002737 | 97,41% | 0,001107 | 98,42% | 0,001484 | 98,12% |
| Xylolabs MLX 6-bit | 7,276 | 0,005471 | 96,83% | 0,003193 | 97,86% | 0,004809 | 97,25% |
| Xylolabs MLX 4-bit | 5,141 | 0,046265 | 90,18% | 0,032751 | 92,47% | 0,046145 | 90,61% |
| Xylolabs MLX 3-bit | 3,836 | 0,171576 | 81,87% | 0,137884 | 85,07% | 0,176864 | 82,12% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 9,515 GB de pesos en 8 bits; la model card indica compatibilidad con 16 GB (contexto 8K) y con 24, 36, 48, 64, 128 y 256 GB de memoria unificada (contexto 32K).
- GPU recomendadas: exclusivamente Apple Silicon (MacBook Air, MacBook Pro, Mac mini, Mac Studio, Mac Studio Ultra), por el formato MLX.
- Cabe en GPU de consumo: si, en equipos Apple con 16 GB o mas de memoria unificada; no es ejecutable en GPU NVIDIA/AMD con MLX (requeriria convertir a otro formato).
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), con guia en Model Zoo de Xylolabs y repositorio ml-explore/mlx-lm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-MLX-8bit | 9B | hasta 32K | MLX 8-bit, safetensors | MIT | 9,515 GB; top-1 97,41% vs BF16 |
| Ornith-1.5-9B-MLX-6bit | 9B | hasta 32K | MLX 6-bit | MIT | 7,276 GB; top-1 96,83% |
| Ornith-1.5-9B-MLX-4bit | 9B | hasta 32K | MLX 4-bit | MIT | 5,141 GB; top-1 90,18% |
| ornith-ai/Ornith-1.5-9B (BF16) | 9B | no disponible | safetensors BF16 | MIT (heredada) | Referencia de calidad; mayor huella de memoria |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una divergencia pequena pero no nula frente a BF16 (KL 0,002737 en WikiText-2); para tareas sensibles a la precision conviene validar con la referencia.
- El modelo solo se distribuye en formato MLX: no es directamente ejecutable en vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- La longitud de contexto efectiva depende de la memoria del equipo: 8K en 16 GB y 32K en 24 GB o mas.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo base en la documentacion proporcionada.
- El campo de parametros no esta verificado por Hugging Face; el tamano de 9B proviene del nombre del modelo.
- Licencia MIT: permite uso comercial, pero el modelo base debe conservar su aviso de licencia y atribucion.
- El repositorio tiene un numero bajo de descargas (348) y cero likes en el momento de la consulta, lo que limita la validacion comunitaria.
- No se han publicado benchmarks de tareas estandar, por lo que el rendimiento en razonamiento, codigo o matematicas no esta cuantificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ornith-1.5-9b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
