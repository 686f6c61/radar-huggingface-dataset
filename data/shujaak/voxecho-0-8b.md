# shujaAK/voxecho-0.8b

## Resumen
VoxEcho-0.8B es un modelo de reconocimiento automático del habla (ASR) de unos 782 millones de parámetros, desarrollado por Suja Akhter (usuario `shujaAK`) y distribuido bajo licencia Apache 2.0. Está afinado a partir de `maya-research/maya-transcribe` (a su vez derivado de la familia Qwen3-ASR) y se orienta a un caso muy concreto y poco cubierto: telefonía real india, acentos regionales del hindi y habla combinada hindi-inglés (hinglish) con doble sistema de escritura, esto es, hindi en devanagari y palabras inglesas en alfabeto latino.

Su relevancia radica en el tratamiento explícito del problema de la escritura mixta. El autor introduce un condicionamiento por idioma (`language Hindi` para salida en devanagari y `language None` para hinglish de doble escritura) que reduce drásticamente los errores a nivel de carácter provocados por grafías híbridas, además de una receta de «rescate» de datos sintéticos y aumentación telefónica a 8 kHz. El modelo se entrenó con LoRA sobre GPU gratuitas de Kaggle (2xT4) y se evaluó sobre 12.435 enunciados completos de test, sin muestreo.

Según la model card, mejora a su modelo base en los cinco conjuntos de evaluación considerados, con especial énfasis en Lahaja (hindi multiacento fuera de dominio), FLEURS-hi y Gram Vaani (telefonía real a 8 kHz).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de reconocimiento automático del habla (familia Qwen3-ASR, base `maya-research/maya-transcribe`) |
| Parametros totales | 782.426.112 (~782 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la receta de servicio en vLLM usa `--max-model-len 2048`) |
| Tipos de cuantizacion | No disponible (la model card solo documenta servicio en float16) |
| Idiomas soportados | Hindi (hi) e inglés (en), con modo específico de hinglish de doble escritura |
| Licencia | Apache 2.0 (con reservas documentadas sobre la licencia de tres corpus de entrenamiento) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento
El modelo parte de `maya-research/maya-transcribe`, un backbone de la familia Qwen3-ASR, y se ajusta mediante LoRA en precisión fp32 con rango 64, alpha 128 y dropout 0,05, lo que supone 40,37 millones de parámetros entrenables (6,34 % del total). El ajuste usa `GradScaler`, tasa de aprendizaje 6e-5 con decaimiento coseno, tamaño de lote efectivo de 32 (2x16) y 687 pasos, completados en 64,8 minutos sobre dos T4 de Kaggle. La pérdida de validación pasa de 3,6535 a 1,0854 (−70,3 %).

El conjunto de entrenamiento tiene 22.000 filas a 16 kHz: 10.000 de Gram Vaani (telefonía real), 6.500 de OpenSLR-104 (hinglish, CC BY 4.0), 3.500 de IndicVoices (CC BY 4.0) y 2.000 de `v3_rescued`, un conjunto sintético depurado que incluye 511 ejemplos de escritura mixta y 1.489 en devanagari. La innovación principal es doble: por un lado, el condicionamiento explícito de doble escritura para separar la salida devanagari de la hinglish; por otro, el «rescate forense» de datos sintéticos, que elimina repeticiones (factor 1,88x), recupera etiquetas con texto latino y aplica aumentación agresiva con remuestreo a 8 kHz y ruido. El autor documenta que entrenar solo con datos sintéticos sin depurar produce una ilusión in-domain (5,11 % WER) pero degrada la telefonía real en 12,37 puntos y reduce la retención de inglés latino al 1,7 %.

## Capacidades
- Transcripción de voz a texto en hindi y en inglés, con salida en devanagari para hindi puro.
- Modo de doble escritura para hinglish: palabras hindi en devanagari y palabras inglesas en alfabeto latino en la misma transcripción.
- Robustez ante telefonía real de banda estrecha (8 kHz) y ruido de canal telefónico.
- Cobertura de acentos regionales del hindi (evaluado en Lahaja, fuera de dominio).
- Reconocimiento de habla espontánea y conversacional, no solo lectura limpia (evaluado en Gram Vaani y FLEURS-hi).
- API de inferencia mediante la librería `qwen_asr` (`Qwen3ASRModel.transcribe`) con parámetro `language` para seleccionar el modo de escritura.
- Servicio compatible con vLLM en float16.
- No se documentan capacidades de traducción, diarización, marcas de tiempo, tool calling ni razonamiento multimodal.

## Casos de uso
- Transcripción de centros de atención telefónica en la India: el modelo está entrenado con 10.000 filas de telefonía real a 8 kHz (Gram Vaani) y obtiene 34,40 % WER / 19,86 % CER en ese dominio, por lo que es adecuado para volcar llamadas de soporte a texto sin remuestreo previo.
- Generación de subtítulos para contenido mixto hindi-inglés: el modo `language=None` mantiene las palabras inglesas en alfabeto latino, algo útil para vídeos, podcasts y cursos donde el hablante alterna idiomas.
- Sistemas de atención al cliente con reconocimiento de nombres propios y términos técnicos en inglés: la retención de texto latino (65,07 % en OpenSLR-104) permite conservar marcas, productos y siglas en su grafía original.
- Procesamiento de encuestas de voz y audios de campo en hindi regional: el rendimiento en Lahaja (13,04 % WER / 4,35 % CER) lo hace apto para grabaciones con acentos diversos y fuera del dominio de entrenamiento.
- Pipelines de transcripción masiva en infraestructura modesta: con 782 M de parámetros y servicio en float16, puede desplegarse en una única GPU de consumo o en instancias T4, lo que abarata el procesado por lotes de horas de audio.
- Normalización de audio para búsqueda y análisis de llamadas: la salida en devanagari limpio (CER del 4,35 % en Lahaja) reduce las grafías híbridas que rompen la indexación y el emparejamiento por texto.
- Evaluación comparativa de ASR para hindi: el modelo incluye métricas completas sobre cinco conjuntos con tamaños de muestra explícitos, lo que facilita usarlo como referencia en estudios de reconocimiento de habla india.

## Benchmarks y rendimiento
Evaluación completa sobre conjuntos de test sin límite de muestreo (12.435 enunciados en total):

| Benchmark | Dominio | n | WER | CER | Extra |
|---|---|---:|---:|---:|---|
| Lahaja (OOD) | Hindi multiacento indio | 6.152 | 13,04 % | 4,35 % | Mejora de −7,33 pp WER y −12,75 pp CER frente a Maya Base |
| FLEURS-hi (OOD) | Hindi leído limpio | 418 | 11,73 % | 4,89 % | Mejora de −3,13 pp WER y −5,94 pp CER frente a Maya Base |
| Gram Vaani | Telefonía real a 8 kHz | 2.230 | 34,40 % | 19,86 % | Mejora de −7,03 pp WER frente a Maya Base |
| OpenSLR-104 | Hinglish de doble escritura | 3.099 | 36,30 % | 30,73 % | LatinRet: 65,07 %; −8,92 pp WER frente a Maya Base |
| v3_rescued | Dominio sintético aumentado | 536 | 5,15 % | 2,43 % | — |

Ablación controlada con n=400 y semilla 42 (WER y, entre paréntesis, CER):

| Modelo | Lahaja | FLEURS-hi | Gram Vaani | OpenSLR-104 (Ret) | v3_rescued |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B (Base) | 24,11 % (12,30 %) | 19,29 % (8,72 %) | 50,70 % (29,31 %) | 48,26 % (48,67 %) | 14,03 % (7,99 %) |
| maya-transcribe (Base) | 20,37 % (17,10 %) | 14,86 % (10,83 %) | 41,43 % (25,93 %) | 45,22 % (71,59 %) | 15,49 % (16,87 %) |
| Exp B (solo v3) | 25,03 % (11,19 %) | 19,92 % (9,07 %) | 63,07 % (40,55 %) | 75,46 % (1,7 %) | 5,11 % (2,32 %) |
| Exp C (Qwen3, solo real) | 18,99 % (7,78 %) | 21,28 % (9,25 %) | 44,79 % (27,05 %) | 43,88 % (71,88 %) | 12,25 % (5,14 %) |
| Exp D (Qwen3, real+v3) | 19,68 % (7,90 %) | 21,76 % (9,33 %) | 42,73 % (25,49 %) | 42,32 % (73,2 %) | 8,81 % (3,76 %) |
| Exp E (Qwen3, soup) | 19,36 % (7,76 %) | 21,55 % (9,19 %) | 42,79 % (25,55 %) | 37,17 % (72,2 %) | 9,39 % (3,95 %) |
| VoxEcho-0.8B (Maya Hero) | 12,41 % (4,17 %) | 11,86 % (4,96 %) | 34,81 % (20,19 %) | 36,21 % (68,1 %) | 5,30 % (2,46 %) |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el servicio documentado es en float16, lo que para 782 M de parámetros supone aproximadamente 1,6 GB solo en pesos, además del estado del decodificador y los buffers de audio.
- GPU recomendadas: el autor entrenó y validó sobre 2xT4 de Kaggle; el despliegue en vLLM se documenta con `--dtype float16`.
- GPU de consumo: no confirmado en la información disponible; por tamaño de pesos, el modelo es compatible con tarjetas de consumo de gama media en float16, aunque la model card no aporta pruebas al respecto.
- Opciones de despliegue: librería `qwen_asr` (`Qwen3ASRModel.from_pretrained` con `dtype=torch.float16` y `device_map="auto"`) y servidor vLLM (`vllm serve shujaAK/voxecho-0.8b --dtype float16 --max-model-len 2048 --port 8000`). No se documentan GGUF, Ollama, llama.cpp ni TGI.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio en el Hub: 1,6 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Lahaja WER / CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxEcho-0.8B | 782 M | No disponible | 12,41 % / 4,17 % (n=400); 13,04 % / 4,35 % (n=6.152) | Apache 2.0 | Hugging Face |
| maya-transcribe (Base) | No disponible | No disponible | 20,37 % / 17,10 % (n=400) | Apache 2.0 (según la model card de VoxEcho) | Hugging Face |
| Qwen3-ASR-0.6B (Base) | 0,6 B (aprox., por nombre) | No disponible | 24,11 % / 12,30 % (n=400) | Apache 2.0 (según la model card de VoxEcho) | Hugging Face |

En el resto de conjuntos la ventaja es igualmente consistente: FLEURS-hi (11,86 % frente a 14,86 % de Maya Base), Gram Vaani (34,81 % frente a 41,43 %) y retención de texto latino en OpenSLR-104 (68,1 % frente a 71,59 % de Maya Base y 48,67 % de Qwen3 Base). Nótese que en la retención latina medida sobre el subconjunto de 400 ejemplos, Maya Base supera ligeramente a VoxEcho-0.8B, mientras que en el test completo OpenSLR-104 la retención reportada es del 65,07 %.

## Limitaciones y advertencias
- La retención de texto latino en OpenSLR-104 (65,07 %) deja margen de mejora; el autor apunta a un objetivo superior al 73 % en una futura versión v2.
- Las referencias de Gram Vaani contienen erratas y repeticiones humanas, por lo que parte del error medido en telefonía real puede no ser imputable al modelo.
- La evaluación se circunscribe a hindi e inglés/hinglish; no hay datos para otros idiomas.
- Riesgo de alucinación y de transcripciones incorrectas especialmente en audio telefónico ruidoso: el WER en Gram Vaani es del 34,40 %, insuficiente para usos que exijan transcripción literal exacta sin revisión humana.
- Advertencia de licencia relevante: aunque los pesos están etiquetados como Apache 2.0 y los backbones Qwen3-ASR-0.6B y maya-transcribe también lo son, el autor señala que la licencia de tres corpus de entrenamiento sigue en revisión: `hindi-asr-all-augmented-v3` (2.000 filas, sin licencia declarada), OpenSLR-104 (6.500 filas, CC BY-SA 4.0 con implicaciones de share-alike sobre pesos entrenados) y `dianavdavidson/gram-vaani-preprocessed` (10.000 filas, licencia del espejo sin confirmar). Solo `ai4bharat/IndicVoices` (3.500 filas) está confirmado como CC BY 4.0. Cualquier uso comercial en producción debería revisarse con criterio legal.
- La receta de entrenamiento se ejecutó sobre GPU gratuitas de Kaggle, sin datos publicados sobre estabilidad numérica en otros entornos.
- No se documentan cuantizaciones ni versiones GGUF, lo que limita el despliegue en CPU o en hardware muy restringido.
- El modelo cuenta con 61 descargas y 0 «likes» en el momento de la consulta, por lo que la validación independiente por la comunidad es todavía escasa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shujaAK/voxecho-0.8b
- Modelo base: https://huggingface.co/maya-research/maya-transcribe
- Backbone Qwen3-ASR-0.6B (citado en la nota de licencia): https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- OpenSLR-104: https://openslr.org/104/
- IndicVoices (AI4Bharat): https://huggingface.co/datasets/ai4bharat/IndicVoices
- Gram Vaani preprocesado: https://huggingface.co/datasets/dianavdavidson/gram-vaani-preprocessed
- Cita sugerida por el autor: Akhter, S. (2026). «VoxEcho-0.8B: Dual-Script Hindi and Hinglish Conversational ASR via Forensic Synthetic Rescue and Script Conditioning».
