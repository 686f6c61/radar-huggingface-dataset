# VenkataRamanaKurumallajaddangi/jlfm-100m-base

## Resumen

JLFM-100M Base es un modelo de lenguaje de 106,61 millones de parámetros desarrollado por VenkataRamanaKurumallajaddangi, entrenado desde cero con una arquitectura híbrida que combina bloques ShortConv con doble compuerta causal y capas de Grouped-Query Attention (GQA) con RoPE y QK-Norm, junto con FFN SwiGLU. El modelo se orienta a un caso de uso poco cubierto: el pretraining multilingüe en inglés, telugu e hindi, además de código Python con licencia permisiva.

El checkpoint publicado corresponde a un entrenamiento en curso (etapa `stage1_1k`, paso 26.200 de 32.000, 1.717 millones de tokens vistos), con una pérdida de validación media de 2,5467. Su relevancia radica en ser un experimento reproducible de arquitectura híbrida a escala pequeña con cobertura explícita de lenguas índicas, algo infrecuente en modelos de este tamaño, y en publicar todo el estado de entrenamiento (optimizador, scaler, estado de RNG y del stream de datos) para permitir reanudación exacta.

Con un contexto de 1.024 tokens, vocabulario de 32.768 y pesos en formato PyTorch (`.pt`), está pensado como base para investigación en arquitecturas híbridas y para fine-tuning en tareas concretas, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: ShortConv con doble compuerta causal + GQA (RoPE, QK-Norm) + FFN SwiGLU |
| Parametros totales | 106,61 M (weight-tied) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (`rope_mode=standard`, `mscale=1.0000`) |
| Tipos de cuantizacion | No disponible (solo pesos PyTorch sin cuantizar) |
| Idiomas soportados | Inglés (en), telugu (te), hindi (hi); código Python |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`jlfm_100m_best.pt`, `jlfm_100m_latest.pt`) |

Dimensiones internas: `d_model=768`, `num_layers=12`, `num_heads=12`, `num_kv_heads=3`, `vocab_size=32.768`. Capas GQA en los índices `[2, 5, 8, 11]`; ShortConv en el resto.

## Arquitectura y entrenamiento

El modelo alterna dos tipos de bloque: ShortConv con doble compuerta causal (convoluciones cortas que modelan dependencias locales sin coste cuadrático) y capas de Grouped-Query Attention con 12 cabezas de consulta y 3 de clave/valor, RoPE estándar y QK-Norm. Las FFN usan SwiGLU y los pesos están atados (weight-tied) entre embedding de entrada y cabeza de salida. Esta combinación busca reducir el coste de atención manteniendo capacidad de recuperación de contexto largo dentro de una ventana corta de 1.024 tokens.

El entrenamiento se realizó desde cero con DDP en 2 procesos (`world size=2`), con `shuffle_buffer=2000` y semilla de stream `20261222`. En el momento de la publicación se habían procesado 1.717,0 millones de tokens en el paso 26.200 de 32.000, con pérdida de validación media de 2,5467. No se indica en la información disponible si hubo fases de RLHF, DPO o SFT; el checkpoint es de pretraining puro. La pérdida por dominio en el último registro es: inglés 3,1672, telugu 2,7833, hindi 2,7324 y código 1,5042.

## Capacidades

- Generación de texto autoregresiva en inglés, telugu e hindi, con etiquetas de idioma explícitas (`<|en|>`, `<|te|>`, `<|hi|>`, `<|code|>`).
- Generación de código Python básico (funciones, docstrings, estructuras de control), entrenado con código de licencia permisiva.
- Modelado de lenguaje de dominio general a escala de 100 M de parámetros; las muestras publicadas muestran coherencia local y repetición típica de modelos pequeños.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento con etiquetas think.
- No se documenta visión, audio ni otras modalidades.
- Tokenizador propio de 32.768 entradas (`jlfm-32k-tokenizer`), compartido con el modelo.

## Casos de uso

- Investigación en arquitecturas híbridas: el modelo sirve como banco de pruebas reproducible para comparar ShortConv + GQA frente a transformers puros a escala de 100 M, con todo el estado de entrenamiento publicado para reanudar y modificar.
- Fine-tuning para tareas de generación en telugu o hindi: con 1.717 M de tokens vistos en lenguas índicas, es una base razonable para adaptar a clasificación de texto, resumen o generación de respuestas cortas en esos idiomas tras un ajuste supervisado.
- Autocompletado de código Python en entornos de desarrollo: el modelo genera funciones y docstrings; puede integrarse en un plugin de editor para sugerencias de una o dos líneas dentro de su ventana de 1.024 tokens.
- Experimentos de destilación y compresión: al ser un modelo de 106 M con licencia MIT y pesos abiertos, es candidato como alumno o profesor en pipelines de destilación hacia modelos más pequeños.
- Generación de datos sintéticos multilingües: puede producir borradores en inglés, telugu e hindi para aumentar datasets de entrenamiento, siempre con revisión humana por la tasa de repetición observada.
- Evaluación de tokenizadores: el par modelo + `jlfm-32k-tokenizer` permite medir la eficiencia de compresión de tokens en lenguas índicas frente a tokenizadores occidentales.
- Docencia y demostraciones: por su tamaño, se puede ejecutar en una GPU de consumo y mostrar en vivo el comportamiento de una arquitectura híbrida durante una clase o taller.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son las pérdidas de validación por dominio del propio entrenamiento:

| Dominio | Val loss (paso 26.200) |
|---|---|
| Inglés | 3,1672 |
| Telugu | 2,7833 |
| Hindi | 2,7324 |
| Código | 1,5042 |
| Media | 2,5467 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,43 GB solo de pesos (106,61 M × 4 bytes), más activaciones y caché KV; en la práctica, menos de 2 GB en total.
- VRAM estimada en fp16/bf16: aproximadamente 0,21 GB de pesos; cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para pruebas.
- Cabe en GPU de consumo: sí, en todas las gamas actuales, incluidas GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: al publicarse solo en `.pt`, requiere cargar los pesos con PyTorch y el código del modelo del autor; no hay conversión oficial a GGUF, safetensors ni integración en vLLM, llama.cpp, Ollama o TGI documentada. Sería necesaria una conversión manual para usar esos motores.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| JLFM-100M Base | 106,61 M | 1.024 | en, te, hi + Python | MIT | `.pt` |
| GPT-2 (small) | 124 M | 1.024 | en | MIT | safetensors, GGUF |
| SmolLM-135M | 135 M | 2.048 | en (principalmente) | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 494 M | 32.768 | multilingüe amplio | Apache 2.0 | safetensors, GGUF |

JLFM-100M se distingue por su cobertura explícita de telugu e hindi y por su arquitectura híbrida ShortConv + GQA, frente a los transformers puros de GPT-2 y SmolLM. En cambio, carece de benchmarks públicos, de formatos cuantizados listos para usar y de integración en motores de inferencia estándar, lo que limita su adopción frente a alternativas como SmolLM-135M o Qwen2.5-0.5B, que ofrecen contexto mucho mayor y ecosistema de despliegue maduro.

## Limitaciones y advertencias

- Modelo en entrenamiento incompleto: el checkpoint corresponde al paso 26.200 de 32.000; la calidad final puede variar y no hay garantía de que la pérdida de validación siga bajando.
- Tamaño reducido: con 106,61 M de parámetros, la coherencia a largo plazo es limitada; las muestras publicadas muestran repeticiones y divagaciones típicas de modelos pequeños.
- Contexto muy corto: 1.024 tokens impiden tareas que requieran documentos largos, conversaciones multi-turno extensas o razonamiento con muchas etapas.
- Riesgo de alucinación alto: al ser un modelo de pretraining sin alineación (no consta RLHF, DPO ni SFT), no está calibrado para rechazar peticiones ni para admitir desconocimiento.
- Sesgos: no se documenta análisis de sesgos; el dataset de código Python con licencia permisiva y los corpus en inglés, telugu e hindi pueden introducir sesgos de dominio y de representación no medidos.
- Cobertura lingüística desigual: la pérdida de validación en inglés (3,1672) es notablemente peor que en telugu (2,7833) e hindi (2,7324), lo que sugiere un desequilibrio en la composición del dataset.
- Licencia MIT: permite uso comercial y modificación sin restricciones, pero el autor no ofrece garantías ni soporte.
- Formato de pesos: solo `.pt` de PyTorch; no hay safetensors ni GGUF oficiales, lo que complica el despliegue en motores estándar y aumenta el riesgo de ejecutar código arbitrario al cargar el modelo.
- Tamaño del repositorio: 118,6 GB, muy superior a lo esperable para 106,61 M de parámetros, probablemente por checkpoints completos y cachés de validación; conviene revisar qué ficheros se descargan.
- Sin benchmarks públicos: no es posible comparar su rendimiento con otros modelos de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VenkataRamanaKurumallajaddangi/jlfm-100m-base
- Tokenizador: https://huggingface.co/VenkataRamanaKurumallajaddangi/jlfm-32k-tokenizer
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
