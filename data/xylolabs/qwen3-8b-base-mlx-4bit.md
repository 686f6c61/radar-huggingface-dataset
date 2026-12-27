# Xylolabs/Qwen3-8B-Base-MLX-4bit

## Resumen
Qwen3-8B-Base-MLX-4bit es una cuantización en 4 bits de Qwen/Qwen3-8B-Base publicada por Xylolabs, lista para su uso con la biblioteca `mlx` y `mlx-lm`. El objetivo es ofrecer una versión reducida (5,00 GB de pesos) del modelo base de Qwen de 8.000 millones de parámetros, pensada para inferencia de texto sobre Apple Silicon con memoria unificada.

Se trata de un modelo base, no ajustado para seguir instrucciones ni para chat, por lo que genera continuaciones de texto en lugar de respuestas conversacionales. La cuantización a 4 bits se evaluó contra la referencia en BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2 y un conjunto reservado (held-out).

Su relevancia radica en el equilibrio entre tamaño (5,00 GB frente a los 8,70 GB de la variante MLX 8-bit) y degradación medida (KL de 0,024076 en WikiText-2 y 0,015168 en held-out), lo que permite ejecutar un modelo base de 8B en equipos Apple con memoria unificada a un coste de calidad cuantificado de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), no se detalla variante concreta; modelo base |
| Parametros totales | 8B (derivado de Qwen/Qwen3-8B-Base; recuento del repo no verificado) |
| Parametros activos | No es MoE |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX 4-bit (tambien existe variante MLX 8-bit del mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (`library_name: mlx`) |

## Arquitectura y entrenamiento
El modelo es una cuantización a 4 bits de Qwen/Qwen3-8B-Base, un transformer de 8B parámetros de la familia Qwen3 en su variante base. No se publican en la información disponible detalles sobre la composición del dataset de entrenamiento original, número de tokens, ni si hubo etapas de RLHF o DPO; al tratarse de un modelo base, es esperable que no incluya ajuste por preferencias, pero no se confirma en la ficha.

La aportación técnica de esta publicación es la cuantización en MLX 4-bit y su evaluación frente a la referencia BF16: divergencia KL media de 0,024076 en WikiText-2 (top-1 del 92,37 %) y 0,015168 en held-out (top-1 del 94,29 %). La variante 8-bit del mismo autor logra KL de 0,002972 (WikiText-2) y 0,001163 (held-out), con top-1 del 95,691 % y 97,725 % respectivamente, a un tamaño de 8,703049 GB.

## Capacidades
- Generación de texto autoregresiva a partir de prompts (modelo base, sin ajuste de instrucciones).
- Continuación y completado de texto técnico y general.
- Ser punto de partida para fine-tuning posterior, dado que es la versión base de Qwen3-8B.
- Ejecución nativa en Apple Silicon mediante `mlx` y `mlx-lm`.
- Ventana de contexto de 32K según la tabla de hardware de la model card.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Soporte multilingüe no disponible en la información proporcionada.

## Casos de uso
- Generación de texto en local sobre Mac: usar `mlx_lm.generate` con prompts de continuación (por ejemplo, "A heat pump works by") para obtener texto de dominio técnico sin depender de servicios en la nube, aprovechando el tamaño reducido de 5,00 GB.
- Base para fine-tuning en Apple Silicon: emplear los pesos 4-bit o su referencia bajo licencia Apache-2.0 como punto de partida para adaptar el modelo a un dominio concreto (documentación técnica, código, textos legales).
- Evaluación y benchmarking en MLX: usar los CSV de precisión (`accuracy-by-size.csv`, `BENCHMARKS.md`) para comparar variantes 4-bit y 8-bit en KL y top-1 antes de decidir el despliegue.
- Prototipado de pipelines de texto en portátiles Apple con memoria unificada, validando calidad frente a la referencia BF16 antes de escalar a producción.
- Completado de texto en herramientas de edición o IDE con integración local, aprovechando la ventana de 32K para contexto de documentos extensos.
- Estudio académico de cuantización: analizar la degradación introducida por 4-bit frente a 8-bit y BF16 en un modelo base de 8B con métricas KL y top-1 publicadas.

## Benchmarks y rendimiento

| Metrica | MLX 4-bit (5,00 GB) | MLX 8-bit (8,703049 GB) |
|---|---:|---:|
| WikiText-2 KL | 0,024076 | 0,002972 |
| WikiText-2 top-1 | 92,37 % | 95,691 % |
| Held-out KL | 0,015168 | 0,001163 |
| Held-out top-1 | 94,29 % | 97,725 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La referencia de comparación es BF16.

## Requisitos de hardware
- Tamaño de pesos: 5,00 GB (4-bit); la variante 8-bit ocupa 8,703049 GB.
- Hardware objetivo declarado: Apple Silicon con memoria unificada de 128 GB, 256 GB o 512 GB según la tabla de la model card.
- No se especifican GPU NVIDIA ni requisitos de VRAM; el formato MLX está orientado a Apple Silicon.
- Despliegue: `mlx-lm` sobre MLX (`pip install mlx-lm`; comando de ejemplo `mlx_lm.generate --model Xylolabs/Qwen3-8B-Base-MLX-4bit --prompt "..."`).
- Latencia y throughput: no disponibles en la información proporcionada.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Calidad (KL WikiText-2 / top-1) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| Xylolabs/Qwen3-8B-Base-MLX-4bit | 8B | 32K | 5,00 GB | 0,024076 / 92,37 % | Apache-2.0 | Hugging Face, 327 descargas |
| Xylolabs/Qwen3-8B-Base-MLX-8bit | 8B | 32K | 8,703049 GB | 0,002972 / 95,691 % | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B-Base (BF16) | 8B | No disponible en esta ficha | No disponible | Referencia | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias
- Es un modelo base: no sigue instrucciones ni mantiene formato conversacional de forma fiable; para chat o tareas con instrucciones requiere ajuste posterior.
- La cuantización 4-bit introduce una degradación medible frente a BF16 (KL de 0,024076 en WikiText-2, top-1 del 92,37 %); si la precisión es crítica, la variante 8-bit reduce la pérdida aproximadamente un orden de magnitud en KL.
- Riesgo de alucinación inherente a un modelo base de 8B sin ajuste por preferencias; no se documentan salvaguardas.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe más allá de lo que herede de Qwen3-8B-Base.
- El formato MLX limita su uso a entornos Apple Silicon; no es directamente portable a ecosistemas CUDA sin reconversión.
- El recuento de parámetros del repositorio no está verificado; el tamaño de pesos (5,00 GB) es el dato fiable para planificar memoria.
- Licencia Apache-2.0, permisiva para uso comercial; los cambios respecto al modelo original se listan en `NOTICE` y deben conservarse.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-base-mlx-4bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precisión: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit/blob/main/accuracy-by-size.csv
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit/blob/main/BENCHMARKS.md
- Gráfica KL: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit/resolve/main/accuracy-kl-dark.png
- Gráfica top-1: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit/resolve/main/accuracy-top1-dark.png
