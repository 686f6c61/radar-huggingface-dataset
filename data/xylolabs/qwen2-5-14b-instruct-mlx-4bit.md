# Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit

## Resumen

Qwen2.5-14B-Instruct-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen2.5-14B-Instruct de Alibaba Qwen, publicada por Xylolabs. El objetivo es ofrecer una version del modelo base optimizada para ejecutarse en Apple Silicon mediante el framework MLX, reduciendo el peso de los pesos a aproximadamente 8,5 GB para que pueda caber en equipos Mac con memoria unificada de 16 GB o superior.

El modelo conserva la arquitectura transformer densa del Qwen2.5-14B-Instruct original, con una ventana de contexto nativa de 32K tokens (reducida a 8K en configuraciones de 16 GB de memoria unificada segun la tabla de hardware del autor). La cuantizacion emplea una mezcla de precisiones 4-bit/6-bit/8-bit con calibracion Hessian OBS y grupos de cuantizacion de tamano 64, manteniendo normas, escalas y sesgos en BF16.

Es relevante para desarrolladores que necesitan desplegar un modelo de 14B parametros en portatiles y equipos de escritorio Apple sin depender de GPU dedicadas, con una perdida de calidad medida y documentada frente a la referencia BF16 (KL media de 0,070 en WikiText-2 y 90,07% de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5) |
| Parametros totales | 14B (heredados del modelo base Qwen2.5-14B-Instruct; recuento sin verificar en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens (8K en configuraciones de 16 GB de memoria unificada) |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixta con calibracion Hessian OBS, grupos affine g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen2.5-14B-Instruct original, que emplea una arquitectura transformer densa con atencion por grupos (GQA) y entrenamiento supervisado seguido de optimizacion por preferencias (RLHF/DPO) por parte de Alibaba Qwen. La informacion disponible no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

La innovacion tecnica de esta version reside en el proceso de cuantizacion: se aplica calibracion Hessian OBS (Optimal Brain Surgeon) con asignacion mixta de precisiones (4-bit, 6-bit y 8-bit) y grupos affine de tamano 64, manteniendo las normas, escalas y sesgos en BF16. El autor reporta metricas de fidelidad frente a la referencia BF16: KL media de 0,070046 y 90,07% de acuerdo top-1 en WikiText-2, y KL media de 0,020581 y 94,17% de acuerdo top-1 en prosa de validacion. El repo ocupa 8,5 GB.

## Capacidades

- Generacion de texto conversacional y completado de instrucciones, heredadas del Qwen2.5-14B-Instruct.
- Razonamiento, matematicas y generacion de codigo, segun las capacidades del modelo base.
- Soporte de tool calling y function calling (capacidad del modelo base Qwen2.5-Instruct).
- Capacidades multilingues del modelo base (la lista concreta de idiomas no esta disponible en la informacion proporcionada).
- Ejecucion nativa en Apple Silicon mediante MLX y `mlx_lm`.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en un MacBook Air o Mac mini con 16 GB de memoria unificada con contexto de 8K, gestionando conversaciones multi-turno sin conexion a servicios en la nube.
- Generacion de codigo en portatiles Apple: con 32K de contexto en equipos de 24 GB o mas, puede integrarse en flujos de desarrollo local para autocompletado, refactorizacion y explicacion de codigo mediante `mlx_lm`.
- Prototipado de agentes con tool calling: el soporte de function calling del modelo base permite construir agentes que invocan APIs locales o remotas en entornos de desarrollo sobre macOS.
- Procesamiento de documentos largos en local: la ventana de 32K tokens permite resumir o extraer informacion de contratos, informes o articulos sin enviar datos a terceros.
- Educacion y tutoria tecnica: el modelo puede explicar conceptos de matematicas y programacion en un entorno privado, util en aulas o entornos con requisitos de confidencialidad.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 frente a BF16, lo que permite usar esta version como referencia practica para estudiar el impacto de la cuantizacion 4-bit en tareas reales.
- Despliegue en Mac Studio para cargas de inferencia ligeras: con 64-256 GB de memoria unificada se dispone de contexto completo de 32K y margen para lotes pequenos.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a la referencia BF16 publicadas por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 8,54 GB | 0,070046 | 90,07% | 0,020581 | 94,17% |
| Xylolabs MLX 8-bit | 15,69 GB | 0,001753 | 97,45% | 0,000887 | 98,16% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 8,5 GB de pesos; el autor indica que cabe en 16 GB de memoria unificada con contexto de 8K, y en 24 GB o mas con contexto de 32K.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra). No esta pensado para GPU NVIDIA o AMD.
- Cabe en GPU consumer: si, en equipos Apple con memoria unificada de 16 GB o superior; no aplica a GPU dedicadas convencionales por el formato MLX.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate`), biblioteca MLX de Apple. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit | 14B | 32K (8K en 16 GB) | MLX safetensors 4-bit | Apache 2.0 | Cuantizacion OBS mixta, 8,54 GB |
| Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit | 14B | 32K | MLX safetensors 8-bit | Apache 2.0 | 15,69 GB, mayor fidelidad (KL 0,00175) |
| Qwen/Qwen2.5-14B-Instruct | 14B | 32K | safetensors BF16 | Apache 2.0 | Modelo base de referencia |

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: 90,07% de acuerdo top-1 en WikiText-2 frente al 97,45% de la version 8-bit, lo que puede afectar a tareas sensibles a precision.
- En equipos con 16 GB de memoria unificada el contexto se limita a 8K tokens, por debajo de los 32K del modelo base.
- El formato MLX solo es compatible con Apple Silicon; no puede desplegarse en GPU NVIDIA/AMD ni en servidores Linux convencionales sin conversion.
- La lista de idiomas soportados no esta documentada en la informacion disponible; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-14B-Instruct; no se han publicado evaluaciones de seguridad especificas para esta cuantizacion.
- El recuento de parametros del repo no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribucion y avisos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Version 8-bit: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-MLX-8bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
