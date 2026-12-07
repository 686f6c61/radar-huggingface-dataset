# Richopera/Shimeng-rvc-v2

## Resumen
Shimeng-rvc-v2 es un modelo de conversión de voz (voice conversion, no text-to-speech) entrenado con la arquitectura RVC v2 sobre la herramienta Applio. Lo desarrolla el usuario Richopera y reproduce el timbre de Shimeng (诗萌), personaje de los videojuegos *Transparent Her* y *妹控计划*, con la voz en chino de la actriz 可可味 kokomi. Convierte una grabación vocal existente (canto o habla) al timbre de Shimeng manteniendo la interpretación original.

El modelo parte de los pesos preentrenados oficiales de RVC v2 y se ha afinado con 389,4 minutos de audio (5.462 archivos fuente, 10.999 segmentos tras el troceado) durante 200 épocas y 275.000 pasos con batch size 8. Emplea RMVPE para la extracción de tono y ContentVec para las características de contenido, con un generador HiFi-GAN a 40 kHz.

Es relevante para quien necesite hacer covers cantados o doblaje de personaje con una calidad de timbre concreta y un ecosistema de inferencia ligero (Applio, RVC). El repositorio ocupa 4,6 GB e incluye 20 checkpoints y dos índices de recuperación de características (completo y comprimido).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 con generador HiFi-GAN a 40 kHz; extractor de tono RMVPE y características de contenido ContentVec |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo audio-audio, no secuencial de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen checkpoints .pth en precisión de entrenamiento) |
| Idiomas soportados | chino (zh) |
| Licencia | richopera-voice-model-license-v2.0 (etiquetada como "other") |
| Formato de pesos | .pth (checkpoints) e índices .index (completo de 3,45 GB y comprimido de 31,6 MB) |

## Arquitectura y entrenamiento
Se trata de un modelo de conversión de voz basado en RVC v2, una arquitectura que separa contenido y timbre: ContentVec extrae representaciones lingüísticas independientes del hablante, RMVPE estima el contorno de tono (F0) y un decoder HiFi-GAN a 40 kHz sintetiza la onda con el timbre objetivo. El índice de recuperación de características (feature retrieval) actúa como memoria de timbre durante la inferencia, mezclando frames del dataset de entrenamiento con los del audio de entrada.

El entrenamiento se realizó con Applio sobre los pesos preentrenados oficiales de RVC v2, durante 200 épocas y 275.000 pasos con batch size 8, el 17 de octubre de 2026. El dataset (Richopera/Shimeng-voice) consta de 5.462 archivos y 389,4 minutos de grabaciones de alta calidad recopiladas por jugadores, con material abundante de canto (temas de apertura y cierre, canciones insertadas y bandas sonoras), filtrado para excluir clips con reverberación excesiva. La mediana de tono del audio de entrenamiento es de 334 Hz (percentiles 10 y 90: 248 Hz y 459 Hz), lo que indica un registro alto. No se documenta uso de RLHF ni DPO, algo esperable en este tipo de modelos.

## Capacidades
- Conversión de voz cantada (singing voice conversion) preservando la interpretación, el tempo y la letra del audio original.
- Conversión de voz hablada al timbre de Shimeng.
- Extracción de tono robusta mediante RMVPE, con control de desplazamiento de tono en semitonos.
- Ajuste de formantes (formant shifting) y división de audio para grabaciones largas.
- Selección entre 20 checkpoints (de 10e a 200e) para equilibrar calidad y artefactos.
- Dos modos de índice: completo (máxima calidad) y comprimido (carga rápida con 10.000 centroides).
- No soporta tool calling, agentes ni generación de texto: es exclusivamente audio-a-audio.
- Idioma de trabajo: chino; no se documenta soporte multilingüe.

## Casos de uso
- Covers musicales de aficionados: se extrae la pista vocal con UVR o MSST y se convierte al timbre de Shimeng, manteniendo la interpretación original; el modelo está entrenado específicamente con material cantado.
- Doblaje de personaje en proyectos fan: para mods o vídeos de *Transparent Her* o *妹控计划*, se convierte la voz de un actor al timbre del personaje con coherencia de registro gracias al ajuste de tono.
- Producción de contenido para redes: creadores que quieran publicar versiones cantadas con una voz de personaje concreta pueden generar clips cortos con el checkpoint 150e o 200e y el índice completo.
- Pruebas de preproducción de audio: comparar rápidamente cómo suena una melodía con distintos timbres antes de contratar a un cantante o sintetizador vocal.
- Investigación en conversión de voz: el par de índices (completo frente a comprimido) y los 20 checkpoints permiten estudiar el compromiso entre calidad, artefactos y latencia de carga.
- Integración en pipelines de Applio: automatizar la conversión por lotes de stems vocales en un flujo de postproducción musical, usando RMVPE y una ratio de búsqueda de 0,75 como punto de partida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de entrenamiento (200 épocas, 275.000 pasos, pérdida mínima en 176e) y la distribución de tono del dataset, sin comparaciones objetivas tipo MCD, MOS o similitud de hablante.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; los checkpoints individuales pesan unos 55 MB, por lo que la carga del modelo es ligera y el cuello de botella suele ser el índice completo de 3,45 GB si se mantiene en memoria.
- GPU recomendadas: no especificadas; por el tamaño de los pesos, cualquier GPU consumer con suficiente memoria para el índice debería bastar. Se recomienda priorizar VRAM para el índice completo.
- Cabe en GPU consumer: previsiblemente sí, aunque no se documenta la VRAM exacta necesaria con el índice completo.
- Opciones de despliegue: Applio (WebUI oficial) es el método documentado; RVC v2 es compatible con otros frontends del ecosistema RVC, aunque no se confirman en la información disponible.
- Latencia y throughput: no disponibles. El índice comprimido (31,6 MB) reduce el tiempo de carga frente al completo (3,45 GB), a costa de posibles artefactos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano repo | Contexto/idioma | Licencia | Notas |
|---|---|---|---|---|---|
| Richopera/Shimeng-rvc-v2 | RVC v2, conversión de voz | 4,6 GB | chino | richopera-voice-model-license-v2.0 | 20 checkpoints, índice completo y comprimido |
| Richopera/Shimeng-gpt-sovits-v2proplus | GPT-SoVITS, text-to-speech | no disponible | chino | no disponible | Genera habla desde texto; misma voz, tarea distinta |
| IAHispano/Applio (base) | Framework RVC | no disponible | multilingüe según dataset | no disponible | Herramienta de entrenamiento e inferencia, no un modelo de voz concreto |

La comparación directa con otros modelos RVC de personajes no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Es conversión de voz, no text-to-speech: requiere un audio vocal de entrada; para generar habla desde texto hace falta el modelo GPT-SoVITS del mismo autor.
- El audio de entrada debe ser una pista vocal aislada y seca; una mezcla con acompañamiento produce resultados notablemente peores.
- El registro de entrenamiento es alto (mediana de 334 Hz); las notas graves pueden sonar apagadas o chirriantes y las agudas tensas o zumbantes, por lo que conviene ajustar el tono en pasos de 1-2 semitonos y no aplicar +12 por defecto.
- El índice comprimido puede introducir más artefactos en transiciones; solo debe cargarse un índice a la vez.
- La selección de checkpoint por pérdida de entrenamiento no es fiable; el autor recomienda comparar 200e y 150e a oído.
- Riesgo de alucinación no aplica en el sentido textual, pero sí de artefactos acústicos y pérdida de naturalidad en entradas ruidosas o con reverberación.
- Idioma limitado al chino; no se documenta soporte para otras lenguas.
- Licencia "other" (richopera-voice-model-license-v2.0): es imprescindible revisar LICENSE.md antes de cualquier uso comercial, ya que las condiciones no están resumidas en la información disponible.
- La voz reproduce a un personaje de videojuego y a una actriz real (可可味 kokomi); el uso comercial o difamatorio puede vulnerar derechos de imagen y de propiedad intelectual.
- Solo 70 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Richopera/Shimeng-rvc-v2
- Modelo GPT-SoVITS del mismo autor: https://huggingface.co/Richopera/Shimeng-gpt-sovits-v2proplus
- Dataset de voz: https://huggingface.co/datasets/Richopera/Shimeng-voice
- Applio (herramienta de entrenamiento e inferencia): https://github.com/IAHispano/Applio
- Modelo base en Hugging Face: https://huggingface.co/IAHispano/Applio
- *Transparent Her* en Steam: https://store.steampowered.com/app/3021350
- *妹控计划* en Steam: https://store.steampowered.com/app/4169160/
