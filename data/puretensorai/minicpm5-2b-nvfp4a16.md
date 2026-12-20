# PureTensorAI/MiniCPM5-2B-NVFP4A16

## Resumen

MiniCPM5-2B-NVFP4A16 es una cuantizacion NVFP4 de pesos (W4A16) del modelo base openbmb/MiniCPM5-2B, publicada por PureTensorAI. Se trata de un checkpoint experimental que comprime los pesos de todas las capas `Linear` de los 42 bloques transformer a 4 bits en formato E2M1, manteniendo activaciones, embeddings, cabeza de salida y normalizaciones en BF16. El archivo resultante ocupa 2.18 GB frente a los 5.03 GB del BF16 original.

El modelo resuelve un problema concreto de despliegue: reducir la huella de memoria y aumentar el throughput de inferencia en GPUs Blackwell que soportan FP4 nativo, a cambio de una perdida medible de calidad. Segun las mediciones del autor, la cuantizacion cuesta 2.69 puntos en MMLU y 4.02 puntos en GSM8K respecto al BF16, pero ofrece entre 1.28x y 1.53x mas throughput en vLLM segun la concurrencia.

Es relevante ahora porque el formato NVFP4 (4-bit con escalas FP8 por grupo de 16 y escala FP32 por tensor) esta ganando soporte en motores de serving como vLLM mediante kernels weight-only. El autor advierte explicitamente de que es una release de prueba, no afiliada a OpenBMB, y que las diferencias de MMLU de uno o dos puntos entre builds cuantizados deben tratarse como empates.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (42 bloques), segun la model card del checkpoint cuantizado |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4A16: pesos 4-bit E2M1, una escala FP8 E4M3 por grupo de 16, una escala FP32 por tensor; activaciones en 16-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, formato compressed-tensors `nvfp4-pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint parte de openbmb/MiniCPM5-2B en BF16 y aplica cuantizacion GPTQ con `block_size` 128, `dampening_frac` 0.01 y `actorder` estatico sobre los pesos de todas las capas `Linear` de los 42 bloques transformer. Se mantienen en BF16 los embeddings de tokens, la cabeza de salida, todas las normalizaciones y todas las activaciones. La calibracion se realizo con las primeras 512 muestras de `mlabonne/open-perfectblend`, con hasta 2.048 tokens por muestra, usando llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1.

No se ha realizado ningun reentrenamiento ni ajuste fino: es una cuantizacion post-entrenamiento de solo pesos. El autor senala una advertencia metodologica importante: 180 de las 512 muestras de calibracion son problemas de matematicas (MetaMathQA y Orca-Math) y 75 provienen de UltraChat, la misma familia de datos que su conjunto de evaluacion de chat. Como MetaMathQA se construye a partir de los conjuntos de entrenamiento de GSM8K y MATH, las filas de GSM8K y chat pueden favorecer artificialmente a este checkpoint; las filas de MMLU y WikiText no estan relacionadas con los datos de calibracion.

## Capacidades

- Generacion de texto conversacional en el formato del modelo base MiniCPM5-2B.
- Razonamiento y matematicas basicas, con un resultado de 68.46 de exact match en GSM8K segun el autor.
- Conocimiento general medido en MMLU con 54.60 de accuracy.
- Compatible con el pipeline `text-generation` de transformers y con endpoints compatibles con text-generation-inference.
- Despliegue en vLLM mediante el kernel weight-only FP4 (`MarlinNvFp4LinearKernel`).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Serving de bajo coste en GPUs Blackwell: el checkpoint esta pensado para servirse en vLLM con el kernel FP4 nativo, donde el autor midio 1.40x de throughput en un solo stream y 1.53x con 8 peticiones concurrentes frente al BF16.
- Evaluacion de la perdida de calidad de NVFP4: util como referencia practica para medir el impacto de cuantizar a 4 bits pesos de un modelo de 2B, con pares de metricas BF16 frente a cuantizado y pruebas de McNemar.
- Prototipado rapido en un unico workstation GPU: el archivo de 2.18 GB reduce el espacio de almacenamiento y de memoria frente a los 5.03 GB del BF16, lo que facilita cargar el modelo en maquinas con VRAM limitada.
- Inferencia por lotes con alta concurrencia moderada: el mayor beneficio de throughput se observa con 8 peticiones concurrentes (1.53x), por lo que encaja en servicios de generacion con carga media constante.
- Generacion de respuestas conversacionales de dominio general: el modelo conserva un 90.2% de coincidencia en el token top-1 frente al BF16 en conversaciones de `ultrachat_200k`, lo que lo hace aceptable para chats informales donde no se exige precision matematica.
- Base para experimentos de cuantizacion adicional: al mantener activaciones en 16 bits y un esquema documentado con receta reproducible, sirve como punto de partida para comparar con builds AWQ o con activaciones de 4 bits, donde el autor reporta perdidas de 7 a 10 puntos en MMLU.
- Analisis de divergencia KL en pipelines de evaluacion: las metricas publicadas (KL media de 0.064 en WikiText-2 y 0.068 en chat) permiten usar el checkpoint como caso de estudio en herramientas de comparacion de modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, segun el model-index de la model card):

| Benchmark | BF16 | Este checkpoint | Cambio | Prueba pareada |
|---|---:|---:|---:|---|
| MMLU, accuracy (14.042 preguntas) | 57.29 | 54.60 | -2.69 | 1.176 perdidas, 799 ganadas, p = 2e-17 |
| GSM8K, exact match (1.319 problemas) | 72.48 | 68.46 | -4.02 | 130 perdidas, 77 ganadas, p = 3e-4 |
| WikiText-2, perplejidad (131.072 tokens) | 15.64 | 16.27 | +0.63 | No disponible |

Divergencia KL frente al BF16:

| Texto | Tokens | KL media | Percentil 99 de KL | Mismo token top-1 que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test | 131.072 | 0.064 | 0.52 | 87.5% |
| Chat (`ultrachat_200k`, `test_sft`, 256 conversaciones) | 224.534 | 0.068 | 0.97 | 90.2% |

Rendimiento en vLLM 0.34.0 sobre una GPU NVIDIA Blackwell (compute capability 12.0):

| Metrica | BF16 | Este checkpoint |
|---|---:|---:|
| GSM8K via completions API (flexible-extract) | 72.10 | 68.23 |
| Throughput, un stream | 1.00x | 1.40x |
| Throughput, 8 concurrentes | 1.00x | 1.53x |
| Throughput, 32 concurrentes | 1.00x | 1.28x |

Comparativa con otros builds de 4 bits del mismo modelo, puntuados por el autor en el mismo harness:

| Build | Activaciones | MMLU | GSM8K | KL wiki | KL chat |
|---|---|---:|---:|---:|---:|
| Referencia BF16 | 16-bit | 57.29 | 72.48 | 0 | 0 |
| Este checkpoint: GPTQ, dampening 0.01 | 16-bit | 54.60 | 68.46 | 0.064 | 0.068 |
| Build GPTQ publico, dampening 0.1 | 16-bit | 55.92 | 62.93 | 0.069 | 0.099 |
| Build AWQ publico con escalas buscadas | 16-bit | 50.45 | 61.71 | 0.103 | 0.149 |
| Build GPTQ del autor con activaciones 4-bit (no publicado) | 4-bit | 49.88 | 59.59 | 0.167 | 0.205 |
| Build AWQ publico con activaciones 4-bit | 4-bit | 47.14 | 52.92 | 0.208 | 0.286 |

El autor indica que las diferencias de uno o dos puntos en MMLU entre builds deben tratarse como empates: al repetir su receta con distintas muestras de calibracion, MMLU vario entre 51.9 y 56.2 en ocho builds, mientras GSM8K se mantuvo entre 66.1 y 69.6 y la divergencia KL apenas cambio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El tamano del repo es de 2.2 GB (2.18 GB de pesos segun la model card), pero el recuento de parametros no esta verificado y no debe inferirse VRAM a partir de el.
- GPU recomendadas: el autor probo el checkpoint en una GPU NVIDIA Blackwell (compute capability 12.0) con vLLM 0.34.0, usando el kernel `MarlinNvFp4LinearKernel`. El soporte de NVFP4 depende de hardware con capacidad FP4 nativa.
- Cabe en GPU consumer: no disponible; no se documenta compatibilidad con GPUs consumer en la informacion proporcionada.
- Opciones de despliegue: vLLM (`vllm serve PureTensorAI/MiniCPM5-2B-NVFP4A16`) y transformers con `pip install compressed-tensors`. Tambien figura el tag `text-generation-inference` en la metadata.
- Latencia y throughput: en la prueba del autor, 1.40x de throughput en un stream, 1.53x con 8 concurrentes y 1.28x con 32 concurrentes frente al BF16, con generaciones fijas de 256 tokens en modo greedy. El autor advierte de que estos numeros variaran en otro hardware.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada. La unica comparativa disponible es interna, entre el BF16 de referencia y distintos builds cuantizados de 4 bits del mismo modelo base (ver tabla en la seccion de benchmarks). Frente a esos builds, este checkpoint es el mas cercano al BF16 en acuerdo a nivel de token y en GSM8K, mientras que un build GPTQ publico con dampening 0.1 obtiene 1.3 puntos mas en MMLU, diferencia que el autor considera dentro del ruido.

## Limitaciones y advertencias

- Es una release de prueba, no afiliada ni respaldada por OpenBMB.
- La cuantizacion degrada la calidad de forma medible: 2.69 puntos en MMLU y 4.02 en GSM8K, ambas diferencias estadisticamente significativas segun el autor.
- Sesgo de calibracion: 180 de las 512 muestras son problemas de matematicas y 75 provienen de UltraChat, la misma familia que el conjunto de evaluacion de chat; los resultados de GSM8K y chat pueden estar inflados.
- Las diferencias de MMLU de uno o dos puntos entre builds cuantizados deben tratarse como empates, segun las mediciones de variabilidad del propio autor.
- Con activaciones de 4 bits el modelo pierde entre 7 y 10 puntos de MMLU, motivo por el que solo se publica la variante weight-only.
- La longitud de contexto, los idiomas soportados y los parametros totales no estan disponibles en la informacion proporcionada.
- El soporte de NVFP4 depende de hardware y kernels especificos; el rendimiento medido es sobre una GPU Blackwell con vLLM 0.34.0 y no es extrapolable a otro hardware.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; el modelo base tiene 2B de parametros y la cuantizacion anade divergencia respecto al BF16 (87.5% de coincidencia en token top-1 en WikiText-2).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El recuento de descargas es de 151 y no hay likes, lo que indica una adopcion muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/PureTensorAI/MiniCPM5-2B-NVFP4A16
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset de calibracion: `mlabonne/open-perfectblend` (referenciado en la model card, sin URL completa en la informacion disponible)
- Dataset de evaluacion de chat: `HuggingFaceH4/ultrachat_200k` (referenciado en la model card, sin URL completa en la informacion disponible)
- Herramientas citadas: llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0, torch 2.14.1, vLLM 0.34.0, lm-evaluation-harness 0.4.13 (sin URLs en la informacion disponible)
