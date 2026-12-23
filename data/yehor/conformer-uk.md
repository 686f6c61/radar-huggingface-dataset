# Yehor/conformer-uk

## Resumen

Conformer-uk es un modelo de reconocimiento automático del habla (ASR) basado en arquitectura Conformer con salida CTC, desarrollado por Yehor y entrenado desde cero sobre 1313 horas de audio de YouTube. Con 103,1 millones de parámetros, está diseñado específicamente para transcribir ucraniano, ruso e inglés, incluyendo cambios de idioma dentro de una misma grabación (code-switching). El modelo genera texto con mayúsculas y puntuación, e inserta etiquetas de idioma (`<uk>`, `<ru>`, `<en>`) al inicio de cada tramo lingüístico.

Su relevancia radica en que sirve como línea base del proyecto Attentive ConMamba (Yehor/conmamba-uk), una comparativa arquitectónica entre Conformer y modelos híbridos basados en Mamba para ASR multilingüe. El modelo se distribuye en formato ONNX (fp32 e int8) y PyTorch (safetensors), con scripts de transcripción y soporte para KenLM. Con un WER del 10,45 % en ucraniano (FLEURS test con LM), ofrece un rendimiento sólido para un modelo de su tamaño, aunque su atención global limita la longitud de las grabaciones procesables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer CTC (6 bloques, d_model 768, self-attention relativa de 12 cabezas, FFN x4, kernel de convolución 31) |
| Parametros totales | 103.133.452 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con clips de hasta 30 s; memoria cuadrática con la longitud de entrada) |
| Tipos de cuantizacion | fp32 y int8 (pesos lineales int8) |
| Idiomas soportados | ucraniano (uk), ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |
| Tamano del repo | 1.0 GB |
| Tokenizer | SentencePiece de 1801 piezas (w2v-bert-v6) + 3 etiquetas de idioma (1804 ids) |
| Frames de salida | 40 ms por frame |

## Arquitectura y entrenamiento

El modelo utiliza un encoder Conformer con subsampling Conv2d 4x sobre 80 características log-mel, seguido de 6 bloques Conformer con atención global de posición relativa de 12 cabezas, FFN de expansión x4 y convolución de kernel 31 con LayerNorm. La salida es una cabeza CTC sobre el tokenizer SentencePiece de w2v-bert-v6 (1801 piezas, con mayúsculas y puntuación) más tres etiquetas de idioma. Las características log-mel se calculan dentro del grafo ONNX.

El entrenamiento se realizó desde cero sobre 1313 horas de audio de YouTube, combinando los datasets yodas-tinyasr-50h, yodas-tinyasr-650h y yodas-tinyasr-820h, con evaluación en google/fleurs. El modelo se entrenó con clips de hasta 30 segundos. No se especifica en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación. El código de entrenamiento y la receta están publicados en los repositorios PositiveLoss/conmamba-ukrainian y PositiveLoss/attentive-mamba.

## Capacidades

- Reconocimiento automático del habla en ucraniano, ruso e inglés.
- Detección de cambios de idioma (code-switching) mediante etiquetas `<uk>`, `<ru>`, `<en>` al inicio de cada tramo lingüístico.
- Transcripción con mayúsculas y puntuación (tokenizer cased y punctuated).
- Clasificación del idioma de cada enunciado (99,95 % de acierto en FLEURS test).
- Decodificación con modelo de lenguaje KenLM (beam search, beam 64, alpha 0.3, beta 0) para reducir el WER.
- Inferencia en ONNX Runtime (fp32 e int8) y en PyTorch.
- No dispone de tool calling, capacidades de agente, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción de vídeos de YouTube en ucraniano y ruso: el modelo está entrenado sobre datos de YouTube y maneja cambios de idioma, por lo que es adecuado para subtitular contenido donde los hablantes alternan ucraniano, ruso e inglés.
- Subtitulado automático de contenido multilingüe: las etiquetas de idioma permiten segmentar y etiquetar cada tramo, facilitando la generación de subtítulos con detección de idioma por fragmento.
- Atención al cliente en centros de contacto ucranianos: con clips de hasta 30 s y decodificación con KenLM, puede transcribir llamadas grabadas por tramos para análisis de calidad o búsqueda de texto.
- Investigación en ASR multilingüe: sirve como línea base Conformer para comparar con arquitecturas híbridas Mamba (conmamba-uk, conmamba-mamba2-uk) bajo el mismo dataset y tokenizer.
- Evaluación de code-switching: el modelo permite medir el rendimiento en grabaciones donde se alternan idiomas, con métricas publicadas sobre clips empalmados de YODAS.
- Despliegue en entornos con recursos limitados: la versión int8 (131 MB) permite inferencia en CPU con ONNX Runtime para transcripción por lotes de clips cortos.
- Pipeline de transcripción de archivos de audio de hasta 30 s: integrable mediante el script `transcribe.py` con `onnxruntime`, `sentencepiece` y `soundfile`.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER %, reglas de puntuación de w2v-bert-v6: sin mayúsculas, sin puntuación, ё = е, apóstrofos unificados; LM: lm-wiki de w2v-bert-v6, beam 64, alpha 0.3, beta 0):

| | uk | ru | en |
|---|---:|---:|---:|
| FLEURS test, greedy | 16,52 | 22,00 | 34,02 |
| FLEURS test + LM | 10,45 | 12,72 | 22,72 |
| FLEURS dev, greedy | 16,97 | 20,90 | 34,61 |
| FLEURS dev + LM | 10,63 | 11,97 | 23,93 |
| YODAS test (vídeos reservados), greedy | 14,70 | 25,41 | 22,78 |
| Attentive ConMamba 107M, FLEURS test, greedy | 16,43 | 21,87 | 33,95 |
| Attentive ConMamba 107M, FLEURS test + LM | 10,81 | 13,43 | 22,60 |

Otros datos declarados:

- ONNX int8 (FLEURS uk): test 16,41 greedy, 10,63 con LM (alpha 0,3, beta -1); dev 17,16 y 10,68.
- Los resultados con LM se decodifican del modelo ONNX fp32 en CPU (su salida greedy: uk 16,52, ru 21,94, en 33,99).
- Idioma por enunciado: 99,95 % correcto en FLEURS test. En clips de YODAS test empalmados en 2-3 piezas de idioma de hasta 60 s, la secuencia de etiquetas es exactamente correcta en el 96,3 % de las piezas (WER 22,1).
- Comparación bootstrap pareada frente a Attentive ConMamba (epoch 20) en FLEURS test (diferencia, intervalo de confianza al 95 %): greedy uk +0,09 [-0,45, 0,65]; con LM uk -0,36 [-0,75, 0,06], ru -0,71 [-1,17, -0,22], en +0,12 (no significativo).
- ConMamba con Mamba2 plano (Yehor/conmamba-mamba2-uk): greedy 0,8-0,9 puntos mejor en FLEURS ucraniano y ruso (15,71 y 21,08 %), con LM a la par (10,69 y 12,84 %).

## Requisitos de hardware

- VRAM estimada: el modelo fp32 ocupa 415 MB en disco; la versión int8, 131 MB. La memoria de activaciones crece cuadráticamente con la longitud de entrada por la atención global.
- GPU: el autor indica que el modelo Conformer agota una GPU de 24 GB en grabaciones de más de aproximadamente 7 minutos.
- Cabe en GPU de consumo: sí, para clips cortos (hasta 30 s de entrenamiento) y con la versión int8 o fp32 en tarjetas de 8-12 GB.
- Despliegue: ONNX Runtime (fp32 e int8), PyTorch con el código de attentive-mamba; decodificación con KenLM mediante `flashctc==0.7.1` y `camel-kenlm`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Recomendación del autor: con int8, alimentar un enunciado cada vez para obtener salida reproducible (las activaciones se cuantizan por lote).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / longitud | FLEURS uk (greedy) | FLEURS uk + LM | Licencia |
|---|---:|---|---:|---:|---|
| conformer-uk (este modelo) | 103,1M | clips de hasta 30 s; agota 24 GB a partir de ~7 min | 16,52 | 10,45 | Apache 2.0 |
| Yehor/conmamba-uk (Attentive ConMamba) | 107M | decodifica 23 min de una vez | 16,43 | 10,81 | no disponible |
| Yehor/conmamba-mamba2-uk (Mamba2) | no disponible | no disponible | 15,71 | 10,69 | no disponible |

El Conformer iguala a Attentive ConMamba en precisión por enunciado (greedy) y es ligeramente mejor con LM en ucraniano y ruso, sin degradarse en entradas largas; la ventaja de los modelos Mamba es la memoria en grabaciones extensas. ConMamba con Mamba2 plano es 0,8-0,9 puntos mejor en greedy en ucraniano y ruso.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: inherente a los modelos ASR CTC; el uso de LM puede introducir sustituciones no presentes en el audio.
- Limitación de contexto: atención global con memoria cuadrática; el modelo se entrenó con clips de hasta 30 s y agota una GPU de 24 GB en grabaciones de más de ~7 minutos. Es necesario trocear grabaciones largas.
- Limitación de idioma: solo ucraniano, ruso e inglés; el rendimiento en inglés es notablemente peor (WER 34,02 greedy en FLEURS).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo de lenguaje KenLM (lm-wiki de w2v-bert-v6) tiene su propia licencia Apache 2.0 y debe verificarse por separado.
- Caveat de producción: con int8, procesar un enunciado por lote para salida reproducible; la cuantización de activaciones es por lote.
- El modelo no incluye capacidades de agente, tool calling ni visión.

## Enlaces

- Hugging Face: https://huggingface.co/Yehor/conformer-uk
- Modelo comparativo Attentive ConMamba: https://huggingface.co/Yehor/conmamba-uk
- Modelo comparativo Mamba2: https://huggingface.co/Yehor/conmamba-mamba2-uk
- Tokenizer y LM de referencia: https://huggingface.co/speech-uk/w2v-bert-v6
- Código de entrenamiento (receta): https://github.com/PositiveLoss/conmamba-ukrainian
- Código de arquitectura: https://github.com/PositiveLoss/attentive-mamba
- Dataset yodas-tinyasr-50h: https://huggingface.co/datasets/speech-uk/yodas-tinyasr-50h
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
