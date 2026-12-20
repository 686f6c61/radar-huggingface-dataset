# Yehor/conformer-uk

## Resumen

Conformer-uk es un modelo de reconocimiento automático del habla (ASR) basado en arquitectura Conformer con decodificación CTC, desarrollado por el autor Yehor. Está entrenado desde cero sobre 1313 horas de audio extraído de YouTube en ucraniano, ruso e inglés, y destaca por su soporte nativo de code-switching: el modelo inserta etiquetas de idioma (`<uk>`, `<ru>`, `<en>`) al inicio de cada tramo de habla, lo que permite identificar cambios de idioma dentro de una misma grabación. Con 103,1 millones de parámetros y una ventana de entrenamiento de hasta 30 segundos por clip, está pensado para transcripción multilingüe con puntuación y mayúsculas.

El modelo se distribuye en formato ONNX (fp32 e int8) y también como pesos PyTorch en safetensors. Su relevancia radica en que sirve como línea base del modelo Yehor/conmamba-uk (Attentive ConMamba), que comparte datos, tokenizador y receta de entrenamiento pero sustituye la auto-atención por un mezclador Mamba bidireccional. Con licencia Apache 2.0 y un tamaño de repositorio de 1,0 GB, es un candidato práctico para despliegues en CPU con cuantización int8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer (CTC), 6 bloques, d_model 768, auto-atención relativa de 12 cabezas, FFN x4, conv kernel 31 con LayerNorm, subsampling Conv2d 4x sobre 80 características log-mel |
| Parámetros totales | 103.133.452 (103,1 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; entrenado con clips de hasta 30 s, frames de 40 ms |
| Tipos de cuantización | fp32 (ONNX) e int8 (pesos lineales cuantizados, ONNX) |
| Idiomas soportados | ucraniano (uk), ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32 e int8), safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer clásica para ASR: un subsampling Conv2d con factor 4 sobre 80 características log-mel calculadas dentro del grafo ONNX, seguido de 6 bloques Conformer con d_model de 768, auto-atención global de 12 cabezas con posiciones relativas, FFN con expansión x4 y convolución de kernel 31 con LayerNorm. La salida es una capa CTC sobre un vocabulario de 1804 tokens: el tokenizador SentencePiece de 1801 piezas de w2v-bert-v6 (con mayúsculas y puntuación) más tres etiquetas de idioma (`<uk>`, `<ru>`, `<en>`) y el token blank.

El entrenamiento se realizó en dos etapas sobre 869.105 clips y 1313 horas de audio de los datasets yodas-tinyasr-50h, -650h y -820h (547 h de ucraniano, 507 h de ruso, 259 h de inglés), con particiones de desarrollo y test del 2 % cada una separadas por hash del identificador de vídeo. La etapa 1 consistió en 2000 pasos sobre ucraniano con un BPE desechable de 256 piezas; la etapa 2 entrenó la mezcla completa desde ese encoder con una nueva capa de salida, incluyendo un 10 % de clips con piezas sintéticas de code-switching de 2-3 fragmentos. Se usó AdamW con lr máximo 4e-4, schedule coseno, bf16, 1200 s de audio por paso y 20 épocas (83.460 pasos, aproximadamente 16 horas en dos RTX 3090).

## Capacidades

- Reconocimiento automático del habla en ucraniano, ruso e inglés con un único modelo.
- Detección e inserción de etiquetas de idioma (`<uk>`, `<ru>`, `<en>`) al inicio de cada tramo, lo que permite marcar code-switching dentro de una grabación.
- Transcripción con mayúsculas y puntuación (tokenizador cased y punctuated).
- Decodificación CTC greedy o con búsqueda por haz usando un modelo de lenguaje KenLM (lm-wiki de w2v-bert-v6, beam 64, alpha 0.3, beta 0).
- Procesamiento de audio de 16 kHz con características log-mel calculadas internamente en el grafo ONNX.
- Ejecución en CPU mediante ONNX Runtime, con variante int8 para menor huella de memoria.
- No dispone de tool calling, capacidades de agente, visión ni audio generativo; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de vídeos de YouTube multilingües: el modelo está entrenado sobre ese dominio y sus etiquetas de idioma permiten segmentar automáticamente tramos en ucraniano, ruso e inglés dentro de un mismo vídeo, algo habitual en canales de Europa del Este.
- Subtitulado y accesibilidad: con clips de hasta 30 s y salida con puntuación y mayúsculas, se puede integrar en un pipeline que trocea audio largo y genera subtítulos listos para revisión humana.
- Análisis de contenido con code-switching: en entornos donde los hablantes alternan ucraniano y ruso en la misma frase, la secuencia de etiquetas (96,3 % exacta en clips empalmados de hasta 60 s) permite separar segmentos por idioma para estudios sociolingüísticos o moderación de contenido.
- Transcripción en CPU para despliegues sin GPU: la variante int8 de 131 MB con ONNX Runtime permite ejecutar ASR en servidores sin acelerador, con decodificación greedy o con KenLM para reducir el WER de 16,52 a 10,45 en FLEURS ucraniano.
- Procesamiento por lotes de archivos de audio de archivo o medios: al soportar entrada con `wav` y `wav_lengths` en batch, encaja en pipelines offline de transcripción masiva, siempre que se troceen grabaciones largas en piezas de 30 s o menos.
- Evaluación comparativa de arquitecturas ASR: al compartir datos, tokenizador y receta con Attentive ConMamba (Yehor/conmamba-uk), sirve como referencia controlada para medir el impacto de sustituir auto-atención por Mamba en tareas de reconocimiento del habla.
- Generación de corpus etiquetados por idioma: la precisión del 99,95 % en detección de idioma de enunciado en FLEURS test lo hace útil para preetiquetar datos de entrenamiento en proyectos de ASR multilingüe.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER %, reglas de puntuación de w2v-bert-v6: sin mayúsculas, sin puntuación, ё = е, apóstrofos unificados; LM con beam 64, alpha 0.3, beta 0):

| Conjunto | uk | ru | en |
|---|---:|---:|---:|
| FLEURS test, greedy | 16,52 | 22,00 | 34,02 |
| FLEURS test + LM | 10,45 | 12,72 | 22,72 |
| FLEURS dev, greedy | 16,97 | 20,90 | 34,61 |
| FLEURS dev + LM | 10,63 | 11,97 | 23,93 |
| YODAS test (vídeos reservados), greedy | 14,70 | 25,41 | 22,78 |
| Attentive ConMamba 107M, FLEURS test, greedy | 17,15 | 22,53 | 34,77 |
| Attentive ConMamba 107M, FLEURS test + LM | 11,36 | 14,14 | 24,36 |

Otros datos declarados:

- ONNX int8 (FLEURS uk): test 16,41 greedy y 10,63 con LM (alpha 0.3, beta -1); dev 17,16 y 10,68.
- Los números con LM se decodifican desde el modelo ONNX fp32 en CPU (su salida greedy: uk 16,52, ru 21,94, en 33,99).
- Bootstrap emparejado frente a Attentive ConMamba en FLEURS test (diferencia, intervalo 95 %): greedy uk -0,63 [-1,17, -0,10]; con LM uk -0,91 [-1,30, -0,51], ru -1,42 [-1,87, -0,93], en -1,64 [-2,23, -1,05].
- Idioma de cada enunciado: 99,95 % correcto en FLEURS test. En clips YODAS test empalmados en 2-3 piezas de idioma de hasta 60 s, la secuencia de etiquetas es exacta en el 96,3 % de las piezas (WER 22,1).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo fp32 ONNX ocupa 415 MB y el int8 131 MB, por lo que la memoria necesaria es muy reducida; el factor limitante es la memoria de activaciones, que crece con el cuadrado de la longitud de entrada por la auto-atención global.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre es suficiente para clips cortos; el modelo se entrenó en dos RTX 3090, pero la inferencia es viable en GPUs consumer modestas (GTX 1660, RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer con soporte de ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (vía `transcribe.py` del repositorio), con soporte de KenLM mediante `flashctc==0.7.1` y `camel-kenlm`; los pesos PyTorch en safetensors se cargan con el código de `PositiveLoss/attentive-mamba`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR CTC).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Se indica que con int8 conviene alimentar un enunciado por vez para salida reproducible, ya que las activaciones se cuantizan por batch.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | WER FLEURS uk (greedy / +LM) | Disponibilidad |
|---|---|---|---:|---|---|
| Conformer-uk (este modelo) | 103,1 M | uk, ru, en | Apache 2.0 | 16,52 / 10,45 | ONNX fp32 e int8, safetensors |
| Yehor/conmamba-uk (Attentive ConMamba) | 107 M | uk, ru, en | No disponible en la información | 17,15 / 11,36 | Hugging Face (mismo autor) |
| w2v-bert-v6 | No disponible | uk (y otros, no detallado) | Apache 2.0 (según referencia al LM) | No disponible | Hugging Face (speech-uk) |

La comparación directa disponible es con Attentive ConMamba 107M, que comparte datos, tokenizador y receta: Conformer-uk es 0,5-1,3 puntos de WER más preciso en enunciados, mientras que ConMamba tiene ventaja en entradas largas por la memoria cuadrática de la auto-atención. w2v-bert-v6 se cita como origen del tokenizador y del modelo de lenguaje, pero no se proporcionan sus resultados de WER en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; el entrenamiento sobre YouTube puede heredar la distribución de hablantes y temas de esa plataforma.
- Riesgo de alucinación: al ser un modelo CTC, no genera texto libre, pero puede producir transcripciones erróneas en audio ruidoso o fuera de dominio; el WER en inglés (34,02 greedy) es notablemente alto.
- Limitaciones de contexto: la auto-atención es global y la memoria crece con el cuadrado de la longitud de entrada; el modelo se entrenó con clips de hasta 30 s, por lo que las grabaciones largas deben trocearse.
- Reproducibilidad con int8: las activaciones se cuantizan por batch, así que conviene alimentar un enunciado por vez para obtener salida reproducible.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el modelo de lenguaje KenLM proviene de w2v-bert-v6 (Apache 2.0).
- Caveat para producción: el modelo solo cubre ucraniano, ruso e inglés; no hay soporte de otros idiomas. Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yehor/conformer-uk
- Modelo comparado (Attentive ConMamba): https://huggingface.co/Yehor/conmamba-uk
- Código de entrenamiento (receta ConMamba): https://github.com/PositiveLoss/conmamba-ukrainian
- Código de entrenamiento (Attentive Mamba): https://github.com/PositiveLoss/attentive-mamba
- Tokenizador y modelo de lenguaje de referencia: https://huggingface.co/speech-uk/w2v-bert-v6
- Dataset yodas-tinyasr-50h: https://huggingface.co/datasets/speech-uk/yodas-tinyasr-50h
- Dataset yodas-tinyasr-650h: https://huggingface.co/datasets/speech-uk/yodas-tinyasr-650h
- Dataset yodas-tinyasr-820h: https://huggingface.co/datasets/speech-uk/yodas-tinyasr-820h
- Dataset FLEURS (evaluación): https://huggingface.co/datasets/google/fleurs
