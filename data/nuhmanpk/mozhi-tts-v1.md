# nuhmanpk/mozhi-tts-v1

## Resumen

Mozhi TTS v1 es un modelo de síntesis de voz (text-to-speech) especializado en malayalam, desarrollado por el usuario nuhmanpk y publicado en Hugging Face. Se trata de un fine-tuning del modelo Kokoro-82M de hexgrad, un modelo TTS ligero de arquitectura StyleTTS2, adaptado específicamente para producir voz natural en malayalam y en manglish (malayalam escrito con alfabeto latino). El modelo está pensado para inferencia en dispositivo (on-device) y en CPU, con vocación de funcionar offline y en tiempo real.

El modelo resuelve un problema concreto: la escasez de sistemas TTS de calidad para malayalam, un idioma con más de 35 millones de hablantes y recursos limitados en el ecosistema open source. Al partir de Kokoro-82M, hereda una arquitectura compacta y eficiente, y se distribuye en formato ONNX para facilitar su despliegue sin dependencias pesadas de GPU. El repositorio ocupa 2,0 GB y acumula 588 descargas y 11 likes en el momento de la consulta.

Es relevante ahora porque combina tres factores poco habituales en TTS de idiomas de bajos recursos: licencia abierta (CC-BY-SA-4.0), acceso a pesos en ONNX y un tamaño que permite ejecución en CPU. El acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (base: hexgrad/Kokoro-82M) |
| Parametros totales | 937.817.577 (según safetensors del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | malayalam (ml), manglish |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (librería transformers; repo de 2,0 GB) |

## Arquitectura y entrenamiento

El modelo se basa en Kokoro-82M, un TTS construido sobre StyleTTS2, una arquitectura que combina un encoder de estilo y un decoder basado en difusión para generar habla expresiva. Kokoro-82M es conocido por su reducido tamaño (82 millones de parámetros en su versión original) y su capacidad de ejecutarse en CPU. Mozhi TTS v1 parte de ese checkpoint y se ajusta finamente para malayalam, si bien el recuento de parámetros del repositorio (937,8 millones según safetensors) es notablemente superior al del modelo base, lo que sugiere que el artefacto publicado incluye componentes adicionales o un empaquetado distinto del checkpoint original.

Los datos de entrenamiento declarados incluyen el dataset nuhmanpk/mozhi-malayalam-speech y el dataset ai4bharat/Rasa, ambos orientados a habla en malayalam. No se especifican en la información disponible el número de horas de audio, la composición exacta del corpus ni si se aplicaron técnicas de RLHF o DPO (poco habituales en TTS). Tampoco se detallan innovaciones técnicas adicionales más allá de la propia arquitectura StyleTTS2 y la optimización para inferencia ONNX en CPU.

## Capacidades

- Síntesis de voz (text-to-speech) en malayalam a partir de texto de entrada.
- Soporte de manglish: entrada en alfabeto latino que representa malayalam hablado.
- Generación de voz expresiva, heredada del modelado de estilo de StyleTTS2.
- Inferencia on-device y offline, sin necesidad de conexión a servicios en la nube.
- Ejecución en CPU con vocación de tiempo real.
- Orientado a voice-over y doblaje de contenido.
- No se documentan capacidades de clonación de voz, control de emoción por prompt ni tool calling (no aplica a un modelo TTS).

## Casos de uso

- Voice-over para vídeos en malayalam: el modelo genera narración a partir de guiones de texto, adecuado para creadores de contenido que necesitan voces en malayalam sin depender de servicios cloud.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla que conviertan texto en malayalam a voz en tiempo real, aprovechando la ejecución en CPU y offline.
- Asistentes de voz locales: despliegue en dispositivos de bajos recursos o entornos sin conectividad, donde la inferencia on-device evita latencia de red y problemas de privacidad.
- Doblaje y localización de contenido educativo: conversión de material formativo escrito en malayalam a audio para plataformas de e-learning.
- Audiolibros y podcasts automatizados: generación de narraciones largas en malayalam con una voz consistente, procesando el texto por fragmentos.
- Sistemas de anuncios y megafonía: generación de avisos pregrabados en malayalam para transporte público, comercios o eventos, donde el coste de un TTS local es marginal.
- Prototipado de aplicaciones de voz para el mercado de Kerala: los desarrolladores pueden integrar el modelo vía ONNX en aplicaciones móviles o de escritorio sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ejecutarse en ONNX y estar orientado a CPU, no requiere GPU dedicada.
- GPU recomendadas: no disponibles; el modelo está diseñado para CPU y no se documentan requisitos de GPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el enfoque on-device y el tamaño del repo (2,0 GB), aunque no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime (formato principal del repo), con integración vía la librería transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a TTS en la mayoría de casos).
- Latencia y throughput estimados: no disponibles; el modelo se promociona como apto para tiempo real en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Mozhi TTS v1 | 937,8 M (según safetensors) | malayalam, manglish | ONNX | CC-BY-SA-4.0 | TTS on-device en CPU |
| hexgrad/Kokoro-82M | 82 M | inglés y otros | PyTorch/ONNX | Apache-2.0 (según model card del base) | TTS ligero multilingüe |
| ai4bharat IndicTTS (familia) | no disponible | varios idiomas índicos | no disponible | no disponible | TTS para lenguas de la India |

La comparación directa con alternativas específicas de malayalam no está disponible en la información proporcionada. Frente a su modelo base Kokoro-82M, Mozhi TTS v1 añade cobertura de malayalam y manglish a costa de un artefacto de mayor tamaño y una licencia más restrictiva (CC-BY-SA-4.0 frente a la licencia del base).

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatización de despliegues.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribución y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios que no quieran abrir su código o sus derivados.
- Cobertura lingüística limitada a malayalam y manglish; no se documenta soporte para otros idiomas.
- Riesgo de alucinación en TTS: puede producir pronunciaciones incorrectas o artefactos en palabras poco frecuentes, nombres propios o números, algo habitual en modelos ajustados con corpus limitados.
- Sesgos potenciales derivados de los datasets de entrenamiento (nuhmanpk/mozhi-malayalam-speech y ai4bharat/Rasa): la voz generada puede reflejar el acento, género o registro predominante en el corpus.
- No se documentan mecanismos de control de emoción, velocidad o clonación de voz, lo que limita la expresividad controlable.
- El recuento de parámetros del repo (937,8 M) difiere notablemente del modelo base (82 M), sin que la información disponible explique la causa; conviene verificar el artefacto antes de integrarlo en producción.
- No hay benchmarks publicados que permitan evaluar la calidad objetiva frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nuhmanpk/mozhi-tts-v1
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Dataset de entrenamiento: https://huggingface.co/datasets/nuhmanpk/mozhi-malayalam-speech
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4bharat/Rasa
