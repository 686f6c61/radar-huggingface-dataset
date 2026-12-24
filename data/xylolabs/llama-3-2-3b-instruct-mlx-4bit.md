# Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit

## Resumen

Llama-3.2-3B-Instruct-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo instructivo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs. Está pensada para ejecutar inferencia de un modelo Llama 3.2 de 3.000 millones de parámetros en Apple Silicon (chips de la serie M) aprovechando el framework MLX de Apple, con huella de memoria reducida (1,850 GB en disco) para equipos con memoria unificada limitada.

El modelo base es un transformer decoder-only denso de ~3B parámetros con ventana de contexto de 128K tokens (32K en la tabla de hardware del autor), entrenado por Meta para generación de texto, conversación, razonamiento y código. Esta versión cuantizada a 4 bits conserva la licencia Llama 3.2 Community License y se distribuye en safetensors, lista para usarse con mlx_lm.

Su relevancia práctica es que permite desplegar un modelo conversacional de calidad razonable en portátiles Mac con 16 GB de memoria unificada, sin GPU dedicada, a costa de una pérdida medible de precisión frente a la referencia BF16 (KL media de 0,0376 en WikiText-2 y 90,15% de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | ~3B (modelo base Llama-3.2-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens en el modelo base; 32K indicado en la tabla de hardware del autor |
| Tipos de cuantizacion | 4-bit MLX (por debajo de 4,5 bpw) |
| Idiomas soportados | no disponible (el modelo base Llama 3.2 soporta oficialmente 8 idiomas, pero la model card no lo detalla) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del checkpoint meta-llama/Llama-3.2-3B-Instruct (commit `0cb88a4f`), un transformer decoder-only denso con atención por grupos (GQA) y tokenizador Llama 3. El autor ha convertido los pesos a MLX y los ha cuantizado a 4 bits con un presupuesto inferior a 4,5 bits por peso (bpw), orientado a escenarios con memoria limitada. No se documenta en la información disponible ningún entrenamiento adicional ni ajuste fino por parte de Xylolabs: se trata exclusivamente de conversión y cuantización de pesos.

La model card reporta métricas de fidelidad frente a la referencia BF16: divergencia KL media y acuerdo top-1 en WikiText-2, chat y prosa retenida. Para la variante 4-bit, la KL media es 0,037574 en WikiText-2 (90,15% top-1), 0,041731 en chat (91,31% top-1) y 0,050510 en prosa retenida (87,10% top-1). El autor compara estas cifras con sus variantes de 3, 6 y 8 bits, mostrando que el salto de calidad entre 4 y 6 bits es notable (la 6-bit baja la KL a 0,001929 en WikiText-2). No se detallan datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas del modelo base Llama 3.2 (la model card no enumera idiomas).
- Razonamiento y respuesta a instrucciones, heredados del ajuste instructivo de Llama 3.2.
- Generación de código y matemáticas básicas, propias del modelo base de 3B.
- Soporte de conversaciones multi-turno con historial.
- Ventana de contexto amplia (hasta 128K en el modelo base; 32K en la tabla de hardware del autor).
- No se documenta soporte explícito de tool calling, function calling, modo thinking, visión ni audio en esta cuantización.
- Ejecución nativa en Apple Silicon mediante MLX (mlx_lm).

## Casos de uso

- Asistente conversacional local en Mac: ejecutar un chatbot privado en un MacBook Air con 16 GB de memoria unificada usando `mlx_lm.generate`, sin enviar datos a la nube.
- Prototipado rápido de aplicaciones de texto en Apple Silicon: validar prompts y flujos conversacionales con un modelo de 3B antes de escalar a modelos mayores o a producción en servidor.
- Generación de texto en entornos sin GPU dedicada: portátiles y Mac mini donde no hay CUDA disponible y se quiere un modelo instructivo razonable con 1,85 GB de pesos.
- Resumen y reescritura de documentos cortos: aprovechar la ventana de contexto del modelo base para condensar informes o correos en local.
- Generación asistida de código en el editor: completar fragmentos y explicar código con latencia baja en hardware Apple, aceptando la pérdida de precisión del 4-bit.
- Educación y experimentación: estudiar el efecto de la cuantización comparando esta variante 4-bit con las variantes 3, 6 y 8 bits del mismo autor mediante las métricas KL y top-1 publicadas.
- Filtrado y clasificación de texto por lotes: procesar grandes volúmenes de texto en local con un modelo pequeño y cuantizado para tareas de etiquetado simple.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Publica métricas de fidelidad de cuantización frente a la referencia BF16:

| Variante | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 1,850 | 0,037574 | 90,15% | 0,041731 | 91,31% | 0,050510 | 87,10% |
| Xylolabs MLX 8-bit | 3,414 | 0,001313 | 98,14% | 0,001379 | 98,69% | 0,001863 | 97,75% |
| Xylolabs MLX 6-bit | 2,766 | 0,001929 | 97,65% | 0,002904 | 97,80% | 0,002717 | 96,71% |
| Xylolabs MLX 3-bit | 1,680 | 0,097052 | 85,86% | 0,104113 | 86,78% | 0,112110 | 81,71% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,850 GB de pesos en disco; el autor indica que cabe en Mac con 16 GB de memoria unificada con contexto de 32K.
- Hardware recomendado por el autor: MacBook Air, Mac mini, MacBook Pro, Mac Studio y Mac Studio Ultra con 16, 24, 36, 48, 64, 128 y 256 GB de memoria unificada, todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX está orientado a Apple Silicon y no se documenta ejecución en CUDA.
- Consumer GPU: no disponible para GPUs NVIDIA/AMD; en Apple Silicon cabe en cualquier Mac con 16 GB o más.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit --prompt "Hello"`), según la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-MLX-4bit | ~3B | 128K base / 32K en tabla | 4-bit MLX | Llama 3.2 Community | Hugging Face, MLX |
| Xylolabs Llama-3.2-3B-Instruct-MLX-8bit | ~3B | 128K base | 8-bit MLX | Llama 3.2 Community | Hugging Face, MLX |
| meta-llama/Llama-3.2-3B-Instruct | ~3B | 128K | BF16 | Llama 3.2 Community | Hugging Face, MLX, transformers |
| Llama-3.2-1B-Instruct | ~1B | 128K | BF16 | Llama 3.2 Community | Hugging Face |

Frente a la variante 8-bit del mismo autor, la 4-bit ocupa casi la mitad de espacio (1,850 GB frente a 3,414 GB) pero pierde precisión: la KL en WikiText-2 sube de 0,001313 a 0,037574 y el acuerdo top-1 baja de 98,14% a 90,15%. Frente al modelo base en BF16, la 4-bit permite ejecutarlo en Mac de 16 GB a cambio de esa pérdida de fidelidad. No se proporcionan comparativas con modelos de otros fabricantes (Qwen, Gemma, Mistral) en la información disponible.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce una pérdida medible de precisión: 90,15% de acuerdo top-1 en WikiText-2 y 87,10% en prosa retenida frente a BF16. Para tareas sensibles a la exactitud conviene usar la variante 6-bit u 8-bit.
- El modelo base Llama 3.2 de 3B tiene capacidad limitada de razonamiento y matemáticas comparado con modelos de mayor tamaño; el riesgo de alucinación es relevante en tareas factuales.
- La model card no enumera idiomas soportados; el modelo base Llama 3.2 está oficialmente orientado a inglés, alemán, francés, italiano, portugués, hindi, español y tailandés, pero no se verifica en esta cuantización.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar `LICENSE.txt` y `USE_POLICY.md` antes de un despliegue comercial.
- El formato MLX está restringido a Apple Silicon; no es directamente portable a CUDA ni a servidores x86 sin reconversión.
- La tabla de hardware del autor indica contexto de 32K, mientras que el modelo base soporta 128K; no se aclara si la limitación a 32K es de memoria o de configuración.
- El repositorio tiene 269 descargas y 0 likes; no hay evidencia de validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
