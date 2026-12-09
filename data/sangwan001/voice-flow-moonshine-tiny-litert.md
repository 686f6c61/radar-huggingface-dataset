# sangwan001/voice-flow-moonshine-tiny-litert

## Resumen

Voice Flow Moonshine Tiny LiteRT es una conversión a formato LiteRT (TFLite) del modelo de reconocimiento automático del habla Moonshine Tiny, desarrollado originalmente por Moonshine AI (anteriormente Useful Sensors) y convertido por el usuario sangwan001 para su uso en el proyecto Voice Flow. El modelo realiza transcripción de audio a texto en inglés y está pensado para inferencia en dispositivos de borde y entornos con recursos limitados, gracias a su reducido tamaño y a su empaquetado en LiteRT.

La arquitectura subyacente es la del modelo Moonshine Tiny, un encoder-decoder de tipo transformer optimizado para ASR de baja latencia. No se trata de un fine-tuning: la model card indica explícitamente que los artefactos son "unmodified", es decir, los pesos y el tokenizador son los originales de Moonshine Tiny, únicamente reempaquetados en formato LiteRT por Google AI Edge. El repositorio ocupa 0,2 GB y la licencia es MIT.

Su relevancia radica en que permite desplegar reconocimiento de voz en inglés en dispositivos móviles, navegadores o hardware embebido sin dependencia de frameworks de inferencia pesados, usando el runtime LiteRT. Al estar basado en un modelo de apenas decenas de millones de parámetros, es adecuado para transcripción en tiempo real en local, aunque con las limitaciones propias de un modelo "tiny".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Moonshine Tiny) |
| Parametros totales | no disponible (modelo "tiny" de Moonshine; no se especifica cifra en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente del modelo base) |
| Tipos de cuantizacion | no disponible (artefactos LiteRT preconvertidos; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | LiteRT / TFLite (artefactos preconvertidos) |

## Arquitectura y entrenamiento

El modelo base Moonshine Tiny es un transformer encoder-decoder diseñado específicamente para reconocimiento automático del habla, con una arquitectura optimizada para reducir la latencia frente a enfoques clásicos como Whisper en segmentos cortos de audio. Moonshine AI (antes Useful Sensors) publicó la familia Moonshine con variantes tiny y base, orientadas a ejecución en dispositivos de borde.

Esta ficha corresponde a una reconversión, no a un reentrenamiento: los pesos y el tokenizador son los originales de Moonshine Tiny, y Google AI Edge (LiteRT Community) publicó los conversos independientes en formato LiteRT. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo original y no se reproducen aquí. La innovación principal de este artefacto es el empaquetado en LiteRT, que permite inferencia en runtime ligero para móvil y edge.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés: transcripción de audio a texto.
- Inferencia en dispositivos de borde mediante runtime LiteRT/TFLite.
- Ejecución de baja latencia en segmentos cortos de audio, adecuada para dictado y comandos de voz.
- No se documentan capacidades de traducción, diarización, identificación de hablante ni emoción.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (es un modelo puramente ASR).
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Dictado por voz en aplicaciones móviles: el modelo transcribe audio en inglés directamente en el dispositivo usando LiteRT, sin enviar datos a la nube, lo que reduce latencia y mejora la privacidad.
- Comandos de voz en asistentes embebidos: al ser un modelo tiny, puede ejecutarse en microcontroladores o SoC de baja potencia para reconocer órdenes cortas en inglés en tiempo real.
- Subtitulado local de notas de voz: integración en apps de productividad que convierten grabaciones breves en texto sin conexión.
- Accesibilidad: transcripción en vivo de conversaciones en inglés para personas con dificultades auditivas en entornos con hardware limitado.
- Procesamiento por lotes en el borde: transcripción de archivos de audio cortos en dispositivos con poca memoria, usando el runtime LiteRT en lugar de frameworks pesados.
- Prototipado rápido de pipelines ASR: al ser un artefacto preconvertido y de licencia MIT, sirve para validar flujos de voz en inglés antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 0,2 GB, por lo que el modelo cabe holgadamente en memoria de dispositivos móviles y sistemas embebidos.
- GPU recomendadas: no aplica en el sentido tradicional; está pensado para CPU, GPU integrada o aceleradores de borde compatibles con LiteRT (p. ej., delegados de GPU/NPU móviles).
- Cabe en GPU de consumo: sí, con enorme margen; también en hardware sin GPU dedicada.
- Opciones de despliegue: runtime LiteRT/TFLite (Android, iOS, Linux, web mediante delegados compatibles); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Voice Flow Moonshine Tiny LiteRT (este) | no disponible (tiny) | no disponible | en | MIT | LiteRT/TFLite |
| Moonshine Tiny (original) | no disponible (tiny) | no disponible | en | MIT | safetensors/PyTorch |
| Whisper Tiny | ~39 M | 30 s de audio | multilingue | MIT | safetensors, GGUF, etc. |
| Whisper Base | ~74 M | 30 s de audio | multilingue | MIT | safetensors, GGUF, etc. |

La comparación con Whisper se ofrece como referencia de categoría (ASR de tamano reducido); los datos de parametros de Whisper son ampliamente conocidos, mientras que la cifra exacta de Moonshine Tiny no se detalla en la informacion disponible. La ventaja diferencial de este artefacto es el formato LiteRT listo para edge, no un mejor rendimiento ASR.

## Limitaciones y advertencias

- Solo soporta inglés; no es adecuado para transcripción multilingüe.
- Al ser un modelo "tiny", la precisión en audio con ruido, acentos marcados o vocabulario técnico será inferior a la de modelos mayores.
- Riesgo de errores de transcripción y alucinaciones en segmentos de audio ambiguos o silenciosos, comportamiento típico de modelos ASR pequeños.
- No se documentan sesgos específicos, pero al derivar de un modelo entrenado con datos no detallados en esta ficha, pueden existir sesgos de acento y dominio.
- La licencia MIT permite uso comercial, pero conviene verificar la procedencia exacta de los artefactos LiteRT (provenance.json) antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes; es un artefacto reciente y sin validación comunitaria, por lo que se recomienda evaluar su calidad antes de usarlo en producción.
- No es un modelo de lenguaje: no admite prompts de texto libre, tool calling ni generación más allá de la transcripción.

## Enlaces

- Hugging Face: https://huggingface.co/sangwan001/voice-flow-moonshine-tiny-litert
- Modelo base (Moonshine Tiny): https://huggingface.co/UsefulSensors/moonshine-tiny
- Conversos LiteRT de Moonshine Tiny: https://huggingface.co/litert-community/moonshine-tiny
- Model card de Moonshine AI: https://huggingface.co/UsefulSensors/moonshine-tiny/blob/390624ed33d594443aa4aa221f5b9f283b545b5a/README.md
- Model card de LiteRT Community: https://huggingface.co/litert-community/moonshine-tiny/blob/152d4b5527c532b79cf264a6cf414b7a07978c0b/README.md
