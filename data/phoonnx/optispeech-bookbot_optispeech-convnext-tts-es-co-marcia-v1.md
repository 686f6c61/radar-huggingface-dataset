# Phoonnx/optispeech-bookbot_OptiSpeech-ConvNext-TTS-es-CO-Marcia-v1

## Resumen

OptiSpeech-ConvNext-TTS-es-CO-Marcia-v1 es un modelo de síntesis de voz (text-to-speech) de la familia OptiSpeech, desarrollado originalmente por bookbot y empaquetado por Phoonnx para su librería de inferencia ONNX homónima. El modelo convierte texto en audio con una voz concreta identificada como "Marcia", asociada a la variante dialectal del español de Colombia (es-CO). Su propósito es ofrecer una voz TTS ligera y ejecutable en local dentro del ecosistema phoonnx, que da soporte tanto a Python como a OVOS (Open Voice OS).

El modelo se distribuye como un artefacto ONNX de aproximadamente 0,1 GB, lo que lo sitúa en la categoría de TTS compactos aptos para despliegue en CPU y dispositivos de bajos recursos. La arquitectura subyacente es OptiSpeech con bloques ConvNext, una combinación orientada a síntesis neuronal eficiente. No se dispone de información pública sobre el número de parámetros, la longitud de contexto textual ni el volumen de datos de entrenamiento.

La relevancia actual del modelo radica en su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, y en su formato ONNX, que facilita la integración en pipelines de producción sin dependencias de frameworks pesados. No obstante, la documentación disponible es mínima y no se han publicado benchmarks objetivos de calidad de síntesis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OptiSpeech con bloques ConvNext |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | es-CO (español de Colombia) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

OptiSpeech es una arquitectura de síntesis de voz neuronal que combina componentes convolucionales tipo ConvNext con módulos de modelado acústico, según se desprende del nombre del modelo y de la colección OptiSpeech publicada por Phoonnx. El modelo empaquetado es una conversión a ONNX del checkpoint original de bookbot, por lo que la arquitectura interna no se modifica, solo el formato de serialización para inferencia.

No se dispone de información sobre el corpus de entrenamiento, el número de horas de audio, la composición del dataset ni si se aplicaron técnicas de alineamiento forzado, RLHF o ajuste fino perceptual. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La model card únicamente indica el idioma (es-CO) extraído de la configuración del propio modelo y remite al repositorio upstream para más detalles.

## Capacidades

- Síntesis de voz a partir de texto en español de Colombia (es-CO) con una voz femenina identificada como "Marcia".
- Generación de audio en formato ONNX ejecutable mediante la librería phoonnx, tanto en Python como en OVOS.
- Integración con scriptconv para normalización de texto, conversión de script y fonemización previa a la síntesis.
- Ejecución local sin dependencias de servicios en la nube.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio de entrada.
- Capacidad multilingüe limitada al español de Colombia; no se documentan otras variantes.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra directamente en el ecosistema Open Voice OS a través de phoonnx, permitiendo respuestas habladas en español colombiano en dispositivos domésticos sin conexión.
- Lectura de textos largos en aplicaciones de accesibilidad: al ser un TTS ligero (0,1 GB), puede ejecutarse en lectores de pantalla o aplicaciones para personas con discapacidad visual en hardware modesto.
- Generación de audiolibros y pódcast automatizados: la voz "Marcia" permite narrar contenido en español de Colombia con una identidad vocal consistente a lo largo de múltiples fragmentos.
- Sistemas de megafonía y anuncios en comercios: despliegue en dispositivos embebidos con CPU para anuncios pregrabados o dinámicos en español colombiano.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz TTS local para pruebas de UX pueden usar el modelo sin coste de API ni latencia de red.
- Integración en pipelines de doblaje o localización: combinado con scriptconv para normalización, puede generar pistas de voz para contenido dirigido al mercado colombiano.
- Educación y aprendizaje de idiomas: reproducción de frases en español de Colombia para materiales didácticos o ejercicios de pronunciación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un artefacto ONNX de 0,1 GB, la huella de memoria es muy reducida y probablemente inferior a 1 GB en RAM.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: sí, con total seguridad dado el tamaño del repositorio (0,1 GB), aunque no se documentan requisitos oficiales.
- Opciones de despliegue: phoonnx (Python y OVOS) con ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|
| OptiSpeech-ConvNext-TTS-es-CO-Marcia-v1 (este) | OptiSpeech + ConvNext | es-CO | Apache 2.0 | ONNX | 0,1 GB |
| bookbot/OptiSpeech-ConvNext-TTS-es-CO-Marcia-v1 (upstream) | OptiSpeech + ConvNext | es-CO | Apache 2.0 | no disponible | no disponible |
| Otros modelos de la colección OptiSpeech de Phoonnx | OptiSpeech | varias | Apache 2.0 (según modelo) | ONNX | variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un TTS entrenado presumiblemente con una única voz, puede presentar limitaciones de expresividad y naturalidad fuera del dominio de entrenamiento.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede producir artefactos acústicos, pronunciaciones incorrectas o ruido en palabras fuera del vocabulario o en nombres propios.
- Limitación de idioma: solo se declara es-CO; no se garantiza un comportamiento correcto en otras variantes del español ni en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento originales de bookbot, no documentados en esta ficha.
- El índice de voces de phoonnx no lista una voz para este modelo, lo que puede complicar su descubrimiento y uso automatizado dentro de la librería.
- No se documentan requisitos de hardware ni latencias, por lo que la planificación de producción requiere pruebas empíricas propias.
- El modelo fue creado y actualizado en noviembre de 2026 según los metadatos; verificar la vigencia y el soporte del repositorio upstream.

## Enlaces

- [Hugging Face: Phoonnx/optispeech-bookbot_OptiSpeech-ConvNext-TTS-es-CO-Marcia-v1](https://huggingface.co/Phoonnx/optispeech-bookbot_OptiSpeech-ConvNext-TTS-es-CO-Marcia-v1)
- [Modelo upstream: bookbot/OptiSpeech-ConvNext-TTS-es-CO-Marcia-v1](https://huggingface.co/bookbot/OptiSpeech-ConvNext-TTS-es-CO-Marcia-v1)
- [Colección OptiSpeech de Phoonnx](https://huggingface.co/collections/Phoonnx/optispeech-6af8ea9492a4f8f4e0f1cf30)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
