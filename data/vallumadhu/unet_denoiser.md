# vallumadhu/unet_denoiser

## Resumen

UNet Denoiser es un modelo de mejora de voz (speech enhancement) basado en una arquitectura U-Net consciente de la fase, con 8,6 millones de parámetros, desarrollado por el usuario vallumadhu. Su tarea es eliminar ruido de fondo de grabaciones de voz y devolver audio limpio, operando dentro de la categoría `audio-to-audio` de Hugging Face.

El modelo se entrenó sobre el conjunto de datos VoiceBank-DEMAND, un corpus de referencia habitual en la investigación de reducción de ruido de voz. Su principal atractivo es el tamaño reducido: con menos de 9 millones de parámetros, está pensado para ser ligero y desplegable en entornos con recursos limitados, a diferencia de los modelos generativos de audio de gran escala.

Es relevante ahora porque la eliminación de ruido en tiempo real es una necesidad transversal en telefonía, transcripción automática, asistentes de voz y pipelines de audio en producción, donde los modelos grandes resultan inviables por latencia y coste. No obstante, el repositorio tiene 0 descargas y un tamaño de 0,0 GB en el momento de la consulta, lo que sugiere que los pesos no están publicados o el repositorio está vacío.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net consciente de la fase (phase-aware U-Net) |
| Parametros totales | 8,6 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (tamaño del repo: 0,0 GB) |

## Arquitectura y entrenamiento

El modelo emplea una U-Net, arquitectura de red convolucional con conexiones de salto entre codificador y decodificador, adaptada al dominio del audio. La descripción del autor indica que es "phase-aware", es decir, que tiene en cuenta la información de fase de la señal, un aspecto habitualmente descuidado en los modelos que operan solo sobre magnitud espectral y que mejora la calidad perceptual del audio reconstruido.

El entrenamiento se realizó sobre VoiceBank-DEMAND, un dataset estándar de mejora de voz que combina grabaciones de voz con ruidos de fondo de distintas categorías. No se dispone de información sobre el número de épocas, la función de pérdida, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos o ajuste fino. Tampoco hay datos sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Eliminación de ruido de fondo en grabaciones de voz (speech denoising / noise suppression).
- Mejora de inteligibilidad de voz en entornos ruidosos.
- Procesamiento audio-a-audio: recibe audio ruidoso y devuelve audio limpio.
- Modelo consciente de la fase, lo que permite reconstruir la señal con información de fase además de magnitud.
- Tamaño reducido (8,6 M de parámetros) que facilita la inferencia en CPU y dispositivos con poca memoria.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es un modelo puramente de audio.
- Solo etiquetado para inglés, aunque al operar sobre señal de voz la dependencia del idioma es menor que en modelos de texto.

## Casos de uso

- **Limpieza de audio para transcripción automática (ASR):** el modelo se coloca como preprocesado antes de un sistema de reconocimiento de voz; al reducir el ruido de fondo, mejora la precisión de la transcripción en grabaciones de llamadas o reuniones. Es adecuado por su bajo coste computacional, que permite procesar audio casi en tiempo real.
- **Telefonía y VoIP:** integrado en el pipeline de captura de audio de una aplicación de llamadas, elimina ruido ambiental (tráfico, teclado, ventiladores) antes de codificar la señal, mejorando la calidad percibida por el interlocutor.
- **Grabación de podcasts y vídeo:** como etapa de postproducción, limpia tomas grabadas en habitaciones no tratadas acústicamente. Su tamaño permite ejecutarlo en un portátil sin GPU dedicada.
- **Asistentes de voz y dispositivos IoT:** al requerir menos de 9 millones de parámetros, puede desplegarse en dispositivos con recursos limitados (Raspberry Pi, altavoces inteligentes) para limpiar la señal del micrófono antes de la detección de palabra clave.
- **Preprocesado de datasets de audio:** para investigadores que necesitan normalizar y limpiar grandes volúmenes de grabaciones antes de entrenar otros modelos (ASR, diarización, clasificación de emociones), el modelo ofrece una pasada de denoising rápida y ligera.
- **Atención al cliente con grabaciones de llamadas:** las centralitas pueden aplicar el modelo a las grabaciones almacenadas para mejorar su calidad antes de análisis posteriores (sentimiento, cumplimiento, resumen automático).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor menciona VoiceBank-DEMAND como dataset de entrenamiento, pero no incluye métricas como PESQ, STOI o SI-SDR en la model card, ni comparaciones con otros modelos.

## Requisitos de hardware

- **VRAM estimada:** con 8,6 millones de parámetros, los pesos en precisión completa (FP32) ocupan aproximadamente 34 MB; en FP16, unos 17 MB. La VRAM necesaria para inferencia es mínima (del orden de cientos de MB incluyendo buffers de audio), aunque no se han publicado cifras oficiales.
- **GPU recomendadas:** cualquier GPU moderna es sobrada; el modelo está diseñado para funcionar incluso en CPU. No requiere A100, H100 ni RTX 4090.
- **GPU de consumo:** cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU, y es viable en CPU pura.
- **Opciones de despliegue:** no se especifican frameworks de despliegue (vLLM, llama.cpp, Ollama o TGI no son aplicables a un modelo de audio de este tipo). La model card enlaza una demo Gradio en Hugging Face Spaces y un repositorio de GitHub (StemSplit) con el código fuente.
- **Latencia y throughput:** no disponible. No se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de comparaciones oficiales, por lo que la comparativa se limita a características estructurales conocidas de alternativas habituales en mejora de voz.

| Modelo | Parametros | Arquitectura | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UNet Denoiser (vallumadhu) | 8,6 M | U-Net phase-aware | Denoising de voz (audio-a-audio) | MIT | Repo HF con 0,0 GB (pesos no verificables) |
| Demucs (Meta) | ~80-300 M según variante | U-Net / Transformer híbrido | Separación de fuentes y denoising | MIT | Público en GitHub y HF |
| DeepFilterNet | ~2-5 M | Red híbrida con filtrado en frecuencia | Denoising en tiempo real | MIT / Apache-2.0 según versión | Público en GitHub |
| Facebook Denoiser (denoiser) | ~10-20 M | U-Net sobre espectrograma | Denoising de voz | MIT | Público en GitHub |

La comparativa de rendimiento (PESQ, STOI) no está disponible para UNet Denoiser.

## Limitaciones y advertencias

- **Pesos no verificables:** el tamaño del repositorio es de 0,0 GB, lo que indica que los archivos de pesos pueden no estar publicados o accesibles; conviene comprobar el repo antes de integrarlo en producción.
- **Sin métricas publicadas:** no hay resultados de PESQ, STOI ni SI-SDR, por lo que no es posible evaluar su calidad objetiva frente a alternativas.
- **Entrenamiento limitado a VoiceBank-DEMAND:** el modelo puede generalizar mal a tipos de ruido o condiciones acústicas no representadas en ese dataset (reverberación fuerte, ruido no estacionario, música de fondo).
- **Idioma:** etiquetado solo para inglés; aunque el denoising es en gran medida independiente del idioma, la voz de entrenamiento es inglesa y podría degradar ligeramente el rendimiento con otros idiomas.
- **Riesgo de artefactos:** los modelos de denoising pueden introducir artefactos musicales o distorsión en la voz, especialmente en segmentos con relación señal-ruido muy baja.
- **Licencia MIT:** permite uso comercial sin restricciones, pero el autor no ofrece garantías ni soporte.
- **Madurez del proyecto:** 0 descargas y 2 likes en el momento de la consulta; es un proyecto personal sin validación comunitaria extensa.
- **No apto para tareas de texto:** no tiene capacidades de generación de texto, razonamiento ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/vallumadhu/unet_denoiser
- Demo Gradio en Hugging Face Spaces: https://huggingface.co/spaces/dropperhoonmein/unet-denoiser
- Repositorio GitHub (StemSplit): https://github.com/vallumadhu/StemSplit
