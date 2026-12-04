# nephrael/dicktator-whisper

## Resumen

DickTator Whisper es un repositorio de modelos de reconocimiento automatico del habla (ASR) basados en Whisper large-v3-turbo, distribuidos en formato ggml cuantizado a q5_0 para su uso con whisper.cpp. Lo publica el usuario nephrael como parte de la aplicacion de diccionario DickTator, donde estos modelos se emplean para busqueda por voz totalmente offline. El repositorio no contiene un modelo entrenado desde cero, sino dos artefactos derivados: una version cuantizada del modelo ivrit-ai/whisper-large-v3-turbo-ggml (optimizado para hebreo) y una copia sin modificar del ggml-large-v3-turbo-q5_0.bin oficial de ggerganov/whisper.cpp.

El interes practico reside en que empaqueta en un unico repositorio de 1,1 GB dos modelos listos para inferencia local en CPU con whisper.cpp, cubriendo hebreo (he) y ruso (ru) segun los metadatos de idioma declarados. La cuantizacion q5_0 reduce el peso del modelo large-v3-turbo (aproximadamente 809 millones de parametros en su version original) a un tamano manejable para dispositivos sin GPU dedicada, manteniendo una calidad de transcripcion razonable.

Es relevante para desarrolladores que necesiten ASR offline multilingue (hebreo y ruso) en entornos con recursos limitados, integrado en aplicaciones de escritorio o moviles mediante whisper.cpp, sin dependencia de servicios en la nube. La licencia Apache-2.0 del repositorio facilita su redistribucion, aunque el modelo base de whisper.cpp figura como MIT en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | no disponible (el modelo base large-v3-turbo ronda los 809 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | q5_0 (ggml) |
| Idiomas soportados | he (hebreo), ru (ruso) |
| Licencia | Apache-2.0 (repositorio); modelo base whisper.cpp bajo MIT |
| Formato de pesos | ggml (.bin) para whisper.cpp |

## Arquitectura y entrenamiento

Los artefactos incluidos derivan de Whisper large-v3-turbo, la variante "turbo" de la familia Whisper de OpenAI, que reduce el numero de capas del decoder respecto a large-v3 para acelerar la inferencia manteniendo el encoder. La model card no aporta detalles sobre el entrenamiento original; se limita a indicar que el fichero `ggml-ivrit-large-v3-turbo-q5_0.bin` procede de ivrit-ai/whisper-large-v3-turbo-ggml y fue cuantizado con la herramienta `whisper-quantize`, mientras que `ggml-large-v3-turbo-q5_0.bin` es una copia sin cambios del publicado por ggerganov/whisper.cpp.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO (no aplicable en un modelo ASR). La innovacion tecnica relevante es la cuantizacion q5_0 a formato ggml, que permite ejecutar el modelo en CPU con whisper.cpp reduciendo el uso de memoria frente a los pesos en punto flotante. Los tamanos y sumas de verificacion SHA-256 de cada fichero se detallan en el `manifest.json` del repositorio.

## Capacidades

- Transcripcion automatica del habla (speech-to-text) offline para hebreo y ruso.
- Ejecucion local en CPU mediante whisper.cpp, sin conexion a red.
- Deteccion y transcripcion de audio en ventanas de 30 segundos propias de Whisper.
- Uso como motor de busqueda por voz en la aplicacion DickTator (caso de uso declarado por el autor).
- Formato ggml optimizado para despliegue ligero en dispositivos con recursos limitados.
- No se documentan capacidades de traduccion, diarizacion, tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Busqueda por voz offline en aplicaciones de diccionario: el modelo transcribe la consulta hablada del usuario en hebreo o ruso para resolverla contra una base de datos local, sin enviar audio a servidores externos.
- Aplicaciones de escritorio sin conectividad: integracion via whisper.cpp para dictado o transcripcion en entornos aislados o con requisitos de privacidad estrictos.
- Herramientas de accesibilidad: conversion de voz a texto en tiempo casi real en CPU para usuarios con dificultades de tecleado en hebreo o ruso.
- Prototipado rapido de ASR: al ser ficheros ggml listos para usar, permiten montar un pipeline de transcripcion en minutos sin entrenamiento ni conversion adicional.
- Transcripcion de notas de voz en dispositivos de gama baja: la cuantizacion q5_0 reduce la huella de memoria, lo que facilita su ejecucion en portatiles sin GPU.
- Investigacion comparativa de ASR: sirve como referencia cuantizada para medir la perdida de calidad frente a pesos completos en tareas de hebreo y ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,1 GB; la inferencia con q5_0 en whisper.cpp requiere del orden de 1-2 GB de memoria, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible; el formato ggml esta pensado principalmente para CPU.
- Cabe en GPU consumer: no confirmado; el diseno apunta a ejecucion en CPU sin GPU dedicada.
- Opciones de despliegue: whisper.cpp (formato nativo ggml); no se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| DickTator Whisper (este repo) | no disponible | no disponible | he, ru | Apache-2.0 | ggml q5_0 |
| ivrit-ai/whisper-large-v3-turbo-ggml | no disponible | no disponible | he (principal) | no disponible | ggml |
| ggerganov/whisper.cpp (large-v3-turbo) | ~809 M (base) | no disponible | multilingue | MIT | ggml |

La comparativa se limita a los modelos citados en la propia model card; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.
- Solo se declaran los idiomas hebreo y ruso; el rendimiento en otros idiomas no esta garantizado.
- La cuantizacion q5_0 introduce perdida de precision respecto a los pesos originales; no se documenta su impacto en la tasa de error.
- Riesgo de alucinacion y errores de transcripcion inherentes a los modelos Whisper, especialmente en audio con ruido o acentos marcados.
- La licencia Apache-2.0 del repositorio no cubre necesariamente los derechos del modelo base; el fichero de whisper.cpp figura como MIT, pero conviene verificar la procedencia de ivrit-ai antes de un uso comercial.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de robustez.
- El repositorio es un empaquetado de artefactos de terceros, no un modelo entrenado por el autor; la responsabilidad sobre la calidad recae en los modelos de origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nephrael/dicktator-whisper
- Modelo de origen hebreo: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo-ggml
- Repositorio whisper.cpp: https://huggingface.co/ggerganov/whisper.cpp
