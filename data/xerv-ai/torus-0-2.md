# Xerv-AI/Torus-0.2

## Resumen

Torus 0.2 es un modelo de lenguaje de tipo Transformer recurrente circular desarrollado desde cero por Xerv AI, con 360.445.440 parámetros únicos y 20 capas efectivas (10 pares de recurrencia circular). Se entrenó sobre 7.210 millones de tokens de HuggingFaceFW/fineweb-edu (sample-10BT) en una única GPU AMD Instinct MI300X durante 25,02 horas, seguido de un ajuste supervisado (SFT) de 600 pasos sobre yahma/alpaca-cleaned.

La propuesta técnica del modelo combina una arquitectura Transformer con recurrencia circular y un mecanismo de "detached local ipc_step" basado en codificación predictiva, junto con salida temprana (early-exit) configurable por umbral de confianza. Es relevante porque demuestra que un modelo de ~360M de parámetros entrenado con solo 7.210M de tokens puede superar a Pythia-410M (entrenado con ~8.400M de tokens) en todos los benchmarks evaluados, y mantiene competitividad con modelos legacy entrenados con 40B-180B de tokens en tareas de razonamiento (ARC-Easy, HellaSwag, PIQA), todo ello con licencia Apache 2.0 y entrenamiento completo en hardware AMD (ROCm/MI300X).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente circular (circular recurrent Transformer) con codificación predictiva local (ipc_step) y salida temprana (early-exit) |
| Parametros totales | 360.445.440 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (seq_len) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, inferencia en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

Torus 0.2 es un Transformer recurrente circular con `d_model = 1536`, 24 cabezas de atención y `d_ff = 4096`. El modelo tiene 360.445.440 parámetros únicos pero 20 capas efectivas, resultado de 10 pares de recurrencia circular: las capas se reutilizan en dos pasadas, lo que reduce el número de parámetros únicos mientras mantiene profundidad efectiva. Incorpora un mecanismo de salida temprana (early-exit) basado en un umbral de confianza configurable (`early_exit_conf`), que permite terminar la generación antes de recorrer todas las capas efectivas cuando la confianza supera el umbral. La arquitectura también incluye un paso local de codificación predictiva desconectado (`ipc_step`), etiquetado en el modelo como `circular-predictive-coding` y `predictive-coding`.

El preentrenamiento se realizó sobre 7.208.960.000 tokens de HuggingFaceFW/fineweb-edu (sample-10BT) durante 90.072 segundos (25,02 h) en una MI300X, con una pérdida de validación que descendió de 11,1230 a 2,8738 (perplejidad de 67.713,75 a 17,70), un throughput de 80.035,5 tok/s, 749,09 W de potencia media, 9,36 kJ por millón de tokens y 125,81 GB de VRAM pico. Posteriormente se aplicó un ajuste supervisado (SFT) de 600 pasos sobre yahma/alpaca-cleaned con `seq = 1024` durante 258,9 segundos, reduciendo la pérdida de entrenamiento de 2,4470 a 1,5400. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con contexto de 1024 tokens.
- Razonamiento de sentido común y respuesta a preguntas de opción múltiple (evaluado en ARC-Easy, HellaSwag, PIQA).
- Modelado de lenguaje y predicción de siguiente token (evaluado en WikiText y LAMBADA).
- Salida temprana configurable por umbral de confianza para acelerar la generación a costa de una pequeña pérdida de precisión.
- Aprendizaje continuo (tag `continual-learning` en los metadatos del modelo).
- Ajuste mediante instrucciones (SFT sobre Alpaca), lo que habilita uso conversacional básico.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Experimentación en investigación sobre arquitecturas recurrentes circulares: el modelo sirve como referencia reproducible para estudiar el equilibrio entre parámetros únicos, profundidad efectiva y calidad, gracias a que el autor publica los logs JSON de entrenamiento y los scripts de evaluación.
- Evaluación de salida temprana en producción: el umbral `early_exit_conf` permite medir el compromiso entre latencia y precisión (por ejemplo, 37,9% de tasa de salida temprana con -3,5% de precisión en LAMBADA a `conf = 0,35`) antes de desplegar el mecanismo en un pipeline real.
- Generación de texto de bajo coste en GPU de consumo: con 360M de parámetros en bfloat16 (aproximadamente 720 MB de pesos), el modelo cabe en GPUs consumer y puede ejecutarse con PyTorch o convertirse a GGUF para llama.cpp/Ollama.
- Clasificación y puntuación de texto en inglés: las métricas de log-likelihood por token (WikiText BPB de 0,9606 en base) permiten usar el modelo como scorer para filtrado de datos o detección de anomalías textuales.
- Fine-tuning específico de dominio: al estar bajo Apache 2.0 y con un checkpoint SFT ya disponible, es adecuado como base para ajustes ligeros en tareas de inglés con presupuestos de cómputo reducidos.
- Benchmarking de hardware AMD/ROCm: el modelo se entrenó y evaluó íntegramente en MI300X con ROCm, por lo que sirve como caso de referencia para validar stacks de entrenamiento e inferencia en hardware AMD.
- Educación y demostraciones: su tamaño manejable y su licencia permisiva lo hacen apto para cursos y talleres donde se explique el entrenamiento desde cero de un LM.

## Benchmarks y rendimiento

Evaluación principal con EleutherAI `lm-eval==0.4.13` en MI300X (bfloat16):

| Modelo | Params | Tokens de entrenamiento | WikiText Word PPL ↓ | WikiText BPB ↓ | LAMBADA Acc ↑ | ARC-Easy (acc_norm) ↑ | HellaSwag (acc_norm) ↑ | PIQA (acc_norm) ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Torus 0.1 (Base) | 128,6M | 1,05B | 71,52 | 1,1520 | 17,87% | 43,06% | 28,68% | 59,58% |
| GPT-2 Small | 124,4M | ~40B | 37,79 | 0,9799 | 30,80% | 39,90% | 31,23% | 62,73% |
| Pythia-160M | 162,3M | 300B | 59,75 | 1,1035 | 12,34% | 37,29% | 30,80% | 57,78% |
| Torus 0.2 (Base) | 360,4M | 7,21B | 35,18 | 0,9606 | 30,45% | 52,74% | 39,37% | 66,76% |
| Torus 0.2 (SFT) | 360,4M | 7,21B + SFT | 37,17 | 0,9755 | 29,63% | 51,56% | 39,63% | 66,21% |
| Pythia-410M @ step4000 (token-matched) | 405,3M | ~8,4B | 39,92 | 0,9947 | 28,55% | 38,76% | 29,19% | 60,77% |
| GPT-2 Medium | 354,8M | ~40B | 27,07 | 0,8899 | 41,45% | 43,35% | 39,32% | 66,16% |
| OPT-350M | 331,2M | 180B | 25,48 | 0,8736 | 46,75% | 40,28% | 36,83% | 64,04% |

Rendimiento de sistemas en MI300X (`batch_size = 1`, generación de 256 tokens, `bfloat16`):

| Modelo / Modo | Throughput (tok/s) ↑ | Potencia media | Energía / 1M tok ↓ | Coste no batcheado ($1,99/h, bs=1) | Tasa de early-exit |
|---|---:|---:|---:|---:|---:|
| Torus 0.1 (Full 12L) | 139,7 | 248,1 W | 1.775,8 kJ | $3,96 | 0,0% |
| Torus 0.1 (Early-Exit, conf ≥ 0,35) | 182,1 | 251,4 W | 1.380,4 kJ | $3,04 | 51,6% |
| GPT-2 Small (12L) | 166,4 | 218,7 W | 1.314,8 kJ | $3,32 | 0,0% |
| Pythia-160M (12L) | 189,0 | 220,7 W | 1.167,6 kJ | $2,92 | 0,0% |
| Torus 0.2 Base (Full 20L) | 96,8 | 285,6 W | 2.952,0 kJ | $5,71 | 0,0% |
| Torus 0.2 Base (Early-Exit, conf ≥ 0,35) | 113,2 | 288,8 W | 2.551,6 kJ | $4,88 | 37,9% |
| Torus 0.2 SFT (Early-Exit, conf ≥ 0,35) | 109,2 | 282,5 W | 2.587,5 kJ | $5,06 | 45,3% |
| Pythia-410M @ step4000 (24L) | 107,2 | 231,3 W | 2.157,6 kJ | $5,16 | 0,0% |
| GPT-2 Medium (24L) | 100,3 | 231,7 W | 2.310,4 kJ | $5,51 | 0,0% |
| OPT-350M (24L) | 122,3 | 233,3 W | 1.907,2 kJ | $4,52 | 0,0% |

Comprobación de precisión con early-exit en LAMBADA (1.000 muestras, Torus 0.2 Base): profundidad completa de 20 capas = 29,8% frente a `early_exit_conf = 0,35` = 26,3% (20,9% de tasa de early-exit), una pérdida de 3,5 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB para los pesos en bfloat16 (360,4M de parámetros), más overhead de activaciones y KV-cache; el pico de VRAM durante el preentrenamiento fue de 125,81 GB en MI300X.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM libre para inferencia en bfloat16 o float16; el modelo se entrenó y evaluó en AMD Instinct MI300X con ROCm.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; también es viable en CPU con cuantización.
- Opciones de despliegue: PyTorch con `modeling_torus.py` (requiere `torch`, `tiktoken`, `safetensors`, `huggingface_hub`); no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI, aunque al ser safetensors podría convertirse a GGUF.
- Latencia y throughput estimados: 96,8 tok/s en modo completo (20 capas) y 113,2 tok/s con early-exit (`conf ≥ 0,35`) en MI300X con `batch_size = 1`; 109,2 tok/s para la variante SFT con early-exit.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Tokens de entrenamiento | ARC-Easy | HellaSwag | PIQA | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---:|---|---|
| Torus 0.2 (Base) | 360,4M | 1024 | 7,21B | 52,74% | 39,37% | 66,76% | Apache 2.0 | Hugging Face (Xerv-AI/Torus-0.2) |
| Pythia-410M @ step4000 | 405,3M | 2048 | ~8,4B | 38,76% | 29,19% | 60,77% | Apache 2.0 | Hugging Face (EleutherAI) |
| GPT-2 Medium | 354,8M | 1024 | ~40B | 43,35% | 39,32% | 66,16% | MIT | Hugging Face (openai-community) |
| OPT-350M | 331,2M | 2048 | 180B | 40,28% | 36,83% | 64,04% | OPT-175B license | Hugging Face (facebook) |

Frente a Pythia-410M con tokens comparables, Torus 0.2 supera en todos los benchmarks (ARC-Easy +13,98 puntos, HellaSwag +10,18, PIQA +5,99). Frente a GPT-2 Medium y OPT-350M, entrenados con 40B-180B de tokens, Torus 0.2 gana en ARC-Easy, HellaSwag y PIQA, pero pierde en perplejidad de WikiText y LAMBADA porque se entrenó solo con FineWeb-Edu, sin Wikipedia ni libros de ficción.

## Limitaciones y advertencias

- Solo soporta inglés; no hay datos de rendimiento multilingüe.
- La ventana de contexto es de 1024 tokens, inferior a la de modelos comparables como Pythia-410M u OPT-350M (2048).
- El entrenamiento se limitó a FineWeb-Edu y Alpaca, sin Wikipedia ni ficción, lo que explica su peor perplejidad en WikiText y LAMBADA frente a GPT-2 Medium y OPT-350M.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo de 360M con 7,21B de tokens, la fiabilidad factual en preguntas abiertas es limitada.
- La salida temprana introduce una pérdida de precisión medible (-3,5 puntos en LAMBADA a `conf = 0,35`); debe calibrarse el umbral según el caso de uso.
- No se documentan sesgos específicos, pero el modelo hereda los sesgos de FineWeb-Edu y Alpaca.
- La licencia Apache 2.0 permite uso comercial, pero la model card no ofrece garantías ni avisos adicionales sobre uso en producción.
- El modelo tiene 0 likes y 260 descargas en el momento de la consulta, con poca validación comunitaria; no se han publicado evaluaciones independientes.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines agénticos.

## Enlaces

- Hugging Face: https://huggingface.co/Xerv-AI/Torus-0.2
- Repositorio de resultados (referenciado en la model card): `./results` dentro del repo de Hugging Face
- Datasets de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu y https://huggingface.co/datasets/yahma/alpaca-cleaned
- No se han encontrado papers, blogs, repositorios externos ni demos adicionales en la información proporcionada.
