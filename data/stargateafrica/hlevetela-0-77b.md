# StargateAfrica/Hlevetela-0.77B

## Resumen

Hlevetela-0.77B es un modelo de reconocimiento automático del habla (ASR) desarrollado por StargateAfrica, obtenido mediante fine-tuning de openai/whisper-medium. El nombre indica un tamaño aproximado de 0,77 mil millones de parámetros, coherente con la arquitectura Whisper medium, orientada a transcripción de audio. El repositorio tiene un tamaño de 3,8 GB y se distribuye en formato de pesos compatible con la familia Whisper (safetensors/checkpoint estándar de Hugging Face Transformers).

Su relevancia radica en que se trata de un ajuste específico de Whisper orientado a lenguas africanas o contextos de África (según indica el perfil del autor, StargateAfrica), un dominio tradicionalmente poco cubierto por los modelos ASR generalistas de OpenAI. Sin embargo, el repositorio no declara idiomas soportados ni documentación técnica detallada, por lo que la evaluación debe hacerse con cautela.

El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo. La licencia es una licencia propia del autor, «stargate-africa-research-academic-licence», de uso académico/investigación, lo que condiciona su empleo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper medium (encoder-decoder transformer para ASR), fine-tuning de openai/whisper-medium |
| Parametros totales | ~0,77B (según nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (para Whisper medium, ventana de audio estándar de 30 segundos, no declarada en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | stargate-africa-research-academic-licence (licencia personalizada de investigación/académica) |
| Formato de pesos | safetensors / checkpoint Transformers (no especificado; repo de 3,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-medium, un transformer encoder-decoder de tipo secuencia-a-secuencia entrenado originalmente por OpenAI para transcripción multilingüe y traducción de voz. El fine-tuning realizado por StargateAfrica se ha publicado como un checkpoint con la librería Transformers (`automatic-speech-recognition`) y está etiquetado como `base_model:finetune:openai/whisper-medium`.

No se dispone de información sobre los datos de entrenamiento utilizados en el fine-tuning (volumen de horas de audio, idiomas o acentos concretos, composición del dataset), ni sobre técnicas de optimización (RLHF, DPO, decodificación especulativa, etc.). Tampoco se documentan innovaciones técnicas específicas más allá del propio ajuste sobre el modelo base. Cualquier afirmación sobre el dominio concreto (presumiblemente lenguas africanas, por el nombre del autor y la licencia) es una inferencia a partir de los metadatos, no un dato confirmado en la información disponible.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) como tarea principal, según la etiqueta `automatic-speech-recognition`.
- Hereda las capacidades del modelo base Whisper medium: transcripción multilingüe y posible traducción de voz, aunque los idiomas concretos del fine-tuning no están declarados.
- Procesamiento de audio mediante la pipeline estándar de Transformers (`pipeline("automatic-speech-recognition")`).
- Soporte de tool calling / function calling: no disponible (no es una capacidad inherente a Whisper).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados en el repositorio).
- Capacidades especiales (modo de razonamiento, visión, etc.): no disponible.

## Casos de uso

- Transcripción de audio en contextos africanos: el modelo, finetuneado por StargateAfrica, está presumiblemente orientado a variedades lingüísticas africanas, un nicho poco cubierto por Whisper generalista; se usaría como paso previo a pipelines de subtitulado o indexación de contenido.
- Servicios de subtitulado y accesibilidad: transcripción de grabaciones (podcasts, reuniones, material educativo) a texto mediante la pipeline de ASR de Hugging Face Transformers, con la ventaja de ser un modelo ligero de ~0,77B parámetros desplegable en hardware modesto.
- Documentación de testimonios y entrevistas de campo: proyectos de investigación etnográfica o lingüística que necesitan convertir horas de audio en texto, con la salvedad de que la licencia académica encaja con este tipo de uso.
- Evaluación comparativa de ASR en lenguas de bajos recursos: el modelo sirve como punto de partida para investigación sobre fine-tuning de Whisper en lenguas africanas, permitiendo medir mejoras de WER frente al modelo base.
- Prototipado rápido de transcripción: al ser un modelo de tamaño medio, puede ejecutarse en una GPU de consumo con cuantización o en CPU para volúmenes bajos, útil para validar pipelines ASR antes de escalar a modelos mayores.
- Integración en aplicaciones de dictado o asistentes de voz locales: el modelo puede alojarse on-premise y usarse como componente de reconocimiento de voz en aplicaciones que requieran privacidad de datos, siempre respetando las restricciones de la licencia de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para ~0,77B parámetros en precisión FP32 se requieren del orden de 3 GB de VRAM; en FP16/BF16 aproximadamente 1,5-2 GB; en cuantizaciones de 8 bits o 4 bits (si se generan, no distribuidas) alrededor de 1 GB o menos. Estas cifras son estimaciones genéricas para un modelo de ese tamaño, no valores publicados.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; modelos como RTX 3060/4060, RTX 4090, A100 o H100 pueden ejecutarlo sobradamente (las GPU de datacenter están sobre/dimensionadas para este tamaño).
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas consumer actuales (RTX 3050 en adelante, incluso iGPU modernas para volúmenes bajos).
- Opciones de despliegue: pipeline de Hugging Face Transformers; exportación a ONNX; potencialmente soporte vía Whisper.cpp / faster-whisper si el checkpoint es compatible con la conversión (no confirmado); el despliegue en vLLM o TGI no es el camino natural para Whisper, aunque TGI tiene soporte experimental para ASR en algunas versiones (no confirmado para este modelo).
- Latencia y throughput estimados: no disponible; dependerá del hardware y de la duración de los audios (Whisper procesa ventanas de 30 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hlevetela-0.77B | ~0,77B | no disponible | no disponible | stargate-africa-research-academic-licence | Gated en HF |
| openai/whisper-medium | 769M | ventanas de 30 s | ~99 idiomas (según OpenAI) | MIT (según repositorio de OpenAI) | Abierto en HF |
| openai/whisper-small | 244M | ventanas de 30 s | ~99 idiomas | MIT | Abierto en HF |
| openai/whisper-large-v3 | 1,55B | ventanas de 30 s | ~99 idiomas | MIT | Abierto en HF |

La comparación directa más relevante es con openai/whisper-medium, del que deriva: el finetune puede mejorar el rendimiento en dominios específicos, pero no hay benchmarks publicados que lo confirmen, y su licencia restrictiva (solo investigación/académica) contrasta con la licencia MIT del modelo original. Frente a whisper-small o whisper-large-v3, Hlevetela-0.77B ocupa una posición intermedia en tamaño, pero no hay datos que permitan comparar precisión.

## Limitaciones y advertencias

- Licencia restrictiva: la «stargate-africa-research-academic-licence» limita el uso a investigación y ámbito académico; no se debe asumir uso comercial sin revisar las condiciones completas.
- Acceso gated: requiere aceptar términos en Hugging Face, lo que puede impedir automatizaciones de descarga.
- Idiomas no declarados: no hay documentación sobre qué lenguas o acentos cubre el fine-tuning, un riesgo importante si se asume cobertura específica.
- Riesgo de alucinación: los modelos Whisper pueden generar texto plausible en tramos de silencio o ruido (alucinaciones de transcripción), riesgo que se hereda del modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora sobre whisper-medium; conviene validar en el dominio objetivo antes de usar en producción.
- Sesgos: los sesgos del corpus de entrenamiento de Whisper (predominantemente no africano) pueden persistir tras un fine-tuning no documentado.
- Poca tracción: 0 descargas y 1 like en el repositorio; no existe una comunidad que haya validado el modelo.
- Actualización reciente (diciembre de 2026) sin historial de versiones visible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StargateAfrica/Hlevetela-0.77B
- Modelo base: https://huggingface.co/openai/whisper-medium
- Perfil del autor: https://huggingface.co/StargateAfrica
