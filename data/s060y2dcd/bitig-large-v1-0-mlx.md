# s060y2dcd/bitig-large-v1.0-mlx

## Resumen

Bitig Large 1.0 MLX es la conversion al formato MLX (Apple Silicon) de Bitig Large 1.0, un ajuste fino en turco de Whisper Large v3 desarrollado por el colectivo turkish-sa-asr. El modelo original parte de los pesos de openai/whisper-large-v3 y se ha especializado en reconocimiento automatico del habla (ASR) para turco, manteniendo la arquitectura encoder-decoder transformer propia de Whisper. Esta version concreta la publica el usuario s060y2dcd y su unico proposito es permitir la ejecucion nativa del modelo en runtimes MLX, como el servidor Whisper de VoxtMini, sin necesidad de convertir los pesos manualmente.

El modelo resuelve el problema de la transcripcion de audio en turco con un rendimiento superior al de Whisper Large v3 generico, que tiende a degradarse en idiomas con menos representacion en sus datos de entrenamiento. Al conservar el vocabulario y el tokenizador de Whisper Large v3, la conversion mantiene plena compatibilidad con las herramientas y pipelines existentes para Whisper, lo que facilita su integracion en flujos ya establecidos.

Con 1.541.571.200 parametros (aproximadamente 1,54 mil millones) y un repositorio de 3,1 GB en precision float16, el modelo se posiciona en la gama de Whisper Large, lo que exige recursos de memoria considerables pero sigue siendo viable en hardware de consumo con la cuantizacion adecuada. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales mas alla de las obligaciones de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3) |
| Parametros totales | 1.541.571.200 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana nativa de Whisper; no disponible el limite total en tokens) |
| Tipos de cuantizacion | float16 en el repositorio; no cuantizado en origen (convertible a 4-bit/8-bit con herramientas MLX) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, float16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper Large v3: un encoder transformer que procesa espectrogramas mel de audio y un decoder transformer autorregresivo que genera tokens de transcripcion. Whisper Large v3 emplea 32 capas de encoder y 32 de decoder, con atencion multi-cabeza estandar y una dimension de modelo de 1280. La entrada de audio se divide en ventanas de 30 segundos que el encoder procesa de forma independiente, lo que condiciona el contexto efectivo a esa duracion por segmento.

El ajuste fino original de turkish-sa-asr parte de los pesos de openai/whisper-large-v3 y entrena sobre datos de habla en turco, entre los que se incluye Common Voice 27 segun la model card. No se dispone de informacion sobre el numero exacto de tokens de audio, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card del autor de la conversion no detalla el proceso de entrenamiento del modelo base. La conversion a MLX se realizo con el script convert.py de mlx-examples/whisper usando dtype float16, sin cuantizacion, renombrando y reorganizando los pesos de Bitig para el formato MLX. El tokenizador y el vocabulario son los de Whisper Large v3, con 1.609 tokens anadidos identicos a los del modelo original.

## Capacidades

- Transcripcion de audio a texto en turco con calidad de ajuste fino especializado.
- Reconocimiento automatico del habla sobre ventanas de 30 segundos, con posibilidad de concatenar segmentos para audio mas largo.
- Deteccion de idioma limitada al turco (el modelo esta especializado en un unico idioma).
- Generacion de marcas de tiempo a nivel de segmento propias de Whisper.
- Compatibilidad con el ecosistema Whisper: tokenizador, generation_config y vocabulario estandar.
- Ejecucion nativa en Apple Silicon mediante MLX, con soporte para el servidor Whisper de VoxtMini.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de capacidades de vision, audio generativo ni modo thinking.

## Casos de uso

- Transcripcion de reuniones y entrevistas en turco: el modelo procesa audio dividido en ventanas de 30 segundos y genera transcripciones con marcas de tiempo, adecuado para actas automaticas en empresas turcas.
- Subtitulado de video en turco: la salida con timestamps de Whisper permite generar ficheros SRT directamente, integrándose en pipelines de postproduccion.
- Atencion al cliente por voz: transcripcion de llamadas para analisis de calidad y busqueda de texto en grabaciones, con la ventaja de ejecucion local en equipos Apple Silicon.
- Investigacion linguistica en turco: corpus de habla transcritos de forma automatica para estudios foneticos o de variacion dialectal, con la ventaja de que el modelo corre en portatiles Mac sin GPU dedicada.
- Aplicaciones de accesibilidad: dictado y transcripcion en tiempo real en macOS o iOS mediante MLX, sin enviar audio a servidores externos.
- Archivado y digitalizacion de contenido audiovisual turco: conversion masiva de archivos de audio a texto indexable, aprovechando la licencia Apache 2.0 para uso comercial.
- Prototipado rapido en entornos Apple: desarrollo de asistentes de voz o herramientas de notas con MLX, sin necesidad de configurar CUDA ni dependencias de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,1 GB en float16 para los pesos; el pico de memoria durante la inferencia con audio de 30 segundos ronda los 4-6 GB segun el runtime.
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) es el objetivo nativo de esta conversion MLX. En hardware NVIDIA, el modelo puede ejecutarse con PyTorch o vLLM tras convertir los pesos, pero esta version concreta esta pensada para MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon con al menos 8 GB de memoria unificada; en NVIDIA, una RTX 3060 de 12 GB o superior es suficiente en float16.
- Opciones de despliegue: MLX (mlx-examples/whisper, servidor Whisper de VoxtMini), llama.cpp con soporte Whisper, faster-whisper y transformers con el modelo base original.
- Latencia y throughput: no disponibles en la informacion proporcionada; en Apple Silicon se espera una latencia de pocos segundos por ventana de 30 segundos, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bitig Large 1.0 MLX | 1,54 B | 30 s por ventana | Turco | Apache 2.0 | Hugging Face (esta ficha) |
| openai/whisper-large-v3 | 1,55 B | 30 s por ventana | Multilingue (99 idiomas) | Apache 2.0 | Hugging Face, ampliamente desplegado |
| Whisper Large v3 Turbo | 809 M | 30 s por ventana | Multilingue | Apache 2.0 | Hugging Face |
| Modelos ASR turcos especializados (p. ej. variantes de Wav2Vec2) | variable | variable | Turco | variable | Hugging Face |

La ventaja principal de Bitig frente a Whisper Large v3 generico es la especializacion en turco, que suele traducirse en menor tasa de error en ese idioma. Frente a Whisper Large v3 Turbo, Bitig ofrece mas parametros y presumiblemente mayor precision a costa de velocidad. No se dispone de datos de benchmarks que permitan cuantificar la mejora.

## Limitaciones y advertencias

- El modelo solo soporta turco; el uso con otros idiomas producira transcripciones incorrectas o traducciones no deseadas.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto plausible en segmentos con silencio, ruido o audio ininteligible.
- La ventana de contexto de 30 segundos obliga a segmentar audios largos, lo que puede introducir errores en las fronteras entre segmentos.
- El entrenamiento incluye Common Voice 27, cuyos terminos exigen declarar las salidas como generadas por maquina; la model card indica que las transcripciones de este modelo lo son.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion del modelo base.
- Esta conversion MLX no esta cuantizada; para reducir memoria hay que aplicar cuantizacion adicional con herramientas MLX, lo que puede degradar la precision.
- El repositorio tiene 0 descargas y fue creado en diciembre de 2026, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.
- No se dispone de informacion sobre sesgos especificos del ajuste fino turco ni sobre el rendimiento en acentos o dialectos regionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s060y2dcd/bitig-large-v1.0-mlx
- Modelo base: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0
- Whisper Large v3 original: https://huggingface.co/openai/whisper-large-v3
- Script de conversion MLX: https://github.com/ml-explore/mlx-examples/tree/main/whisper
- Repositorio MLX: https://github.com/ml-explore/mlx
