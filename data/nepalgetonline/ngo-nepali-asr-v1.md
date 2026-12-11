# nepalgetonline/ngo-nepali-asr-v1

## Resumen

ngo-nepali-asr-v1 es un modelo de reconocimiento automático del habla (ASR) para nepalí, desarrollado por Nepal Get Online. Se trata de un fine-tune mediante LoRA de openai/whisper-large-v3-turbo, orientado a transcribir audio en nepalí con salida en escritura devanagari. El modelo parte de una base sólida y multilingüe y la adapta a un dominio lingüístico concreto con recursos abiertos muy limitados.

La relevancia de esta ficha es doble. Por un lado, documenta un caso realista de adaptación de bajo coste: solo 1,8 horas de audio CC0 procedente de Mozilla Common Voice 22.0 (subconjunto ne-NP) y un entrenamiento LoRA de 324 pasos en una única máquina Apple M5 Max. Por otro, el propio autor es transparente sobre sus límites: reduce el error de palabra (WER) del 90,38 % al 69,90 % respecto a su base, pero queda muy por detrás de alternativas públicas como IndicConformer (24,84 %) o el Whisper de Himalaya AI (26,49 %).

El modelo se publica como una primera versión (v1) con el objetivo de validar de extremo a extremo el pipeline de datos, las comprobaciones de licencia y la exportación a tres formatos (Safetensors, GGUF y MLX). No está pensado para producción hoy, sino como paso intermedio reproducible hacia una v2. La licencia es MIT y el modelo es compatible con endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (fine-tune LoRA de openai/whisper-large-v3-turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; no se especifica en la información) |
| Tipos de cuantizacion | Safetensors fp16; LoRA adapter; GGUF Q8_0, Q4_K_M, f16; MLX fp16, 8-bit, 4-bit |
| Idiomas soportados | nepalí (ne, salida en devanagari) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo se construye sobre openai/whisper-large-v3-turbo, un transformer encoder-decoder para ASR. La adaptación se realiza mediante LoRA con r=32, α=64 y precisión bf16, entrenado en una única Apple M5 Max (MPS), con batch efectivo de 16, learning rate 2e-4 con schedule coseno y 4 épocas (324 pasos). La pérdida de validación bajó de 1,3926 a 0,3711. El autor señala un bug de patrón en esta v1: el LoRA solo afectó a las capas de atención, dejando fuera las capas MLP (fc1/fc2); el bug está corregido para la v2.

Los datos de entrenamiento proceden de Mozilla Common Voice 22.0 ne-NP vía fsicoli/common_voice_22_0 (CC0-1.0): 1.316 clips, unas 1,8 horas (1.285 de entrenamiento y 31 de validación con hablantes disjuntos). Se aplicó aumento de datos con ruido 1/f a 12–22 dB de SNR en la mitad de los clips. Un guardián automático de licencias excluyó OpenSLR-43 y OpenSLR-54 (ShareAlike), conjuntos CC-BY-NC y los splits train/dev de FLEURS.

## Capacidades

- Transcripción de voz a texto en nepalí con salida en escritura devanagari.
- Reconocimiento de voz en inglés, heredado de la base Whisper large-v3-turbo.
- Robustez moderada frente a ruido de fondo: con ruido rosa de 10–14 dB el WER pasa de 69,90 % a 70,43 % (+0,53 puntos), gracias al aumento de datos con ruido.
- Inferencia en tres ecosistemas: Transformers (Safetensors), whisper.cpp (GGUF) y Apple Silicon (MLX).
- Exportación como adaptador LoRA independiente, además de pesos completos.
- No se documentan capacidades de traducción, diarización, timestamps por palabra ni tool calling.

## Casos de uso

- Evaluación comparativa de ASR nepalí: sirve como línea base reproducible en benchmarks internos para medir el efecto de más datos o de cambios en el pipeline, dado que el autor publica el protocolo de evaluación (FLEURS ne_np test, seed=42).
- Prototipado de subtitulado en nepalí: con un WER del 69,90 % no es apto para subtítulos finales, pero puede usarse para generar borradores que un humano revise, especialmente en dominios acotados.
- Investigación sobre fine-tuning de bajo recurso: documenta cuánto mejora un LoRA sobre Whisper con solo 1,8 horas de audio (de 90,38 % a 69,90 % de WER), útil para calibrar expectativas en idiomas con pocos datos.
- Despliegue en Apple Silicon: la variante MLX (fp16, 8-bit y 4-bit) permite ejecutar el modelo en portátiles y equipos de sobremesa con chip de Apple sin GPU dedicada.
- Integración en whisper.cpp: los GGUF Q8_0 y Q4_K_M permiten incorporar ASR nepalí en aplicaciones de escritorio o embebidas con requisitos de memoria reducidos.
- Validación de pipelines de licencias y exportación: el modelo demuestra de extremo a extremo un flujo con guardián de licencias, aumento de datos y exportación a tres formatos, reutilizable para otros idiomas.

## Benchmarks y rendimiento

Evaluación sobre 200 clips (38,9 minutos de habla leída) del split test de google/fleurs ne_np, con normalización de texto común (Unicode NFC, eliminación de ZWJ/ZWNJ, danda y puntuación, dígitos devanagari y latinos equivalentes). WER y CER en %, menor es mejor; velocidad en × tiempo real sobre Apple M5 Max.

| Rank · modelo | WER | CER | Velocidad |
|---|---:|---:|---:|
| 1 · IndicConformer fp32 | 24,84 | 8,52 | 26,3× |
| 2 · Himalaya AI Whisper | 26,49 | 10,96 | 32,4× |
| 3 · IndicConformer int8 | 29,16 | 10,64 | 24,9× |
| 4 · shruti-nepali | 43,02 | 18,91 | 157,3× |
| 5 · ngo-nepali-asr-v1 (este modelo) | 69,90 | 24,67 | 34,7× |
| 6 · Whisper large-v3-turbo base | 90,38 | 30,33 | 33,5× |

Mejora sobre la base: −20,53 puntos de WER, con intervalo de confianza del 95 % por bootstrap emparejado de [−22,67, −18,23]. La diferencia entre IndicConformer y Himalaya AI (−1,64 puntos de WER, IC 95 % [−3,33, +0,01]) no es estadísticamente concluyente en WER, aunque IndicConformer lidera en CER por 2,44 puntos.

Con ruido de fondo (50 clips, ruido rosa de 10–14 dB), WER/CER en %:

| Modelo | Limpio | Con ruido |
|---|---:|---:|
| IndicConformer fp32 | 24,84 / 8,52 | 26,51 / 8,67 |
| Himalaya AI Whisper | 26,49 / 10,96 | 25,85 / 9,32 |
| shruti-nepali | 43,02 / 18,91 | 47,43 / 21,88 |
| ngo-nepali-asr-v1 | 69,90 / 24,67 | 70,43 / 23,72 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información. Con 808,9 M de parámetros, en fp16 el modelo ocupa aproximadamente 1,6 GB de pesos; en GGUF Q4_K_M y MLX 4-bit, del orden de 0,4–0,5 GB, aunque estas cifras son estimaciones a partir del número de parámetros y no datos publicados por el autor.
- GPU recomendadas: no se especifican en la información. El entrenamiento se realizó en una Apple M5 Max (MPS); la evaluación de velocidad también en M5 Max.
- Cabe en GPU de consumo: por tamaño, sí; no se documenta una tabla de compatibilidad con RTX 4090, A100 o H100.
- Opciones de despliegue: Transformers (Safetensors), whisper.cpp (GGUF Q8_0, Q4_K_M, f16) y MLX en Apple Silicon (fp16, 8-bit, 4-bit).
- Latencia y throughput: 34,7× tiempo real sobre Apple M5 Max en la evaluación del autor; no hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | WER (FLEURS ne) | CER | Formatos | Notas |
|---|---|---:|---:|---:|---|---|
| ngo-nepali-asr-v1 | 808,9 M | MIT | 69,90 | 24,67 | Safetensors, GGUF, MLX | Este modelo; LoRA sobre Whisper large-v3-turbo |
| IndicConformer fp32 | no disponible | MIT | 24,84 | 8,52 | ONNX (export OpenVoiceOS) | Mejor WER del benchmark; recomendado por el autor para producción |
| Himalaya AI Whisper | no disponible | Apache-2.0 | 26,49 | 10,96 | no disponible | Fine-tune de Whisper large-v3-turbo |
| shruti-nepali | no disponible (repo de 29,7 MB) | Apache-2.0 | 43,02 | 18,91 | no disponible | El más rápido (157,3×) |
| Whisper large-v3-turbo base | 808,9 M (aprox.) | MIT | 90,38 | 30,33 | Safetensors, GGUF, MLX | Base sin fine-tune |

## Limitaciones y advertencias

- Precisión insuficiente para producción: con un WER del 69,90 % en FLEURS, el propio autor recomienda IndicConformer (OpenVoiceOS/ai4bharat-indicconformer-ne-onnx) para uso real en nepalí.
- Sesgo de dominio: entrenado con solo 1,8 horas de Common Voice (habla leída y donada), por lo que probablemente generaliza mal a acentos, registros coloquiales, ruido real o audio telefónico.
- Bug de entrenamiento conocido: en esta v1 el LoRA no cubrió las capas MLP (fc1/fc2); corregido en v2, lo que limita la comparabilidad entre versiones.
- Riesgo de alucinación y errores de normalización: como todo modelo Whisper, puede generar texto plausible no presente en el audio, especialmente con silencios o ruido.
- Idiomas: solo nepalí e inglés; no se documenta soporte para otros idiomas del sur de Asia.
- Contexto de audio: no se especifica la ventana máxima en la información; hereda las restricciones de Whisper large-v3-turbo.
- Licencia MIT: permite uso comercial, pero el autor desaconseja su uso en producción por precisión, no por restricciones legales.
- Datos de evaluación limitados: 200 clips de un único corpus (FLEURS), lo que reduce la representatividad frente a habla espontánea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nepalgetonline/ngo-nepali-asr-v1
- Perfil del autor: https://huggingface.co/nepalgetonline
- Benchmark y leaderboard en vivo: https://nepalgetonline.com/nepali-ai/
- Sitio de Nepal Get Online: https://nepalgetonline.com
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Alternativa recomendada para producción: https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-ne-onnx
- IndicConformer original de AI4Bharat: https://huggingface.co/ai4bharat/indicconformer_stt_ne_hybrid_ctc_rnnt_large
- Himalaya AI Whisper: https://huggingface.co/himalaya-ai/whisper-large-v3-turbo
- shruti-nepali: https://huggingface.co/udgamlabs/shruti-nepali
- Dataset Common Voice 22.0 (espejo): https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
