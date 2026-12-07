# puretensor/MiniCPM5-2B-NVFP4-QAD

## Resumen

MiniCPM5-2B-NVFP4-QAD es una versión cuantizada a 4 bits del modelo openbmb/MiniCPM5-2B, publicada por puretensor (PureTensor) como release de prueba. Se trata de una cuantización NVFP4 con pesos y activaciones a 4 bits (W4A4), lo que permite a vLLM ejecutarla con su kernel FP4 nativo. El resultado es un checkpoint de 2,18 GB frente a los 5,03 GB del modelo BF16 original.

El proceso combina GPTQ seguido de una destilación corta consciente de la cuantización, usando el modelo BF16 como profesor y divergencia KL sobre las distribuciones de siguiente token como pérdida. Solo se entrenan los pesos cuantizados, manteniendo las escalas fijas. Esto recupera aproximadamente la mitad de la degradación que introduce la cuantización a 4 bits completa.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización QAD aplicada a un modelo pequeño de 2.500 millones de parámetros; por otro, es transparente sobre su coste en calidad. El autor advierte explícitamente de que este checkpoint queda 3,1 puntos por debajo de BF16 en MMLU y 7,3 puntos en GSM8K, y recomienda el hermano de solo pesos (NVFP4A16) si la calidad prima sobre el throughput bajo concurrencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia llama), 42 bloques; cuantizacion NVFP4 en todas las capas `Linear` |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4): pesos y activaciones E2M1 de 4 bits, escalas FP8 E4M3 por grupo de 16; formato compressed-tensors `nvfp4-pack-quantized` |
| Idiomas soportados | no disponible (los benchmarks del autor son solo en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors; compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 42 bloques con 2.516 millones de parámetros. La cuantización se aplica a todas las capas `Linear` de esos 42 bloques, mientras que los embeddings de tokens, la cabeza de salida y todas las normas se mantienen en BF16. El esquema NVFP4 usa pesos y activaciones de entrada en formato E2M1 de 4 bits con escalas FP8 E4M3 por grupo de 16 elementos.

El proceso de cuantización tiene dos etapas. La primera es GPTQ con `dampening_frac` 0,01 y `actorder` estático, calibrado con las primeras 512 muestras de mlabonne/open-perfectblend, con hasta 2.048 tokens por muestra. La segunda es una destilación consciente de la cuantización: el modelo BF16 actúa como profesor y la pérdida es divergencia KL sobre las distribuciones de siguiente token; solo entrenan los pesos cuantizados, las escalas permanecen fijas y los gradientes atraviesan directamente el redondeo a 4 bits. El presupuesto fue de 1.451 pasos, 1,69 millones de tokens, AdamW con tasa de aprendizaje 5e-6, warm-up y decaimiento coseno. Los datos de destilación son open-perfectblend en formato chat desde la fila 20.000, excluyendo las fuentes matemáticas (MetaMathQA, Orca-Math) para que GSM8K siga siendo una prueba justa. Herramientas: llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1. Tras el entrenamiento, los pesos se ajustan a la rejilla de 4 bits, se guardan y se recargan; todas las métricas se midieron sobre el archivo recargado.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat compatible con transformers.
- Razonamiento y matemáticas básicas, aunque degradadas respecto a BF16 (ver benchmarks).
- Inferencia de alto rendimiento en vLLM mediante kernel FP4 nativo (FlashInfer CUTLASS).
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no evaluadas ni documentadas.
- Capacidades especiales (visión, audio, thinking mode): no documentadas.

## Casos de uso

- Servicio de chat a alta concurrencia: el checkpoint está pensado para cargas con muchas peticiones simultáneas, donde su ventaja de throughput (1,50x frente a BF16 con 32 peticiones concurrentes) compensa la pérdida de calidad. Adecuado para asistentes conversacionales de propósito general donde la latencia agregada importa más que la precisión exacta.
- Clasificación y etiquetado de texto a gran escala: para tareas de extracción de etiquetas o categorización sobre volúmenes altos de documentos, donde una caída de 3 puntos en MMLU es tolerable y el ahorro de memoria (2,18 GB frente a 5,03 GB) permite más instancias por GPU.
- Generación de resúmenes en pipelines por lotes: el modelo cabe en GPUs de consumo con cuantización de 4 bits, lo que permite desplegar resumidores en estaciones de trabajo sin GPU de centro de datos.
- Prototipado y pruebas de integración: al ser un checkpoint de 2,18 GB, se carga rápido en entornos de desarrollo y permite validar pipelines de vLLM, plantillas de chat y flujos de tool calling antes de pasar a un modelo mayor.
- Moderación y filtrado de contenido en tiempo real: con 2.500 millones de parámetros y W4A4, ofrece latencia baja por petición, adecuada para prefiltrar mensajes antes de un modelo mayor.
- Evaluación comparativa de técnicas de cuantización: sirve como referencia reproducible de QAD frente a GPTQ puro y frente al hermano de solo pesos, útil para equipos que investigan el equilibrio calidad/throughput en modelos pequeños.

## Benchmarks y rendimiento

Datos medidos por el autor con lm-evaluation-harness 0.4.13 (MMLU y GSM8K, configuración por defecto, sin plantilla de chat; "offline" significa transformers con aritmética de 4 bits emulada).

| Metrica | BF16 | 4-bit sin destilacion | Este checkpoint |
|---|---:|---:|---:|
| MMLU, accuracy (14.042 preguntas, offline) | 57,29 | 51,03 | 54,17 |
| GSM8K, exact match (1.319 problemas, offline) | 72,48 | 59,89 | 66,03 |
| GSM8K servido por vLLM con kernel FP4 nativo | 72,10 | 58,15 | 64,82 |
| Divergencia KL media vs BF16, WikiText-2 (131.072 tokens) | 0 | 0,164 | 0,154 |
| Divergencia KL media vs BF16, chat (224.534 tokens) | 0 | 0,201 | 0,164 |
| Mismo token top que BF16, WikiText-2 / chat | 100% | 80,1% / 83,1% | 80,7% / 84,0% |

Comparación servida con vLLM 0.34.0 en una GPU NVIDIA Blackwell (compute capability 12.0), generaciones greedy de 256 tokens fijos:

| Metrica | BF16 | Hermano solo pesos (NVFP4A16) | Este checkpoint |
|---|---:|---:|---:|
| Kernel vLLM | — | FP4 solo pesos (Marlin) | FP4 nativo (FlashInfer CUTLASS) |
| MMLU (offline) | 57,29 | 54,60 | 54,17 |
| GSM8K (servido) | 72,10 | 68,23 | 64,82 |
| Throughput, un stream | 1,00x | 1,40x | 1,36x |
| Throughput, 8 concurrentes | 1,00x | 1,53x | 1,55x |
| Throughput, 32 concurrentes | 1,00x | 1,28x | 1,50x |

El autor señala que la emulación de 4 bits es optimista para activaciones: el GSM8K servido queda entre 1 y 3 puntos por debajo del offline en sus pruebas, por lo que la fila servida es la de referencia. MMLU no se midió sobre el modelo servido.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 2,18 GB, por lo que en vLLM con kernel FP4 nativo la huella de pesos ronda los 2,2 GB; el consumo total depende de la caché KV y del contexto configurado.
- GPU recomendadas: el autor midió sobre una GPU NVIDIA Blackwell (compute capability 12.0) con vLLM 0.34.0. El kernel FP4 nativo requiere hardware con soporte FP4 (Blackwell); en GPUs anteriores el soporte depende de vLLM y del kernel disponible.
- GPU de consumo: por tamaño de pesos, cabe en GPUs consumer con 8 GB o más de VRAM, aunque el rendimiento FP4 nativo depende de la generación de la GPU.
- Opciones de despliegue: vLLM (`vllm serve PureTensorAI/MiniCPM5-2B-NVFP4-QAD`) como ruta recomendada; transformers con `compressed-tensors` instalado, solo para verificación (aritmética emulada, sin aceleración).
- Latencia y throughput: ratios relativos a BF16 de 1,36x (un stream), 1,55x (8 concurrentes) y 1,50x (32 concurrentes) en la GPU medida. No se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | MMLU | GSM8K (servido) | Licencia |
|---|---|---:|---:|---:|---|
| Este checkpoint (MiniCPM5-2B NVFP4-QAD) | 2.516 M | W4A4 NVFP4 | 54,17 | 64,82 | Apache-2.0 |
| PureTensorAI/MiniCPM5-2B-NVFP4A16 (hermano) | 2.516 M | solo pesos NVFP4 | 54,60 | 68,23 | Apache-2.0 |
| openbmb/MiniCPM5-2B (BF16) | 2.516 M | ninguna | 57,29 | 72,10 | Apache-2.0 |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Calidad inferior a BF16 y al hermano de solo pesos en todas las métricas publicadas: 3,1 puntos menos en MMLU y 7,3 menos en GSM8K servido respecto a BF16.
- La destilación fue corta (unos 20 minutos en una GPU); una ejecución más larga probablemente recuperaría más calidad, pero no se ha hecho.
- Una sola ejecución de entrenamiento, una sola calibración y sin semillas repetidas: los resultados no tienen robustez estadística más allá de las pruebas pareadas reportadas.
- Benchmarks solo en inglés; no se evaluó seguridad, multilingüismo ni contexto largo sobre el modelo cuantizado.
- Los ratios de throughput provienen de una GPU y una carga de trabajo concretas; no son extrapolables a otros entornos.
- El release es de prueba y no está afiliado ni respaldado por OpenBMB.
- Licencia Apache-2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial.
- Riesgo de alucinación no cuantificado en la información disponible; la degradación de la cuantización puede amplificarlo en tareas de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/puretensor/MiniCPM5-2B-NVFP4-QAD
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Hermano de solo pesos: https://huggingface.co/PureTensorAI/MiniCPM5-2B-NVFP4A16
- Dataset de calibración y destilación: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Herramienta de cuantización: llm-compressor (https://github.com/vllm-project/llm-compressor)
- Formato de pesos: compressed-tensors (https://github.com/neuralmagic/compressed-tensors)
