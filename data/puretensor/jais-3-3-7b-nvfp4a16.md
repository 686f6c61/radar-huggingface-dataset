# puretensor/Jais-3-3.7B-NVFP4A16

## Resumen

Jais-3-3.7B-NVFP4A16 es una cuantizacion de 4 bits del modelo Jais-3-3.7B, un modelo de lenguaje de Inception (Inception42) orientado a texto y especializado en arabe e ingles. El checkpoint lo publica PureTensor, un tercero no afiliado a los autores originales del modelo, y aplica cuantizacion de solo pesos (W4A16) con el esquema NVFP4A16 sobre los pesos BF16 oficiales. El objetivo es reducir el espacio en disco y acelerar la inferencia sin degradar de forma apreciable la calidad en arabe.

El modelo base tiene 5.058.255.360 parametros reales segun los safetensors (el nombre comercial "3.7B" no coincide con el conteo efectivo), una ventana de contexto que la model card no detalla y una plantilla de chat que exige un campo de razonamiento en los turnos del asistente. La cuantizacion mantiene en BF16 las embeddings de tokens, la cabeza de salida, todas las normas y todas las activaciones, y cuantiza solo los pesos de las capas `Linear` de los 36 bloques del transformer.

La relevancia de esta ficha es doble: por un lado, es un ejemplo practico de cuantizacion NVFP4 con GPTQ calibrada en dos idiomas y validada con tests pareados de McNemar y divergencia KL; por otro, documenta con honestidad un compromiso real: la calibracion mixta arabe/ingles preserva el rendimiento en arabe y en GSM8K pero pierde 4 puntos en MMLU en ingles respecto a BF16. El autor advierte que es un lanzamiento de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Jais-3), 36 bloques, con codigo personalizado (`custom_code`) |
| Parametros totales | 5.058.255.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4A16 (W4A16): valores de 4 bits E2M1, una escala FP8 E4M3 por grupo de 16 y una escala FP32 por tensor; metodo GPTQ con `block_size` 128, `dampening_frac` 0.01 y `actorder` estatico |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con `compressed-tensors` (`nvfp4-pack-quantized`); tamano del repo 4,7 GB frente a 10,12 GB en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Jais-3 con 36 bloques. La cuantizacion afecta exclusivamente a los pesos de las capas `Linear` de esos 36 bloques; las embeddings de tokens y la cabeza de salida se mantienen en BF16 (aproximadamente un cuarto de los parametros, lo que explica que el archivo sea 2,2 veces mas pequeno y no 3,5), igual que todas las normas y todas las activaciones. El esquema es de solo pesos: las activaciones permanecen en 16 bits, lo que segun el autor evita la perdida severa de calidad de una cuantizacion completa W4A4 (que perdio 6,3 puntos en MMLU, 4,7 en ArabicMMLU y 6,0 en GSM8K servido, sin ser mas rapida).

La calibracion uso 2.048 muestras con formato de chat de hasta 2.048 tokens cada una: 1.024 pares de instruccion y respuesta en arabe de las primeras filas de `arbml/CIDAR` y 1.024 de `mlabonne/open-perfectblend`. Las herramientas empleadas fueron llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1. La plantilla de chat del modelo base exige un campo de razonamiento en los turnos del asistente; para calibracion y evaluacion se paso un campo `reasoning_content` vacio. No se detalla en la informacion disponible el volumen de tokens de preentrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en arabe e ingles, con plantilla de chat que incluye un campo de razonamiento (`reasoning_content`) en los turnos del asistente.
- Razonamiento y conocimiento general medido en MMLU (64,28 de accuracy) y ArabicMMLU (61,81 de accuracy).
- Razonamiento matematico de varios pasos medido en GSM8K (79,23 de exact match en la evaluacion del autor; 78,77 servido a traves de la API de completions de vLLM).
- Capacidad multilingue limitada a arabe e ingles; no se declaran otros idiomas.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo thinking explicito mas alla del campo de razonamiento de la plantilla de chat.

## Casos de uso

- Atencion al cliente en arabe: el modelo puede gestionar conversaciones multi-turno con la plantilla de chat nativa y responder en arabe estandar, idioma para el que fue calibrada la cuantizacion con pares de instruccion de CIDAR.
- Asistentes conversacionales bilingues arabe/ingles: la calibracion mixta mantiene la divergencia KL baja en ambos idiomas (0,047 en wiki ingles y 0,048 en arabe), lo que permite desplegar un unico checkpoint para usuarios que alternan idiomas.
- Despliegue en produccion con vLLM: el checkpoint se sirve con `vllm serve PureTensorAI/Jais-3-3.7B-NVFP4A16 --trust-remote-code` y rinde aproximadamente 1,78 veces mas rapido que BF16 en un solo flujo, lo que reduce coste por token en GPUs Blackwell.
- Razonamiento matematico asistido en arabe: con 79,23 de exact match en GSM8K, es adecuado para tutoria o resolucion de problemas aritmeticos paso a paso en entornos educativos.
- Clasificacion y respuesta a preguntas sobre examenes academicos: los resultados en ArabicMMLU (61,81) permiten usarlo como base para sistemas de evaluacion o generacion de preguntas de opcion multiple en arabe.
- Prototipado e investigacion: al ser un lanzamiento de prueba con licencia Apache 2.0 y solo 4,7 GB, es util para experimentar con cuantizacion NVFP4 y GPTQ en pipelines de investigacion sin requerir hardware de gama alta.
- Generacion de contenido y resumenes en ingles: pese a la perdida de 4 puntos en MMLU, conserva calidad suficiente para tareas generativas donde la precision en conocimiento factual no es critica.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con BF16 como referencia y test pareado de McNemar:

| Benchmark | BF16 | Este checkpoint | Cambio | Test pareado |
|---|---:|---:|---:|---|
| ArabicMMLU, accuracy (14.455 preguntas) | 61,56 | 61,81 | +0,25 | 675 perdidas, 712 ganadas, p = 0,33 |
| GSM8K, exact match (1.319 problemas) | 79,45 | 79,23 | -0,22 | 79 perdidas, 76 ganadas, p = 0,87 |
| MMLU, accuracy (14.042 preguntas) | 68,28 | 64,28 | -4,00 | 1.024 perdidas, 462 ganadas, p = 4e-49 |
| WikiText-2, perplejidad (131.072 tokens) | 11,67 | 12,21 | +0,54 | No disponible |

Divergencia KL respecto a BF16:

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test (ingles) | 131.072 | 0,047 | 0,37 | 88,9% |
| Chat (`HuggingFaceH4/ultrachat_200k`, `test_sft`, 256 conversaciones, ingles) | 238.748 | 0,061 | 0,85 | 90,9% |
| Arabe (`arbml/CIDAR`, 256 pares desde la fila 9.000) | 64.040 | 0,048 | 0,81 | 91,4% |

Rendimiento en vLLM 0.34.0 sobre una GPU Blackwell (compute capability 12.0) con el kernel `MarlinNvFp4LinearKernel`:

| Metrica | BF16 | Este checkpoint |
|---|---:|---:|
| GSM8K via API de completions (flexible-extract) | 79,38 | 78,77 |
| Throughput, un solo flujo | 1,00x | 1,78x |
| Throughput, 8 concurrentes | 1,00x | 1,75x |
| Throughput, 32 concurrentes | 1,00x | 1,58x |

El autor advierte que el throughput corresponde a generaciones greedy fijas de 256 tokens y variara en otro hardware. Una segunda construccion de la receta mixta con filas de calibracion distintas obtuvo 66,44 en MMLU, 60,83 en ArabicMMLU y 78,24 en GSM8K, con KL de 0,046 en wiki ingles y 0,040 en arabe, lo que indica que la diferencia de MMLU entre recetas esta dentro del ruido entre construcciones.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5 GB para los pesos en 4 bits mas el coste de las activaciones en 16 bits y la cache KV, que depende de la longitud de contexto (no disponible). En la practica, 8-10 GB de VRAM son un punto de partida razonable para contextos moderados.
- GPU recomendadas: el autor valido el checkpoint en una GPU Blackwell (compute capability 12.0) con el kernel `MarlinNvFp4LinearKernel` de vLLM; las NVFP4 requieren hardware compatible con FP4, por lo que en GPUs anteriores el kernel caera a una ruta mas lenta o no estara disponible.
- Cabe en GPU de consumo: si, el tamano de 4,7 GB permite cargarlo en GPUs de consumo con suficiente VRAM, aunque el rendimiento optimo de NVFP4 depende de la generacion de la GPU.
- Opciones de despliegue: vLLM (recomendado, con `--trust-remote-code`) y transformers con `compressed-tensors` instalado. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 1,78x frente a BF16 en un solo flujo, 1,75x con 8 concurrentes y 1,58x con 32 concurrentes, medido en una GPU Blackwell con generaciones greedy de 256 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jais-3-3.7B-NVFP4A16 (este) | 5.058.255.360 | No disponible | ArabicMMLU 61,81; MMLU 64,28; GSM8K 79,23 | Apache 2.0 | Hugging Face, 4,7 GB |
| inception42/Jais-3-3.7B (BF16) | 5.058.255.360 | No disponible | ArabicMMLU 61,56; MMLU 68,28; GSM8K 79,45 | Apache 2.0 (segun modelo base) | Hugging Face, 10,12 GB |
| Construccion W4A4 (no publicada) | 5.058.255.360 | No disponible | MMLU -6,3; ArabicMMLU -4,7; GSM8K servido -6,0 frente a BF16 | No publicada | No disponible |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de la misma categoria (por ejemplo, otros modelos arabes de tamano similar) ni de sus resultados en los mismos benchmarks.

## Limitaciones y advertencias

- Es un lanzamiento de prueba y no esta afiliado ni respaldado por los autores del modelo base; no debe tratarse como una version oficial.
- Perdida de 4,00 puntos en MMLU en ingles respecto a BF16, con test pareado altamente significativo (p = 4e-49); no es ruido estadistico.
- La calibracion mixta arabe/ingles esta pensada para un modelo arab-first; el rendimiento en ingles es inferior al de una calibracion solo en ingles, aunque el autor matiza que la diferencia esta dentro del ruido entre construcciones.
- Las metricas KL de arabe y de chat son favorables porque los conjuntos de evaluacion comparten familia con los datos de calibracion; ArabicMMLU y WikiText son los unicos independientes.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar despliegues con ventanas largas.
- Solo soporta arabe e ingles; no hay evidencia de otros idiomas.
- No se documenta soporte de tool calling, agentes, vision ni audio.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; los benchmarks de conocimiento (MMLU 64,28) sugieren un margen de error relevante en preguntas factuales.
- El rendimiento de NVFP4 depende del hardware: en GPUs sin soporte FP4 el checkpoint puede no aprovechar sus ventajas o requerir rutas alternativas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint cuantizado.
- Requiere `--trust-remote-code` en vLLM y el paquete `compressed-tensors` en transformers, lo que implica ejecutar codigo personalizado del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/puretensor/Jais-3-3.7B-NVFP4A16
- Modelo base: https://huggingface.co/inception42/Jais-3-3.7B
- Dataset de calibracion arabe: https://huggingface.co/datasets/arbml/CIDAR
- Dataset de calibracion ingles: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluacion de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Paper referenciado en los tags (arXiv:2611.10224): https://arxiv.org/abs/2611.10224
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
