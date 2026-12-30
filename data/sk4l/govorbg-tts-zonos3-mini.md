# sk4l/GovorBG-TTS-ZONOS3-Mini

## Resumen

GovorBG TTS v1 (`sk4l/GovorBG-TTS-ZONOS3-Mini`) es un modelo de síntesis de voz (text-to-speech) expresivo para búlgaro con soporte de code-switching a inglés, publicado por el autor `sk4l` bajo licencia Apache 2.0. Está afinado a partir de `Zyphra/ZONOS3-Mini-hf`, una arquitectura Mixture-of-Experts de aproximadamente 800M de parámetros totales y unos 100M activos por token, que genera audio nativo a 44,1 kHz mediante el códec ZAC-1 y emplea el codificador de hablante MECT-B2 para clonación de voz.

El modelo resuelve un hueco concreto: la síntesis de voz búlgara de calidad de estudio con prosodia natural, acento léxico móvil y capacidad de inferir emoción directamente desde texto plano y puntuación, sin necesidad de un LLM director externo. Además maneja de forma fluida el code-switching búlgaro-inglés habitual en el habla técnica moderna (términos como "deploy", "pull request" o "Kubernetes" incrustados en frases en búlgaro).

Su relevancia actual radica en que combina licencia comercial permisiva (Apache 2.0), clonación de voz zero-shot desde clips de 5 a 10 segundos y audio a 44,1 kHz, características poco frecuentes en modelos TTS abiertos para lenguas de baja representación como el búlgaro. El repositorio ocupa 4,2 GB e incluye tanto pesos `safetensors` para `transformers` como pesos nativos ZONOS3 para despliegue rápido en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) ZONOS3-Mini: LM MoE de 886M con ~100M activos por token, codec ZAC-1 a 44,1 kHz y speaker encoder MECT-B2 |
| Parametros totales | 1.041.465.640 (metadatos del Hub); 886M en el LM MoE segun la model card |
| Parametros activos | ~100M por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bulgaro (bg) e ingles (en), con code-switching inline bg+en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) y pesos nativos ZONOS3 (native_lm/model.pth) |

## Arquitectura y entrenamiento

El modelo se basa en ZONOS3-Mini de Zyphra, una arquitectura Mixture-of-Experts con un LM de 886M de parámetros totales y aproximadamente 100M activos por token, acoplada a un codec de audio ZAC-1 que opera de forma nativa a 44,1 kHz y a un codificador de hablante MECT-B2. Durante el ajuste fino, tanto el codificador de hablante como el codec se mantuvieron congelados para preservar la capacidad universal de clonación de voz.

El entrenamiento consistió en un SFT completo de 3 épocas sobre 243,87 horas (96.719 clips) de audio limpio de pausas y verificado con doble ASR (menos del 0,5% de discrepancia de caracteres). La composición del corpus es de 171,58 horas de habla búlgara diversa de calidad de estudio, 70,0 horas de `nvidia/hifitts-2` en inglés y 2,29 horas reservadas para evaluación. Se aplicó un 50% de dropout de condición acústica para que el modelo infiera emoción y entonación (ira, sorpresa, tristeza, calidez, orgullo, sarcasmo, entonación interrogativa) directamente desde el texto y la puntuación. El checkpoint final es un Model Soup 50/50 de las épocas 2 y 3. No se menciona uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz expresiva en búlgaro con prosodia natural y acento léxico móvil.
- Inferencia automática de emoción y tono desde texto plano y puntuación, sin LLM director externo.
- Clonación de voz zero-shot a 44,1 kHz a partir de un clip de referencia limpio de 5 a 10 segundos.
- Code-switching búlgaro-inglés inline (términos técnicos en inglés dentro de frases en búlgaro).
- Inglés nativo preservado tras el ajuste fino (regresión de WER de 5,41% a 4,05%).
- Normalizador de inferencia búlgaro incluido (`bg_normalizer.py`): fechas, horas, divisas (лв., €, $), porcentajes, fracciones, números romanos y abreviaturas cotidianas y de cocina (с.л., ч.л., гр., мг., кг., мл., л., °C, ул., бул., д-р), sin dependencias externas.
- Normalización de sonoridad de broadcast a -18 dB RMS y -1 dBFS.
- Audio de salida nativo a 44,1 kHz.

## Casos de uso

- Audiolibros y narración en búlgaro: el modelo infiere tono y emoción desde el texto y la puntuación, por lo que permite narrar diálogos y pasajes expresivos sin etiquetas manuales de emoción.
- Atención al cliente y asistentes de voz en búlgaro: la clonación zero-shot permite generar una voz de marca consistente a partir de un único clip de referencia de 5 a 10 segundos, manteniendo el inglés para términos técnicos.
- Doblaje y locución para contenido técnico: el code-switching inline (por ejemplo "deploy-а", "pull request", "meeting-а") evita pronunciaciones forzadas del inglés en formaciones y tutoriales en búlgaro.
- Accesibilidad y lectura de pantalla: la normalización integrada de fechas, divisas, porcentajes y abreviaturas reduce los errores de pronunciación en contenidos cotidianos y administrativos sin preprocesar el texto manualmente.
- Publicidad y piezas de audio con carga emocional: el modelo produce ira, sorpresa, tristeza, calidez, orgullo y sarcasmo desde texto plano, útil para spots y vídeos cortos.
- Prototipado de productos TTS en búlgaro: la licencia Apache 2.0 y la disponibilidad de pesos `safetensors` para `transformers` y pesos nativos para CUDA permiten integrar el modelo en pipelines propios sin restricciones de uso comercial.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el conjunto GovorBG TTS Eval v1: 50 prompts, hablantes no vistos y referencias secas a 44,1 kHz.

| Metrica | Valor |
|---|---|
| BG Round-Trip WER (normalizado por digitos, GovorBG v3 STT) | 5,32 |
| Emotion Prompts WER | 3,81 |
| BG+EN Code-Switching WER | 5,07 |
| English Regression WER | 4,05 |
| Held-Out Expressive Acoustic Loss (nats/frame) | 6,261 |
| Suspicious Premature Cutoffs (sospechas de corte prematuro) | 0 |

La model card indica además una mejora del WER de inglés de 5,41% a 4,05% tras el ajuste fino. No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- El modelo tiene 1.041.465.640 parámetros totales, pero solo unos 100M están activos por token, por lo que la carga computacional por paso es mucho menor que la de un modelo denso del mismo tamaño.
- VRAM estimada en fp16: aproximadamente 2,1 GB solo para pesos, más las cachés de inferencia y el codec de audio; no se han publicado cifras oficiales de VRAM ni tipos de cuantización soportados.
- GPU recomendadas: no disponible. Dado el tamaño reducido de parámetros activos, cabe en GPUs de consumo como la RTX 4090, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: `transformers` (pesos `safetensors`) y pesos nativos ZONOS3 (`native_lm/model.pth`) para servicio rápido en CUDA o `sglang`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Audio |
|---|---|---|---|---|---|
| GovorBG-TTS-ZONOS3-Mini | 1.041M totales / ~100M activos (MoE) | No disponible | bg, en | Apache 2.0 | 44,1 kHz |
| Zyphra/ZONOS3-Mini-hf (base) | 800M totales / ~100M activos (MoE) | No disponible | Multilingue (no detallado) | No disponible | 44,1 kHz |
| Otros modelos TTS para bulgaro | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información detallada sobre alternativas TTS específicas para búlgaro en la información proporcionada, por lo que no es posible completar una comparativa cuantitativa más allá del modelo base.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- La evaluación se realizó sobre un conjunto propio de 50 prompts; el rendimiento fuera de ese conjunto no está cuantificado.
- La longitud de contexto no está documentada, por lo que no se conoce el límite de texto por inferencia.
- El modelo está orientado al búlgaro y al inglés; no se ha validado en otros idiomas.
- La clonación de voz zero-shot plantea riesgos de uso indebido (suplantación de identidad); la licencia Apache 2.0 no restringe el uso comercial, por lo que la responsabilidad de uso ético recae en el desplegador.
- Existe riesgo de alucinación o artefactos acústicos en textos muy largos, entradas fuera de dominio o referencias de audio de baja calidad (el modelo requiere clips de referencia limpios de 5 a 10 segundos).
- No se especifican sesgos lingüísticos ni demográficos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sk4l/GovorBG-TTS-ZONOS3-Mini
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini-hf
- Demos de audio: https://huggingface.co/sk4l/GovorBG-TTS-ZONOS3-Mini/resolve/main/samples/demo_01_angry_bg.mp3 (y demos 02 a 04 en la misma carpeta)
- Repositorio de pesos nativos: incluido en el propio repositorio (`native_lm/model.pth`)
- No se han encontrado papers, blogs ni repositorios adicionales en la búsqueda web.
