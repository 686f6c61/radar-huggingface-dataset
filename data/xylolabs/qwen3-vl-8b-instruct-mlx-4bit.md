# Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit

## Resumen

Qwen3-VL-8B-Instruct-MLX-4bit es una cuantizacion en 4 bits del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Qwen, empaquetada por Xylolabs para su ejecucion sobre Apple Silicon mediante el framework MLX. El modelo base combina comprension de texto e imagen dentro de la familia Qwen3-VL, y esta version reduce el peso de los pesos a 4,72 GB para que pueda ejecutarse en equipos Mac con memoria unificada desde 16 GB.

La relevancia de esta ficha radica en que traslada un modelo vision-lenguaje de 8.190 millones de parametros al ecosistema local de Apple, sin depender de GPUs dedicadas ni de servicios en la nube. La cuantizacion emplea una calibracion OBS (Hessian-based) con precision mixta de 4, 6 y 8 bits en grupos de 64, manteniendo normas, escalas y sesgos en BF16, lo que segun el autor limita la degradacion frente a la referencia BF16 a una divergencia KL media de 0,022 y un 93,24 % de acuerdo top-1 en WikiText-2.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para inferencia local en Mac, con una ventana de contexto declarada de 32K tokens en todas las configuraciones de hardware listadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) de la familia Qwen3-VL; pesos cuantizados con MLX |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4 bits con mezcla 4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16; existe variante 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer multimodal que procesa texto e imagenes, con 8.190 millones de parametros totales. Esta version no reentrena el modelo: aplica una cuantizacion post-entrenamiento sobre los pesos del checkpoint `0c351dd0` del modelo original. La tecnica empleada es una cuantizacion OBS (Optimal Brain Surgeon, basada en informacion de Hessian) con precision mixta: capas asignadas a 4, 6 u 8 bits segun su sensibilidad, agrupacion affine de tamano 64 y mantenimiento de normas, escalas y sesgos en BF16 para preservar la estabilidad numerica.

El autor publica una evaluacion de fidelidad frente a la referencia BF16 sobre WikiText-2 y un corpus de prosa reservado, midiendo divergencia KL media y acuerdo top-1. No se documentan en la informacion disponible los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO), por lo que esos detalles deben consultarse en la model card de Qwen/Qwen3-VL-8B-Instruct.

## Capacidades

- Generacion de texto y conversacion multi-turno en el pipeline `text-generation`.
- Comprension de imagenes y texto combinados, heredada del modelo base Qwen3-VL (vision-lenguaje).
- Razonamiento y respuesta a instrucciones en formato Instruct.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible para esta version cuantizada.
- Modo thinking y otras capacidades especiales del modelo base: no detalladas en la informacion disponible.
- Ejecucion local en Apple Silicon mediante MLX, sin GPU dedicada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener dialogos multi-turno con hasta 32K tokens de contexto en equipos con 16 GB o mas de memoria unificada, sin enviar datos a la nube.
- Analisis de documentos e imagenes en el dispositivo: al ser un modelo vision-lenguaje, permite describir capturas, extraer texto de imagenes o responder preguntas sobre figuras en flujos de trabajo locales.
- Prototipado rapido de aplicaciones multimodal en macOS: desarrolladores pueden validar prompts e interfaces con `mlx_lm.generate` antes de desplegar en infraestructura mayor.
- Procesamiento por lotes de contenido sensible: al ejecutarse integramente en local, es adecuado para tareas con datos que no deben salir del equipo (informes internos, imagenes medicas anonimizadas, etc.).
- Generacion de resumenes y extraccion de informacion en pipelines de escritorio: su contexto de 32K permite ingerir documentos largos por fragmentos y consolidar respuestas.
- Educacion y experimentacion: sirve como banco de pruebas para estudiar el impacto de la cuantizacion 4 bits frente a la variante 8 bits del mismo autor, comparando divergencia KL y acuerdo top-1.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion. Si publica metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16) | 8,70 GB | 0,001322 | 97,84 % | 0,001185 | 98,35 % |
| MLX 4-bit OBS (4/6/8 bits mixto, g=64, BF16) | 4,72 GB | 0,021952 | 93,24 % | 0,018502 | 94,36 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada: la cuantizacion 4 bits ocupa 4,72 GB en disco; el autor indica que encaja en Mac con 16 GB de memoria unificada en adelante.
- Equipos soportados segun el autor: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra, desde 16 GB hasta 256 GB de memoria unificada, todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX esta orientado a Apple Silicon.
- Despliegue: `mlx_lm.generate` con el identificador `Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit | 8,19 B | 32K | 4 bits (mixto 4/6/8) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit | 8,19 B | 32K | 8 bits | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3-VL-8B-Instruct (BF16) | 8,19 B | no disponible en esta ficha | BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento de tareas que permitan contrastar con otras familias.

## Limitaciones y advertencias

- La cuantizacion 4 bits introduce degradacion medible: 93,24 % de acuerdo top-1 en WikiText-2 y 0,022 de divergencia KL media, frente al 97,84 % y 0,0013 de la variante 8 bits.
- No se han publicado evaluaciones de tareas (razonamiento, codigo, matematicas, vision) para esta version cuantizada; el rendimiento real en tareas puede diferir del modelo BF16.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion puede amplificarlo en dominios sensibles.
- Idiomas soportados no documentados en esta ficha; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribucion y las condiciones del modelo base Qwen3-VL.
- El formato MLX limita el despliegue a Apple Silicon; no es portable directamente a CUDA ni a servidores x86 sin reconversion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Variante 8 bits del mismo autor: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
