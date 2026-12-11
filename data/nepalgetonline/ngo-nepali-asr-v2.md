# nepalgetonline/ngo-nepali-asr-v2

## Resumen

ngo-nepali-asr-v2 es un modelo de reconocimiento automático del habla (ASR) para nepalí en escritura devanagari, desarrollado por Nepal Get Online. Se trata de un ajuste fino completo (full fine-tune) de `openai/whisper-large-v3-turbo` (licencia MIT), entrenado sobre 505,44 horas de audio nepalí auditado y publicado en tres formatos listos para producción: Safetensors, GGML para whisper.cpp y MLX para Apple Silicon.

El modelo aborda un problema concreto: el rendimiento del Whisper original en nepalí es muy deficiente (90,38 % WER en FLEURS-200), lo que lo hace inservible en la práctica. Este ajuste reduce el WER a 31,69 % en ese mismo conjunto, una mejora de 58,68 puntos, y mantiene resultados sólidos en dominios conversacionales y de podcast (13,78 % WER en podcasts nepalíes no vistos). La relevancia actual radica en que combina una licencia permisiva (MIT) con una procedencia de datos auditada, algo poco habitual en modelos de idiomas de bajos recursos.

Con 808,9 millones de parámetros totales, arquitectura transformer encoder-decoder de Whisper y una ventana de contexto de audio de 30 segundos por segmento, el modelo está pensado para despliegue en infraestructura modesta, incluidas GPUs de consumo y equipos Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 (807,0 M entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana nativa de Whisper) |
| Tipos de cuantizacion | fp16 (Safetensors); GGML f16, q8_0, q4_k; MLX fp16, 8bit, 4bit |
| Idiomas soportados | Nepalí (ne), salida en devanagari |
| Licencia | MIT |
| Formato de pesos | Safetensors, GGML (whisper.cpp), MLX |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3-turbo: un transformer encoder-decoder con atención estándar, especializado en transcripción de audio a texto. El ajuste fino fue completo (no LoRA ni adaptadores), en precisión bf16 con maestro fp32 y optimizador AdamW, durante 4.061 pasos (una época), con batch efectivo de 64 (32 × 2 de acumulación), learning rate de 1,5e-5 con decaimiento lineal, warmup de 300 pasos y recorte de gradiente de 1,0. Todo el entrenamiento se ejecutó en una única GPU NVIDIA A100, con un pico de 29,4 GiB de memoria y un throughput de 14,36 muestras por segundo.

Los datos de entrenamiento suman 505,44 horas y 259.964 clips, procedentes de cuatro fuentes: IndicVoices (444,76 h, CC-BY-4.0), podcasts nepalíes de YouTube con licencia CC-BY (37,83 h, con peso de muestreo 2×), Rasa en estilos limpios (21,57 h, CC-BY-4.0) y Common Voice 22.0 (1,28 h, CC0-1.0). Se aplicó un filtro de licencias que excluyó todo el material CC-BY-SA y CC-BY-NC, eliminó las categorías WIKI, NEWS y BOOK de Rasa (29,10 h) y verificó la ausencia de solapamiento con FLEURS y de hablantes o canales entre entrenamiento y validación. Las aumentaciones incluyeron ruido rosa al 35 %, simulación de teléfono a 8 kHz con μ-law al 20 % y SpecAugment. La curva de validación bajó de 23,70 % WER en el paso 500 a 13,96 % WER y 5,65 % CER en el paso 4.061.

## Capacidades

- Transcripción de voz a texto en nepalí con salida en escritura devanagari.
- Reconocimiento robusto en audio conversacional, podcasts y grabaciones telefónicas gracias a las aumentaciones de ruido y banda estrecha.
- Manejo de audio de dominio abierto: el modelo fue evaluado en podcasts no vistos con 13,78 % WER.
- Inferencia en tiempo real: 34,4× tiempo real en M5 Max con MPS y 52,1× tiempo real en MLX con cuantización 4bit.
- Despliegue multiplataforma mediante tres formatos: Safetensors para transformers, GGML para whisper.cpp y MLX para Apple Silicon.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo puramente ASR.
- Capacidad multilingüe limitada al nepalí; no se documenta soporte para otros idiomas.
- No dispone de modo thinking, visión ni audio de entrada más allá de la transcripción.

## Casos de uso

- Transcripción de podcasts nepalíes: el modelo logra 13,78 % WER en clips de podcasts no vistos, por lo que es adecuado para generar transcripciones automáticas de programas de audio y vídeo de larga duración, segmentando el audio en ventanas de 30 segundos.
- Subtitulado de vídeo en nepalí: con 34,4× tiempo real en hardware Apple y 52,1× en MLX 4bit, permite generar subtítulos en devanagari de forma casi instantánea en un portátil, integrándose en pipelines de postproducción.
- Atención al cliente por voz: las aumentaciones de ruido rosa y simulación telefónica a 8 kHz hacen que el modelo sea adecuado para transcribir llamadas de centros de contacto con calidad telefónica, alimentando sistemas de análisis de conversaciones.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de archivos de audio nepalíes para indexación y búsqueda por texto, aprovechando el formato GGML q4_k (452 MiB) para despliegue en servidores con recursos limitados.
- Investigación lingüística y sociolingüística: la procedencia auditada y la separación estricta de hablantes en los conjuntos de evaluación permiten usar el modelo como herramienta de transcripción en estudios con garantías de reproducibilidad.
- Aplicaciones móviles y de borde: la cuantización MLX 4bit (441,99 MiB) y GGML q4_k permiten ejecutar el modelo en dispositivos Apple Silicon y en entornos con poca memoria, habilitando dictado por voz sin conexión.
- Accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva en nepalí, con latencia baja gracias al rendimiento en tiempo real documentado.

## Benchmarks y rendimiento

| Benchmark | ngo-nepali-asr-v2 | Whisper large-v3-turbo base | v1 | IndicConformer-600M |
|---|---|---|---|---|
| FLEURS-200 WER | 31,69 % | 90,38 % | 69,90 % | 22,86 % (RNNT) / 23,17 % (CTC) |
| FLEURS-200 CER | 12,22 % | no disponible | no disponible | no disponible |
| FLEURS-726 WER | 32,12 % | no disponible | no disponible | no disponible |
| FLEURS-726 CER | 11,97 % | no disponible | no disponible | no disponible |
| IndicVoices held-out WER | 19,69 % | no disponible | no disponible | no disponible |
| Common Voice 22.0 held-out WER | 28,74 % | no disponible | no disponible | no disponible |
| Podcasts nepalíes no vistos WER | 13,78 % | no disponible | no disponible | no disponible |
| Validación interna WER | 13,96 % | no disponible | no disponible | no disponible |
| Validación interna CER | 5,65 % | no disponible | no disponible | no disponible |

Nota: los resultados de podcasts nepalíes están etiquetados con Conformer, según indica la model card. El conjunto de evaluación de podcasts comprende 3.438 clips, de los cuales 3.230 proceden de Bahas Bench.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,5 GiB de pesos más overhead de activaciones; en la práctica, menos de 4 GiB en la mayoría de configuraciones.
- VRAM estimada en GGML q8_0: unos 834 MiB de pesos; en q4_k, unos 452 MiB.
- VRAM estimada en MLX 4bit: unos 442 MiB; en MLX 8bit, unos 824 MiB.
- GPU recomendadas: NVIDIA A100 o H100 para entrenamiento o inferencia de alto throughput; RTX 4090 y RTX 3090 para inferencia en fp16 sin problemas.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GiB o más de VRAM; también en Apple Silicon mediante MLX.
- Opciones de despliegue: transformers (Safetensors), whisper.cpp (GGML), MLX para Apple Silicon, y servidores compatibles con endpoints de Hugging Face.
- Latencia y throughput: 34,4× tiempo real en M5 Max con MPS; 52,1× tiempo real en MLX 4bit. Durante el entrenamiento se midieron 14,36 muestras/s en A100 con batch 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | FLEURS-200 WER | Licencia | Formatos |
|---|---|---|---|---|---|
| ngo-nepali-asr-v2 | 808,9 M | 30 s | 31,69 % | MIT | Safetensors, GGML, MLX |
| IndicConformer-600M multilingual | 600 M | no disponible | 22,86 % (RNNT) | MIT | no disponible en la información |
| OpenVoiceOS ai4bharat-indicconformer-ne-onnx | 600 M | no disponible | 24,84 % | MIT (derivado) | ONNX |
| Whisper large-v3-turbo base | 809 M | 30 s | 90,38 % | MIT | Safetensors, GGML, MLX |
| Himalaya Whisper | no disponible | no disponible | 12,59 % en podcasts | no disponible | no disponible |

IndicConformer-600M obtiene mejor WER en habla leída y limpia (FLEURS), mientras que ngo-nepali-asr-v2 es competitivo en habla conversacional y podcasts, y ofrece una pila Whisper completa con tres formatos de despliegue y procedencia auditada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en nepalí; no transcribe otros idiomas ni cambia de idioma automáticamente.
- En habla leída y limpia, IndicConformer-600M supera a este modelo (22,86 % frente a 31,69 % WER en FLEURS-200), por lo que no es la mejor opción para ese dominio concreto.
- Los resultados en podcasts nepalíes están etiquetados por un modelo Conformer, no por transcripción humana, lo que introduce incertidumbre en la métrica.
- Riesgo de alucinación inherente a los modelos Whisper: pueden generar texto plausible en segmentos de silencio o ruido extremo.
- La auditoría de licencias se basa en metadatos declarados por las fuentes y en la metadata CC-BY de YouTube, no en cadenas de copyright verificadas de forma independiente.
- El conjunto de validación de Rasa comparte dos hablantes con el entrenamiento y se excluye del reporte de WER, lo que limita la comparabilidad de esa partición.
- La licencia MIT permite uso comercial sin restricciones, pero el usuario debe verificar la procedencia de los datos de audio que introduzca en producción.
- No se documentan sesgos específicos de género, dialecto o registro más allá de la composición del corpus de entrenamiento.
- El modelo tiene cero descargas y cero likes en Hugging Face en el momento de la ficha, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nepalgetonline/ngo-nepali-asr-v2
- Organización Nepal Get Online en Hugging Face: https://huggingface.co/nepalgetonline
- Benchmark y leaderboard en vivo: https://nepalgetonline.com/nepali-ai/
- Sitio web de Nepal Get Online: https://nepalgetonline.com
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset Common Voice 22.0: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Modelo comparable IndicConformer-600M: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- Versión ONNX de IndicConformer: https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-ne-onnx
