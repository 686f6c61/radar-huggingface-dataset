# puretensor/MiniCPM5-2B-NVFP4A16

## Resumen

MiniCPM5-2B-NVFP4A16 es una cuantización de 4 bits en formato NVFP4A16 (pesos W4, activaciones A16) del modelo openbmb/MiniCPM5-2B, publicada por PureTensor como release de prueba y no afiliada a OpenBMB. El checkpoint reduce el tamaño de los pesos de 5,03 GB en BF16 a 2,18 GB, un 57 % menos, manteniendo las activaciones, embeddings, cabezal de salida y normalizaciones en BF16. La cuantización se aplicó con GPTQ sobre las capas `Linear` de los 42 bloques transformer del modelo base.

El interés práctico está en el compromiso declarado por el autor: la cuantización cuesta 2,69 puntos de MMLU y 4,02 puntos de GSM8K frente al BF16, pero a cambio sirve aproximadamente un 40 % más rápido en una sola secuencia y hasta un 53 % con 8 peticiones concurrentes en vLLM sobre una GPU Blackwell. Es relevante para quienes despliegan modelos de 2B en hardware con soporte FP4 y necesitan reducir huella de memoria y aumentar throughput aceptando una pérdida de calidad medible y documentada.

El modelo base tiene 2B de parámetros y arquitectura Llama; la ficha del checkpoint no aporta longitud de contexto ni lista de idiomas, por lo que esos campos se marcan como no disponibles. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (42 bloques), según tags del repo |
| Parametros totales | 2B (modelo base MiniCPM5-2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4A16: 4 bits E2M1 en pesos, escala FP8 E4M3 por grupo de 16, escala FP32 por tensor; activaciones en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, `nvfp4-pack-quantized`) |
| Metodo de cuantizacion | GPTQ, block_size 128, dampening_frac 0.01, actorder static |
| Calibracion | 512 primeras muestras de mlabonne/open-perfectblend, hasta 2.048 tokens cada una |
| Herramientas | llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0, torch 2.14.1 |
| Tamano del repo | 2,2 GB (frente a 5,03 GB en BF16) |

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo nuevo: cuantiza los pesos de openbmb/MiniCPM5-2B en BF16. La cuantización cubre las capas `Linear` de los 42 bloques transformer; se mantienen en BF16 los embeddings de tokens, el cabezal de salida, todas las normalizaciones y todas las activaciones. El esquema NVFP4A16 usa valores de 4 bits en formato E2M1 con una escala FP8 E4M3 por cada grupo de 16 pesos y una escala FP32 por tensor, y se aplica con GPTQ (`block_size` 128, `dampening_frac` 0.01, `actorder` static) sobre 512 muestras de calibración de `mlabonne/open-perfectblend` con hasta 2.048 tokens por muestra.

El autor advierte de una limitación metodológica relevante: 180 de las 512 muestras de calibración son problemas de matemáticas (MetaMathQA y Orca-Math) y 75 proceden de UltraChat, la misma familia de datos que su conjunto de evaluación de chat; MetaMathQA se construye a partir de los conjuntos de entrenamiento de GSM8K y MATH. Por tanto, las cifras de GSM8K y de chat pueden favorecer al checkpoint, mientras que las de MMLU y WikiText son independientes de los datos de calibración. El checkpoint se sirve en vLLM 0.34.0 mediante el kernel de pesos FP4 `MarlinNvFp4LinearKernel`.

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`.
- Razonamiento y matemáticas de nivel moderado: 54,6 de precisión en MMLU y 68,46 de exact match en GSM8K según el autor.
- Soporte de cuantización para despliegue en vLLM con kernels FP4 (compute capability 12.0, Blackwell).
- Compatibilidad con `compressed-tensors` y `transformers` (requiere `pip install compressed-tensors`).
- Soporte de tool calling, agentes, visión, audio y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio de chat de bajo coste en GPU Blackwell: el checkpoint reduce los pesos a 2,18 GB y sirve un 40 % más rápido en un solo flujo que el BF16, lo que permite atender más conversaciones por GPU en despliegues con presupuesto de memoria ajustado.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de divergencia KL por token (0,064 en WikiText-2, 0,068 en chat) y porcentaje de coincidencia del token top (87,5 % y 90,2 %), útiles para decidir si la pérdida de calidad es aceptable en una aplicación concreta.
- Despliegue en entornos con restricción de VRAM: los 2,18 GB de pesos permiten cargar el modelo en GPUs de gama media con soporte FP4 sin recurrir a cuantizaciones de activaciones que degradan más la calidad (el autor mide 7 a 10 puntos de MMLU peor con activaciones de 4 bits).
- Generación de texto en pipelines de transformers: el checkpoint se carga con `AutoModelForCausalLM` y `AutoTokenizer` tras instalar `compressed-tensors`, lo que facilita integrarlo en scripts de inferencia existentes.
- Prototipado de aplicaciones de razonamiento matemático en bucle: con 68,46 en GSM8K, es adecuado para pruebas internas de resolución de problemas aritméticos, siempre que se valide el impacto de la cuantización en el dominio concreto.
- Benchmarking de kernels FP4 en vLLM: el checkpoint sirve como referencia pública para medir el rendimiento de `MarlinNvFp4LinearKernel` frente a BF16 en distintas cargas concurrentes (1,40x con 1 flujo, 1,53x con 8, 1,28x con 32).
- Experimentación en investigación sobre cuantización GPTQ: el autor documenta la receta completa con `llmcompressor`, incluyendo hiperparámetros y datos de calibración, lo que permite reproducir y comparar variantes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el mismo harness, con el BF16 como referencia:

| Metrica | BF16 | Este checkpoint | Cambio | Test emparejado |
|---|---:|---:|---:|---|
| MMLU, accuracy (14.042 preguntas) | 57,29 | 54,60 | -2,69 | 1.176 perdidas, 799 ganadas, p = 2e-17 |
| GSM8K, exact match (1.319 problemas) | 72,48 | 68,46 | -4,02 | 130 perdidas, 77 ganadas, p = 3e-4 |
| WikiText-2, perplejidad (131.072 tokens) | 15,64 | 16,27 | +0,63 | - |

Divergencia KL frente a BF16 (profesor forzado, ventanas de 1.024 tokens):

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test | 131.072 | 0,064 | 0,52 | 87,5 % |
| Chat (HuggingFaceH4/ultrachat_200k, test_sft, 256 conversaciones) | 224.534 | 0,068 | 0,97 | 90,2 % |

Rendimiento en vLLM 0.34.0 sobre una GPU Blackwell (compute capability 12.0), generaciones fijas de 256 tokens, greedy:

| Metrica | BF16 | Este checkpoint |
|---|---:|---:|
| GSM8K vía API de completions (flexible-extract) | 72,10 | 68,23 |
| Throughput, 1 flujo | 1,00x | 1,40x |
| Throughput, 8 concurrentes | 1,00x | 1,53x |
| Throughput, 32 concurrentes | 1,00x | 1,28x |

Comparación con otras construcciones de 4 bits del mismo modelo, puntuadas por el autor en el mismo harness:

| Build | Activaciones | MMLU | GSM8K | KL wiki | KL chat |
|---|---|---:|---:|---:|---:|
| BF16 de referencia | 16 bits | 57,29 | 72,48 | 0 | 0 |
| Este checkpoint: GPTQ, dampening 0,01 | 16 bits | 54,60 | 68,46 | 0,064 | 0,068 |
| GPTQ público, dampening 0,1 | 16 bits | 55,92 | 62,93 | 0,069 | 0,099 |
| AWQ público con escalas buscadas | 16 bits | 50,45 | 61,71 | 0,103 | 0,149 |
| GPTQ propio con activaciones de 4 bits (no publicado) | 4 bits | 49,88 | 59,59 | 0,167 | 0,205 |
| AWQ público con activaciones de 4 bits | 4 bits | 47,14 | 52,92 | 0,208 | 0,286 |

El autor señala que las diferencias de 1 o 2 puntos en MMLU entre builds entran dentro del ruido: al repetir su receta con distintas muestras de calibración, MMLU varió entre 51,9 y 56,2 en ocho builds, mientras GSM8K se mantuvo entre 66,1 y 69,6. Con activaciones de 4 bits el modelo pierde entre 7 y 10 puntos de MMLU, motivo por el que se publica la variante weights-only.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 2,18 GB; con activaciones BF16 y caché KV el consumo real depende de la longitud de contexto, que no está disponible.
- GPU recomendadas: el autor valida el checkpoint en una GPU NVIDIA Blackwell (compute capability 12.0) con vLLM 0.34.0, que usa el kernel `MarlinNvFp4LinearKernel` para pesos FP4.
- Compatibilidad con GPU consumer: no disponible; el formato NVFP4 requiere hardware con soporte FP4, por lo que no se garantiza su uso en GPUs anteriores.
- Opciones de despliegue: vLLM (`vllm serve PureTensorAI/MiniCPM5-2B-NVFP4A16`) y transformers con `compressed-tensors` instalado.
- Latencia y throughput: en la prueba del autor, 1,40x con un flujo, 1,53x con 8 concurrentes y 1,28x con 32 concurrentes frente a BF16, con generaciones fijas de 256 tokens y decodificación greedy; los valores variarán en otro hardware.

## Comparativa con modelos similares

No hay datos de modelos alternativos de otros autores en la información proporcionada. La única comparación disponible es entre construcciones de 4 bits del mismo MiniCPM5-2B, recogida en la tabla de benchmarks:

| Build | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| BF16 de referencia (openbmb/MiniCPM5-2B) | 2B | no disponible | 57,29 | 72,48 | Apache 2.0 | publico |
| Este checkpoint (NVFP4A16, GPTQ) | 2B | no disponible | 54,60 | 68,46 | Apache 2.0 | publico |
| GPTQ publico, dampening 0,1 | 2B | no disponible | 55,92 | 62,93 | no disponible | publico |
| AWQ publico con escalas buscadas | 2B | no disponible | 50,45 | 61,71 | no disponible | publico |
| AWQ publico con activaciones de 4 bits | 2B | no disponible | 47,14 | 52,92 | no disponible | publico |

## Limitaciones y advertencias

- La cuantización degrada la calidad de forma medible: -2,69 puntos en MMLU y -4,02 en GSM8K frente al BF16, con significación estadística según el test emparejado del autor.
- Sesgo de calibración: 180 de las 512 muestras de calibración son problemas matemáticos y 75 proceden de UltraChat, la familia del conjunto de evaluación de chat; las cifras de GSM8K y chat pueden estar favorecidas.
- El checkpoint es un release de prueba y no está afiliado ni respaldado por OpenBMB.
- El formato NVFP4A16 requiere hardware con soporte FP4 y kernels específicos (vLLM con `MarlinNvFp4LinearKernel`); en transformers es necesario instalar `compressed-tensors`.
- Las variantes con activaciones de 4 bits pierden entre 7 y 10 puntos de MMLU, por lo que no se recomienda reducir también las activaciones.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación, idiomas soportados ni longitud de contexto del modelo base en la documentación proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base openbmb/MiniCPM5-2B antes de producción.
- Los benchmarks publicados no están verificados (`verified: false` en el model-index) y proceden del propio autor de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/puretensor/MiniCPM5-2B-NVFP4A16
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset de calibración: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluación de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
