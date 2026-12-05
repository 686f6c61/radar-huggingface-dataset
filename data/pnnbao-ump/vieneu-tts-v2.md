# pnnbao-ump/VieNeu-TTS-v2

## Resumen

VieNeu-TTS-v2 es un modelo de síntesis de voz (text-to-speech) centrado en vietnamita e inglés, desarrollado por Phạm Nguyễn Ngọc Bảo bajo el identificador pnnbao-ump. Resuelve el problema de generar habla bilingüe natural con cambio de código (code-switching) entre vietnamita e inglés dentro de una misma frase, además de permitir clonación de voz instantánea con muestras de 3 a 5 segundos y síntesis multi-hablante para guiones tipo pódcast.

El modelo tiene 293.666.816 parámetros (aproximadamente 0,3B), se distribuye en safetensors y GGUF, y está construido sobre una base Qwen3 según las etiquetas del repositorio. Se entrenó con más de 10.000 horas de datos bilingües del dataset pnnbao-ump/VieNeu-TTS-10k-ENVI. La licencia es Apache 2.0, lo que facilita su uso comercial.

Es relevante ahora porque cubre un nicho poco atendido: TTS de alta calidad para vietnamita con integración natural del inglés, orientado a pódcasts, lectura de libros y chatbots en tiempo real. No obstante, el autor ha marcado esta versión como obsoleta y recomienda migrar a VieNeu-TTS-v3 Turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3 (según etiquetas del repositorio); detalles internos no disponibles |
| Parametros totales | 293.666.816 (≈0,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variante Turbo optimizada para CPU); otras cuantizaciones no disponibles |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se apoya en una arquitectura derivada de Qwen3, con un total de 293,7 millones de parámetros. El repositorio incluye pesos en safetensors y una variante GGUF destinada a despliegue en CPU con baja latencia (VieNeu-TTS-v2-Turbo). No se detallan en la model card el número exacto de capas, la dimensión oculta ni el mecanismo de atención empleado.

El entrenamiento se realizó sobre más de 10.000 horas de datos bilingües vietnamita-inglés procedentes del dataset pnnbao-ump/VieNeu-TTS-10k-ENVI. La model card menciona soporte para conversaciones multi-hablante con matices emocionales y code-switching de alta calidad. No se especifica si hubo fases de RLHF o DPO, ni la composición exacta del dataset más allá del nombre y el volumen. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz (text-to-speech) en vietnamita e inglés con calidad orientada a contenido largo.
- Cambio de código (code-switching) fluido: integración de fragmentos en inglés dentro de oraciones en vietnamita.
- Clonación de voz instantánea a partir de 3 a 5 segundos de audio de referencia.
- Síntesis multi-hablante para guiones tipo pódcast, con voces diferenciadas y matices emocionales.
- Modos de emoción configurables: "natural" (conversacional) y "storytelling" (narración).
- Voces predefinidas seleccionables mediante API (por ejemplo, la voz femenina del norte "Trúc Ly").
- SDK de Python (`vieneu`) con modos local y remoto.
- Despliegue como servidor API compatible con endpoints, con soporte de LMDeploy y Docker.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Producción de pódcasts bilingües: el modelo permite generar guiones multi-hablante con voces distintas y cambio natural entre vietnamita e inglés, adecuado para programas dirigidos a audiencias vietnamitas con terminología técnica en inglés.
- Audiolibros y lectura de textos largos: la variante de 0,3B está optimizada para contenido de formato largo, de modo que se puede narrar un libro completo manteniendo consistencia de voz entre capítulos.
- Clonación de voz para accesibilidad: con 3-5 segundos de audio de referencia se puede recrear la voz de un usuario para convertir texto en habla personalizada en aplicaciones de lectura asistida.
- Chatbots de voz en tiempo real: la variante Turbo en GGUF permite inferencia en CPU con baja latencia, útil para asistentes conversacionales desplegados sin GPU.
- Localización de contenido educativo: traducción y doblaje de material formativo del inglés al vietnamita conservando términos técnicos en su idioma original gracias al code-switching.
- Integración en pipelines de medios: el servidor API con Docker y LMDeploy permite conectar el TTS a flujos automatizados de generación de audio para vídeos, cursos o anuncios.
- Prototipado rápido en investigación: el SDK `vieneu` y el modo remoto facilitan experimentar con síntesis y clonación sin cargar modelos pesados localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 293,7M de parámetros, la inferencia en precisión completa requiere del orden de 1-2 GB, y menos de 1 GB en cuantización GGUF.
- GPU recomendadas: no especificadas en la model card; por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) debería ser suficiente para el modelo completo.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPUs con al menos 2 GB de VRAM; la variante Turbo está pensada para CPU.
- Opciones de despliegue: SDK `vieneu` (local y remoto), servidor Docker con LMDeploy, Web UI (`vieneu-web`), GGUF para CPU.
- Latencia y throughput: no disponibles; la model card solo indica que la variante Turbo está optimizada para "ultra-low latency" en CPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el autor: recomienda migrar a VieNeu-TTS-v3 Turbo, que ofrece audio a 48 kHz, clonación instantánea y tiempo real en CPU.
- Cobertura lingüística limitada a vietnamita e inglés; no se documenta soporte de otros idiomas.
- No se especifican la longitud de contexto ni los límites de texto por inferencia.
- Riesgo de alucinación en la prosodia o pronunciación de términos poco frecuentes, especialmente en code-switching; no cuantificado.
- No se documentan sesgos de género, acento o dialecto; las voces predefinidas parecen centradas en variantes del norte de Vietnam.
- La clonación de voz plantea riesgos éticos y legales (suplantación, deepfakes); la licencia Apache 2.0 no impone restricciones de uso, por lo que la responsabilidad recae en el implementador.
- Dependencia del SDK `vieneu` y de un servidor LMDeploy para el modo remoto; en Windows se requieren índices de paquetes adicionales para evitar errores de compilación de llama-cpp.
- No hay datos publicados de benchmarks que permitan validar la calidad objetiva frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v2
- Repositorio GitHub: https://github.com/pnnbao97/VieNeu-TTS
- Versión recomendada (v3 Turbo): https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/pnnbao-ump/VieNeu-TTS-10k-ENVI
- Discord del proyecto: https://discord.gg/yJt8kzjzWZ
- Apoyo al proyecto: https://buymeacoffee.com/pnnbao
