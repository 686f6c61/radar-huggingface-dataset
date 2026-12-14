# rahulmandal11/bhashascribe-whisper-small

## Resumen

BhashaScribe Whisper-small es un ajuste fino mediante LoRA de `openai/whisper-small` orientado al reconocimiento automático de voz (ASR) en cinco idiomas índicos: hindi (`hi`), bengalí (`bn`), maratí (`mr`), guyaratí (`gu`) y tamil (`ta`). Lo desarrolla el usuario de Hugging Face `rahulmandal11` y se distribuye como checkpoint Transformers fusionado en fp16, con licencia Apache-2.0 heredada del modelo base.

El problema que aborda es el rendimiento deficiente de Whisper-small en idiomas índicos: según la propia model card, el modelo base obtiene WER de 0,533 en hindi y superiores a 1,0 en bengalí, maratí y guyaratí sobre FLEURS test. El ajuste reduce esos valores a 0,227, 0,465, 0,347 y 0,563 respectivamente, manteniendo además la capacidad de traducción voz-a-inglés del modelo original.

Es relevante porque demuestra que un adaptador LoRA de rango 32 sobre un modelo de ~244 millones de parámetros puede acercarse al rendimiento de `whisper-large-v3` en varios de estos idiomas con una fracción del coste computacional, lo que facilita el despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) con adaptadores LoRA fusionados |
| Parametros totales | No disponible (el modelo base `openai/whisper-small` tiene ~244 M; el recuento del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper-small procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | No disponible en la model card; el checkpoint publicado está en fp16 |
| Idiomas soportados | `hi`, `bn`, `mr`, `gu`, `ta` (reconocimiento); traducción a inglés mantenida |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint Transformers fusionado, fp16) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder para ASR y traducción de voz. El ajuste se realizó con LoRA de rango 32, alpha 64 y dropout 0,05 aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1` y `fc2`. Los adaptadores se fusionaron posteriormente en el checkpoint Transformers publicado.

Los datos de entrenamiento combinan FLEURS train (todas las locuciones) y Kathbath train (5000 locuciones por idioma), mezclados con muestreo por temperatura (alpha = 0,7). Para preservar la traducción voz-a-inglés, el 18 % de los clips de FLEURS se repiten con la frase en inglés como objetivo `translate`. El entrenamiento usó AdamW con learning rate 0,001, 500 pasos de warmup, batch efectivo 32, 2000 pasos y precisión fp16. Se aplicó aumento de datos al vuelo: ruido MUSAN a 0-20 dB SNR, filtro band-pass telefónico, códecs de baja tasa de bits y cambios de ganancia y velocidad.

## Capacidades

- Reconocimiento automático de voz en hindi, bengalí, maratí, guyaratí y tamil.
- Traducción de voz a inglés (capacidad `translate` del modelo base, reforzada durante el ajuste).
- Transcripción de audio en ventanas de hasta 30 segundos, con segmentación para audio más largo.
- Robustez parcial frente a ruido y condiciones telefónicas gracias al aumento de datos con MUSAN y filtros band-pass.
- No se menciona soporte de tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Transcripción de contenidos en hindi, bengalí, maratí, guyaratí o tamil: el modelo convierte audio en texto en estos cinco idiomas con WER entre 0,227 y 0,563 en FLEURS test, adecuado para subtitulado y archivado de material hablado.
- Traducción de voz a inglés: la capacidad `translate` permite generar subtítulos en inglés a partir de audio en cualquiera de los cinco idiomas, útil en medios y formación multilingüe.
- Atención al cliente en centros de contacto regionales: con un modelo de ~244 M de parámetros y checkpoint fp16, se puede desplegar en GPU de gama media para transcribir llamadas en tiempo casi real.
- Procesamiento de audio telefónico: el aumento de datos con filtro band-pass y códecs de baja tasa mejora la transcripción de grabaciones de call center, un escenario habitual en la India.
- Investigación en ASR de bajos recursos: sirve como línea base reproducible (LoRA r=32, 2000 pasos, datos públicos FLEURS y Kathbath) para comparar técnicas de ajuste en idiomas índicos.
- Pipelines de accesibilidad: generación de transcripciones automáticas para vídeos y podcasts en idiomas índicos en entornos con presupuesto de cómputo reducido.
- Etiquetado y minería de datos de audio: transcripción masiva de corpus de voz para construir conjuntos de datos de texto alineado en estos idiomas.

## Benchmarks y rendimiento

WER en desarrollo (mejor checkpoint, paso 2000; 100 locuciones retenidas por idioma):

| Idioma | hi | bn | mr | gu | ta | Macro |
|---|---|---|---|---|---|---|
| WER | 0,219 | 0,375 | 0,352 | 0,404 | 0,436 | 0,357 |

WER en FLEURS test:

| Sistema | hi | bn | mr | gu | ta |
|---|---|---|---|---|---|
| whisper-small | 0,533 | 1,114 | 1,055 | 1,103 | 0,693 |
| whisper-large-v3 | 0,274 | 0,761 | 0,749 | 0,680 | 0,459 |
| bhashascribe | 0,227 | 0,465 | 0,347 | 0,563 | 0,398 |

El ajuste supera a whisper-small en los cinco idiomas y mejora a whisper-large-v3 en hindi (0,227 frente a 0,274), maratí (0,347 frente a 0,749), bengalí (0,465 frente a 0,761), tamil (0,398 frente a 0,459) y guyaratí (0,563 frente a 0,680). Las cifras de texto se calculan tras normalización (puntuación eliminada, escrituras normalizadas), por lo que la salida cruda puede diferir en puntuación y estilo de dígitos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card; el checkpoint en fp16 ocupa ~0,5 GB en el repo, y el modelo base Whisper-small tiene ~244 M de parámetros, por lo que la inferencia en fp16 requiere aproximadamente 1 GB de VRAM más overhead de activaciones y audio.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM para fp16; GPU de centro de datos como A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 e incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: Transformers (`pipeline("automatic-speech-recognition")`), vLLM no aplica de forma estándar para ASR, llama.cpp no soporta Whisper en este formato, Whisper.cpp requiere conversión a GGML, y es compatible con servidores de inferencia que envuelvan Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | WER medio (FLEURS test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bhashascribe-whisper-small | ~244 M (base) + LoRA fusionado | 30 s por ventana | 0,400 (media de hi, bn, mr, gu, ta) | Apache-2.0 | Hugging Face |
| openai/whisper-small | ~244 M | 30 s por ventana | 0,900 (media de los mismos cinco) | Apache-2.0 | Hugging Face |
| openai/whisper-large-v3 | ~1,55 B | 30 s por ventana | 0,585 (media de los mismos cinco) | Apache-2.0 | Hugging Face |

Los valores medios se han calculado a partir de la tabla de FLEURS test de la model card. BhashaScribe supera a whisper-small y a whisper-large-v3 en los cinco idiomas evaluados, con un tamaño de modelo muy inferior al de large-v3.

## Limitaciones y advertencias

- Entrenado con habla leída; el habla conversacional, el code-mixing y el audio de campo lejano siguen siendo más difíciles.
- Las métricas de desarrollo y test provienen únicamente de FLEURS y Kathbath, por lo que la generalización a otros dominios no está verificada.
- El texto se puntúa tras normalización (puntuación eliminada, escrituras normalizadas); la salida cruda puede diferir en puntuación y estilo de dígitos.
- El recuento de parámetros del repo no está verificado; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de él.
- No hay información sobre sesgos específicos, riesgo de alucinación en ASR (inserciones espurias) ni restricciones adicionales de uso comercial más allá de la licencia Apache-2.0.
- Los datos de entrenamiento (FLEURS y Kathbath) son CC-BY-4.0; conviene revisar las obligaciones de atribución si se redistribuye el modelo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rahulmandal11/bhashascribe-whisper-small
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
