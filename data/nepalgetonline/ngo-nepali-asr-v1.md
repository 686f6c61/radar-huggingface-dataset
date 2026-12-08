# nepalgetonline/ngo-nepali-asr-v1

## Resumen

ngo-nepali-asr-v1 es un modelo de reconocimiento automático del habla (ASR) para nepalí, desarrollado por Nepal Get Online. Se trata de un ajuste fino mediante LoRA sobre openai/whisper-large-v3-turbo, el modelo de transcripción de OpenAI publicado bajo licencia MIT. El modelo resuelve el problema de la transcripción de voz en nepalí (escritura devanagari), un idioma con escasa representación en los sistemas ASR comerciales y de código abierto.

La relevancia de este lanzamiento es doble: por un lado, reduce el error de palabra (WER) del modelo base sin ajustar del 90,38 % al 69,90 % en el conjunto de test de FLEURS nepalí; por otro, demuestra una cadena de entrenamiento y exportación completa (Transformers, whisper.cpp, MLX) reutilizable en futuras versiones. El propio autor advierte que no es el modelo más preciso disponible hoy y recomienda alternativas como IndicConformer de AI4Bharat para producción.

El modelo se distribuye con licencia MIT, soporta nepalí e inglés, y está disponible en formatos safetensors, GGUF y MLX, lo que facilita su despliegue tanto en servidores como en hardware de consumo y Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) con adaptadores LoRA fusionados |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | fp16, GGUF Q8_0, GGUF Q4_K_M, GGUF f16, MLX fp16, MLX 8-bit, MLX 4-bit |
| Idiomas soportados | nepalí (ne), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16 fusionado), LoRA adapter safetensors (r=32, α=64), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo, un transformer encoder-decoder diseñado para ASR multilingüe. Sobre él se aplicó un ajuste fino con LoRA de rango 32 y α=64 en precisión bf16, ejecutado en una Apple M5 Max mediante MPS, con batch efectivo de 16, tasa de aprendizaje 2e-4 con decaimiento coseno y 4 épocas (324 pasos). La pérdida de validación descendió de 1,3926 a 0,3711.

Los datos de entrenamiento provienen de Mozilla Common Voice 22.0 ne-NP (a través de fsicoli/common_voice_22_0, CC0-1.0): 1.316 clips, aproximadamente 1,8 horas, con 1.285 para entrenamiento y 31 para validación con separación por hablante. La mitad de los clips se aumentaron con ruido 1/f a 12–22 dB de SNR. Un guardián automático de licencias excluyó OpenSLR-43, OpenSLR-54, conjuntos CC-BY-NC y los splits train/dev de FLEURS. Nota de transparencia del autor: en esta v1 el LoRA solo afectó a las capas de atención por un error de patrón; las capas MLP (fc1/fc2) quedaron fuera, bug corregido para v2.

## Capacidades

- Transcripción de voz a texto en nepalí con salida en escritura devanagari.
- Transcripción y traducción de voz en inglés (heredadas del modelo base Whisper).
- Robustez ante ruido de fondo: entrenado con aumento de ruido, apenas empeora 0,53 puntos de WER bajo ruido rosa de 10–14 dB.
- Mitigación del bucle de repetición infinita que el Whisper base presentaba en una muestra de voz sintética.
- Ejecución en CPU, GPU CUDA, Apple Silicon (MPS y MLX) y whisper.cpp.
- No dispone de tool calling, function calling, capacidades de agente ni visión.
- Capacidades multilingües limitadas a nepalí e inglés.

## Casos de uso

- Transcripción de entrevistas y grabaciones de campo en nepalí: el modelo convierte audio de 30 s por ventana en texto devanagari, útil para investigación cualitativa o periodismo, aunque la tasa de error actual exige revisión humana.
- Subtitulado automático de vídeo en nepalí: integrable en pipelines con whisper.cpp en formato GGUF Q4_K_M (452 MB) para generar subtítulos preliminares que después se corrigen manualmente.
- Prototipado en Apple Silicon: los formatos MLX 4-bit (442 MB) y 8-bit (824 MB) permiten ejecutar la transcripción en un Mac con mlx-whisper a 33–38 veces tiempo real, adecuado para demos y pruebas de concepto.
- Preprocesamiento de corpus de voz: transcripción masiva de audio nepalí para construir datasets de texto, con la advertencia de que el WER del 69,90 % limita su uso como etiquetado automático de alta calidad.
- Evaluación comparativa de ASR nepalí: sirve como línea base reproducible (MIT, formatos múltiples) frente a IndicConformer o Himalaya AI en pruebas internas.
- Despliegue en dispositivos con recursos limitados: la versión GGUF Q4_K_M de 452 MB cabe en entornos con poca memoria y funciona con whisper.cpp 1.8.4 a unas 10,7 veces tiempo real.
- Base para ajustes posteriores: la cadena de entrenamiento y exportación probada permite reutilizarla en la v2 con las capas MLP incluidas.

## Benchmarks y rendimiento

Resultados en FLEURS nepalí test, 200 clips (38,9 minutos), semilla 42, misma normalización de texto para todos los modelos. Velocidad medida en Apple M5 Max.

| Modelo | Licencia | WER (%) | CER (%) | Velocidad (× tiempo real) |
|---|---|---:|---:|---:|
| OpenVoiceOS/ai4bharat-indicconformer-ne-onnx (fp32) | MIT | 24,84 | 8,52 | 26,3× |
| himalaya-ai/whisper-large-v3-turbo | Apache-2.0 | 26,49 | 10,96 | 32,4× |
| OpenVoiceOS/ai4bharat-indicconformer-ne-onnx (int8, 137,7 MB) | MIT | 29,16 | 10,64 | 24,9× |
| udgamlabs/shruti-nepali (29,7 MB) | Apache-2.0 | 43,02 | 18,91 | 157,3× |
| ngo-nepali-asr-v1 (este modelo) | MIT | 69,90 | 24,67 | 34,7× |
| openai/whisper-large-v3-turbo (base sin ajustar) | MIT | 90,38 | 30,33 | 33,5× |

Con ruido de fondo (50 clips, ruido rosa de 10–14 dB):

| Modelo | WER / CER limpio (%) | WER / CER con ruido (%) |
|---|---:|---:|
| IndicConformer (fp32) | 24,84 / 8,52 | 26,51 / 8,67 |
| Himalaya AI Whisper | 26,49 / 10,96 | 25,85 / 9,32 |
| udgamlabs/shruti-nepali | 43,02 / 18,91 | 47,43 / 21,88 |
| ngo-nepali-asr-v1 | 69,90 / 24,67 | 70,43 / 23,72 |

La mejora sobre el base es de −20,53 puntos de WER con intervalo de confianza bootstrap del 95 % de [−22,67, −18,23]. IndicConformer supera a Himalaya AI en 1,64 puntos de WER (IC 95 % [−3,33, +0,01], no concluyente) y en 2,44 puntos de CER.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB en fp16 (safetensors fusionado), unos 0,83 GB en GGUF Q8_0, 0,45 GB en GGUF Q4_K_M, 0,82 GB en MLX 8-bit y 0,44 GB en MLX 4-bit.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM para fp16; funciona en CPU y en Apple Silicon vía MPS o MLX.
- Cabe en GPU de consumo: sí, en cualquier RTX con 2 GB o más, y en Macs con Apple Silicon.
- Opciones de despliegue: pipeline de Transformers, whisper.cpp 1.8.4 (GGUF), mlx-whisper (MLX), PEFT para el adaptador LoRA.
- Latencia y throughput: 34,7× tiempo real en Transformers fp16, 10,7–10,9× en whisper.cpp, 33,3× en MLX 8-bit y 38,3× en MLX 4-bit, todos medidos en Apple M5 Max. El arranque en frío de MLX fp16 baja a 5,7×.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS ne (%) | Licencia | Formatos |
|---|---|---:|---:|---|---|
| ngo-nepali-asr-v1 | 808,9 M | ventana de 30 s | 69,90 | MIT | safetensors, GGUF, MLX |
| OpenVoiceOS/ai4bharat-indicconformer-ne-onnx | no disponible | no disponible | 24,84 | MIT | ONNX |
| himalaya-ai/whisper-large-v3-turbo | no disponible | ventana de 30 s | 26,49 | Apache-2.0 | no disponible |
| udgamlabs/shruti-nepali | no disponible (29,7 MB) | no disponible | 43,02 | Apache-2.0 | no disponible |

IndicConformer y Himalaya AI ofrecen una precisión muy superior; shruti-nepali es mucho más pequeño y rápido (157,3× tiempo real) pero con peor WER que los dos primeros. Este modelo queda por debajo de todos ellos en precisión, aunque por delante del Whisper base.

## Limitaciones y advertencias

- Tasa de error elevada: aproximadamente 7 de cada 10 palabras difieren de la referencia en FLEURS; no debe usarse en producción donde la precisión sea crítica.
- El propio autor recomienda IndicConformer para producción en nepalí y advierte que este modelo no es el más preciso disponible hoy.
- El ajuste LoRA de esta v1 solo cubrió las capas de atención por un bug de patrón; las capas MLP quedaron sin ajustar, lo que probablemente limita el rendimiento (corregido en v2).
- Entrenamiento con solo 1,8 horas de audio y 31 clips de validación, lo que aumenta el riesgo de sobreajuste y de baja generalización a acentos o dominios no vistos.
- Riesgo de alucinación y de transcripciones inventadas inherente a los modelos Whisper, especialmente con audio ruidoso o silencios.
- Sesgos potenciales derivados de la composición de Common Voice ne-NP (hablantes voluntarios, posible sobrerrepresentación de ciertos perfiles).
- Licencia MIT permite uso comercial sin restricciones, pero la precisión actual desaconseja ese uso.
- Soporte limitado a nepalí e inglés; no cubre otros idiomas del sur de Asia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nepalgetonline/ngo-nepali-asr-v1
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Alternativa recomendada por el autor: https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-ne-onnx
- Modelo original de AI4Bharat: https://huggingface.co/ai4bharat/indicconformer_stt_ne_hybrid_ctc_rnnt_large
- Dataset de entrenamiento: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset de evaluación FLEURS: https://huggingface.co/datasets/google/fleurs
- Modelo comparable Himalaya AI: https://huggingface.co/himalaya-ai/whisper-large-v3-turbo
- Modelo comparable shruti-nepali: https://huggingface.co/udgamlabs/shruti-nepali
