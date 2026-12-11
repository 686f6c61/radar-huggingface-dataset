# Xerv-AI/Torus-0.2

## Resumen

Torus 0.2 es un modelo de lenguaje de 360,4 millones de parámetros desarrollado por Xerv AI, presentado como la segunda generación de su arquitectura de transformer recurrente circular con mecanismo de *early exit* basado en *predictive coding*. El modelo parte de Torus 0.1 (128,6M de parámetros, 1,05B de tokens) y escala hasta 360,4M de parámetros únicos con una dimensión de modelo de 1536, 24 cabezas de atención, dimensión de feed-forward de 4096 y longitud de secuencia de 1024. Se entrenó desde cero sobre 7,21 mil millones de tokens de FineWeb-Edu (muestra sample-10BT) en una única GPU AMD Instinct MI300X durante 25,02 horas, alcanzando 80.035,5 tokens por segundo.

La propuesta técnica diferencial es su arquitectura circular: 10 capas físicas que se recorren dos veces para dar 20 capas efectivas, combinada con un paso local de *predictive coding* desconectado (*ipc_step*). Esto permite un mecanismo de salida temprana (*early exit*) por confianza que, con umbral 0,35, activa la salida anticipada en el 37,9% de los tokens (base) y el 45,3% (SFT), reduciendo el coste energético por millón de tokens de 2.952 kJ a 2.551,6 kJ a cambio de una pérdida de precisión de 3,5 puntos en LAMBADA.

El modelo es relevante para quienes investigan arquitecturas eficientes y recurrentes, entrenamiento en hardware AMD (ROCm) y decodificación adaptativa con salida temprana. Su licencia Apache 2.0 y su tamaño contenido lo hacen accesible para experimentación en GPU de consumo. No obstante, sus resultados en perplejidad y en benchmarks de conocimiento general quedan por detrás de modelos del mismo orden de magnitud con mucho más entrenamiento, como SmolLM2-360M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente circular con *detached local ipc_step* (predictive coding) y *early exit* |
| Parametros totales | 360.445.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (seq_len de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería pytorch); tokenizador tiktoken (codificación gpt2) |

## Arquitectura y entrenamiento

Torus 0.2 es un transformer de 20 capas efectivas construidas como 10 capas físicas recorridas dos veces en un esquema circular recurrente, con d_model = 1536, 24 cabezas de atención y d_ff = 4096. Sobre esta base se añade un paso local de *predictive coding* desconectado (*ipc_step*) que alimenta un mecanismo de salida temprana por confianza: si la confianza de la predicción supera un umbral configurable (`early_exit_conf`), la generación abandona el cómputo de capas restantes, ahorrando tiempo y energía. El tokenizador es tiktoken con codificación GPT-2.

El preentrenamiento se realizó desde cero sobre 7.208.960.000 tokens de HuggingFaceFW/fineweb-edu (sample-10BT) durante 90.072 segundos (25,02 h) en una única AMD Instinct MI300X con bfloat16, con un throughput de 80.035,5 tok/s, 749,09 W de potencia media, 9,36 kJ por millón de tokens y un pico de VRAM de 125,81 GB. La pérdida de validación pasó de 11,1230 a 2,8738 (perplejidad de 67.713,75 a 17,70). Posteriormente se aplicó un ajuste supervisado (SFT) de 600 pasos sobre yahma/alpaca-cleaned con secuencia 1024, en 258,9 segundos, reduciendo la pérdida de entrenamiento de 2,4470 a 1,5400. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés con decodificación configurable (temperatura, top_k, penalización por repetición).
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el volumen de entrenamiento (7,21B de tokens).
- Salida temprana adaptativa (*early exit*) con umbral de confianza ajustable para priorizar velocidad o precisión.
- Aprendizaje continuo (*continual learning*) como etiqueta declarada por el autor, ligada al diseño de predictive coding.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de salida temprana; no se documentan visión, audio ni modo thinking.

## Casos de uso

- Investigación en arquitecturas recurrentes eficientes: el modelo sirve como banco de pruebas reproducible para comparar transformers circulares frente a transformers estándar del mismo tamaño, con logs y JSON de resultados publicados en el repositorio.
- Estudio de decodificación con salida temprana: permite medir empíricamente el compromiso entre throughput (113,2 tok/s frente a 96,8 tok/s en modo completo) y precisión (29,8% frente a 26,3% en LAMBADA) ajustando `early_exit_conf`.
- Evaluación de eficiencia energética en hardware AMD: al estar entrenado y medido íntegramente en MI300X con ROCm, es útil para caracterizar coste energético por token en aceleradores AMD frente a NVIDIA.
- Prototipado de asistentes de texto en inglés con presupuesto de cómputo reducido: con 360M de parámetros cabe en GPU de consumo y puede servir para demos de generación de texto donde la latencia importa más que la calidad puntera.
- Ajuste fino supervisado sobre dominios concretos: el autor demuestra un SFT ligero (600 pasos sobre Alpaca) en menos de 5 minutos, lo que lo hace adecuado para experimentos de adaptación rápida a tareas específicas.
- Educación y docencia en modelos de lenguaje: su tamaño contenido, licencia Apache 2.0 y código de modelado incluido (`modeling_torus.py`) facilitan su uso en cursos y talleres sobre entrenamiento e inferencia de LLM.

## Benchmarks y rendimiento

Resultados zero-shot y perplejidad (medidos en MI300X, bfloat16):

| Modelo | Params | Tokens de entrenamiento | WikiText Word PPL ↓ | WikiText BPB ↓ | LAMBADA Acc ↑ | ARC-Easy Acc ↑ | HellaSwag Acc ↑ | PIQA Acc ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Torus 0.1 (Base) | 128,6M | 1,05B | 134,29 | 1,3183 | 16,4% | 46,2% | 37,0% | 60,4% |
| Torus 0.2 (Base) | 360,4M | 7,21B | 64,48 | 1,1210 | 29,8% | 54,6% | 43,2% | 66,8% |
| Torus 0.2 (SFT) | 360,4M | 7,21B + SFT | 76,99 | 1,1687 | 27,8% | 52,4% | 43,8% | 67,2% |
| GPT-2 Medium | 354,8M | ~40B (WebText) | 45,80 | 1,0289 | 41,1% | 45,2% | 41,6% | 66,0% |
| Pythia-410M | 405,3M | 300B (Pile) | 40,55 | 0,9961 | 47,1% | 46,0% | 42,0% | 69,4% |
| SmolLM2-360M | 361,8M | 4T | 30,99 | 0,9238 | 52,4% | 68,2% | 50,0% | 72,4% |

Rendimiento de inferencia y energía (batch_size = 1, MI300X):

| Modelo / modo | Throughput ↑ | Potencia media | Energía / 1M tok ↓ | Coste no batcheado ($1,99/h) | Tasa de early exit |
|---|---:|---:|---:|---:|---:|
| Torus 0.1 (12L completo) | 139,7 tok/s | 248,1 W | 1.775,8 kJ | $3,96 | 0,0% |
| Torus 0.1 (early exit, conf ≥ 0,35) | 182,1 tok/s | 251,4 W | 1.380,4 kJ | $3,04 | 51,6% |
| Torus 0.2 Base (20L completo) | 96,8 tok/s | 285,6 W | 2.952,0 kJ | $5,71 | 0,0% |
| Torus 0.2 Base (early exit, conf ≥ 0,35) | 113,2 tok/s | 288,8 W | 2.551,6 kJ | $4,88 | 37,9% |
| Torus 0.2 SFT (early exit, conf ≥ 0,35) | 109,2 tok/s | 282,5 W | 2.587,5 kJ | $5,06 | 45,3% |
| GPT-2 Medium (24L) | 100,3 tok/s | 231,7 W | 2.310,4 kJ | $5,51 | 0,0% |
| Pythia-410M (24L) | 97,4 tok/s | 230,7 W | 2.367,8 kJ | $5,67 | 0,0% |
| SmolLM2-360M (32L) | 53,6 tok/s | 225,0 W | 4.194,9 kJ | $10,31 | 0,0% |

Comprobación de precisión del early exit en LAMBADA (1.000 muestras, Torus 0.2 Base): 29,8% con 20 capas completas frente a 26,3% con `early_exit_conf = 0,35` (20,9% de tasa de early exit sobre tokens LAMBADA).

## Requisitos de hardware

- VRAM de entrenamiento documentada: 125,81 GB de pico en una AMD Instinct MI300X (bfloat16).
- VRAM estimada para inferencia: el repo pesa 1,4 GB en safetensors; en bfloat16 la inferencia requiere del orden de 1 GB de pesos más memoria de activaciones y caché KV, por lo que cabe holgadamente en GPU de consumo de 8 GB o más.
- GPU recomendadas: MI300X (referencia del autor, ROCm), y por tamaño cualquier GPU NVIDIA con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090, A100, H100) o AMD equivalente.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: el autor proporciona `modeling_torus.py` con `CircFlashIPCLM.from_pretrained` sobre PyTorch y tiktoken; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 96,8 tok/s en modo completo y 113,2 tok/s con early exit (conf ≥ 0,35) a batch 1 en MI300X; 285,6 W de potencia media en modo completo.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Entrenamiento | LAMBADA | ARC-Easy | HellaSwag | PIQA | Licencia |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Torus 0.2 (SFT) | 360,4M | 1024 | 7,21B tokens | 27,8% | 52,4% | 43,8% | 67,2% | Apache 2.0 |
| GPT-2 Medium | 354,8M | 1024 | ~40B tokens | 41,1% | 45,2% | 41,6% | 66,0% | MIT |
| Pythia-410M | 405,3M | 2048 | 300B tokens | 47,1% | 46,0% | 42,0% | 69,4% | Apache 2.0 |
| SmolLM2-360M | 361,8M | 8192 (según model card del autor original) | 4T tokens | 52,4% | 68,2% | 50,0% | 72,4% | Apache 2.0 |

Torus 0.2 supera a GPT-2 Medium y Pythia-410M en ARC-Easy y HellaSwag pese a entrenar con 40 veces menos tokens que Pythia, pero queda por detrás en perplejidad de WikiText y LAMBADA. Frente a SmolLM2-360M, entrenado con 4T de tokens, la diferencia es amplia en todos los benchmarks. La ventaja diferencial de Torus 0.2 no es la calidad bruta sino el coste energético y el throughput con early exit.

## Limitaciones y advertencias

- Entrenado exclusivamente con 7,21B de tokens de FineWeb-Edu: la perplejidad en WikiText (64,48) y LAMBADA (29,8%) refleja un conocimiento limitado y sesgo hacia el registro educativo.
- Solo inglés: no hay soporte multilingüe declarado.
- Contexto corto: 1024 tokens, insuficiente para tareas de contexto largo, RAG con documentos extensos o conversaciones multi-turno largas.
- Riesgo elevado de alucinación por el reducido volumen de entrenamiento y la ausencia de RLHF/DPO; no se documentan evaluaciones de seguridad ni de sesgo.
- El SFT sobre Alpaca empeora la perplejidad de WikiText (de 64,48 a 76,99) y LAMBADA (de 29,8% a 27,8%), lo que sugiere sobreajuste al formato de instrucciones y degradación del modelado base.
- El early exit introduce una pérdida de precisión medible (3,5 puntos en LAMBADA con conf 0,35); debe calibrarse por caso de uso.
- No hay soporte documentado para tool calling, agentes ni integraciones con servidores de inferencia estándar (vLLM, TGI, llama.cpp, Ollama); el despliegue requiere el código de modelado propio del autor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción: cero descargas y cero likes en el momento de la ficha, sin evidencia de uso en entornos reales.
- El rendimiento reportado se midió en una MI300X con ROCm; el comportamiento en otras GPU puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/Xerv-AI/Torus-0.2
- Resultados y logs del autor: carpeta `results/` del repositorio en Hugging Face
- Código de modelado: `modeling_torus.py` en el repositorio de Hugging Face
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de SFT: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Paper, blog o demo adicionales: no disponible en la información proporcionada
