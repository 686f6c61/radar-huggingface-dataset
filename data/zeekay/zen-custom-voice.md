# zeekay/zen-custom-voice

## Resumen

Zen Custom Voice es un modelo de síntesis de voz (text-to-speech) de pesos abiertos con capacidad de adaptación de voz personalizada en modo zero-shot. Lo desarrollan Hanzo AI, Inc. y Zoo Labs Foundation como parte de la suite de especialistas independientes Zen LM, y esta ficha concreta corresponde a un fork de investigación personal de Zach Kelling (zeekay) derivado del modelo maestro `zenlm/zen-custom-voice`.

El modelo resuelve el problema de generar habla con una identidad vocal personalizada sin necesidad de entrenamiento específico por voz, lo que lo hace adecuado para clonación de voz y despliegues de TTS con voces propias. Según los metadatos del Hub, cuenta con 1.916.676.352 parámetros y un repositorio de 4,5 GB en formato safetensors, y se distribuye bajo licencia Apache-2.0 para uso comercial.

Es relevante ahora porque amplía el ecosistema de TTS abierto con una alternativa de licencia permisiva, integrada en la librería `transformers` y compatible con endpoints, orientada a idiomas inglés y chino. La model card no detalla la longitud de contexto ni los datos de entrenamiento, por lo que varios apartados técnicos quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetada como `qwen3_tts` en los tags del Hub; no se detalla la arquitectura interna) |
| Parametros totales | 1.916.676.352 (1,92 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria / runtime | transformers |
| Pipeline | text-to-speech |
| Tamano del repositorio | 4,5 GB |
| Modelo base | zenlm/zen-custom-voice (finetune) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna más allá de la etiqueta `qwen3_tts` asociada al pipeline de síntesis de voz y del uso de la librería `transformers`. El modelo tiene 1,92 mil millones de parámetros y se distribuye en safetensors, con un tamaño de repositorio de 4,5 GB. No se especifica si emplea un transformer puro, un diseño híbrido ni detalles de decodificación.

Tampoco se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas concretas. La model card únicamente indica que se trata de un finetune derivado del modelo canónico `zenlm/zen-custom-voice`, con enfásis en clonación de voz zero-shot, y menciona la etiqueta "12hz" en los tags, sin explicar su significado técnico. Todos estos puntos deben considerarse no disponibles.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés y chino.
- Clonación de voz zero-shot: adaptación a una voz personalizada sin entrenamiento adicional según la model card.
- Generación de voz personalizada ("custom voice"), orientada a identidades vocales propias.
- Integración con la librería `transformers` y compatibilidad con endpoints.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No se documenta un modo de pensamiento ni etiquetas think.

## Casos de uso

- Audiolibros y narración: el modelo puede sintetizar texto largo en inglés o chino con una voz personalizada clonada en zero-shot, útil para producir narraciones con identidad vocal consistente sin entrenar un modelo por voz.
- Asistentes de voz con marca propia: permite generar respuestas habladas con una voz corporativa concreta, integrando el modelo vía `transformers` o endpoints en un backend de atención al cliente.
- Accesibilidad y lectura de contenidos: conversión de artículos, documentación o correos a audio con una voz elegida por el usuario, aprovechando la clonación zero-shot para personalizar la experiencia.
- Localización de contenido multimedia: doblaje o locución en inglés y chino reutilizando una misma identidad vocal entre distintos materiales, reduciendo el coste de grabación.
- Prototipado de productos de voz: desarrolladores que necesitan evaluar rápidamente un TTS con voz propia pueden desplegar el modelo con la licencia Apache-2.0 y sustituir la voz de referencia sin reentrenar.
- Generación de avisos y notificaciones habladas: síntesis de mensajes cortos en aplicaciones, IVR o sistemas de alertas, donde el tamaño de 1,92 mil millones de parámetros permite despliegue en infraestructura moderada.
- Investigación en clonación de voz: base de pesos abiertos para experimentar con adaptación zero-shot y comparar con otros sistemas de TTS bajo una licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,92 mil millones de parámetros y pesos safetensors de 4,5 GB en el repositorio, el modelo completo en precisión de 16 bits requiere del orden de 4 GB de VRAM solo para pesos, más memoria para activaciones y estado de decodificación de audio (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamaño, cabría esperar funcionamiento en GPU de consumo de gama alta (por ejemplo, RTX 4090) y en GPU de datacenter (A100, H100), pero el autor no publica requisitos.
- Compatibilidad con GPU de consumo: probable por el tamaño de parámetros, aunque no está confirmada en la documentación.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles según los tags; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeekay/zen-custom-voice | 1,92 mil millones | no disponible | no disponible | Apache-2.0 | Hugging Face (fork de investigación) |
| zenlm/zen-custom-voice | no disponible en esta ficha | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo canónico) |
| zenlm/zen-tts-1.7b | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face (mencionado en la model card) |
| zenlm/zen-tts-0.6b | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face (mencionado en la model card) |
| zenlm/zen-voice-design | no disponible en esta ficha | no disponible | no disponible | no disponible | Hugging Face (mencionado en la model card) |

La model card cita los modelos Zen TTS 1.7B, Zen TTS 0.6B y Zen Voice Design como parte de la misma suite de audio. No se dispone de datos de parámetros, contexto ni benchmarks de esos modelos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta sesgos de voz, acento ni género.
- Riesgo de alucinación: en TTS el riesgo se traduce en pronunciación incorrecta o artefactos de audio; no se documenta evaluación al respecto.
- Limitaciones de idioma: solo se declaran inglés y chino; el rendimiento en otros idiomas no está soportado ni documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio. La clonación de voz plantea además riesgos legales y éticos por suplantación de identidad que la licencia no cubre.
- Es un fork de investigación personal ("Zach Kelling Research Edition") derivado del modelo canónico; puede no recibir mantenimiento ni actualizaciones y sus resultados pueden diferir del modelo maestro.
- No se documentan requisitos de hardware, cuantizaciones ni benchmarks, lo que dificulta estimar coste y calidad en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen-custom-voice
- Modelo base: https://huggingface.co/zenlm/zen-custom-voice
- Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Blog de Zen LM: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Sitio personal de Zach Kelling: https://zeekay.io
- Blog de Zach Kelling: https://blog.zeekay.io
- Colección Zen TTS: https://huggingface.co/collections/zenlm/zen-3-tts-speech-and-voice-design
- Zen TTS 1.7B: https://huggingface.co/zenlm/zen-tts-1.7b
- Zen TTS 0.6B: https://huggingface.co/zenlm/zen-tts-0.6b
- Zen Voice Design: https://huggingface.co/zenlm/zen-voice-design
