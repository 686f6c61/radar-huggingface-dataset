# shujaAK/voxecho-0.8b

## Resumen

VoxEcho-0.8B es un modelo de reconocimiento automático del habla (ASR) de aproximadamente 782 millones de parámetros, desarrollado por Suja Akhter (usuario shujaAK en Hugging Face) y publicado bajo licencia Apache 2.0. Está especializado en hindi conversacional con acentos regionales de la India y en hinglish de doble escritura, es decir, hindi en escritura devanagari combinado con palabras en inglés en alfabeto latino. Se obtiene mediante ajuste fino (LoRA) del modelo base maya-research/maya-transcribe, que a su vez deriva de la familia Qwen3-ASR.

Su relevancia radica en que aborda un problema poco cubierto por los modelos ASR multilingües genéricos: la transcripción de audio telefónico real de 8 kHz con cambio de código (code-switching) hindi-inglés, donde los modelos base tienden a degradar la retención del inglés en escritura latina. El autor reporta mejoras consistentes frente al modelo base en cinco conjuntos de evaluación, incluidos datos reales de telefonía (Gram Vaani) y benchmarks fuera de dominio (Lahaja, FLEURS-hi).

El modelo se distribuye en formato safetensors con un tamaño de repositorio de 1,6 GB y está pensado para despliegue en GPUs de consumo mediante el paquete qwen-asr o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para reconocimiento de voz, según el pipeline `qwen3_asr`; detalles internos no disponibles) |
| Parametros totales | 782.426.112 (~782 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de vLLM usa `--max-model-len 2048`) |
| Tipos de cuantizacion | No disponible (el autor muestra fp16 en los ejemplos; no se documentan GGUF ni cuantizaciones de 4/8 bits) |
| Idiomas soportados | Hindi (hi) e inglés (en); hinglish de doble escritura |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

VoxEcho-0.8B se construye sobre maya-research/maya-transcribe, un modelo de la familia Qwen3-ASR con etiqueta de pipeline `qwen3_asr`. El autor remapea 611 de 612 tensores y mantiene el `lm_head` atado (tied). El ajuste se realiza con LoRA en precisión fp32 con rango r=64, alpha=128, dropout de 0,05, lo que supone 40,37 millones de parámetros entrenables (6,34 % del total), usando GradScaler, tasa de aprendizaje 6e-5 con decaimiento coseno y tamaño de lote efectivo 32 (2x16) durante 687 pasos, en aproximadamente 64,8 minutos sobre GPUs Kaggle T4.

El conjunto de entrenamiento combina 22.000 filas a 16 kHz: 10.000 de Gram Vaani (telefonía real), 6.500 de OpenSLR-104 (CC BY 4.0), 3.500 de IndicVoices y 2.000 de un dominio sintético "v3_rescued". La innovación técnica principal es el condicionamiento explícito de doble escritura: con `language="Hindi"` el modelo produce devanagari puro, mientras que con `language=None` produce hinglish con palabras inglesas en alfabeto latino. Además, el autor aplica una "rescate forense" de datos sintéticos (deduplicación de repeticiones 1,88x, recuperación de etiquetas con caracteres latinos) y aumentación agresiva con ruido y remuestreo a 8 kHz para simular telefonía. La pérdida de validación baja de 3,6535 a 1,0854 (-70,3 %).

## Capacidades

- Transcripción de voz a texto en hindi con acentos regionales diversos y en condiciones de telefonía real de 8 kHz.
- Transcripción de hinglish de doble escritura: hindi en devanagari y palabras inglesas en alfabeto latino, controlable mediante el parámetro `language` (`"Hindi"` frente a `None`).
- Reconocimiento robusto ante ruido y degradación telefónica gracias a la aumentación con remuestreo a 8 kHz.
- Evaluación con métricas WER (word error rate) y CER (character error rate), con seguimiento específico de la retención de caracteres latinos (LatinRet).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio generativo; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de llamadas de atención al cliente en la India: el modelo está ajustado sobre Gram Vaani, un corpus de telefonía real de 8 kHz, por lo que puede transcribir conversaciones grabadas en centros de llamadas con acentos regionales y mezcla hindi-inglés.
- Subtitulado y actas de reuniones bilingües hindi-inglés: con `language=None` conserva las palabras inglesas en alfabeto latino, lo que facilita la lectura de transcripciones de hablantes que alternan idiomas.
- Sistemas de voz a texto para aplicaciones móviles en zonas con conectividad limitada: el tamaño de 782 M parámetros y el formato safetensors de 1,6 GB permiten desplegarlo en una sola GPU de consumo o en servidores modestos con vLLM.
- Análisis de encuestas de campo y entrevistas en hindi: los benchmarks fuera de dominio (Lahaja, FLEURS-hi) muestran un WER de 13,04 % y 11,73 % respectivamente, adecuado para transcripción de audio limpio con acentos variados.
- Generación de datos de entrenamiento para otros modelos ASR: las transcripciones de doble escritura pueden servir como etiquetas para ajustar modelos más grandes o para construir corpus de hinglish.
- Pipelines de análisis de calidad de llamadas: integrado con vLLM (`vllm serve shujaAK/voxecho-0.8b --dtype float16 --max-model-len 2048`), permite procesar lotes de grabaciones y calcular métricas de WER/CER frente a transcripciones de referencia.
- Investigación sobre code-switching: el modelo documenta el "Script-CER Paradox" y el colapso sintético ingenuo, por lo que es útil como línea base reproducible en estudios de ASR bilingüe.

## Benchmarks y rendimiento

El autor publica resultados sobre conjuntos completos de test (sin muestreo) y una ablación controlada con n=400 y semilla 42.

| Benchmark | Dominio | n | WER | CER | Extra |
|---|---|---|---|---|---|
| Lahaja (OOD) | Hindi indio multi-acento | 6.152 | 13,04 % | 4,35 % | - |
| FLEURS-hi (OOD) | Hindi leído limpio | 418 | 11,73 % | 4,89 % | - |
| Gram Vaani | Telefonía real 8 kHz | 2.230 | 34,40 % | 19,86 % | - |
| OpenSLR-104 | Hinglish doble escritura | 3.099 | 36,30 % | 30,73 % | LatinRet: 65,07 % |
| v3_rescued | Dominio sintético aumentado | 536 | 5,15 % | 2,43 % | - |

Ablación controlada (n=400, seed=42), formato WER (CER entre paréntesis):

| Modelo | Lahaja | FLEURS-hi | Gram Vaani | OpenSLR-104 (Ret) | v3_rescued |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B (Base) | 24,11 % (12,30 %) | 19,29 % (8,72 %) | 50,70 % (29,31 %) | 48,26 % (48,67 %) | 14,03 % (7,99 %) |
| maya-transcribe (Base) | 20,37 % (17,10 %) | 14,86 % (10,83 %) | 41,43 % (25,93 %) | 45,22 % (71,59 %) | 15,49 % (16,87 %) |
| Exp B (v3 only) | 25,03 % (11,19 %) | 19,92 % (9,07 %) | 63,07 % (40,55 %) | 75,46 % (1,7 %) | 5,11 % (2,32 %) |
| Exp C (Qwen3, Real-Only) | 18,99 % (7,78 %) | 21,28 % (9,25 %) | 44,79 % (27,05 %) | 43,88 % (71,88 %) | 12,25 % (5,14 %) |
| Exp D (Qwen3, Real+v3) | 19,68 % (7,90 %) | 21,76 % (9,33 %) | 42,73 % (25,49 %) | 42,32 % (73,2 %) | 8,81 % (3,76 %) |
| Exp E (Qwen3, Soup) | 19,36 % (7,76 %) | 21,55 % (9,19 %) | 42,79 % (25,55 %) | 37,17 % (72,2 %) | 9,39 % (3,95 %) |
| VoxEcho-0.8B (Maya Hero) | 12,41 % (4,17 %) | 11,86 % (4,96 %) | 34,81 % (20,19 %) | 36,21 % (68,1 %) | 5,30 % (2,46 %) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 782 M parámetros en fp16 los pesos ocupan aproximadamente 1,6 GB, por lo que la inferencia cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: el autor entrenó y validó en Kaggle T4 (16 GB); para producción se puede usar cualquier GPU con al menos 4 GB de VRAM en fp16.
- GPU de consumo: sí, cabe en RTX 3060, RTX 4060, RTX 4090 y similares; el cuello de botella será el audio de entrada y el tamaño de lote, no los pesos.
- Opciones de despliegue: paquete `qwen-asr` (`Qwen3ASRModel.from_pretrained`) y vLLM (`vllm serve shujaAK/voxecho-0.8b --dtype float16 --max-model-len 2048 --port 8000`). No se documentan soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER Lahaja (CER) | WER Gram Vaani (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VoxEcho-0.8B | ~782 M | No disponible | 12,41 % (4,17 %) | 34,81 % (20,19 %) | Apache 2.0 | Hugging Face (shujaAK/voxecho-0.8b) |
| maya-transcribe (base) | No disponible | No disponible | 20,37 % (17,10 %) | 41,43 % (25,93 %) | No disponible en la informacion | Hugging Face (maya-research/maya-transcribe) |
| Qwen3-ASR-0.6B | ~600 M | No disponible | 24,11 % (12,30 %) | 50,70 % (29,31 %) | No disponible en la informacion | Familia Qwen3-ASR |

## Limitaciones y advertencias

- La retención de caracteres latinos en OpenSLR-104 es del 65,07 %, por debajo del 73 %+ que el autor menciona como objetivo para una versión v2; las palabras inglesas pueden perderse o transcribirse en devanagari en algunos casos.
- Las referencias de Gram Vaani contienen erratas y repeticiones humanas ocasionales, lo que puede inflar el WER reportado en telefonía real.
- El modelo está especializado en hindi e inglés; no se documenta soporte para otras lenguas indias ni para inglés puro fuera del contexto hinglish.
- Riesgo de alucinación en audio ruidoso o con acentos no representados en el conjunto de entrenamiento; no se han publicado análisis de sesgos.
- Aunque la licencia es Apache 2.0, el autor indica que se excluyeron estrictamente corpus no comerciales; conviene verificar la procedencia de los datos de entrenamiento antes de usos comerciales regulados.
- No se documentan cuantizaciones GGUF ni soporte en llama.cpp/Ollama, lo que limita el despliegue en entornos sin GPU compatible con PyTorch o vLLM.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 22 de diciembre de 2026, por lo que su validación por la comunidad es todavía incipiente.

## Enlaces

- Hugging Face: https://huggingface.co/shujaAK/voxecho-0.8b
- Modelo base: https://huggingface.co/maya-research/maya-transcribe
