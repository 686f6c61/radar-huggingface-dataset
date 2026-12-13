# shiqianyan/TangYuGe-GPT-SoVITS-v2ProPlus

## Resumen

TangYuGe-GPT-SoVITS-v2ProPlus es un modelo de síntesis de voz (text-to-speech) en chino mandarín, resultado del ajuste fino completo (full fine-tuning) del modelo GPT-SoVITS v2ProPlus sobre la voz del personaje Tang Yuge (唐语歌) de la obra *Sparkling Memories* (夏日花火). Lo desarrolla el usuario shiqianyan y se distribuye con licencia Apache-2.0. El modelo resuelve el problema de clonación de voz de personaje con alta fidelidad prosódica y de eventos no verbales, e incorpora una etapa de optimización por preferencias (DPO) sobre el componente GPT para mejorar la expresividad.

La arquitectura es de dos etapas: un módulo GPT autorregresivo (24 capas, dimensión 512, 16 cabezas de atención) que convierte texto en tokens semánticos, seguido de un módulo SoVITS v2ProPlus que transforma esos tokens junto con un embedding de voz (ERes2NetV2) en forma de onda a 32 kHz. Los pesos ocupan 148,12 MiB (GPT) y 164,76 MiB (SoVITS) en fp16, y el repositorio completo alcanza 2,36 GiB al incluir el overlay de GPT-SoVITS y modelos auxiliares.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de ajuste fino de TTS de personaje con datos limitados (561 grabaciones reales), destilación con datos sintéticos y DPO, con métricas publicadas sobre un conjunto de test de 354 clips. Está orientado a doblaje de personaje, mods de videojuegos, chatbots de rol y proyectos de fansub, no a TTS genérico multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS de dos etapas: GPT autorregresivo (24 capas, d=512, 16 cabezas) + SoVITS v2ProPlus (semántica + ERes2NetV2) |
| Parametros totales | no disponible (pesos GPT 148,12 MiB + SoVITS 164,76 MiB en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en fp16; exportación ONNX incluida) |
| Idiomas soportados | Chino mandarín (zh) |
| Licencia | Apache-2.0 (modelos de terceros en THIRD_PARTY.md) |
| Formato de pesos | `.ckpt` (GPT), `.pth` (SoVITS), ONNX, WAV de referencia; safetensors no disponible |

## Arquitectura y entrenamiento

El modelo sigue el esquema de GPT-SoVITS: un transformer GPT de 24 capas con dimensión 512 y 16 cabezas de atención genera tokens semánticos a partir del texto de entrada y de un prompt de referencia; después, el módulo SoVITS v2ProPlus, que integra un extractor de voz ERes2NetV2, sintetiza la forma de onda a 32 kHz en mono. El ajuste es de parámetros completos (no LoRA) sobre el modelo base lj1995/GPT-SoVITS, con los checkpoints s1v3.ckpt, s2Gv2ProPlus.pth y s2Dv2ProPlus.pth.

El entrenamiento partió de 561 grabaciones reales del personaje. La versión actual (etiqueta v2pp-dpo-e10-20261023) combina audio real con audio de profesor sintético filtrado, aplica annealing de learning rate coseno y una etapa de DPO oficial con β = 0,2 sobre el GPT, mientras que el SoVITS se entrena hasta la época 4 (564 pasos). Existen versiones intermedias: la primera (v2pp-e14-20261020) solo usó las 561 grabaciones reales, y la de destilación (v2pp-d2-20261022) mezcló 561 reales con 561 sintéticas en proporción 1:1. La innovación principal es el uso de DPO para aumentar la recuperación de eventos no verbales (risas, suspiros, respiraciones) sin degradar la pronunciación ni la similitud de hablante.

## Capacidades

- Síntesis de voz en chino mandarín a 32 kHz mono WAV con timbre del personaje Tang Yuge.
- Clonación de voz few-shot basada en audio de referencia y su prompt_text asociado.
- Reproducción de eventos no verbales (risas, suspiros, respiraciones) con recall de 0,77 en el benchmark interno.
- 19 perfiles de escena preconfigurados (saludo, narración, disculpa, pregunta, romanticismo, pedido de comida, etc.).
- Control de prosodia mediante selección de perfil, semilla y parámetros de muestreo (top_k=5, top_p=0,8, temperature=0,7, repetition penalty=1,35).
- Interfaz CLI (`run_tangyuge_infer.py`), servicio HTTP puente (`/tts`, `/health`, `/profiles`, `/references`) y compatibilidad con `api_v2` y WebUI de GPT-SoVITS.
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Doblaje de personaje en mods de videojuegos: se pueden generar líneas de diálogo de Tang Yuge seleccionando el perfil de escena adecuado (por ejemplo `apology` o `bright_fireworks`) y fijando la semilla para reproducibilidad entre tomas.
- Chatbot de rol con voz: el servicio HTTP en el puerto 9881 permite integrar la síntesis en un backend conversacional; cada respuesta se envía a `/tts` con el perfil `soft_daily` o `casual_invite` según el tono.
- Producción de audiolibros o fanfiction: el perfil `narration_calm` y textos largos con `cut5` permiten generar narración continua con baja tasa de errores de pronunciación (PER 2,53 %).
- Vídeos de fansub o contenido de fans: los perfiles `morning`, `lively_daily` y `exclaim` cubren saludos, frases cortas y exclamaciones para edición de vídeo.
- Pruebas de accesibilidad y prototipado de interfaces de voz: el bajo coste computacional (RTF 0,4-0,5 en una RTX 4060 Laptop) permite iterar rápidamente sobre guiones.
- Investigación en TTS de personaje: el repositorio incluye scripts de instalación de modelos auxiliares, referencias y manifiestos, lo que facilita reproducir el pipeline de fine-tuning + DPO con datos propios.
- Generación de audio para demos de novela visual o galgame: los 19 perfiles cubren los registros típicos de una escena romántica o de comedor escolar sin necesidad de reentrenar.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de test no visto de 354 clips (59 frases × 2 referencias × 3 semillas):

| Metrica | Valor |
|---|---|
| PER (phoneme error rate) | 2,53 % |
| Similitud de hablante | 0,885 |
| Suelo de ruido | -56,6 dB |
| Recall de eventos no verbales | 0,77 (frente a 0,58 en la versión previa) |
| RTF en RTX 4060 Laptop 8 GB (precalentado) | 0,4-0,5 |

No se han publicado resultados comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos en fp16 suman unos 313 MiB, por lo que la inferencia cabe holgadamente en GPUs de 4-8 GB.
- GPU validadas por el autor: RTX 4060 Laptop 8 GB (entorno de referencia con PyTorch 2.4.0 + CUDA 12.4, Python 3.10).
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también puede ejecutarse en CPU con GPT-SoVITS, aunque con latencia mayor no cuantificada.
- Opciones de despliegue: GPT-SoVITS (commit ea2d2a8) en modo CLI, `api_v2`, WebUI o el puente HTTP incluido; exportación ONNX disponible en el repositorio.
- Latencia y throughput: RTF 0,4-0,5 en RTX 4060 Laptop, es decir, aproximadamente 2-2,5 segundos de audio generado por segundo de cómputo; no se han publicado cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| TangYuGe-GPT-SoVITS-v2ProPlus | TTS de personaje, dos etapas | zh | Apache-2.0 | Voz única con DPO y perfiles de escena | Hugging Face |
| GPT-SoVITS v2ProPlus (base) | TTS few-shot | multi (incluye zh) | MIT (verificar en repo) | Clonación genérica | GitHub / HF |
| TangYuGe-S2-Pro (mismo autor) | TTS sobre FishAudio | zh | no disponible | Ruta técnica alternativa | Hugging Face |
| TangYuGe-GPT-SoVITS-v2Pro (mismo autor) | TTS de personaje | zh | Apache-2.0 | Versión previa, suelo de ruido 5-6 dB mayor | Hugging Face |

No se dispone de comparación cuantitativa con otros modelos TTS de personaje en la información proporcionada.

## Limitaciones y advertencias

- Solo admite chino mandarín; el texto mixto chino-inglés no ha sido probado y puede degradar la pronunciación.
- No está pensado para imitar con exactitud la interpretación de la actriz de voz original en contextos comerciales.
- Riesgo de alucinación prosódica y de artefactos en frases muy largas o con puntuación atípica; se recomienda usar `cut5` y perfiles adecuados.
- La licencia Apache-2.0 cubre los pesos del ajuste, pero los modelos de terceros (GPT-SoVITS base) tienen sus propias condiciones recogidas en THIRD_PARTY.md; verificar antes de uso comercial.
- Uso ético: prohibido emplear la voz para suplantar a personas reales, generar contenido engañoso o difundir desinformación; el audio generado debe etiquetarse como sintético.
- El modelo tiene 0 descargas y 3 likes en Hugging Face en el momento de la ficha, por lo que la validación comunitaria es todavía muy limitada.
- El campo `inference: false` en la model card indica que no se ejecuta directamente desde el Hub; requiere clonar GPT-SoVITS y descargar el overlay.
- Cada petición debe incluir el audio de referencia y su `prompt_text` emparejado; un desajuste entre ambos degrada la calidad de forma notable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiqianyan/TangYuGe-GPT-SoVITS-v2ProPlus
- Versión previa v2Pro: https://huggingface.co/shiqianyan/TangYuGe-GPT-SoVITS-v2Pro
- Ruta alternativa S2-Pro: https://huggingface.co/shiqianyan/TangYuGe-S2-Pro
- Modelo base: https://huggingface.co/lj1995/GPT-SoVITS
- Repositorio GPT-SoVITS: https://github.com/RVC-Boss/GPT-SoVITS
- Commit de referencia para inferencia: `ea2d2a8` en el repositorio anterior
