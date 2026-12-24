# Xylolabs/Mistral-7B-v0.3-MLX-3bit

## Resumen

Mistral-7B-v0.3-MLX-3bit es una version cuantizada a 3 bits del modelo base Mistral-7B-v0.3 de Mistral AI, distribuida en formato MLX por Xylolabs. El objetivo es ofrecer una variante de muy bajo peso (3,53 GB) que pueda ejecutarse en memoria limitada, especialmente en hardware Apple Silicon, donde MLX es el framework nativo de inferencia.

El modelo subyacente, Mistral-7B-v0.3, es un transformer decoder-only de aproximadamente 7.000 millones de parametros con vocabulario ampliado a 32.768 tokens respecto a v0.2. La version publicada aqui aplica cuantizacion de 3 bits (por debajo de 4,5 bits por peso) y se mantiene la licencia Apache 2.0 del modelo original.

La relevancia de esta ficha radica en su perfil de compromiso entre tamano y calidad: el autor publica metricas de divergencia KL y coincidencia top-1 frente a la referencia en BF16, lo que permite evaluar con datos explicitos la perdida de calidad de esta cuantizacion extrema antes de desplegarla. El repo tiene 932 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 7B v0.3, modelo base) |
| Parametros totales | No disponible (recuento sin verificar; no inferible del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3-bit (MLX); el autor publica tambien variantes 4-bit, 6-bit y 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 3,5 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Mistral-7B-v0.3, un transformer decoder-only de Mistral AI. La diferencia principal respecto a v0.2 es la extension del vocabulario hasta 32.768 tokens. No se proporcionan en la informacion disponible detalles sobre el numero de capas, dimensiones de atencion, uso de sliding window attention o datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la model card facilitada.

Sobre la cuantizacion aplicada: Xylolabs ha convertido los pesos originales al formato MLX y los ha cuantizado a 3 bits, con un tamano de archivo de 3,53 GB. El autor declara haber medido la divergencia KL frente a la referencia BF16 sobre tres conjuntos (WikiText-2, Chat y Held-out) y una comprobacion de respuestas (7/7). No se detalla la metodologia de cuantizacion (si es GPTQ, grupo de calibracion, granularidad por canal o por grupo) mas alla de la referencia al repositorio tensix-bfp-gptq en los assets del autor.

## Capacidades

- Generacion de texto autoregresiva en ingles (idioma declarado por el modelo base; la ficha no lista idiomas).
- Razonamiento de proposito general y generacion de codigo, heredados de Mistral-7B-v0.3.
- Capacidad de fine-tuning posterior: al ser el modelo base (no Instruct), esta pensado como punto de partida para ajuste.
- No se documenta soporte explicito de tool calling, function calling ni agentes en la informacion disponible.
- No se documenta modo de pensamiento (etiquetas think), vision ni audio.
- El modelo base no incorpora mecanismos de moderacion segun la model card de Mistral.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y los 3,53 GB de pesos permiten cargar el modelo en Macs con memoria unificada limitada (por ejemplo, 16 GB) usando `mlx_lm.generate`, sin necesidad de GPU dedicada.
- Prototipado de aplicaciones en portatiles: al caber en memoria de un portatil Apple, permite iterar sobre prompts y pipelines de generacion de texto sin depender de la nube.
- Generacion de texto en entornos con restriccion de memoria: el autor indica explicitamente que esta cuantizacion es "for memory-limited use", por lo que encaja en dispositivos o contenedores con presupuesto de RAM/VRAM muy ajustado.
- Punto de partida para fine-tuning ligero: al ser un modelo base con licencia Apache 2.0 y pesos ligeros, puede servir como inicializacion para ajustes especificos en dominios acotados, con menor coste de almacenamiento y transferencia.
- Evaluacion comparativa de cuantizacion: el autor publica metricas KL y top-1 frente a BF16, lo que permite usar esta variante en estudios de trade-off calidad/tamano junto a las versiones 4, 6 y 8 bits.
- Despliegue en pipelines de generacion de texto de baja criticidad: tareas como autocompletado, resumenes o reescritura donde una perdida de calidad (top-1 de 89,64% en WikiText-2) sea aceptable a cambio de reducir el peso a 3,53 GB.

## Benchmarks y rendimiento

El autor proporciona metricas de fidelidad frente a la referencia BF16 (no benchmarks estandar como MMLU o HumanEval). Se reproducen a continuacion:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 3,53 GB | 0,057627 | 89,64% | 0,044853 | 90,94% | 0,040110 | 90,55% | 7/7 |
| Xylolabs MLX 4-bit | 4,20 GB | 0,017594 | 93,20% | 0,012895 | 94,82% | 0,016213 | 93,12% | - |
| Xylolabs MLX 6-bit | 6,07 GB | 0,001082 | 98,26% | 0,000843 | 98,76% | 0,000899 | 98,35% | 6/7 |
| Xylolabs MLX 8-bit | 7,70 GB | 0,000534 | 98,74% | 0,000475 | 99,06% | 0,000659 | 98,86% | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repo pesa 3,5 GB y la tabla del autor indica 3,53 GB para los pesos en 3 bits. La memoria total necesaria para ejecutar la inferencia (pesos mas cache KV y activaciones) no se especifica en la informacion disponible.
- GPU recomendadas: no se indican modelos concretos. Al estar en formato MLX, el destino principal es hardware Apple Silicon con memoria unificada.
- Cabe en GPU de consumo: no se confirma en la informacion disponible; el autor orienta explicitamente esta variante a entornos con memoria limitada.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/Mistral-7B-v0.3-MLX-3bit --prompt "Hello"`) y la guia del Model Zoo de Xylolabs. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Cuantizacion | Calidad vs BF16 (top-1 WikiText-2) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Xylolabs Mistral-7B-v0.3 MLX 3-bit | 3,53 GB | 3-bit | 89,64% | Apache 2.0 | MLX (Hugging Face) |
| Xylolabs Mistral-7B-v0.3 MLX 4-bit | 4,20 GB | 4-bit | 93,20% | Apache 2.0 | MLX (Hugging Face) |
| Xylolabs Mistral-7B-v0.3 MLX 6-bit | 6,07 GB | 6-bit | 98,26% | Apache 2.0 | MLX (Hugging Face) |
| Xylolabs Mistral-7B-v0.3 MLX 8-bit | 7,70 GB | 8-bit | 98,74% | Apache 2.0 | MLX (Hugging Face) |
| mistralai/Mistral-7B-v0.3 (BF16) | No disponible | Sin cuantizar | Referencia | Apache 2.0 | Hugging Face (transformers / mistral-inference) |

No se dispone de datos de comparativas con cuantizaciones de otros autores (GGUF, GPTQ, AWQ) en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: frente a BF16, la variante 3-bit alcanza un 89,64% de coincidencia top-1 en WikiText-2 y 90,55% en held-out, sensiblemente inferior a las versiones 4-bit (93,20%) y superiores. Es una degradacion no despreciable para tareas sensibles.
- La model card del modelo base advierte de que Mistral 7B no incorpora mecanismos de moderacion; no hay garantias de cumplimiento de guardrails sin filtros adicionales.
- Riesgo de alucinacion: inherente a un modelo de 7B de generacion libre; la cuantizacion agresiva a 3 bits puede ampliarlo.
- La informacion disponible no detalla los idiomas soportados ni la longitud de contexto; cualquier uso multilingue o con contextos largos debe validarse empiricamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y mantencion del aviso de licencia; el modelo base es de Mistral AI y la cuantizacion es de Xylolabs.
- Compatibilidad restringida: el formato MLX no es portable a `llama.cpp`, `vLLM` o `transformers` sin reconversion; el despliegue productivo fuera de ecosistema Apple requiere pasos adicionales.
- El numero de descargas (932) y likes (0) es bajo, lo que limita la validacion comunitaria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/mistral-7b-v0.3-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (referenciado en assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-3bit/blob/main/BENCHMARKS.md
