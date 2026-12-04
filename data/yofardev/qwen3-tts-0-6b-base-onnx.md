# Yofardev/qwen3-tts-0.6b-base-onnx

## Resumen

Qwen3-TTS-12Hz-0.6B-Base es un modelo de síntesis de voz (text-to-speech) desarrollado por el equipo Qwen de Alibaba, publicado bajo licencia Apache-2.0. Esta ficha describe la exportación a ONNX realizada por el usuario Yofardev, que adapta el modelo original para inferencia en dispositivo (on-device) mediante ONNX Runtime, con soporte para Android e iOS. El objetivo es llevar un sistema TTS con clonación de voz a teléfonos móviles sin depender de servicios en la nube.

La exportación incluye versiones cuantizadas en int8 e int4 del componente principal (talker), junto con el predictor de códigos, el vocoder, el codificador de hablante y el codificador de códec, todo empaquetado en un repositorio de 1,6 GB. El modelo cubre diez idiomas (inglés, chino, japonés, coreano, alemán, francés, español, italiano, portugués y ruso) y está pensado para integrarse en la aplicación Flutter `qwen3_tts_flutter`.

La relevancia actual radica en la demanda de TTS local con clonación de voz en movilidad, donde la latencia, la privacidad y el consumo de batería son críticos. Esta exportación permite ejecutar un modelo de 0,6 mil millones de parámetros en hardware móvil, algo que hasta hace poco requería infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (talker de 28 capas + predictor de códigos de 5 capas), con vocoder y codificadores auxiliares |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, int4 (weight-only MatMulNBits) para talker y code predictor; fp16 almacenado y convertido a fp32 en sesión para vocoder y codificadores |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, it, pt, ru |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (int8, int4), q8 para embeddings de texto, binario f32 para embeddings de códec |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-0.6B-Base emplea una arquitectura de tipo transformer con un componente principal denominado talker de 28 capas que genera tokens de códec (codebook 0) y un predictor de códigos de 5 capas que produce los 15 pasos restantes fusionados en un único grafo con muestreo top-k interno. El vocoder decodifica los códigos de habla a 24 kHz con comportamiento causal y admite cualquier número de frames. El codificador de hablante es una red ECAPA-TDNN que calcula el espectrograma mel dentro del grafo, y el codificador de códec es un encoder Mimi con entrada fija de 10 segundos que produce 16 codebooks y embeddings sumados.

La exportación a ONNX no modifica los pesos más allá de la cuantización. Los grafos almacenados en fp16 (vocoder, codificadores, embeddings del predictor de códigos) se convierten a fp32 al crear la sesión de inferencia. Los scripts de exportación y cuantización se encuentran en `tools/export` del repositorio de la aplicación Flutter. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original dentro de la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en diez idiomas.
- Clonación de voz mediante el codificador de hablante ECAPA-TDNN y el codificador de códec Mimi.
- Generación de audio a 24 kHz con decodificación causal y número variable de frames.
- Inferencia en dispositivo (on-device) en Android e iOS mediante ONNX Runtime.
- Integración con Flutter a través del paquete `qwen3_tts_flutter`.
- Soporte de cuantización int8 e int4 para reducir el tamaño y los requisitos de memoria.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso, ya que es un modelo especializado en TTS.
- Capacidades multilingües limitadas a los diez idiomas listados.

## Casos de uso

- Lectura de textos en aplicaciones móviles: el modelo puede convertir artículos, notificaciones o mensajes en voz en el propio dispositivo, sin enviar datos a la nube, gracias a su tamaño de 0,6 mil millones de parámetros y a las cuantizaciones int8 e int4.
- Accesibilidad para personas con discapacidad visual: integración en lectores de pantalla móviles que requieran síntesis de voz local con latencia baja y sin conexión.
- Asistentes de voz sin conexión: el modelo permite generar respuestas habladas en asistentes embebidos en aplicaciones Flutter, manteniendo la privacidad del usuario al no requerir servicios externos.
- Clonación de voz para personalización: el codificador de hablante ECAPA-TDNN y el codificador Mimi permiten generar voces personalizadas a partir de muestras de audio, útil en aplicaciones de audiolibros o contenido educativo.
- Traducción y doblaje en movilidad: con soporte para diez idiomas, el modelo puede emplearse en aplicaciones de doblaje o traducción que necesiten generar audio en el idioma de destino en el dispositivo.
- Prototipado rápido de interfaces de voz: el paquete Flutter y los grafos ONNX facilitan la integración en demos y pruebas de concepto para desarrolladores que evalúan TTS local.
- Sistemas de navegación y conducción: la síntesis local con baja latencia permite dar instrucciones de voz sin depender de conectividad, algo crítico en entornos con cobertura intermitente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,6 GB y las cuantizaciones int8 e int4 reducen el peso del talker y del predictor de códigos, pero no se detallan cifras de memoria en la información proporcionada.
- GPU recomendadas: no disponible; el modelo está orientado a inferencia en CPU móvil mediante ONNX Runtime (Android e iOS).
- Cabe en GPU de consumo: no disponible; el destino principal es hardware móvil, no GPU de escritorio.
- Opciones de despliegue: ONNX Runtime (Android e iOS), paquete Flutter `qwen3_tts_flutter`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yofardev/qwen3-tts-0.6b-base-onnx | 0,6 mil millones | no disponible | 10 | apache-2.0 | Hugging Face (ONNX) |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0,6 mil millones | no disponible | 10 | apache-2.0 | Hugging Face (modelo base) |
| Alternativas TTS ONNX para movil | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos TTS de la misma categoría no está disponible en la información proporcionada. El modelo base Qwen3-TTS-12Hz-0.6B-Base es la referencia directa, y esta exportación añade cuantización y empaquetado para móvil.

## Limitaciones y advertencias

- El repositorio no incluye ninguna voz; el usuario debe aportar muestras de audio para la clonación.
- Los sesgos del modelo base no se detallan en la información proporcionada; al ser un TTS, puede reflejar sesgos de pronunciación o prosodia según el idioma y el hablante.
- Riesgo de alucinación en la síntesis: el modelo puede generar audio ininteligible o incorrecto ante textos fuera de distribución o idiomas no soportados.
- Limitaciones de idioma: solo se soportan los diez idiomas listados; otros idiomas no están cubiertos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de copyright y la atribución al equipo Qwen de Alibaba.
- Caveat para producción: la cuantización int4 puede degradar la calidad de la voz; se recomienda evaluar int8 frente a int4 según el caso de uso.
- El rendimiento en dispositivos móviles concretos no está documentado en la información disponible.

## Enlaces

- [Hugging Face: Yofardev/qwen3-tts-0.6b-base-onnx](https://huggingface.co/Yofardev/qwen3-tts-0.6b-base-onnx)
- [Modelo base: Qwen/Qwen3-TTS-12Hz-0.6B-Base](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base)
- [Repositorio del paquete Flutter qwen3_tts_flutter](https://github.com/YofarDev/qwen3_tts_flutter)
