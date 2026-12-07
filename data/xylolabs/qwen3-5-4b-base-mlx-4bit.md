# Xylolabs/Qwen3.5-4B-Base-MLX-4bit

## Resumen

Qwen3.5-4B-Base-MLX-4bit es una cuantización de 4 bits del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs y empaquetada en formato MLX para su ejecución nativa en Apple Silicon. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada a reducir el consumo de memoria (de aproximadamente 8 GB en BF16 a 2,37 GB) manteniendo una fidelidad alta respecto al modelo de referencia. El resultado es un checkpoint de 4.205.751.296 parámetros totales, con licencia Apache-2.0 heredada del modelo original.

El modelo resuelve un problema muy concreto: permitir que desarrolladores con hardware Apple (unified memory) ejecuten un LLM de 4B parámetros con contexto de hasta 32K tokens sin necesidad de GPUs dedicadas ni de cuantizaciones genéricas. La model card reporta métricas de fidelidad frente a la referencia BF16: una divergencia KL de 0,0299 y un acuerdo top-1 del 90,35 % sobre WikiText-2, lo que sitúa esta cuantización en un punto de compromiso razonable entre tamaño y calidad.

Es relevante ahora porque el ecosistema MLX ha madurado lo suficiente como para ofrecer alternativas reales a llama.cpp en Mac, y porque los modelos base de la familia Qwen3.5 aportan una base sólida para fine-tuning y para tareas de generación de texto sin las restricciones de un chat template cerrado. La ficha se centra en lo que la información disponible permite afirmar; los detalles de arquitectura interna, datos de entrenamiento y benchmarks de capacidad no están publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (esta version); existe tambien una variante 8-bit de Xylolabs |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen3.5-4B-Base: solo se indica que es un modelo de tipo `qwen3_5`, `base-model`, y que esta version es una cuantizacion de 4 bits. No se especifican el número de capas, la dimensión oculta, el tipo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. Tampoco se detallan los datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO), ya que esa información corresponde al modelo original y no se reproduce en esta ficha.

Lo que sí está documentado es el proceso de cuantización: Xylolabs aplica una cuantización de 4 bits sobre los pesos BF16 del modelo base y publica métricas de fidelidad. La tabla de precisión compara la versión 4-bit (2,37 GB) con la 8-bit (4,47 GB) usando WikiText-2 y un conjunto held-out, midiendo divergencia KL y acuerdo top-1 frente a la referencia BF16. La versión 4-bit obtiene KL de 0,029900 y top-1 del 90,35 % en WikiText-2, y KL de 0,033316 y top-1 del 90,46 % en held-out. La 8-bit alcanza KL de 0,000775 y top-1 del 97,77 % en WikiText-2, y KL de 0,000784 y top-1 del 98,19 % en held-out. Estos datos indican que la cuantización 4-bit introduce una degradación medible pero contenida, mientras que la 8-bit es prácticamente indistinguible del original en estas métricas.

## Capacidades

- Generación de texto autoregresiva: el pipeline declarado es `text-generation` y el modelo es un base model, por lo que está pensado para completar texto y para servir de base a fine-tuning.
- Conversación: la etiqueta `conversational` aparece en los tags de Hugging Face, aunque al ser un modelo base no incluye un chat template específico documentado en la model card.
- Razonamiento y código: no hay información específica en la model card sobre capacidades de razonamiento, matemáticas o generación de código; al ser un modelo base de 4B, su comportamiento en estas tareas dependerá del fine-tuning posterior.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; no se mencionan en la documentación.
- Ejecución en Apple Silicon: capacidad operativa destacada, ya que el formato MLX permite inferencia nativa en chips M-series con memoria unificada.

## Casos de uso

- Prototipado local en Mac: un desarrollador puede ejecutar el modelo con `mlx_lm.generate` en un Mac con memoria unificada y obtener completaciones de texto sin depender de servicios en la nube. Es adecuado porque el checkpoint ocupa 2,37 GB y el contexto de 32K cabe en configuraciones de 128 GB o más.
- Fine-tuning de dominio específico: al ser un modelo base con licencia Apache-2.0, se puede partir de él para adaptarlo a tareas concretas (clasificación, extracción, resumen) mediante LoRA o fine-tuning completo, y luego recuantizarlo.
- Generación de texto asistida en herramientas de escritorio: integración en editores o IDE que necesiten autocompletado o generación de borradores sin conexión, aprovechando la inferencia local en MLX.
- Experimentación académica con cuantización: investigadores que estudien el impacto de la cuantización 4-bit frente a 8-bit pueden usar esta release y su tabla de métricas como caso de estudio reproducible.
- Pipelines de generación de datos sintéticos: el modelo puede generar texto a escala en un Mac para construir datasets de entrenamiento o evaluación, con la ventaja de no requerir GPU.
- Evaluación comparativa de runtimes: sirve como punto de referencia para comparar MLX frente a llama.cpp u otros backends en hardware Apple, usando las métricas de fidelidad publicadas.
- Base para aplicaciones de chat ligero: aunque no es un modelo instruct, la etiqueta `conversational` sugiere que puede usarse en diálogos simples tras un prompt adecuado, siempre que se valide su comportamiento.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 4-bit | MLX 8-bit |
|---|---:|---:|
| Tamano | 2,37 GB | 4,469633989 GB |
| WikiText-2 KL | 0,029900 | 0,000775 |
| WikiText-2 top-1 | 90,35 % | 97,77 % |
| Held-out KL | 0,033316 | 0,000784 |
| Held-out top-1 | 90,46 % | 98,19 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,37 GB de pesos en 4-bit; el consumo real de memoria unificada será mayor por el KV cache, que crece con el contexto (hasta 32K tokens).
- GPU recomendadas: Apple Silicon con memoria unificada. La model card lista configuraciones de 128 GB, 256 GB y 512 GB, todas compatibles con contexto de 32K.
- ¿Cabe en consumer GPU? El formato es MLX, específico de Apple Silicon; no está pensado para GPUs NVIDIA o AMD. En un Mac con 16 GB o 32 GB de memoria unificada debería caber, aunque la model card solo documenta configuraciones de 128 GB o superiores.
- Opciones de despliegue: `mlx-lm` (librería oficial de MLX). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-MLX-4bit | 4,2B | 32K | 4-bit | Apache-2.0 | MLX safetensors |
| Xylolabs/Qwen3.5-4B-Base-MLX-8bit | 4,2B | 32K | 8-bit | Apache-2.0 | MLX safetensors |
| Qwen/Qwen3.5-4B-Base (original) | 4,2B | no disponible | BF16 | Apache-2.0 | safetensors |

La comparación se limita a las variantes del mismo modelo base, ya que la información disponible no incluye otros modelos de la misma categoría con datos verificables. La diferencia principal entre las tres variantes es el tamaño (2,37 GB frente a 4,47 GB frente al original) y la fidelidad medida (top-1 del 90,35 % frente al 97,77 % frente a la referencia).

## Limitaciones y advertencias

- Alucinación: al ser un modelo base de 4B, la generación puede derivar en contenido factualmente incorrecto; no hay evaluación de factualidad en la información disponible.
- Sesgos: no se documentan sesgos conocidos, pero al no haber información sobre el corpus de entrenamiento, no se puede descartar la presencia de sesgos de género, idioma o dominio.
- Contexto e idioma: el contexto máximo documentado es de 32K tokens, pero no se especifica qué idiomas cubre; la ausencia de declaración de idiomas es una limitación para aplicaciones multilingües.
- Licencia: Apache-2.0 permite uso comercial, pero se debe conservar el archivo `NOTICE` con los cambios realizados respecto al modelo original.
- Producción: la cuantización 4-bit introduce una degradación del 9,65 % en top-1 respecto a BF16 en WikiText-2; para tareas sensibles a la precisión, se recomienda validar con la variante 8-bit.
- Compatibilidad: el formato MLX solo funciona en Apple Silicon; no es portable a GPUs NVIDIA ni a servidores x86 sin conversión adicional.
- Modelo base: no incluye instrucciones ni chat template; su uso en conversación requiere prompting manual y validación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
