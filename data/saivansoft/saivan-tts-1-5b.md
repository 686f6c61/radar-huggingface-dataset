# saivansoft/saivan-tts-1.5b

## Resumen

saivan-tts-1.5b es un modelo de texto a voz (TTS) desarrollado por saivansoft, construido como un ajuste fino (finetune) del modelo de lenguaje Qwen/Qwen2.5-1.5B. Su propósito es la síntesis de voz con capacidades específicas de clonación de voz y diálogo TTS, con soporte declarado para cantonés (yue) y chino (zh), incluyendo cambio de código (code-switching) entre ambos idiomas.

El modelo se publica en formato safetensors bajo una licencia CC-BY-NC-4.0, lo que restringe su uso a fines no comerciales. Con aproximadamente 1.500 millones de parámetros, se posiciona en la categoría de modelos TTS de tamano medio, heredando la arquitectura transformer de Qwen2.5-1.5B como base.

La relevancia actual del modelo reside en su enfoque en el cantonés y el code-switching yue/zh, un nicho poco cubierto por los sistemas TTS comerciales convencionales. Sin embargo, la información pública disponible es muy limitada: el modelo registra cero descargas y cero likes en el momento de la consulta, y no se han publicado datos detallados sobre arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (finetune de Qwen/Qwen2.5-1.5B) |
| Parametros totales | ~1.500 millones (1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Cantonés (yue), chino (zh); cambio de código yue/zh |
| Licencia | CC-BY-NC-4.0 (uso no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen2.5-1.5B, un transformer decoder-only de aproximadamente 1.500 millones de parámetros, sobre el cual se ha realizado un ajuste fino para tareas de texto a voz. La nomenclatura del tag `saivan_tts` sugiere una arquitectura TTS específica adaptada sobre el backbone del modelo de lenguaje, aunque no se proporcionan detalles técnicos concretos sobre la cabecera de síntesis, el códec de audio, el vocoder ni la representación acústica utilizada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. Los tags indican explícitamente capacidades de clonación de voz y de diálogo TTS (conversación entre múltiples hablantes), pero no se describen los métodos empleados para lograrlas.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto.
- Clonación de voz (voice cloning), según los tags del repositorio.
- Diálogo TTS (dialogue-tts), orientado a conversaciones con múltiples turnos o hablantes.
- Soporte de cantonés (yue) y chino (zh) como idiomas declarados.
- Cambio de código (code-switching) entre cantonés y chino.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso; el modelo está orientado a la tarea TTS, no a tareas de texto generalistas.
- No se documentan capacidades de visión, audio de entrada ni modo thinking.

## Casos de uso

- Síntesis de voz en cantonés para aplicaciones de accesibilidad: el modelo puede generar audio a partir de texto en cantonés, un idioma con menor cobertura que el mandarín, para lectores de pantalla o sistemas de asistencia vocal.
- Asistentes conversacionales de código mixto yue/zh: en regiones donde se alterna cantonés y mandarín en una misma conversación, el modelo puede generar respuestas habladas que reflejen ese cambio de código de forma natural.
- Clonación de voz para personalización de asistentes: mediante la capacidad de voice cloning declarada, se pueden crear voces personalizadas para interfaces conversacionales o personajes.
- Diálogo TTS para entretenimiento y videojuegos: la capacidad dialogue-tts permite generar conversaciones entre múltiples voces para narrativa interactiva o doblaje de contenido corto.
- Generación de locuciones para contenido educativo: producción de material de audio en cantonés para cursos, podcasts o guías, reduciendo la dependencia de grabaciones humanas.
- Prototipado de sistemas de interacción por voz: investigadores pueden usar el modelo como base para experimentar con TTS en cantonés y code-switching antes de optar por soluciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~1.5B parámetros, en precisión de 16 bits (fp16/bf16) se estiman unos 3 GB solo para los pesos; en cuantizaciones de 8 bits o 4 bits, el requisito de memoria para pesos podría reducirse a aproximadamente 1,5-2 GB y 0,8-1 GB respectivamente. No se incluye el coste adicional del códec o vocoder, no documentado.
- GPU recomendadas: no hay información específica del autor; por tamano, cualquier GPU con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060) podría ser suficiente en cuantización int8/int4, aunque no se ha verificado.
- Compatibilidad con GPU de consumo: es plausible en GPU de consumo de gama media por el tamano de 1.5B, pero no está confirmado por el autor.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El formato safetensors sugiere uso con la librería de Transformers, pero no se especifica el pipeline TTS requerido.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos TTS comparables en los datos proporcionados. Los datos disponibles no incluyen benchmarks ni comparaciones con alternativas de síntesis de voz en cantonés o diálogo TTS.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saivan-tts-1.5b | ~1.5B | No disponible | No disponible | CC-BY-NC-4.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas TTS en cantonés | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: restringe el uso comercial. Cualquier despliegue en producto comercial requiere autorización expresa del autor o una licencia distinta.
- Riesgo de alucinación y artefactos: al ser un modelo TTS, existe riesgo de pronunciación incorrecta, omisión de texto o artefactos acústicos, aunque no hay evaluación publicada.
- Cobertura de idiomas limitada: solo se declaran cantonés y chino con code-switching; no hay soporte documentado para otros idiomas, incluido el castellano.
- Sesgos de voz: la clonación de voz puede replicar sesgos o características del dataset de entrenamiento; no se documenta la composición del mismo.
- Privacidad y uso indebido: la capacidad de clonación de voz plantea riesgos de suplantación o uso fraudulento de identidades vocales; no se informa de mecanismos de prevención.
- Estado de validación: el repositorio presenta 0 descargas y 0 likes, y no se han publicado benchmarks, lo que impide verificar la calidad real del modelo.
- Documentación insuficiente: no se detallan requisitos de inferencia, formato de audio de salida, ni código de ejemplo, lo que dificulta su integración en producción.
- Fecha de creación y actualización: el repositorio indica creación el 31 de diciembre de 2026 y no registra actualizaciones posteriores en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/saivansoft/saivan-tts-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
