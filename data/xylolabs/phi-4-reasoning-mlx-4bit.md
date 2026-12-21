# Xylolabs/Phi-4-reasoning-MLX-4bit

## Resumen

Phi-4-reasoning-MLX-4bit es una cuantización en 4 bits del modelo microsoft/Phi-4-reasoning, publicada por Xylolabs y orientada a ejecución local sobre Apple Silicon mediante el framework MLX de Apple. El modelo original es un transformer de la familia Phi-3/Phi-4 especializado en razonamiento, y esta versión cuantizada lo adapta para su despliegue en equipos con memoria unificada desde 16 GB.

La cuantización emplea una estrategia mixta de 4/6/8 bits con calibración Hessian OBS (Optimal Brain Surgeon), manteniendo normas, escalas y sesgos en BF16. El repositorio ocupa 8,6 GB y se distribuye con licencia MIT, lo que facilita su uso comercial y su integración en aplicaciones locales de generación de texto y razonamiento.

Su relevancia radica en que permite ejecutar un modelo de razonamiento de la familia Phi-4 en portátiles y equipos de sobremesa con Apple Silicon sin necesidad de GPUs dedicadas, con una pérdida de fidelidad medida y documentada frente a la referencia en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-3/Phi-4, tag `phi3`) |
| Parametros totales | No disponible (el recuento del repositorio no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K según memoria unificada (8K en equipos de 16 GB) |
| Tipos de cuantizacion | 4-bit mixto (4/6/8 bits, affine g=64, normas/escalas/sesgos en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base, microsoft/Phi-4-reasoning, es un transformer de la familia Phi-4 orientado a tareas de razonamiento. Esta versión concreta no ha sido reentrenada: es una cuantización post-entrenamiento del checkpoint `1de18ec9` de microsoft/Phi-4-reasoning, realizada con calibración Hessian OBS y cuantización mixta de 4/6/8 bits con grupo affine de 64, manteniendo normas, escalas y sesgos en BF16.

La evaluación de fidelidad se realizó midiendo la divergencia KL media y la concordancia top-1 frente a la referencia en BF16 sobre WikiText-2 y prosa reservada. Los detalles completos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento multi-paso, al ser una variante de la familia Phi-4-reasoning.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Ejecución local en Apple Silicon mediante MLX (librería `mlx-lm`).
- Compatibilidad con el pipeline `text-generation` de Hugging Face.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Asistente conversacional local en portátiles Apple Silicon: el modelo puede ejecutarse en MacBook Air o Mac mini con 16 GB de memoria unificada con una ventana de 8K, lo que permite mantener conversaciones multi-turno sin conexión a servicios en la nube.
- Razonamiento y resolución de problemas en entornos sin GPU dedicada: al caber en equipos de 24 GB o más con contexto de 32K, es adecuado para tareas de análisis y deducción en estaciones de trabajo Mac.
- Prototipado de aplicaciones de IA en macOS: la integración con `mlx_lm.generate` facilita pruebas rápidas de prompts y flujos de generación antes de escalar a modelos mayores.
- Procesamiento de documentos largos en local: con 32K de contexto en equipos de 24 GB o más, permite resumir o analizar textos extensos sin enviar datos a terceros.
- Educación e investigación: al tener licencia MIT y ejecutarse localmente, es útil para experimentos académicos sobre cuantización y razonamiento en hardware de consumo.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de divergencia KL y concordancia top-1 frente a BF16, lo que lo convierte en un caso de estudio para medir el impacto de la cuantización en modelos de razonamiento.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a la referencia en BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 8,57 GB | 0,016709 | 93,70% | 0,009729 | 95,21% |
| Xylolabs MLX 8-bit | 15,58 GB | 0,000518 | 98,29% | 0,000409 | 98,58% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 8,6 GB; según la tabla del autor, funciona desde 16 GB de memoria unificada (contexto 8K) y desde 24 GB con contexto de 32K.
- GPU recomendadas: Apple Silicon (MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra). No está pensado para GPUs NVIDIA/AMD, al usar el framework MLX.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon desde 16 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/Phi-4-reasoning-MLX-4bit`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-MLX-4bit | No disponible | Hasta 32K (8K en 16 GB) | MLX safetensors 4-bit | MIT | Hugging Face (207 descargas) |
| Xylolabs/Phi-4-reasoning-MLX-8bit | No disponible | No disponible | MLX safetensors 8-bit | MIT | Hugging Face |
| microsoft/Phi-4-reasoning (BF16) | No disponible | No disponible | Safetensors BF16 | No disponible en la información | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas en la información disponible; no se dispone de datos de modelos alternativos de otras familias.

## Limitaciones y advertencias

- La cuantización en 4 bits introduce pérdida de fidelidad medible: divergencia KL de 0,016709 y concordancia top-1 del 93,70% en WikiText-2 frente a BF16.
- El modelo está restringido a entornos Apple Silicon con MLX; no es directamente desplegable en GPUs NVIDIA/AMD ni con runtimes estándar como vLLM o llama.cpp.
- La longitud de contexto efectiva depende de la memoria unificada disponible: 8K en equipos de 16 GB y 32K en equipos de 24 GB o más.
- Los idiomas soportados no están documentados en la información disponible.
- El recuento de parámetros del repositorio no está verificado, por lo que no debe inferirse el tamaño del modelo a partir de él.
- Riesgo de alucinación y sesgos: no documentados específicamente para esta cuantización; deben asumirse los del modelo base.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base microsoft/Phi-4-reasoning antes de producción.
- El número de descargas (207) y likes (0) indica un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Variante 8-bit: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-8bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-reasoning-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
