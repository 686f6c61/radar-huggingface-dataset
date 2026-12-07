# Richopera/LiangZhirou-rvc-v2

## Resumen

LiangZhirou-rvc-v2 es un modelo de conversión de voz (voice conversion, no text-to-speech) entrenado con la arquitectura RVC v2 a 40 kHz sobre pesos preentrenados oficiales, usando Applio como software de entrenamiento. Lo desarrolla el usuario Richopera y reproduce el timbre de Liang Zhirou (梁芷柔), personaje del videojuego *Migrant*, con la voz en chino de 酒儿. El modelo toma una grabación vocal existente (canto o habla) y transforma su timbre, manteniendo el contenido lingüístico y la interpretación original.

El interés técnico reside en su especialización: aproximadamente el 2 % de los segmentos de entrenamiento provienen de la canción temática del juego, lo que según el autor mejora las notas sostenidas y las transiciones con vocal runs. El conjunto de entrenamiento total es de 110,9 minutos (1.820 archivos fuente, 3.493 segmentos tras el corte), con 200 épocas y 87.200 pasos a batch size 8. Emplea RMVPE para extracción de pitch y ContentVec para características de contenido.

El repositorio pesa 2,2 GB e incluye 20 checkpoints (uno cada 10 épocas) y dos índices de recuperación de características: uno completo de 1,04 GB (328.009 frames) y uno comprimido de 31,6 MB con 10.000 centroides. La licencia es propietaria (`richopera-voice-model-license-v2.0`), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2, 40 kHz, vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo audio-audio, no secuencial) |
| Tipos de cuantizacion | no disponible (pesos .pth de ~55 MB por checkpoint) |
| Idiomas soportados | chino (zh) |
| Licencia | richopera-voice-model-license-v2.0 (propietaria, etiquetada como "other") |
| Formato de pesos | .pth (checkpoints) + .index (índices FAISS de recuperación de características) |
| Extraccion de pitch | RMVPE |
| Caracteristicas de contenido | ContentVec |
| Frecuencia de muestreo | 40 kHz |
| Entrenamiento | 200 epocas, 87.200 pasos, batch size 8 |
| Datos de entrenamiento | 1.820 archivos, 110,9 minutos, 3.493 segmentos |
| Fecha de entrenamiento | 19 de septiembre de 2026 |
| Version | v1.0.0 |
| Tamano del repositorio | 2,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RVC v2 (Retrieval-based Voice Conversion), que combina un extractor de características de contenido (ContentVec) con un codificador de pitch basado en RMVPE y un decoder con vocoder HiFi-GAN a 40 kHz. La conversión se apoya en un índice de recuperación de características que empareja los frames de entrada con vecinos del espacio de entrenamiento, lo que preserva el timbre objetivo. Se parte de los pesos preentrenados oficiales de RVC v2 y se hace fine-tuning con Applio.

El entrenamiento se realizó sobre 110,9 minutos de audio (1.820 archivos fuente) segmentados en 3.493 fragmentos, durante 200 épocas y 87.200 pasos con batch size 8. Cerca del 2 % de los segmentos proceden de la canción temática del juego, cantada por 酒儿, una decisión deliberada para mejorar el rendimiento en canto sostenido. El pitch mediano del audio de entrenamiento es de 247 Hz, con percentiles 10 y 90 de 185 Hz y 364 Hz medidos frame a frame con RMVPE. No se documenta uso de RLHF ni DPO, algo esperable en un modelo de conversión de voz.

## Capacidades

- Conversión de voz cantada y hablada: transforma el timbre de una grabación vocal existente al de Liang Zhirou.
- Conversión sobre pista vocal aislada: recomendado para covers, con extracción previa del stem vocal mediante UVR o MSST.
- Control de pitch por semitonos: permite ajustar el registro de la fuente para evitar notas apagadas o tensas.
- Dos modos de índice: índice completo (mayor calidad) e índice comprimido (carga más rápida, más artefactos).
- 20 checkpoints intermedios: permite elegir el punto de entrenamiento óptimo por canción (el autor sugiere comparar 200e y 150e).
- Procesamiento de audio largo: opción de división de audio (Split Audio) para grabaciones extensas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo de texto a voz: no genera habla a partir de texto.

## Casos de uso

- Producción de song covers: se extrae el stem vocal de una canción con UVR o MSST, se pasa por el modelo con el checkpoint e índice adecuados y se ajusta el pitch en semitonos; el resultado es una versión con el timbre de Liang Zhirou manteniendo la interpretación original.
- Doblaje amateur de contenido del juego *Migrant*: conversión de líneas de voz de un actor a la voz del personaje para proyectos de fan dub, usando el índice completo para máxima fidelidad.
- Creación de contenido para redes: generación de versiones con timbre característico de fragmentos hablados o cantados, con el índice comprimido para previsualizaciones rápidas antes de renderizar en calidad final.
- Prototipado de voces para mods: integración en pipelines de modding del juego para sustituir assets de audio por versiones convertidas, dado el formato .pth compatible con Applio.
- Investigación en conversión de voz: banco de pruebas para comparar índice completo frente a comprimido y evaluar el efecto de pequeñas proporciones de canto en el dataset (2 % en este caso).
- Experimentación con ajuste de pitch: el modelo sirve para estudiar cómo el desplazamiento en semitonos afecta a la naturalidad en distintos registros (el autor documenta ajustes de −4 a +9 semitonos según la canción).
- Previsualización rápida en entornos con poca memoria: el índice comprimido de 31,6 MB permite iterar en máquinas modestas antes de pasar al índice completo de 1,04 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye ejemplos de audio comparativos (vocales aisladas y mezcla con acompañamiento) para cinco canciones, sin métricas objetivas como MOS, F0 RMSE ni similitud de hablante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; los checkpoints son pequeños (~55 MB cada uno), pero el índice completo de 1,04 GB debe cargarse en memoria, por lo que se recomienda al menos 4-8 GB de VRAM/RAM para el índice completo.
- GPU recomendadas: no especificadas por el autor; Applio funciona en GPU NVIDIA con CUDA. Una RTX 3060 o superior es suficiente para inferencia; para entrenamiento se recomienda mayor VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más, especialmente usando el índice comprimido de 31,6 MB.
- Opciones de despliegue: Applio (WebUI oficial), con los checkpoints en `logs/ZhirouPro/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Arquitectura | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| LiangZhirou-rvc-v2 | Conversión de voz (canto y habla) | RVC v2, 40 kHz, HiFi-GAN | zh | Propietaria (richopera-voice-model-license-v2.0) | 20 checkpoints, índice completo y comprimido |
| LiangZhirou-zh-gpt-sovits-v2proplus (mismo autor) | Texto a voz | GPT-SoVITS | zh | no disponible | Genera habla desde texto; complementario, no sustituto |
| RVC v2 base (pesos oficiales) | Conversión de voz | RVC v2 | multilingüe | no disponible | Modelo general sin timbre específico; base de este fine-tuning |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de texto a voz: requiere una grabación vocal de entrada; no genera habla desde texto.
- Entrada recomendada: pista vocal aislada y seca; usar la mezcla con acompañamiento degrada el resultado.
- El índice completo y el comprimido no deben cargarse simultáneamente.
- El índice comprimido puede introducir más artefactos en vocal runs y transiciones.
- El último checkpoint no es necesariamente el mejor; hay que comparar por canción.
- Desplazamientos extremos de pitch degradan la calidad; el autor recomienda probar ±1-2 semitonos alrededor del valor inicial.
- Idioma limitado al chino: no se documenta soporte para otras lenguas.
- Riesgo de artefactos y alucinaciones vocales en pasajes difíciles, inherente a la conversión de voz.
- Sesgos: al entrenarse sobre una única voz de personaje, reproduce sus características y no generaliza a otros timbres.
- Licencia propietaria: el uso comercial está sujeto a los términos de `richopera-voice-model-license-v2.0`; es necesario revisar `LICENSE.md` antes de cualquier explotación comercial.
- Posibles implicaciones de derechos sobre la voz del personaje y del videojuego *Migrant*; el autor no aclara la titularidad.
- Modelo con muy baja adopción (59 descargas, 0 likes): poca validación externa y soporte limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Richopera/LiangZhirou-rvc-v2
- Modelo GPT-SoVITS del mismo autor: https://huggingface.co/Richopera/LiangZhirou-zh-gpt-sovits-v2proplus
- Modelo base Applio: https://huggingface.co/IAHispano/Applio
- Repositorio Applio: https://github.com/IAHispano/Applio
- Dataset de voz: https://huggingface.co/datasets/Richopera/LiangZhirou-voice
- Página del juego *Migrant* en Steam: https://store.steampowered.com/app/1765350
- DOI: https://doi.org/10.57967/hf/11767
