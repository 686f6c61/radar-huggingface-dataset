# Tiendat88/PhoWhisper-small-mlx-8bit

## Resumen

PhoWhisper-small-mlx-8bit es una conversión comunitaria a 8 bits en formato MLX del modelo vinai/PhoWhisper-small, un sistema de reconocimiento automático de voz (ASR) especializado en vietnamita. Lo publica el usuario Tiendat88 en Hugging Face, no VinAI, y está pensado para ejecutarse en Mac con chip Apple silicon mediante la librería mlx-whisper.

Resuelve un problema muy concreto: llevar un modelo ASR en vietnamita de calidad a un tamaño de 258 MB y a un pico de memoria de 1,2 GB, de modo que pueda correr en portátiles y equipos de sobremesa con Apple silicon sin depender de GPU dedicadas. La cuantización a 8 bits de las capas Linear y Embedding (group_size=64) introduce una degradación mínima frente a la versión MLX en 16 bits: +0,38 puntos de WER en FLEURS vi (13,16 frente a 13,30) y prácticamente sin cambio en Common Voice 17 (11,42 frente a 11,46).

Es relevante ahora para desarrolladores que despliegan transcripción de voz en vietnamita en local sobre macOS, donde la cuantización permite reducir el peso a la mitad (258 MB frente a 481 MB) manteniendo el rendimiento dentro del intervalo de confianza del modelo sin cuantizar. El modelo base es Whisper-small de OpenAI, ajustado por VinAI para vietnamita, y esta variante conserva el formato Whisper completo (encoder-decoder transformer).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small), cuantizado a 8 bits en MLX |
| Parametros totales | No disponible en la ficha (base: Whisper-small, ~244 M en el modelo original; tamaño del repo: 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; ventana de audio Whisper estándar de 30 s) |
| Tipos de cuantizacion | 8-bit (MLX); capas Linear y Embedding con group_size=64, resto en 16-bit |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | BSD 3-Clause (Copyright (c) 2024 VinAI) |
| Formato de pesos | MLX (librería mlx-whisper; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper-small de OpenAI, un transformer encoder-decoder diseñado para reconocimiento automático de voz sobre fragmentos de audio de hasta 30 segundos. El modelo fue ajustado por VinAI para vietnamita y publicado como PhoWhisper en el ICLR 2024 Tiny Papers track.

Esta publicación concreta es una conversión de inferencia: se han cuantizado a 8 bits las capas Linear y Embedding con group_size=64, mientras que el resto de las capas se mantiene en 16 bits. No se ha reentrenado nada; el autor de la conversión no está afiliado a VinAI. No se dispone de información sobre volumen de datos de entrenamiento, composición del dataset ni uso de RLHF o DPO en la ficha proporcionada.

## Capacidades

- Reconocimiento automático de voz en vietnamita, incluido transcripción de archivos de audio.
- Extracción de texto plano con salida en formato de transcripción Whisper (campo `text`).
- Soporte de inferencia en Apple silicon mediante la librería mlx-whisper.
- Llamada mediante API de Python con parámetros de decodificación (language, condition_on_previous_text, without_timestamps).
- Capacidad de transcripción de audio en formato comprimido (MP3, etc.) previa decodificación con ffmpeg.
- No ofrece generación de texto, razonamiento, código, visión ni tool calling.

## Casos de uso

- Transcripción local de reuniones y notas de voz en vietnamita en Mac: el modelo se ejecuta con mlx-whisper sobre Apple silicon con un pico de 1,2 GB de memoria, adecuado para portátiles.
- Subtitulado de contenido audiovisual en vietnamita: se usa con `without_timestamps=True` para obtener solo el texto, recomendado por el autor para modelos PhoWhisper pequeños.
- Reconocimiento de voz en aplicaciones de productividad para macOS: integración directa en scripts Python usando `mlx_whisper.transcribe`, sin servicios en la nube.
- Investigación en ASR de vietnamita: punto de partida ligero y reproducible para comparar cuantización 8-bit frente a 4-bit y 16-bit.
- Prototipado de asistentes de voz en vietnamita en entornos sin GPU NVIDIA: al estar optimizado para silicon de Apple, no requiere hardware especializado.
- Herramientas offline de transcripción con requisitos de privacidad estrictos: los 258 MB de pesos permiten empaquetar el modelo junto con la aplicación y procesar audio sin salida a red.
- Evaluación de impacto de cuantización en WER: la ficha incluye diferencias con intervalos bootstrap del 95 %, útil para comparar con las variantes 4-bit y 16-bit.

## Benchmarks y rendimiento

Métricas de WER (%) en 300 frases aleatorias por conjunto de test, greedy (temperature=0), language="vi", without_timestamps=True:

| Variante | Tamaño | FLEURS vi | Common Voice 17 vi | Memoria pico |
|---|---|---|---|---|
| Original (PyTorch) | No disponible | 13,00 | 10,56 | No disponible |
| 16-bit (MLX, sin cuantizar) | 481 MB | 13,30 | 11,46 | 1,5 GB |
| 8-bit (este modelo) | 258 MB | 13,16 | 11,42 | 1,2 GB |
| 4-bit | 139 MB | 13,94 | 11,60 | 1,2 GB |

Diferencias de WER frente a 16-bit con intervalo de confianza al 95 % (paired bootstrap):

| Variante | FLEURS vi | Common Voice 17 vi |
|---|---|---|
| 8-bit | -0,38 … +0,03 | -0,31 … +0,18 |
| 4-bit | +0,14 … +1,16 | -0,76 … +1,05 |

Nota metodológica del autor: se ha eliminado puntuación, convertido a minúsculas y unificado la colocación de tildes. El modelo escribe números con letras mientras que las referencias de FLEURS usan dígitos, lo que infla el WER de FLEURS.

## Requisitos de hardware

- Memoria pico de inferencia: 1,2 GB según el autor en la medición sobre MLX.
- Tamaño de pesos: 258 MB en disco.
- Hardware objetivo: chips Apple silicon (Mac), que es el único backend soportado por mlx-whisper.
- CPU/GPU convencionales (A100, H100, RTX 4090): no aplica, el formato MLX está orientado a Apple silicon.
- Consumer GPU: no es el público objetivo; el modelo no se distribuye en GGUF ni safetensors estándar.
- Opciones de despliegue: mlx-whisper con Python (requiere ffmpeg); no hay soporte nativo documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Licencia | Formato | WER FLEURS vi |
|---|---|---|---|---|---|
| PhoWhisper-small-mlx-8bit | 258 MB | vi | BSD 3-Clause | MLX | 13,16 |
| PhoWhisper-small-mlx-4bit | 139 MB | vi | BSD 3-Clause | MLX | 13,94 |
| PhoWhisper-small MLX 16-bit | 481 MB | vi | BSD 3-Clause | MLX | 13,30 |
| PhoWhisper-small original (PyTorch) | No disponible | vi | BSD 3-Clause | PyTorch | 13,00 |

No se han identificado en la información proporcionada alternativas fuera del ecosistema PhoWhisper con datos comparables de benchmarks.

## Limitaciones y advertencias

- No se ha evaluado en audio largo, con ruido, con múltiples hablantes solapados ni en conversaciones telefónicas.
- El autor advierte de que los modelos PhoWhisper pequeños pueden omitir o repetir texto cuando se les pide incluir marcas de tiempo; recomienda `without_timestamps=True`.
- Solo soporta vietnamita; no se documentan otros idiomas.
- Sesgos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la ficha; el WER mide errores de transcripción, no contenido inventado.
- Licencia BSD 3-Clause con copyright de VinAI, que obliga a mantener el aviso de licencia y las cláusulas de redistribución; la conversión es comunitaria y no está respaldada por VinAI.
- La cuantización 8-bit está dentro del intervalo de confianza del modelo 16-bit en ambas métricas; la 4-bit presenta mayor dispersión.
- Dependencia de MLX y Apple silicon: no es desplegable en servidores Linux con GPUs convencionales en este formato.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/PhoWhisper-small-mlx-8bit
- Modelo base: https://huggingface.co/vinai/PhoWhisper-small
- Variante 4-bit: https://huggingface.co/Tiendat88/PhoWhisper-small-mlx-4bit
- Librería mlx-whisper: https://pypi.org/project/mlx-whisper/
- Paper PhoWhisper (ICLR 2024 Tiny Papers): https://openreview.net/forum?id=PhoWhisper (referencia del bibtex proporcionado; URL no disponible de forma explícita en la ficha)
