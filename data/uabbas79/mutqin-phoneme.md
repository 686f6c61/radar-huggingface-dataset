# uabbas79/mutqin-phoneme

## Resumen

Mutqin v0.2 es un modelo de reconocimiento fonético del Corán desarrollado por el usuario uabbas79, pensado para transcribir los sonidos de una recitación coránica (lectura Hafs 'an 'Asim) en una secuencia de 43 símbolos fonéticos. Se trata de un ajuste fino del encoder facebook/wav2vec2-xls-r-1b con una cabeza CTC, por lo que hereda la arquitectura de 48 capas Transformer y anchura 1280 del modelo base, con un total de 967 millones de parámetros. El modelo resuelve un problema muy concreto: detectar qué palabra de un versículo se ha recitado de forma distinta a cualquiera de sus lecturas legales (tajweed), sin necesidad de conocer de antemano el texto del ayah.

La relevancia de esta versión radica en que, según los datos declarados por el autor, obtiene la mejor puntuación de su familia de modelos en el benchmark Quran Tajweed Benchmark (77,19 frente a 74,80 y 74,29 de las alternativas), a costa de una mayor tasa de error fonético (0,91 % frente a 0,54 % de quran-phoneme-w2v-bert v4.2.2). Es, por tanto, un modelo orientado a la detección de errores de recitación más que a la transcripción fonética de alta precisión. Se publica como "research release" con licencia Apache 2.0.

El modelo solo soporta árabe, está entrenado con datos de recitación de estudio y grabaciones de aplicación, y se distribuye en formato safetensors (fp32, 3,9 GB) junto con código de inferencia propio (`enc_ctc.py`, `inference.py`) y un vocabulario de 43 símbolos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder wav2vec2 XLS-R (48 capas, anchura 1280) + cabeza CTC convolucional |
| Parametros totales | 967.470.251 (encoder + cabeza CTC) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en ventanas; clips de entrenamiento limitados a 25 s) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; el autor menciona fp16/bf16 en inferencia) |
| Idiomas soportados | árabe (recitación coránica, lectura Hafs 'an 'Asim) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 3,9 GB), config.json, vocab.json, enc_ctc.py, inference.py |
| Entrada | audio mono a 16 kHz, forma de onda normalizada por clip (media cero, varianza unitaria) |
| Salida | 43 símbolos fonéticos, una trama cada 40 ms (blank = `[PAD]` = 0) |
| Modelo base | facebook/wav2vec2-xls-r-1b |

## Arquitectura y entrenamiento

El modelo parte de facebook/wav2vec2-xls-r-1b, un encoder Transformer de 48 capas y anchura 1280. Sobre él se añade una cabeza CTC que transforma las tramas del encoder de 20 ms en tramas de 40 ms mediante una convolución con stride, seguida de GELU, LayerNorm, dropout 0,1 y una capa lineal de salida de 43 unidades. El front-end convolucional permanece congelado durante el entrenamiento y el encoder se congela durante los primeros 500 pasos. Se entrena con pérdida CTC en fp32, AdamW con learning rate 5e-5 para el encoder (1000 pasos de warm-up, decaimiento lineal a 0) y 1e-3 para la cabeza (200 pasos de warm-up), con lotes de 360 s de audio (6 × 60 s con acumulación de gradientes y checkpointing) y fp16 con loss scaling.

Los datos de entrenamiento combinan tres fuentes: recitación de estudio de obadx/muaalem-annotated-v3 (MIT) con etiquetas fonéticas, grabaciones de aplicación del split limpio de tarteel-ai/tlog (CC-BY-4.0, 44.555 clips, 84,5 h, repetidos 4 veces) y recitadores adicionales de fawazahmed0/quran-audio (CC0, 169.363 clips, 545 h). Las dos últimas fuentes carecen de etiquetas fonéticas, por lo que cada clip se etiquetó con la lectura legal de su ayah que mejor se ajustaba al audio según quran-phoneme-w2v-bert, descartando los clips con mal ajuste. Se aplicó aumento de datos con perturbación de velocidad (0,9–1,15), ruido de fondo, reverberación o canal telefónico simulado en el 60 % de los clips, y limitación de banda a 5–12 kHz en el 30 %. Respecto a v0.1, el cambio principal es el uso de lotes 3 veces mayores (360 s por paso en lugar de 120 s), con reselección del checkpoint (paso 10.000) y del umbral (0,06) sobre datos de desarrollo.

## Capacidades

- Transcripción fonética de recitación coránica en árabe: genera una cadena de 43 símbolos que incluye vocales cortas, longitud vocálica y sukun, sin necesidad de conocer el texto del ayah.
- Detección de errores de recitación: dado el texto del ayah, señala la palabra recitada de forma distinta a todas sus lecturas legales, mediante un pipeline de candidatos, re-scoring y umbral.
- Salida en dos formatos: la cadena de símbolos propia del modelo (`phonemes`) y la misma en los tokens fonéticos del Quran Tajweed Benchmark (`tj3`), con eliminación de reinicios del recitador.
- Reconocimiento de voz restringido al dominio coránico (lectura Hafs 'an 'Asim), no es un ASR general.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR.
- Capacidad multilingüe: únicamente árabe.

## Casos de uso

- Detección automática de errores de tajweed en aplicaciones de aprendizaje del Corán: el modelo compara la recitación del usuario con las lecturas legales del ayah y marca la palabra con mayor probabilidad de error, gracias al pipeline de candidatos y al umbral de 0,06.
- Corrección de recitación en tiempo casi real: con tramas de salida cada 40 ms y un encoder de 967 M de parámetros, puede integrarse en un servicio que devuelva veredictos por palabra tras cada frase recitada.
- Evaluación objetiva de recitadores en plataformas educativas: la puntuación de veredictos por palabra (top-1 por recitación) permite generar métricas agregadas de precisión sin intervención humana.
- Investigación en fonética árabe y coránica: la transcripción en 43 símbolos con vocales cortas y madd facilita estudios cuantitativos sobre pronunciación y variación entre recitadores.
- Anotación semiautomática de corpus de audio coránico: el modelo puede etiquetar clips con su lectura legal más probable, como se hizo para construir parte de sus propios datos de entrenamiento.
- Verificación de calidad en pipelines de publicación de audio coránico: detectar recitaciones que se desvían de las lecturas canónicas antes de su difusión.
- Filtrado y curación de datasets: usar la tasa de error fonético y los veredictos para descartar grabaciones mal alineadas o de recitadores no deseados.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Metrica | Mutqin v0.2 | quran-phoneme-w2v-bert v4.2.2 | Mutqin v0.1 |
|---|---|---|---|---|
| Quran Tajweed Benchmark, correct_t1p_test | Puntuación de tablero | 77,19 | 74,80 | 74,29 |
| Quran Tajweed Benchmark | Detección de palabra errónea (%) | 62,6 | 54,0 | no disponible |
| Quran Tajweed Benchmark | Falsas alarmas sobre recitaciones correctas (%) | 8,2 | 4,4 | no disponible |
| Quran Tajweed Benchmark | Tasa de error fonético (%) | 0,91 | 0,54 | no disponible |

El autor indica que el umbral 0,06 se eligió solo sobre datos de desarrollo y que puede subirse (0,078, 0,104, 0,3) para reducir falsas alarmas a costa de perder errores. Para transcripción pura o cuando las falsas alarmas importan más, recomienda v4.2.2.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 4 GB solo para pesos, más activaciones y buffers de audio; en fp16/bf16 se reduce aproximadamente a la mitad de los pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; A100, H100 o RTX 4090 para mayor throughput y para evitar recomputaciones en fp32 cuando fp16 no es finito.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060/4060 en adelante), aunque el autor advierte que en GPUs sin bf16 un lote con salida fp16 no finita se recomputa en fp32 como salvaguarda.
- Opciones de despliegue: transformers (>= 4.46) con el código `enc_ctc.py` e `inference.py` del repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de audio con cabeza CTC no son directamente aplicables.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuación de tablero | PER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mutqin v0.2 (este) | 967 M | no disponible | 77,19 | 0,91 % | Apache 2.0 | Hugging Face |
| quran-phoneme-w2v-bert v4.2.2 | no disponible | no disponible | 74,80 | 0,54 % | no disponible | Hugging Face |
| Mutqin v0.1 | 967 M (misma base) | no disponible | 74,29 | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación ("research release"): el autor no garantiza su robustez en producción y los resultados no están verificados de forma independiente.
- Sesgos de dominio: entrenado exclusivamente con recitación Hafs 'an 'Asim; no cubre otras lecturas (qira'at) ni árabe general.
- Riesgo de falsas alarmas: al umbral 0,06 marca el 8,2 % de recitaciones correctas como erróneas, frente al 4,4 % de v4.2.2; para aplicaciones sensibles a falsos positivos conviene subir el umbral.
- Menor precisión de transcripción que v4.2.2 (PER 0,91 % frente a 0,54 %): no es la mejor opción si el objetivo es transcribir fonéticamente con máxima fidelidad.
- Dependencia de etiquetas proxy: parte de los datos de entrenamiento se etiquetaron con las predicciones de otro modelo (quran-phoneme-w2v-bert), lo que puede propagar sus errores.
- Limitación de longitud: los clips de entrenamiento se recortaron a 25 s; no se documenta el comportamiento con recitaciones más largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datasets tienen sus propias licencias (MIT, CC-BY-4.0, CC0) que conviene revisar.
- No se documentan sesgos demográficos ni de otro tipo más allá del dominio restringido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uabbas79/mutqin-phoneme
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-1b
- Modelo comparable: https://huggingface.co/uabbas79/quran-phoneme-w2v-bert
- Vocabulario de referencia: https://huggingface.co/obadx/muaalem-model-v3_2
- Dataset de recitación de estudio: https://huggingface.co/datasets/obadx/muaalem-annotated-v3
- Dataset de grabaciones de aplicación: https://huggingface.co/datasets/tarteel-ai/tlog
- Dataset de recitadores adicionales: https://huggingface.co/datasets/fawazahmed0/quran-audio
- Benchmark: https://huggingface.co/datasets/Quran-Lab/quran-tajweed-benchmark
