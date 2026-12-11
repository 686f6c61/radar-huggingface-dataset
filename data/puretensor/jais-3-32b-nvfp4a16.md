# puretensor/Jais-3-32B-NVFP4A16

## Resumen

Jais-3-32B-NVFP4A16 es una versión cuantizada del modelo Jais-3-32B de inception42, publicada por PureTensor. Se trata de un checkpoint de pesos en 4 bits (esquema W4A16) obtenido mediante GPTQ y empaquetado con compressed-tensors en formato NVFP4, lo que reduce el peso de los pesos de 69,56 GB en BF16 a 23,25 GB. El modelo base es un transformer decoder-only bilingüe árabe-inglés de la familia Jais-3, orientado a generación de texto conversacional y razonamiento.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización de precisión muy baja (FP4 con escalas FP8 por grupo de 16) aplicada a un modelo de 32B; por otro lado, el autor publica una evaluación rigurosa frente al BF16, con tests pareados de McNemar y divergencia KL, algo poco habitual en checkpoints cuantizados. Según el autor, la pérdida de calidad es de medio punto en MMLU y ArabicMMLU, prácticamente nula en GSM8K, con una ganancia de throughput de 2,4 a 2,9 veces en vLLM sobre GPU Blackwell.

El checkpoint se declara como "test release", no afiliado a los autores originales del modelo base, y está pensado para servirse con vLLM usando su kernel weight-only FP4 (MarlinNvFp4LinearKernel). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Jais-3), 64 bloques, cuantizacion GPTQ NVFP4A16 |
| Parametros totales | 20.686.443.968 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit E2M1 con escala FP8 E4M3 por grupo de 16 y escala FP32 por tensor (W4A16); pesos en NVFP4, activaciones en BF16 |
| Idiomas soportados | ar, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors `nvfp4-pack-quantized`), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Jais-3-32B es un transformer decoder-only de 64 bloques, con pesos en BF16. Esta versión cuantizada no reentrena el modelo: aplica GPTQ (block_size 128, dampening_frac 0,01, actorder estático) sobre las capas `Linear` de los 64 bloques, manteniendo en BF16 los embeddings de tokens, la cabeza de salida, todas las normas y todas las activaciones. El resultado se empaqueta con compressed-tensors en el esquema NVFP4A16: valores de 4 bits en formato E2M1, una escala FP8 E4M3 por cada grupo de 16 pesos y una escala FP32 por tensor.

La calibración se realizó con 2.048 muestras con formato de chat de hasta 2.048 tokens cada una: 1.024 pares instrucción-respuesta en árabe (primeras filas de `arbml/CIDAR`) y 1.024 de `mlabonne/open-perfectblend`. Se usaron llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1. La plantilla de chat del modelo base exige un campo de razonamiento en los turnos del asistente, por lo que durante calibración y evaluación se pasó un `reasoning_content` vacío (etiquetas think vacías).

## Capacidades

- Generación de texto conversacional en árabe e inglés.
- Razonamiento y respuesta a preguntas de conocimiento general (MMLU, ArabicMMLU).
- Razonamiento matemático de varios pasos (GSM8K con exact match del 92,95 %).
- Soporte de plantilla de chat con campo de razonamiento (etiquetas think) en los turnos del asistente.
- No se ha documentado en la información disponible soporte explícito de tool calling, function calling, agentes multi-paso, visión ni audio.
- Capacidades multilingües limitadas a árabe e inglés según los metadatos del modelo.

## Casos de uso

- Asistencia conversacional en árabe: el modelo mantiene conversaciones multi-turno con plantilla de chat y un rendimiento de 76,71 en ArabicMMLU, adecuado para atención al usuario en mercados arabófonos.
- Razonamiento matemático en producción: con un 92,95 de exact match en GSM8K, sirve para resolución de problemas aritméticos y tutoría educativa.
- Evaluación de conocimiento general bilingüe: útil como base para sistemas de preguntas y respuestas en árabe e inglés con un MMLU de 80,59.
- Despliegue en servidores con VRAM limitada: al ocupar 23,25 GB en lugar de 69,56 GB en BF16, permite servir un modelo de 32B en una sola GPU de 48 GB o en configuraciones multi-GPU más ajustadas.
- Servicio de alto throughput con vLLM: el autor reporta 2,4 a 2,9 veces más throughput que BF16 con el kernel MarlinNvFp4LinearKernel, lo que lo hace adecuado para APIs de generación con muchas peticiones concurrentes.
- Investigación sobre cuantización de precisión ultra-baja: el checkpoint incluye métricas de divergencia KL y tests pareados que sirven como referencia para estudiar el impacto de NVFP4 en modelos de 32B.
- Fine-tuning ligero o destilación sobre un modelo compacto: al reducir el peso del checkpoint, facilita iteraciones de experimentación en hardware modesto (aunque el fine-tuning de pesos cuantizados no está documentado en la información disponible).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente), comparados con el BF16 de referencia:

| Benchmark | BF16 | Este checkpoint | Cambio | Test pareado |
|---|---:|---:|---:|---|
| ArabicMMLU (accuracy, 14.455 preguntas) | 77,36 | 76,71 | -0,65 | 344 perdidas, 249 ganadas, p = 1e-4 |
| GSM8K (exact match, 1.319 problemas) | 93,03 | 92,95 | -0,08 | 27 perdidas, 26 ganadas, p = 1,00 |
| MMLU (accuracy, 14.042 preguntas) | 81,08 | 80,59 | -0,49 | 274 perdidas, 206 ganadas, p = 2e-3 |
| WikiText-2 (perplejidad, 131.072 tokens) | 7,63 | 7,78 | +0,15 | — |

Divergencia KL frente a BF16:

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top-1 |
|---|---:|---:|---:|---:|
| WikiText-2 test (inglés) | 131.072 | 0,026 | 0,25 | 92,8 % |
| Chat (`ultrachat_200k`, test_sft, 256 conversaciones) | 238.748 | 0,048 | 0,81 | 94,0 % |
| Árabe (`arbml/CIDAR`, 256 pares) | 64.040 | 0,037 | 0,55 | 93,4 % |
| WikiText-2 sin token de inicio | 130.944 | 0,048 | 0,45 | 90,9 % |

Rendimiento en vLLM 0.34.0 sobre una GPU Blackwell (compute capability 12.0):

| Métrica | BF16 | Este checkpoint |
|---|---:|---:|
| GSM8K vía completions API | 93,10 | 93,18 |
| Throughput, un solo stream | 1,00x | 2,85x |
| Throughput, 8 concurrentes | 1,00x | 2,70x |
| Throughput, 32 concurrentes | 1,00x | 2,40x |

El autor advierte de que las puntuaciones de benchmark pueden variar uno o dos puntos entre calibraciones distintas de la misma receta, y que esta es una sola tirada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 23,25 GB solo para pesos; con overhead de activaciones y caché KV conviene prever al menos 32-48 GB según longitud de contexto y concurrencia.
- GPU recomendadas: NVIDIA Blackwell (compute capability 12.0) para aprovechar el kernel MarlinNvFp4LinearKernel de vLLM; en GPUs Hopper (H100) o Ampere (A100) el soporte de NVFP4 depende de la versión de vLLM y del kernel disponible.
- GPU de consumo: no se ha documentado en la información disponible compatibilidad con RTX 4090 u otras GPU consumer; el autor solo reporta pruebas en una GPU Blackwell de estación de trabajo.
- Opciones de despliegue: vLLM (`vllm serve PureTensorAI/Jais-3-32B-NVFP4A16 --trust-remote-code`) y transformers con `compressed-tensors` instalado. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,85x en un solo stream, 2,70x con 8 concurrentes y 2,40x con 32 concurrentes frente a BF16, con generaciones greedy fijas de 256 tokens; los valores variarán en otro hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jais-3-32B-NVFP4A16 (este) | 20,69B (pesos 4-bit) | no disponible | Apache 2.0 | Hugging Face |
| Jais-3-32B (BF16, base) | 32B (BF16) | no disponible | Apache 2.0 | Hugging Face (inception42) |
| Jais-3-7B-NVFP4A16 | 7B (pesos 4-bit) | no disponible | Apache 2.0 | Hugging Face (PureTensorAI) |
| Jais-3-3.7B-NVFP4A16 | 3,7B (pesos 4-bit) | no disponible | Apache 2.0 | Hugging Face (PureTensorAI) |

El autor reporta la degradación por tamaño de la familia: Jais-3-0.9B pierde 13,4 puntos en MMLU, 11,0 en ArabicMMLU y 24,6 en GSM8K; Jais-3-3.7B pierde 4,0, gana 0,3 y pierde 0,2; Jais-3-7B pierde 0,8, 0,1 y 1,5; y Jais-3-32B pierde 0,5, 0,7 y 0,1 respectivamente. No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Es una "test release" no afiliada ni respaldada por los autores del modelo base.
- Pérdida de calidad medible: -0,65 puntos en ArabicMMLU y -0,49 en MMLU, con significación estadística (p = 1e-4 y p = 2e-3); GSM8K es estadísticamente indistinguible del BF16.
- La calibración mezcla datos árabes e ingleses; el rendimiento fuera de esos dos idiomas no está documentado.
- Las métricas de divergencia KL en árabe y chat están infladas a favor del modelo porque comparten familia de dataset con la calibración (aunque con filas distintas).
- Las puntuaciones de benchmark pueden moverse uno o dos puntos entre calibraciones distintas de la misma receta; los resultados publicados corresponden a una sola tirada.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base `inception42/Jais-3-32B`.
- El soporte de NVFP4 depende de versiones recientes de vLLM y de hardware Blackwell; en otras GPUs el rendimiento y la compatibilidad pueden degradarse.
- La plantilla de chat requiere un campo de razonamiento (etiquetas think) en los turnos del asistente; si se omite, el comportamiento puede desviarse.

## Enlaces

- Hugging Face: https://huggingface.co/puretensor/Jais-3-32B-NVFP4A16
- Modelo base: https://huggingface.co/inception42/Jais-3-32B
- Variante 7B: https://huggingface.co/PureTensorAI/Jais-3-7B-NVFP4A16
- Variante 3.7B: https://huggingface.co/PureTensorAI/Jais-3-3.7B-NVFP4A16
- Dataset de calibración árabe: `arbml/CIDAR` (Hugging Face)
- Dataset de calibración inglés: `mlabonne/open-perfectblend` (Hugging Face)
- Dataset de chat para KL: `HuggingFaceH4/ultrachat_200k`
- Herramientas: llm-compressor, compressed-tensors, vLLM, lm-evaluation-harness
