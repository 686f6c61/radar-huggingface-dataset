# Xylolabs/Arete-27B-MLX-8bit

## Resumen
Arete-27B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (framework MLX) del modelo NousResearch/Arete-27B, publicada por Xylolabs. El modelo base pertenece a la familia Qwen3.5 (tag `qwen3_5`) y cuenta con 26.895.993.856 parametros totales, lo que lo situa en la categoria de modelos densos de aproximadamente 27B. Esta version cuantizada busca preservar la fidelidad numerica del original en BF16 reduciendo el peso del repositorio a 28,6 GB, un tamano manejable en equipos Mac con memoria unificada de 48 GB o superior.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en hardware de consumo Apple sin GPU dedicada, con una degradacion medida muy baja respecto a la referencia BF16: divergencia KL media de 0,001099 en WikiText-2 y una tasa de coincidencia top-1 del 98,30%. Xylolabs publica ademas una variante de 4 bits con calibracion OBS Hessiana para escenarios con menos memoria.

La licencia es Apache 2.0, lo que facilita el uso comercial, aunque la informacion disponible sobre el modelo base (idiomas, contexto nativo, datos de entrenamiento) es muy limitada en la model card de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 26.895.993.856 (aprox. 26,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card (contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | 8-bit affine group size 64, con normas, escalas y sesgos en BF16; existe variante 4-bit OBS mixta (4/6/8 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento
El modelo base NousResearch/Arete-27B emplea una arquitectura transformer densa etiquetada como `qwen3_5`, con aproximadamente 26,9B parametros. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: Xylolabs aplica cuantizacion affine de 8 bits con group size 64, manteniendo normas, escalas y sesgos en BF16. Para la variante de 4 bits emplea calibracion OBS (Optimal Brain Surgeon) basada en informacion Hessiana y precision mixta (4/6/8 bits). La evaluacion se realiza midiendo divergencia KL media y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite cuantificar la perdida de fidelidad de forma objetiva.

## Capacidades
- Generacion de texto conversacional y continuacion de texto (pipeline `text-generation`).
- Razonamiento y respuesta a instrucciones heredados del modelo base (no verificados en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta poblado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion local en Apple Silicon mediante MLX, con API de generacion (`mlx_lm.generate`).

## Casos de uso
- Asistente conversacional local en Mac: usar `mlx_lm.generate` o `mlx_lm.server` para servir un chatbot privado en un MacBook Pro o Mac Studio con 48 GB o mas de memoria unificada, sin enviar datos a la nube.
- Procesamiento de documentos con contexto medio: con 32K tokens de ventana se pueden resumir o extraer informacion de articulos, contratos o informes de decenas de paginas en una sola pasada.
- Generacion de codigo en local: el modelo hereda las capacidades del base Qwen3.5, habitualmente fuerte en programacion; util para autocompletado y refactorizacion en entornos sin conexion.
- Prototipado de agentes y pipelines: al ejecutarse con MLX se puede integrar en scripts Python para tareas de extraccion estructurada, clasificacion y generacion por lotes.
- Investigacion y evaluacion de cuantizaciones: la publicacion incluye metricas KL y top-1 frente a BF16, lo que la convierte en referencia para estudiar el impacto de la cuantizacion 8-bit en modelos de 27B.
- Despliegue en estaciones de trabajo Apple para equipos pequenos: un Mac Studio de 128 GB puede servir el modelo a varios usuarios internos mediante la API compatible de MLX.
- Fine-tuning ligero o evaluacion comparativa: al estar en safetensors MLX, sirve como punto de partida para LoRA o para comparar contra la variante de 4 bits en funcion del presupuesto de memoria.

## Benchmarks y rendimiento

| Metrica | MLX 8-bit | MLX 4-bit OBS |
|---|---:|---:|
| Tamano | 28,58 GB | 15,49 GB |
| WikiText-2 KL (media) | 0,001099 | 0,019636 |
| WikiText-2 top-1 | 98,30% | 93,39% |
| Held-out KL (media) | 0,001382 | 0,034444 |
| Held-out top-1 | 98,72% | 93,48% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden fidelidad respecto a BF16, no calidad absoluta del modelo.

## Requisitos de hardware
- VRAM/memoria unificada estimada: 28,58 GB de pesos; con overhead de contexto y KV cache, se recomienda un minimo de 48 GB de memoria unificada para 32K de contexto.
- Equipos validados en la model card: MacBook Pro y Mac mini con 48 GB, MacBook Pro y Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por esta publicacion, que esta pensada para MLX en Apple Silicon. Para CUDA habria que usar el modelo base o convertirlo.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere Apple Silicon con memoria unificada de al menos 48 GB.
- Opciones de despliegue: `mlx_lm` (CLI `mlx_lm.generate` y servidor `mlx_lm.server`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Arete-27B-MLX-8bit (esta ficha) | 26,9B | 32K | MLX 8-bit, Apple Silicon | Apache 2.0 | Hugging Face |
| Xylolabs/Arete-27B-MLX-4bit | 26,9B | 32K | MLX 4-bit mixto, Apple Silicon | Apache 2.0 | Hugging Face |
| NousResearch/Arete-27B (base) | 26,9B | No disponible | BF16, CUDA/CPU/MLX | Apache 2.0 (segun esta ficha) | Hugging Face |

No se dispone de datos de benchmarks de tareas que permitan comparar calidad con modelos de otras familias; la comparacion se limita a tamano, formato y fidelidad de cuantizacion.

## Limitaciones y advertencias
- La model card no documenta sesgos, idiomas ni datos de entrenamiento del modelo base; no se puede garantizar un comportamiento multilingue ni libre de sesgos.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones de veracidad publicadas.
- La cuantizacion 8-bit introduce una divergencia KL de 0,001099 y un 1,70% de discrepancias top-1 frente a BF16 en WikiText-2; en tareas sensibles a tokens exactos (codigo, matematicas) conviene validar.
- El contexto maximo practico indicado es 32K; superarlo no esta soportado segun la model card.
- Requiere hardware Apple Silicon con memoria unificada elevada; no es desplegable en GPUs NVIDIA sin conversion.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base NousResearch/Arete-27B antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Arete-27B-MLX-4bit
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Repositorio de herramientas de cuantizacion Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
