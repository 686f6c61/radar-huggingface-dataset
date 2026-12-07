# travis-moore/sema-chatterbox-nonverbal-v0

## Resumen

Sema Chatterbox Non-verbal v0 es un ajuste fino (fine-tune) del modelo de síntesis de voz ResembleAI/chatterbox, desarrollado por el usuario travis-moore. Su particularidad es que introduce la capacidad de emitir eventos no verbales —risas y respiraciones audibles— insertados mediante etiquetas en línea dentro del texto de entrada. Al escribir `[laughing]` o `[breath]`, el modelo genera el sonido correspondiente en ese punto de la locución, ya sea de forma aislada o intercalado en medio de una frase hablada.

El modelo es un proof of concept de investigación: solo se ha entrenado la etapa T3 del pipeline de Chatterbox, mientras que el vocoder S3Gen y el codificador de voz permanecen congelados. Esto preserva la calidad de voz y las capacidades de clonación del modelo base. El repositorio ocupa 3,2 GB y se distribuye como un directorio completo cargable con la librería chatterbox.

Es relevante porque demuestra empíricamente que el comportamiento no verbal reside en la etapa T3 y no en el vocoder, lo que abre la puerta a futuros ajustes más amplios. No obstante, se trata de un modelo de investigación, no apto para uso comercial, entrenado únicamente con el subconjunto de risas actuadas de Expresso dentro de NonverbalTTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS de dos etapas (T3 para modelado acústico + S3Gen como vocoder), con codificador de voz separado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | en (inglés); se espera que las risas se transfieran a otros idiomas por ser un evento acústico agnóstico al idioma, pendiente de confirmar |
| Licencia | other (research proof, no para uso comercial; datos de entrenamiento bajo CC BY-NC-SA 4.0 y licencias de origen VoxCeleb y Expresso) |
| Formato de pesos | safetensors (`t3_cfg.safetensors`, `s3gen.safetensors`, `ve.safetensors`), más `tokenizer.json` y `conds.pt` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Chatterbox, un sistema TTS que separa el modelado acústico (etapa T3) de la síntesis de forma de onda (vocoder S3Gen) y de la codificación de la voz de referencia (voice encoder). En este ajuste solo se entrena T3; S3Gen y el codificador de voz se copian congelados desde el modelo base. El entrenamiento se realizó en bf16 durante 4 épocas.

Los datos provienen exclusivamente de NonverbalTTS (deepvk), concretamente de los clips de risa actuada y respiración de Expresso. No se documenta el número de tokens ni la composición completa del dataset. La innovación técnica clave es la introducción de etiquetas en línea (`[laughing]`, `[breath]`) que el modelo aprende a mapear a eventos acústicos no verbales, demostrando que esta capacidad se localiza en T3 y no en el vocoder. No se menciona uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz expresiva en inglés con eventos no verbales en línea: risas y respiraciones audibles.
- Generación de risa aislada (etiqueta `[laughing]` sola) o intercalada en una frase (el modelo ríe y después habla).
- Generación de respiración audible mediante la etiqueta `[breath]`.
- Clonación de voz y calidad de voz preservadas del modelo base gracias a mantener congelados S3Gen y el codificador de voz.
- Control de expresividad mediante los parámetros `exaggeration` (cercano a 1.0 para la risa más limpia) y `cfg_weight` (cercano a 0.3).
- Posible transferencia de las risas a texto no inglés, al ser un evento acústico agnóstico al idioma (pendiente de confirmación).
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Investigación en TTS expresivo: servir como base para estudiar cómo se representan los eventos no verbales en la etapa T3 y diseñar ajustes más amplios.
- Prototipado de asistentes conversacionales con naturalidad mejorada: insertar risas y respiraciones en diálogos sintéticos para evaluar la percepción de naturalidad en pruebas de usuario.
- Generación de audiolibros y narración: añadir respiraciones en pausas y risas en pasajes cómicos para enriquecer la interpretación, usando la clonación de voz del modelo base.
- Doblaje y localización de contenido: probar la transferencia de risas a otros idiomas para doblajes donde el texto cambia pero el evento no verbal se mantiene.
- Creación de contenido para podcasts y vídeos: generar locuciones con matices emocionales no verbales sin necesidad de un actor de voz.
- Evaluación comparativa de vocoders: al tener S3Gen congelado, permite aislar el efecto de T3 en la calidad y expresividad del resultado final.
- Docencia y demostraciones técnicas: ilustrar en entornos académicos la separación de etapas en pipelines TTS y el efecto de ajustar solo el modelado acústico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,2 GB en disco y los pesos se cargan en bf16, por lo que se estima un consumo moderado, aunque no se confirma.
- GPU recomendadas: no disponible; el ejemplo de uso emplea `device="cuda"`.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repo (3,2 GB) es plausible en GPUs consumer con suficiente VRAM, pero no se documenta.
- Opciones de despliegue: librería `chatterbox` mediante `ChatterboxTTS.from_local(ckpt_dir=..., device="cuda")`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este pipeline TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Eventos no verbales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sema Chatterbox Non-verbal v0 | no disponible | no disponible | Risas y respiraciones en línea | other (no comercial) | Hugging Face |
| ResembleAI/chatterbox (base) | no disponible | no disponible | No documentado | según modelo base | Hugging Face |
| Alternativas TTS expresivas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones comparables suficientes para establecer una comparación cuantitativa con otros modelos TTS expresivos.

## Limitaciones y advertencias

- Modelo de investigación (research proof): no apto para uso comercial según la model card.
- Entrenado solo con el subconjunto de risas actuadas de Expresso dentro de NonverbalTTS; la generalización a otros tipos de risa o contextos no está validada.
- Los datos de audio siguen las licencias de origen (VoxCeleb y Expresso) y las anotaciones están bajo CC BY-NC-SA 4.0, lo que restringe su reutilización.
- Solo se ha entrenado T3; cualquier limitación del vocoder o del codificador de voz del modelo base se hereda sin cambios.
- Idioma principal inglés; la transferencia de eventos no verbales a otros idiomas está pendiente de confirmación.
- Sin datos publicados sobre sesgos, tasas de alucinación acústica o robustez ante entradas adversas.
- Los parámetros de generación (`exaggeration` y `cfg_weight`) afectan a la calidad de la risa; valores fuera del rango recomendado pueden degradar el resultado.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/travis-moore/sema-chatterbox-nonverbal-v0
- Modelo base: https://huggingface.co/ResembleAI/chatterbox
- Dataset NonverbalTTS (deepvk): no disponible enlace directo en la información proporcionada
- Dataset Expresso: no disponible enlace directo en la información proporcionada
