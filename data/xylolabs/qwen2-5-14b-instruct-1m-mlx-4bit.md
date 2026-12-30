# Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon del modelo Qwen/Qwen2.5-14B-Instruct-1M (commit 620fad32), un transformer denso de 14.000 millones de parametros instruido mediante ajuste fino y con una ventana de contexto nominal de 1 millon de tokens. El modelo resuelve el problema de ejecutar un LLM de gama media-alta en ordenadores con memoria unificada de Apple (MacBook Air, Mac mini, MacBook Pro, Mac Studio) sin depender de GPUs dedicadas ni de servicios en la nube.

La cuantizacion emplea precisiones mixtas (4/6/8 bits) con cuantizacion affine y grupo de 64 elementos, manteniendo normas, escalas y sesgos en BF16. El repositorio ocupa 8,54 GB, aproximadamente la mitad que la variante 8 bits del mismo autor (15,69 GB), y se distribuye bajo licencia Apache 2.0. Es relevante porque combina un contexto largo con un formato optimizado para el framework MLX de Apple, lo que permite inferencia local en equipos portatiles con 16 GB o mas de memoria unificada.

El proyecto se complementa con la variante 8 bits, benchmarks de divergencia KL frente a la referencia BF16 y una guia de ejecucion con mlx-lm; a fecha de creacion del repositorio (diciembre de 2026) acumula 372 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2); el modelo base no indica componentes MoE |
| Parametros totales | 14B (según la denominacion del modelo base; el alcance del recuento de parametros figura sin verificar en la ficha de HF) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M tokens en el modelo base; la guia de hardware del autor limita a 8K-32K segun la memoria disponible |
| Tipos de cuantizacion | 4 bits con mezcla 4/6/8 bits, cuantizacion affine con grupo de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | No disponible en la ficha (herencia del modelo base Qwen2.5, que soporta varios idiomas, sin detalle en esta pagina) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, libreria MLX (mlx-lm) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen2.5-14B-Instruct-1M, un transformer decoder-only denso de 14B parametros de la familia Qwen2.5, ajustado para instrucciones y con ventana de 1M tokens en su version base. La aportacion de Xylolabs es la cuantizacion tipo OBS (Optimal Brain Surgeon, segun la abreviatura del autor) con asignacion mixta de precision (4, 6 y 8 bits) y grupo 64, manteniendo normas y parametros de escala en BF16. El efecto medido es una divergencia KL media de 0,05664 frente a la referencia BF16 en WikiText-2, con una tasa de acuerdo top-1 del 90,77%; en prosa reservada, la KL baja a 0,01926 con acuerdos top-1 del 93,36%.

Se dispone de informacion sobre datos de entrenamiento del modelo base solo a nivel indirecto: no se documentan en esta ficha el numero de tokens de entrenamiento del Qwen2.5-14B-Instruct-1M ni el uso de RLHF o DPO en el propio README del proceso de cuantizacion. El repositorio referencia el commit 620fad32 del modelo base Qwen, y se empareja con una variante 8 bits del mismo autor para comparaciones de precision.

## Capacidades

- Generacion de texto conversacional: el modelo base es de tipo instruct y el pipeline indicado es text-generation.
- Razonamiento y matematicas: heredados del Qwen2.5-14B-Instruct-1M segun el modelo base; no hay datos de benchmark en esta ficha.
- Generacion de codigo: no se detalla en la model card de la cuantizacion, aunque Qwen2.5-14B-Instruct es un modelo habitual para tareas de codigo.
- Tool calling y function calling: no documentado en esta ficha.
- Soporte de agentes y razonamiento multi-paso: solo se menciona el uso de agentes para lanzar la descarga y ejecucion del modelo, no capacidades agenticas del modelo.
- Contexto largo: el modelo base declara 1M tokens; segun la tabla de hardware del autor, la ejecucion practica se limita a 8K-32K tokens segun el equipo.
- Multilingue: no disponible en esta ficha.
- Capacidades especiales adicionales (vision, audio, modo de pensamiento): no disponibles.

## Casos de uso

- Asistente local en portatiles Apple: ejecutar un modelo de 14B en un MacBook Air con 16 GB de memoria unificada y una ventana practica de 8K tokens para preguntas-respuestas y redaccion local, sin conexion a red ni coste de API.
- Procesamiento de documentos largos en Mac Studio: con 64-128 GB de memoria unificada y hasta 32K tokens se pueden resumir informes o extraer datos de contratos en local, aprovechando que la misma maquina aloja el modelo y el contexto.
- Automatizacion de escritorio y pipelines de desarrollo en equipo Mac: integracion mediante mlx-lm dentro de scripts locales para generar descripciones, resumir diffs o redactar mensajes de commit; el formato safetensors + MLX reduce la friccion en Python con `mlx_lm.generate`.
- Entornos aislados con requisitos de privacidad: el modelo corre completamente en el dispositivo, por lo que encaja en tareas con datos sensibles (apuntes medicos, documentacion interna) donde no se permite enviar texto a servicios en la nube.
- Pruebas comparativas de cuantizacion: el autor ofrece una variante 8 bits y curvas de KL/top-1, por lo que es util como referencia para investigacion sobre trade-offs de precision (4 bits frente a 8 bits) en modelos de 14B.
- Despliegue de bajo presupuesto para prototipos conversacionales: un Mac mini de 24-48 GB sirve como endpoint local de generacion de texto para demos, validacion de prompts y evaluacion de calidad de respuestas, con la limitacion de contexto practico de 32K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica medicion reportada es de fidelidad de la cuantizacion frente al BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---|---|---|---|---|
| Xylolabs MLX 4-bit OBS (4/6/8 bits mixto, g=64) | 8,54 GB | 0,05664 | 90,77 % | 0,01926 | 93,36 % |
| Xylolabs MLX 8-bit | 15,69 GB | 0,00163 | 97,74 % | 0,00092 | 98,21 % |

## Requisitos de hardware

- Memoria unificada recomendada por el autor (versiones Mac con Apple Silicon):
  - 16 GB (MacBook Air / Mac mini): cabe la variante 4 bits con contexto de 8K.
  - 24, 36, 48, 64, 128 y 256 GB (MacBook Pro, Mac mini, Mac Studio): variante 4 bits con contexto de 32K.
- GPU dedicadas (NVIDIA/AMD): no aplica; el formato MLX esta pensado para Apple Silicon (Metal). No se documentan requisitos de VRAM para CUDA.
- Tamano en disco: 8,54 GB de pesos; el repositorio completo ocupa 8,5 GB.
- Despliegue: mlx-lm (`pip install -U mlx-lm`, `mlx_lm.generate --model Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit --prompt "Hello"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no consumen este formato directamente.
- Latencia y throughput: no disponibles. El autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto practico en MLX | Tamano en disco | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit | 14B | 8K-32K segun RAM | 8,54 GB | Apache 2.0 | MLX (safetensors) |
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit | 14B | No detallado (misma guia de hardware) | 15,69 GB | Apache 2.0 | MLX (safetensors) |
| Qwen/Qwen2.5-14B-Instruct-1M (base) | 14B | 1M tokens nominales | No disponible | Apache 2.0 | safetensors |

No se dispone de datos comparativos con otros cuantizadores MLX (por ejemplo, LLM Compressor o mlx_community) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits con mezcla 4/6/8 introduce una divergencia KL media de 0,05664 frente a BF16 en WikiText-2; en tareas sensibles a la precision (codigo, razonamiento numerico, texto muy tecnico) la degradacion puede ser mayor que la reflejada en top-1.
- El contexto de 1M tokens del modelo base no es utilizable en esta variante con el hardware listado: la guia del autor limita a 8K tokens con 16 GB y 32K tokens con el resto de configuraciones, por debajo del maximo nominal.
- No hay informacion de sesgos, riesgo de alucinacion ni comportamiento multilingue especifica de esta cuantizacion; se asumen los del Qwen2.5-14B-Instruct-1M, que no se documentan aqui.
- El formato MLX solo ejecuta en Apple Silicon; no es portable a GPUs NVIDIA/AMD sin reconversion, y no hay backend compatible con vLLM o TGI indicado.
- El recuento de parametros figura como no verificado en la ficha de Hugging Face; no se deben inferir tamanos de pesos o requisitos de VRAM de ese campo.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio incluye solo los pesos cuantizados; conviene revisar los terminos del modelo base Qwen2.5 antes de producción.
- El autor no publica throughput ni latencia; el rendimiento real dependera del chip Apple (M1-M4, numero de nucleos GPU) y no se puede prometer a partir de la ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-1m-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del proceso de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit/blob/main/BENCHMARKS.md
