# Tiendat88/PhoWhisper-medium-mlx-8bit

## Resumen

PhoWhisper-medium-mlx-8bit es una conversión cuantizada a 8 bits del modelo vinai/PhoWhisper-medium, un sistema de reconocimiento automático del habla (ASR) especializado en vietnamita. La conversión la ha realizado el usuario de la comunidad Tiendat88 (sin afiliación con VinAI) y está empaquetada en formato MLX para su ejecución en Apple Silicon mediante la librería `mlx-whisper`.

El modelo parte de la arquitectura Whisper (transformer encoder-decoder de tipo seq2seq con atención) en su variante medium, cuyos parámetros totales no se detallan en la información proporcionada. La cuantización 8-bit reduce el repositorio a aproximadamente 814 MB (0,8 GB), lo que permite ejecutar reconocimiento de voz en vietnamita en equipos Mac con chip Apple sin necesidad de GPU dedicada, manteniendo una precisión practicamente idéntica a la versión de 16 bits.

Es relevante ahora porque ofrece una alternativa ligera y ejecutable en hardware de consumo para ASR en vietnamita, un idioma con menos recursos que el inglés, manteniendo una licencia permisiva BSD 3-Clause y un consumo de memoria pico medido de 1,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder seq2seq, modelo base medium) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (capas Linear y Embedding, `group_size=64`; resto en 16-bit) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | BSD 3-Clause |
| Formato de pesos | MLX (repositorio de 0,8 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion 8-bit de vinai/PhoWhisper-medium, que a su vez es un ajuste de la arquitectura Whisper de OpenAI para vietnamita. Al tratarse de una conversion post-entrenamiento, no se ha realizado un nuevo entrenamiento: se han cuantizado a 8 bits las capas Linear y Embedding con `group_size=64`, manteniendo el resto de la red en 16 bits. Es una conversion comunitaria realizada por Tiendat88, no oficial de VinAI.

Respecto a los datos de entrenamiento originales, el numero de tokens, la composicion del dataset y el uso de RLHF o DPO no se detallan en la informacion disponible. El modelo original (PhoWhisper) se documento en un articulo presentado en el track Tiny Papers de ICLR 2024 por Le, Nguyen y Nguyen.

## Capacidades

- Reconocimiento automático del habla en vietnamita (transcripcion de audio a texto).
- Adecuado para audio corto, con el parametro `without_timestamps=True` recomendado por el autor para evitar omisiones o repeticiones de texto en modelos PhoWhisper pequenos.
- Funciona en Apple Silicon (chip Apple) mediante `mlx-whisper`.
- No se reportan capacidades de tool calling, agentes, vision ni audio adicional mas alla de la transcripcion.
- Capacidad multilingue limitada a un unico idioma: vietnamita.

## Casos de uso

- Transcripcion de notas de voz en Mac: el modelo permite transcribir archivos de audio locales en vietnamita directamente en un equipo con chip Apple usando `mlx-whisper`, sin enviar audio a servicios en la nube, con un consumo pico de 1,8 GB.
- Generacion de subtitulos (sin marcas de tiempo): con `without_timestamps=True` se obtiene texto limpio para contenidos grabados en vietnamita, aprovechando la precision de 8,09 % WER en Common Voice 17.
- Procesamiento por lotes de entrevistas o llamadas grabadas: al ser un modelo de 814 MB y ejecutable localmente, se puede integrar en un pipeline que recorra muchos archivos de audio en un Mac sin costes de API.
- Prototipado de aplicaciones de voz para mercados vietnamitas: los desarrolladores pueden validar la calidad de transcripcion antes de escalar a infraestructura en produccion.
- Accesibilidad y documentacion: convertir grabaciones de reuniones o clases en vietnamita a texto para archivado o busqueda.
- Evaluacion comparativa de cuantizaciones: sirve como referencia de 8-bit frente a las variantes 16-bit (1,52 GB) y 4-bit (436 MB) para elegir el equilibrio memoria/precision.

## Benchmarks y rendimiento

Los resultados publicados por el autor de la conversion (WER %, menor es mejor, 300 clips aleatorios del conjunto de test; greedy `temperature=0`, `language="vi"`, `without_timestamps=True`, minusculas, sin puntuacion y con normalizacion de colocacion de tonos) son:

| Modelo | Tamano | FLEURS vi (WER %) | Common Voice 17 vi (WER %) | Memoria pico |
|---|---|---|---|---|
| Original (PyTorch) | no disponible | 11,29 | 8,09 | no disponible |
| 16-bit (MLX, sin cuantizar) | 1,52 GB | 11,64 | 8,09 | 2,2 GB |
| 8-bit (este modelo) | 814 MB | 11,63 | 8,09 | 1,8 GB |
| 4-bit | 436 MB | 11,78 | 8,45 | 1,4 GB |

Diferencias de WER frente a 16-bit (IC 95 %, bootstrap emparejado):

| Version | FLEURS vi | Common Voice 17 vi |
|---|---|---|
| 8-bit | -0,16 a +0,14 | +0,00 a +0,00 |
| 4-bit | -0,21 a +0,49 | -0,31 a +1,06 |

Nota metodologica del autor: el modelo escribe los numeros con letras mientras que las referencias de FLEURS usan cifras, lo que infla el WER en FLEURS. Asimismo, el modelo tiny 16-bit empeora de 19 % a 29 % de WER en Common Voice cuando se exigen marcas de tiempo, motivo por el cual se recomienda `without_timestamps=True`.

## Requisitos de hardware

- Memoria pico de inferencia medida: 1,8 GB para la version 8-bit (2,2 GB en 16-bit y 1,4 GB en 4-bit).
- Hardware objetivo: Apple Silicon (chips Apple M-series) mediante `mlx-whisper`; requiere `ffmpeg`.
- No se proporciona informacion sobre GPU NVIDIA (A100, H100, RTX 4090) ni sobre despliegue en vLLM, llama.cpp, Ollama o TGI; el formato MLX no es compatible de forma directa con esos runners.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 0,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS vi | WER CV17 vi | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PhoWhisper-medium-mlx-8bit | no disponible | no disponible | 11,63 | 8,09 | BSD 3-Clause | Hugging Face (0 descargas, 0 likes) |
| PhoWhisper-medium-mlx-16bit | no disponible | no disponible | 11,64 | 8,09 | BSD 3-Clause | Hugging Face (mismo autor) |
| PhoWhisper-medium-mlx-4bit | no disponible | no disponible | 11,78 | 8,45 | BSD 3-Clause | Hugging Face (mismo autor) |
| vinai/PhoWhisper-medium (original) | no disponible | no disponible | 11,29 | 8,09 | BSD 3-Clause | Hugging Face (modelo base) |

## Limitaciones y advertencias

- No evaluado con audio largo, ruidoso, con solapamiento de hablantes ni llamadas telefonicas.
- Modelo de un unico idioma (vietnamita); no soporta otros idiomas.
- Puede omitir o repetir texto si se le piden marcas de tiempo; se recomienda mantener `without_timestamps=True`.
- El WER en FLEURS puede estar inflado porque el modelo escribe numeros con letras y las referencias usan cifras.
- Conversion comunitaria de Tiendat88, no oficial de VinAI; sin descargas ni likes registrados en el momento de la consulta.
- Licencia BSD 3-Clause, Copyright (c) 2024 VinAI; es permisiva para uso comercial, pero se exige citar el articulo original.
- Riesgo de alucinacion o transcripciones erroneas en audio con vocabulario tecnico, nombres propios o acentos no representados en los datos de evaluacion.
- No se han reportado sesgos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/PhoWhisper-medium-mlx-8bit
- Modelo base: https://huggingface.co/vinai/PhoWhisper-medium
- Version 4-bit del mismo autor: https://huggingface.co/Tiendat88/PhoWhisper-medium-mlx-4bit
- Libreria mlx-whisper: https://pypi.org/project/mlx-whisper/
- Articulo original (ICLR 2024 Tiny Papers): PhoWhisper: Automatic Speech Recognition for Vietnamese, Thanh-Thien Le, Linh The Nguyen y Dat Quoc Nguyen.
