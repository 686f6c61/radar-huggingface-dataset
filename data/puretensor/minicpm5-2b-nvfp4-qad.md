# puretensor/MiniCPM5-2B-NVFP4-QAD

## Resumen

MiniCPM5-2B-NVFP4-QAD es una cuantizacion NVFP4 (W4A4) del modelo openbmb/MiniCPM5-2B, publicada por PureTensor a partir de los pesos BF16 oficiales. Tanto pesos como activaciones se almacenan en 4 bits con esquema NVFP4 (E2M1 para pesos y activaciones, escalas FP8 E4M3 por grupo de 16), lo que reduce el fichero de 5,03 GB en BF16 a 2,18 GB. El checkpoint esta pensado para ejecutarse con el kernel FP4 nativo de vLLM en GPU Blackwell.

El proceso de cuantizacion combina GPTQ (dampening_frac 0,01, actorder estatico) sobre 512 muestras de mlabonne/open-perfectblend, seguido de una destilacion corta consciente de cuantizacion (QAD) de 1.451 pasos y 1,69M tokens, donde el modelo BF16 actua como profesor y se minimiza la divergencia KL sobre la distribucion de siguiente token. Solo se entrenan los pesos cuantizados; las escalas permanecen fijas.

El autor lo describe explicitamente como una release de prueba, no afiliada a OpenBMB, y advierte de que la cuantizacion 4-bit completa degrada la calidad: el checkpoint queda 3,1 puntos por debajo de BF16 en MMLU y 7,3 puntos por debajo en GSM8K servido. La destilacion recupera aproximadamente la mitad de lo perdido frente a una cuantizacion 4-bit sin destilar. Su justificacion es el throughput bajo alta concurrencia; para priorizar calidad existe un hermano weights-only (NVFP4A16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (llama), 42 bloques; detalles del modelo base no disponibles |
| Parametros totales | no disponible (el autor no declara el recuento; el nombre indica 2B pero no se verifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4: pesos y activaciones 4-bit E2M1, escalas FP8 E4M3 por grupo de 16; formato compressed-tensors `nvfp4-pack-quantized` |
| Idiomas soportados | no disponible (benchmarks solo en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 2,18 GB; repo de 2,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer tipo llama con 42 bloques. La cuantizacion afecta a todas las capas `Linear` de esos 42 bloques; se mantienen en BF16 los embeddings de tokens, la cabeza de salida y todas las normas. El esquema NVFP4 usa 4 bits para pesos y activaciones de entrada (W4A4) con escalas FP8 E4M3 por grupo de 16 elementos, empaquetado en el formato `nvfp4-pack-quantized` de compressed-tensors.

El entrenamiento de cuantizacion tuvo dos fases. Primero, GPTQ con `dampening_frac` 0,01 y `actorder` estatico sobre las primeras 512 muestras de mlabonne/open-perfectblend (hasta 2.048 tokens por muestra). Despues, destilacion consciente de cuantizacion: el modelo BF16 es profesor, la perdida es divergencia KL sobre distribuciones de siguiente token, solo entrenan los pesos cuantizados con gradientes que atraviesan el redondeo 4-bit (straight-through), y las escalas quedan fijas. Presupuesto: 1.451 pasos, 1,69M tokens, AdamW con learning rate 5e-6, warm-up y decaimiento coseno. Los datos de destilacion son open-perfectblend en formato chat desde la fila 20.000, excluyendo las fuentes de matematicas (MetaMathQA, Orca-Math) para que GSM8K siga siendo una prueba justa. Herramientas: llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0, torch 2.14.1. Tras el entrenamiento, los pesos se ajustan a la rejilla 4-bit, se guardan y se recargan; todas las metricas se midieron sobre el fichero recargado.

## Capacidades

- Generacion de texto conversacional en formato chat (el modelo base usa plantilla de chat).
- Razonamiento y matematicas basicas: GSM8K con 66,03 de exact match en modo offline y 64,82 servido en vLLM.
- Conocimiento general medido por MMLU (54,17 de accuracy offline).
- Integracion con vLLM mediante kernel FP4 nativo (FlashInfer CUTLASS) en GPU Blackwell.
- Carga en Transformers con `compressed-tensors` (aritmetica 4-bit emulada, solo para comprobacion, no para rendimiento).
- Tool calling, agentes, vision, audio, modo thinking y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat de alto rendimiento en GPU Blackwell: con vLLM y el kernel FP4 nativo, el modelo ofrece 1,36x throughput en un solo stream, 1,55x con 8 peticiones concurrentes y 1,50x con 32 concurrentes frente a BF16, lo que lo hace adecuado para endpoints con mucha carga donde el coste por token importa mas que la calidad maxima.
- Clasificacion y resumen de textos cortos en produccion: tareas donde la diferencia de 3,1 puntos en MMLU frente a BF16 es tolerable y el ahorro de memoria (2,18 GB frente a 5,03 GB) permite desplegar mas instancias por GPU.
- Generacion de respuestas conversacionales multi-turno: el modelo conserva el formato chat del base y puede atender dialogos con la plantilla `apply_chat_template`; util en asistentes internos con requisitos moderados de precision.
- Prototipado rapido en estaciones de trabajo Blackwell: el checkpoint cabe en una sola GPU de escritorio y permite iterar sobre prompts y plantillas sin reservar hardware de centro de datos.
- Evaluacion comparativa de tecnicas de cuantizacion: al publicar el autor las metricas de BF16, 4-bit sin destilar y 4-bit con QAD, sirve como referencia reproducible para estudiar el impacto de GPTQ + destilacion en modelos de 2B.
- Razonamiento matematico de nivel escolar en pipelines por lotes: con 64,82 de exact match en GSM8K servido, es viable para resolver problemas aritmeticos simples en tareas de generacion masiva donde el coste por inferencia es critico.
- Despliegue en entornos con restricciones de memoria: al ocupar 2,18 GB en disco y requerir un kernel FP4, encaja en configuraciones donde el modelo BF16 de 5,03 GB no cabe junto a otros servicios.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). Un unico harness, BF16 como referencia; MMLU y GSM8K con las configuraciones por defecto de lm-evaluation-harness 0.4.13, sin plantilla de chat, GSM8K con extraccion flexible. "Offline" significa Transformers con aritmetica 4-bit emulada.

| Metrica | BF16 | 4-bit sin destilar | Este checkpoint |
|---|---:|---:|---:|
| MMLU, accuracy (14.042 preguntas, offline) | 57,29 | 51,03 | **54,17** |
| GSM8K, exact match (1.319 problemas, offline) | 72,48 | 59,89 | **66,03** |
| GSM8K servido por vLLM con kernel FP4 nativo | 72,10 | 58,15 | **64,82** |
| Divergencia KL media frente a BF16, WikiText-2 (131.072 tokens) | 0 | 0,164 | **0,154** |
| Divergencia KL media frente a BF16, chat (224.534 tokens) | 0 | 0,201 | **0,164** |
| Mismo token top que BF16, WikiText-2 / chat | 100% | 80,1% / 83,1% | 80,7% / 84,0% |

Pruebas de significacion del autor: la mejora de la destilacion frente a no destilar es significativa (McNemar emparejado por pregunta: MMLU p = 1e-14, GSM8K p = 2e-5). Este checkpoint sigue siendo significativamente peor que BF16 en ambas tareas (MMLU p = 2e-16, GSM8K p = 6e-7). El autor advierte de que la emulacion offline es optimista para activaciones 4-bit: el GSM8K servido suele ser 1 a 3 puntos menor, por lo que conviene fiarse de la fila servida. MMLU no se midio en el modelo servido.

Comparativa con el hermano weights-only, servido con vLLM 0.34.0 en una GPU Blackwell (compute capability 12.0), generaciones greedy fijas de 256 tokens:

| Metrica | BF16 | Hermano weights-only | Este checkpoint |
|---|---:|---:|---:|
| Kernel vLLM | - | weight-only FP4 (Marlin) | native FP4 (FlashInfer CUTLASS) |
| MMLU (offline) | 57,29 | 54,60 | 54,17 |
| GSM8K (servido) | 72,10 | 68,23 | 64,82 |
| Throughput, un stream | 1,00x | 1,40x | 1,36x |
| Throughput, 8 concurrentes | 1,00x | 1,53x | 1,55x |
| Throughput, 32 concurrentes | 1,00x | 1,28x | 1,50x |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El fichero de pesos ocupa 2,18 GB (frente a 5,03 GB en BF16); a ello hay que sumar la memoria de activaciones, cache KV y overhead del runtime, que el autor no detalla.
- GPU recomendadas: el autor indica que el kernel FP4 nativo de vLLM requiere una GPU NVIDIA Blackwell (midio en una estacion de trabajo con compute capability 12.0). No se mencionan modelos concretos como A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; no se especifica compatibilidad con GPUs de consumo.
- Opciones de despliegue: vLLM (`vllm serve PureTensorAI/MiniCPM5-2B-NVFP4-QAD`, version 0.34.0 en las pruebas del autor) con kernel nativo FP4; Transformers con `compressed-tensors` para comprobacion (aritmetica emulada, no apta para velocidad). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: throughput relativo frente a BF16 de 1,36x en un stream, 1,55x con 8 concurrentes y 1,50x con 32 concurrentes. Latencia absoluta no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (MMLU / GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-NVFP4-QAD (este) | no declarado (nombre: 2B) | no disponible | 54,17 / 66,03 offline; 64,82 GSM8K servido | apache-2.0 | Hugging Face (149 descargas) |
| openbmb/MiniCPM5-2B (BF16) | no declarado (nombre: 2B) | no disponible | 57,29 / 72,48 offline; 72,10 GSM8K servido | apache-2.0 (heredada del base) | Hugging Face |
| PureTensorAI/MiniCPM5-2B-NVFP4A16 (weights-only) | no declarado (nombre: 2B) | no disponible | 54,60 / 68,23 servido | apache-2.0 | Hugging Face |

El checkpoint QAD sacrifica 0,43 puntos de MMLU y 3,41 puntos de GSM8K servido frente al hermano weights-only a cambio de mayor throughput con 32 concurrentes (1,50x frente a 1,28x). Frente a BF16 pierde 3,12 puntos en MMLU y 7,28 en GSM8K servido. No se han proporcionado comparaciones con modelos de otros autores.

## Limitaciones y advertencias

- Calidad inferior a BF16 y al hermano weights-only, segun las mediciones del propio autor; el checkpoint esta significativamente por debajo de BF16 en MMLU y GSM8K.
- La destilacion fue corta (unos 20 minutos en una GPU); una ejecucion mas larga probablemente recuperaria mas calidad, pero no se ha realizado.
- Un unico entrenamiento, una unica muestra de calibracion y sin semillas repetidas: no hay estimacion de varianza entre ejecuciones.
- Benchmarks solo en ingles; no hay datos de seguridad, multilingue ni otros dominios.
- La evaluacion offline emula la aritmetica 4-bit y es optimista para activaciones 4-bit; el autor recomienda fiarse de las cifras servidas. MMLU no se midio en el modelo servido.
- La divergencia KL en el conjunto de chat procede de la misma familia de datos que parte del entrenamiento de destilacion, por lo que la fila de WikiText-2 es la mas limpia.
- Release de prueba no afiliada ni respaldada por OpenBMB.
- Requiere GPU Blackwell para el kernel FP4 nativo de vLLM; en Transformers la aritmetica 4-bit es emulada y no representa el rendimiento real.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y los pesos derivados deben cumplir las condiciones de la licencia heredada; no se detallan restricciones adicionales en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/puretensor/MiniCPM5-2B-NVFP4-QAD
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Hermano weights-only: https://huggingface.co/PureTensorAI/MiniCPM5-2B-NVFP4A16
- Dataset de calibracion y destilacion: mlabonne/open-perfectblend (referenciado en la model card; sin URL directa en la informacion proporcionada)
- Herramientas citadas: llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0, torch 2.14.1, vLLM 0.34.0, lm-evaluation-harness 0.4.13 (sin URLs en la informacion proporcionada)
